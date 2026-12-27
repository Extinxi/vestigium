"""Vestigium's own small program: makes the vault, searches it, saves facts and guards what an AI may do. Only Python's own library.

    vestigium.py new "My notes" [--in FOLDER] [--universe]   a vault with a first set of folders, and a note that explains them
    vestigium.py use FOLDER                                  a folder of Markdown notes you have already
    vestigium.py where | find WORDS | show NOTE | today | check
    vestigium.py add "FACT" --source "said by the user"      one line in the memory note, with its date and source
    vestigium.py hook start | hook guard                     what Claude Code calls (hooks/hooks.json)
"""
import argparse
import difflib
import json
import math
import os
import re
import shutil
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

HOW, MEMORY = "How this vault works.md", "Memory/What I remember.md"
SKIP = {"Templates", "_to_delete", "node_modules", "99_TEMPLATES"}
FOLDERS = {
    "Inbox": "What has no place yet",
    "Notes": "What you want to know again. One subject in each note, with a name that says what it is",
    "Projects": "One note for each project: what it is, where it stands and its next steps",
    "Memory": "What the AI remembers about you, one line for each fact. Change or remove a line as you like",
    "Private": "For you only. The guard keeps Claude Code from opening these notes",
    "Templates": "The beginnings of new notes. The search leaves them out",
}
GUIDE = """# How this vault works

A normal folder with plain text files. Open it in Obsidian with "Open folder as vault", or use any editor.

## Where things go
{rows}

## Before something is saved
1. Would I miss it in a month? If not, it isn't kept.
2. Is there a note about it already? Then it goes into that one.
3. One place for each fact, and links from everywhere else: `[[Name of the note]]`.
4. Is it only for me? Then `private: true` stands at the top of the note, or it lies in Private.
5. Passwords, codes, keys and card numbers never go in here.

## At the top of a note
`type` says what it is, `created` when, and `source` where it came from.

## Make it yours
Rename the folders, add your own, and write here how you want it. The AI reads this note first.
"""
PROJECT = "---\ntype: project\nstatus: active\ncreated: {{date}}\nsource: \n---\n# {{title}}\n\nWhat it is, in two sentences.\n\n## Next steps\n- [ ] \n"

SECRET_FILE = re.compile(r"^(?:\.env(?!\.(?:example|sample|template|dist)$)(?:\..+)?|\.netrc|_netrc|\.git-credentials|\.pypirc|\.npmrc|id_(?:rsa|dsa|ecdsa|ed25519)|.+\.(?:kdbx?|pfx|p12|ppk)"
                         r"|logins\.json|key[34]\.db|\.?credentials(?:\.json)?)$", re.I)
SECRET_FOLDER = {".ssh", ".gnupg", ".aws", ".azure", ".kube"}
SECRET_TEXT = re.compile(r"\b(?:password|passcode|pin(?: code)?|2fa code|recovery (?:code|key)|api[ _-]?key|secret key|access token|cvc|cvv)\b\s*(?:is|=|:)\s*\S{3,}"
                         r"|\b(?:sk-[\w-]{16,}|gh[pousr]_\w{20,}|github_pat_\w{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-[\w-]{10,})|-----BEGIN [A-Z ]*PRIVATE KEY-----|\b(?:\d[ -]?){15,16}\b", re.I)
ASK = (  # (what it looks like, why a person should say yes)
    (r"\brm\s+(?:-\w+\s+|--\w[\w-]*\s+)*(?:-\w*[rR]|--recursive)|\bRemove-Item\b(?=.*\s-Rec)|\b(?:rmdir|rd|del)\b(?=.*\s/s\b)|\bfind\b.*\s-delete\b|\bshred\b|\b(?:mkfs|diskpart)\b|\bformat\s+[a-z]:", "It deletes for good"),
    (r"\bgit\s+(?:-C\s+\S+\s+)?(?:reset\s+--hard|clean\s+-\w*f|checkout\s+--\s|stash\s+(?:drop|clear)|branch\s+-D)", "It throws away work that isn't saved anywhere else"),
    (r"\bgit\s+(?:-C\s+\S+\s+)?push\b.*(?:\s--force|\s-f\b|\s\+\w)", "It replaces history that others may have"),
    (r"\bgh\s+repo\s+(?:create|edit)\b.*(?:--public\b|--visibility[ =]public)|\bgh\s+(?:release|gist)\s+create\b|\b(?:npm|pnpm|yarn|cargo)\s+publish\b|\btwine\s+upload\b", "It makes something public"),
    (r"\bgh\s+repo\s+delete\b", "It can't be undone"),
)
COMMON = set("the and that this with from have has had not are was were you your for but they what when where which who will would can could should about into more some than then there their our his her its use uses using also just very".split())


# --- the vault ---------------------------------------------------------------

def settings() -> Path:
    return Path(os.environ.get("VESTIGIUM_HOME") or Path.home()) / ".vestigium.json"


def vault() -> Path | None:
    """The vault in use: VESTIGIUM_VAULT, the folder Claude works in when it is one, or the one chosen with new or use."""
    if os.environ.get("VESTIGIUM_VAULT"):
        there = Path(os.environ["VESTIGIUM_VAULT"])
        return there if there.is_dir() else None
    here = Path.cwd()
    for folder in (here, *here.parents):
        if (folder / HOW).is_file():
            return folder
    try:
        there = Path(json.loads(settings().read_text(encoding="utf-8"))["vault"])
        return there if there.is_dir() else None
    except (OSError, ValueError, KeyError, TypeError):
        return None


def need() -> Path:
    v = vault()
    if not v:
        raise SystemExit("There is no vault yet. Make one with: new \"My notes\", or point to a folder of notes with: use FOLDER")
    return v


def choose(folder: Path) -> None:
    settings().write_text(json.dumps({"vault": str(folder)}, indent=2), encoding="utf-8")


def put(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def new(name: str, within: Path, universe: bool = False) -> Path:
    if not re.fullmatch(r"\w[\w &'-]{0,38}", name) or re.fullmatch(r"(?:con|prn|aux|nul|com\d|lpt\d)", name, re.I):
        raise SystemExit("Give it a short name with letters and numbers")
    folder = within.expanduser().resolve() / name
    if folder.exists() and any(folder.iterdir()):
        raise SystemExit(f"{folder} is there already, with something in it. Nothing was changed. To use it as it is: use \"{folder}\"")
    for part in FOLDERS:
        (folder / part).mkdir(parents=True, exist_ok=True)
    top = f"---\ntype: guide\ncreated: {date.today()}\nsource: made by Vestigium\n---\n"
    put(folder / HOW, top + GUIDE.format(rows="\n".join(f"- **{k}**: {v}." for k, v in FOLDERS.items())))
    put(folder / "Home.md", top + f"# {name}\n\n[[How this vault works]] · [[What I remember]]\n\n## Projects\n")
    put(folder / MEMORY, top + "# What I remember\n\nOne line for each fact, with its date and where it came from.\n\n")
    put(folder / "Templates/Project.md", PROJECT)
    put(folder / ".obsidian/app.json", json.dumps({"newFileLocation": "folder", "newFileFolderPath": "Inbox", "alwaysUpdateLinks": True}, indent=2) + "\n")
    put(folder / ".obsidian/templates.json", json.dumps({"folder": "Templates"}) + "\n")
    if universe:
        to = folder / ".obsidian/plugins/vestigium-universe"
        shutil.copytree(Path(__file__).resolve().parent.parent / "obsidian/vestigium-universe", to)
        look = json.loads((to / "vault.json").read_text(encoding="utf-8"))
        put(to / "vault.json", json.dumps({**look, "name": name, "title": name.upper()}, indent=2) + "\n")
        put(folder / ".obsidian/community-plugins.json", '["vestigium-universe"]\n')
    choose(folder)
    return folder


# --- notes -------------------------------------------------------------------

def text_of(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8-sig", errors="replace")
    except OSError:
        return ""


def head(text: str) -> dict:
    """The simple `name: value` lines at the top of a note."""
    m = re.match(r"---\s*\n(.*?)\n---\s*(?:\n|$)", text, re.S)
    return {k.strip().lower(): v.strip().strip("\"'") for k, _, v in (line.partition(":") for line in m[1].splitlines()) if v.strip()} if m else {}


def is_private(path: Path, root: Path, text: str | None = None) -> bool:
    try:
        parts = path.resolve().relative_to(root.resolve()).parts
    except (ValueError, OSError):
        return False
    return "private" in (p.casefold() for p in parts[:-1]) or path.suffix.lower() == ".md" and head(text_of(path) if text is None else text).get("private", "").lower() in ("true", "yes")


def notes(root: Path) -> tuple[list[tuple[Path, str]], int]:
    """The notes an AI may read, and how many private ones were left out."""
    found, hidden = [], 0
    for folder, below, files in os.walk(root):
        below[:] = sorted(d for d in below if d not in SKIP and not d.startswith("."))
        for name in sorted(files):
            if name.lower().endswith(".md"):
                path = Path(folder) / name
                text = text_of(path)
                if is_private(path, root, text):
                    hidden += 1
                else:
                    found.append((path, text))
    return found, hidden


def words(text: str) -> list[str]:
    return [w[:-1] if len(w) > 4 and w.endswith("s") else w for w in re.findall(r"[^\W_]{2,}", text.casefold()) if w not in COMMON]


def find(root: Path, asked: str, most: int = 8) -> tuple[list[dict], int]:
    """The best notes for these words. Rare words count most, and a word in the name counts more than one in the text."""
    all_, hidden = notes(root)
    want = set(words(asked))
    bags = [(p, t, set(words(p.stem)), words(t)) for p, t in all_]
    weigh = {w: math.log(1 + len(bags) / (1 + sum(w in name or w in body for _, _, name, body in bags))) for w in want}
    hits = []
    for path, text, name, body in bags:
        points = sum(weigh[w] * (3 * (w in name) + min(body.count(w), 5) / (1 + len(body) / 800)) for w in want)
        if points > 0:
            lines = [(sum(weigh[w] for w in want & set(words(line))), n, line.strip()) for n, line in enumerate(text.splitlines(), 1) if line.strip() and not line.startswith("---")]
            _, n, line = max(lines, key=lambda x: (x[0], -x[1]), default=(0, 1, ""))
            hits.append({"points": points, "path": path.relative_to(root).as_posix(), "line": n, "text": line[:240], "has": sorted(want & (name | set(body))), "status": head(text).get("status", "")})
    return sorted(hits, key=lambda h: -h["points"])[:most], hidden


def show(root: Path, place: str) -> str:
    """One whole note, when it is in the vault and not private."""
    path = (root / place).resolve()
    if root.resolve() not in path.parents or path.suffix.lower() != ".md" or any(p.startswith(".") for p in path.relative_to(root.resolve()).parts) or not path.is_file():
        raise SystemExit(f"There is no note {place} in the vault")
    if is_private(path, root):
        raise SystemExit("That note is marked private, so it isn't sent to an AI")
    return text_of(path)


def add(root: Path, fact: str, source: str) -> str:
    """One line in the memory note. Says no to secrets and to what is there already, and names lines that may say something else."""
    fact = " ".join(fact.split()).strip()
    if SECRET_TEXT.search(fact):
        raise SystemExit("Not saved: that looks like a password, code, key or card number. Those never go in the vault")
    if not fact or len(fact) > 400:
        raise SystemExit("Not saved: give one fact, shorter than 400 letters")
    note = root / MEMORY
    text = text_of(note) or "# What I remember\n\n"
    old = [line for line in text.splitlines() if line.startswith("- ")]
    bare = lambda line: re.sub(r"^- (?:\d{4}-\d\d-\d\d )?|\s*\(source: .*\)$", "", line).casefold().rstrip(".")
    for line in old:
        if difflib.SequenceMatcher(None, bare(line), fact.casefold().rstrip(".")).ratio() > 0.95:
            return f"It is there already: {line[2:]}"
    mine = set(words(fact))
    near = [line for line in old if len(mine & set(words(bare(line)))) >= 2]
    put(note, text.rstrip("\n") + ("\n" if old else "\n\n") + f"- {date.today()} {fact} (source: {' '.join(source.split())})\n")
    if fact not in text_of(note):
        raise SystemExit("Not saved: the note doesn't show it afterwards")
    return f"Saved in {MEMORY}: {fact}" + ("\nThese lines are about something close. If one is no longer true, ask which counts and correct it:\n" + "\n".join(near[:5]) if near else "")


def today(root: Path, now: date | None = None) -> str:
    """Projects with their next step, and open tasks with a date. Read from the notes, never guessed."""
    now, projects, due = now or date.today(), [], []
    all_, hidden = notes(root)
    for path, text in all_:
        top = head(text)
        place = path.relative_to(root).as_posix()
        if top.get("type") == "project" and top.get("status", "active").lower() == "active":
            part = re.search(r"^#+ (?:next(?: steps?)?|to do)\s*\n(.*?)(?=^#|\Z)", text, re.I | re.M | re.S)
            step = next((s.strip() for s in re.findall(r"^\s*(?:[-*]|\d+\.) (?!\[[xX]\])(?:\[ \] )?(.+)$", part[1], re.M) if s.strip() and s.strip() != "[ ]"), "") if part else ""
            projects.append(f"- {path.stem} ({place}): {step[:160] or 'no next step written'}")
        for task in re.findall(r"^\s*[-*] \[ \] (.+)$", text, re.M):
            m = re.search(r"\b(\d{4}-\d\d-\d\d)\b", task)
            try:
                day = date.fromisoformat(m[1]) if m else None
            except ValueError:
                day = None
            if day and day <= now + timedelta(14):
                due.append((day, f"- {day} {'LATE ' if day < now else ''}{task.replace(m[1], '').strip(' ()📅')[:140]} ({place})"))
    for fact in re.findall(r"^- \d{4}-\d\d-\d\d (.+?)(?: \(source: .*\))?$", text_of(root / MEMORY), re.M):  # "The exam is on 2027-01-20"
        for m in re.findall(r"\b\d{4}-\d\d-\d\d\b", fact)[:1]:
            try:
                if now <= date.fromisoformat(m) <= now + timedelta(14):
                    due.append((date.fromisoformat(m), f"- {m} {fact[:140]} ({MEMORY})"))
            except ValueError:
                pass
    waiting = sum(p.relative_to(root).parts[0].casefold() in ("inbox", "90_inbox") for p, _ in all_)
    parts = [f"Today is {now:%A} {now}.", "Dated tasks, late or within two weeks:\n" + "\n".join(line for _, line in sorted(due)[:10]) if due else "No dated tasks within two weeks.",
             "Active projects and their next step:\n" + "\n".join(projects[:12]) if projects else "No active projects.", f"In the inbox: {waiting} notes." if waiting else "", f"{hidden} private notes aren't counted." if hidden else ""]
    return "\n".join(p for p in parts if p)


def check(root: Path, now: date | None = None) -> str:
    """What could be put in order. Changes nothing."""
    now, out = now or date.today(), []
    all_, hidden = notes(root)
    names = {}
    for folder, below, files in os.walk(root):
        below[:] = [d for d in below if not d.startswith(".")]
        for f in files:
            names.setdefault(Path(f).stem.casefold() if f.lower().endswith(".md") else f.casefold(), []).append((Path(folder) / f).relative_to(root).as_posix())
    for path, text in all_:
        place = path.relative_to(root).as_posix()
        for link in sorted(set(re.findall(r"\[\[([^\]|#^]+)", re.sub(r"```.*?```|`[^`]*`", "", text, flags=re.S)))):
            if link.strip().rstrip("\\").rsplit("/", 1)[-1].removesuffix(".md").casefold() not in names:
                out.append(f"- Leads nowhere: [[{link.strip()}]] in {place}")
        if SECRET_TEXT.search(text):
            out.append(f"- Looks like a password, key or card number: {place}. Move it to a password manager")
        top = head(text)
        if top.get("type") == "project" and top.get("status", "active").lower() == "active" and now - datetime.fromtimestamp(path.stat().st_mtime).date() > timedelta(60):
            out.append(f"- Active, but not changed for 60 days: {place}")
    out += [f"- Two notes with one name: {' and '.join(p)}" for n, p in sorted(names.items()) if len(p) > 1 and all(x.lower().endswith(".md") and x.split("/")[0] not in SKIP for x in p)]
    facts = [line[2:] for line in text_of(root / MEMORY).splitlines() if line.startswith("- ")]
    bags = [set(words(re.sub(r"\(source: .*\)$|\d{4}-\d\d-\d\d", "", f))) for f in facts]
    pairs = [(a, b) for i, a in enumerate(facts) for j, b in enumerate(facts[:i]) if len(bags[i] & bags[j]) >= 3]
    out += [f"- About the same thing, so one may be out of date:\n    {b}\n    {a}" for a, b in pairs[:10]]
    return f"{len(all_)} notes read, {hidden} private ones left out.\n" + ("\n".join(out[:60]) + (f"\n… and {len(out) - 60} more" if len(out) > 60 else "") if out else "Nothing to put in order.")


# --- the hooks ---------------------------------------------------------------

def judge(tool: str, given: dict, root: Path | None) -> tuple[str, str] | None:
    """("deny" or "ask", why) for one step of the AI, or None when it isn't Vestigium's business."""
    if tool in ("Bash", "PowerShell"):
        order = str(given.get("command", ""))
        for m in re.finditer(r"[^\s\"'`;|&<>()=]+", order):
            parts = [p for p in re.split(r"[\\/]", m[0]) if p]
            if len(parts) > 1 and SECRET_FOLDER & {p.lower() for p in parts[:-1]} or parts and SECRET_FILE.match(parts[-1]):
                return "ask", f"It uses {parts[-1]}, which can hold passwords or keys"
        if root:
            here, top = Path.cwd().resolve(), root.resolve()
            near = root.name in order or here == top or top in here.parents or here in top.parents
            if near and re.search(r"(?:^|[\s\"'\\/=])Private(?:[\s\"'\\/*]|$)", order):
                return "deny", "Notes in Private are for you only"
            for name in {n for pair in re.findall(r"\"([^\"]+)\"|'([^']+)'|([^\s\"';|&<>()]+)", order) for n in pair if n.lower().endswith(".md")}:
                if any(is_private(place / name, root) for place in (here, top)):
                    return "deny", "That note is marked private, so it isn't sent to an AI"
        return next((("ask", why) for looks, why in ASK if re.search(looks, order, re.I)), None)
    if tool == "Grep":  # a search over the whole vault would show lines from private notes too
        file = Path(str(given.get("path") or Path.cwd())).resolve()
        if root and (is_private(file, root) or (file == root.resolve() or file in root.resolve().parents) and notes(root)[1]):
            return "deny", "There are private notes in there. Search the vault with vestigium.py find, which leaves them out"
        return None
    path = str(given.get("file_path") or given.get("notebook_path") or given.get("path") or "")
    if not path:
        return None
    file = Path(path)
    if SECRET_FILE.match(file.name) or SECRET_FOLDER & {p.lower() for p in file.parts}:
        return "deny", f"{file.name} can hold passwords or keys. Do that part yourself"
    if root and is_private(file, root):
        return "deny", "That note is marked private, so it isn't sent to an AI"
    if root and tool in ("Write", "Edit"):
        try:
            file.resolve().relative_to(root.resolve())
        except ValueError:
            return None
        if SECRET_TEXT.search(str(given.get("content") or given.get("new_string") or "")):
            return "deny", "That looks like a password, code, key or card number. Those never go in the vault"
    return None


def hook(which: str) -> None:
    try:
        said = json.loads(sys.stdin.buffer.read().decode("utf-8") or "{}")
        said = said if isinstance(said, dict) else {}
    except ValueError:
        said = {}
    if said.get("cwd") and Path(said["cwd"]).is_dir():
        os.chdir(said["cwd"])
    root = vault()
    if which == "guard":
        found = judge(str(said.get("tool_name", "")), said.get("tool_input") or {}, root)
        if found:
            print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": found[0], "permissionDecisionReason": f"Vestigium: {found[1]}"}}))
    elif root:
        print(f"Vestigium: the user's notes are in {root}. Search them before answering about the user, their projects or earlier decisions, and say so when they hold no answer.\n{today(root)[:1800]}")


def main() -> None:
    for out in (sys.stdout, sys.stderr):
        out.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Vestigium's vault")
    sub = p.add_subparsers(dest="do", required=True)
    a = sub.add_parser("new"); a.add_argument("name"); a.add_argument("--in", dest="within", default="~/Documents"); a.add_argument("--universe", action="store_true")
    a = sub.add_parser("use"); a.add_argument("folder")
    a = sub.add_parser("find"); a.add_argument("words", nargs="+")
    a = sub.add_parser("show"); a.add_argument("note")
    a = sub.add_parser("add"); a.add_argument("fact"); a.add_argument("--source", required=True)
    for name in ("where", "today", "check"):
        sub.add_parser(name)
    a = sub.add_parser("hook"); a.add_argument("which", choices=("start", "guard"))
    o = p.parse_args()
    if o.do == "hook":
        hook(o.which)
    elif o.do == "new":
        print(f"Made {new(o.name, Path(o.within), o.universe)}")
    elif o.do == "use":
        folder = Path(o.folder).expanduser().resolve()
        if not folder.is_dir():
            raise SystemExit(f"There is no folder {folder}")
        choose(folder)
        print(f"The vault is {folder} now. Nothing in it was changed")
    elif o.do == "find":
        hits, hidden = find(need(), " ".join(o.words))
        print("\n".join(f"{h['path']}:{h['line']}{' [' + h['status'] + ']' if h['status'] else ''} (has: {', '.join(h['has'])})\n    {h['text']}" for h in hits) or "Nothing in the notes has these words.")
        if hidden:
            print(f"{hidden} private notes weren't searched.")
    elif o.do == "show":
        print(show(need(), o.note))
    elif o.do == "add":
        print(add(need(), o.fact, o.source))
    else:
        print({"where": lambda: str(need()), "today": lambda: today(need()), "check": lambda: check(need())}[o.do]())


if __name__ == "__main__":
    main()
