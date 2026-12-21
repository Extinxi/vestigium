"""Send (copy) or move a note from one Vestigium vault to another.

This is the agent-side twin of the "Send note to another vault" command in the
vault view plugin. Both read VAULTS/vaults.json and do the same three things:
  1. write the note into the target vault's inbox (90_INBOX) without overwriting,
     adding `from_vault`, `sent` and an obsidian:// `source` link to the frontmatter;
  2. log one line in the hub's 90_INBOX/Vault Exchange.md;
  3. add an event so the target vault's galaxy view shows the arrival.

Examples
  python tools/vault_send.py "VAULTS/Work/90_INBOX/Idea.md" --to Vestigium
  python tools/vault_send.py "VAULTS/Vestigium/90_INBOX/Meeting notes.md" --to Work --move --why "belongs to Work"
  python tools/vault_send.py --list
"""
import argparse
import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "VAULTS" / "vaults.json"


def load():
    reg = json.loads(REGISTRY.read_text(encoding="utf-8"))
    base = REGISTRY.parent
    for v in reg["vaults"]:
        v["path"] = (base / v.get("folder", v["name"])).resolve()
    return reg, base


def find_vault(reg, name):
    for v in reg["vaults"]:
        if v["name"].lower() == name.lower():
            return v
    sys.exit(f"Unknown vault {name!r}. Known: {', '.join(v['name'] for v in reg['vaults'])}")


def owner(reg, path):
    for v in reg["vaults"]:
        try:
            return v, path.relative_to(v["path"])
        except ValueError:
            continue
    sys.exit(f"{path} is not inside any registered vault")


def link(vault, rel):
    return f"obsidian://open?vault={quote(vault)}&file={quote(str(rel).replace(chr(92), '/').removesuffix('.md'))}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("note", nargs="?", help="note path (absolute, or relative to the Vestigium root)")
    ap.add_argument("--to", help="target vault name")
    ap.add_argument("--move", action="store_true", help="remove the original after copying")
    ap.add_argument("--why", default="", help="short reason for the exchange log")
    ap.add_argument("--list", action="store_true", help="list the vaults and their folders")
    a = ap.parse_args()
    reg, base = load()
    if a.list:
        for v in reg["vaults"]:
            print(f"{v['name']:<10} {v['path']}  inbox={v.get('inbox', '90_INBOX')}  holds: {v.get('holds', '')}")
        return
    if not a.note or not a.to:
        ap.error("give a note and --to")
    src = Path(a.note)
    src = (src if src.is_absolute() else ROOT / src).resolve()
    if not src.is_file():
        sys.exit(f"No such note: {src}")
    source, rel_src = owner(reg, src)
    target = find_vault(reg, a.to)
    if target is source:
        sys.exit("Source and target vault are the same")
    inbox = target["path"].joinpath(*target.get("inbox", "90_INBOX").split("/"))
    inbox.mkdir(parents=True, exist_ok=True)
    dest, k = inbox / src.name, 2
    while dest.exists():
        dest, k = inbox / f"{src.stem} ({k}){src.suffix}", k + 1
    body = src.read_bytes().decode("utf-8").replace("\r\n", "\n")
    meta = (f"from_vault: {source['name']}\nsent: {date.today().isoformat()}\n"
            f"source: \"{'moved from ' if a.move else ''}{link(source['name'], rel_src)}\"\n")
    body = "---\n" + meta + body[4:] if body.startswith("---\n") else "---\n" + meta + "---\n" + body
    dest.write_bytes(body.encode("utf-8"))
    rel_dest = dest.relative_to(target["path"]).as_posix()

    log = base.joinpath(*reg["exchangeLog"].split("/"))
    if log.exists():
        why = f" · {a.why}" if a.why else ""
        with log.open("a", encoding="utf-8") as f:
            f.write(f"- {date.today().isoformat()} · {source['name']} → {target['name']} · "
                    f"[{rel_dest}]({link(target['name'], rel_dest)}) · {'moved' if a.move else 'copied'} by an agent{why}\n")
    if target.get("events"):
        ev = target["path"].joinpath(*target["events"].split("/"))
        ev.parent.mkdir(parents=True, exist_ok=True)
        with ev.open("a", encoding="utf-8") as f:
            f.write(json.dumps({"from": target.get("inbox", "90_INBOX") + "/INBOX.md", "to": rel_dest,
                                "at": datetime.now(timezone.utc).isoformat(), "duration": 6000,
                                "file": "from " + source["name"]}, ensure_ascii=False) + "\n")
    if a.move:
        src.unlink()
    print(f"{'Moved' if a.move else 'Copied'} {source['name']}:{rel_src.as_posix()} -> {target['name']}:{rel_dest}")


if __name__ == "__main__":
    main()
