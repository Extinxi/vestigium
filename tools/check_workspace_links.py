"""Check local Markdown and Obsidian links without changing source notes."""
import argparse
import collections
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
VAULT = ROOT / "VAULTS/Vestigium"
SKIP = {".git", ".obsidian", "__pycache__", ".venv", "node_modules", "_to_delete"}


def files(root):
    return [p for p in root.rglob("*") if p.is_file() and not SKIP.intersection(p.relative_to(root).parts)]


def unlinked_candidates(vault):
    """Find vault files with no observed inbound links. Never modify files."""
    vault = vault.resolve()
    entries = files(vault)
    extensions = {".md", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg",
                  ".pdf", ".mp3", ".wav", ".m4a", ".mp4", ".canvas", ".base"}
    candidates = [p for p in entries if p.suffix.lower() in extensions]
    paths = {}
    names = collections.defaultdict(set)
    for p in candidates:
        paths[p.relative_to(vault).as_posix().casefold()] = p
        names[p.name.casefold()].add(p)
        if p.suffix.lower() == ".md":
            names[p.stem.casefold()].add(p)
    linked = set()

    def resolve(target, source, wiki=False):
        target = unquote(target.split("|", 1)[0].split("#", 1)[0]).replace("\\", "/").strip("<> ")
        if not target:
            return
        parsed = urlsplit(target)
        if parsed.scheme or parsed.netloc:
            return
        options = [source.parent / target, vault / target]
        for option in options:
            try:
                rel = option.resolve().relative_to(vault).as_posix().casefold()
            except (ValueError, OSError):
                continue
            for key in (rel, rel + ".md"):
                if key in paths:
                    if paths[key] != source:
                        linked.add(paths[key])
                    return
        if wiki and "/" not in target:
            # Count all ambiguous basename matches to avoid false orphan reports.
            linked.update(p for p in names.get(target.casefold(), ()) if p != source)

    for source in entries:
        if source.suffix.lower() == ".md":
            content = re.sub(r"```.*?```|~~~.*?~~~", "", source.read_text(encoding="utf-8-sig"), flags=re.S)
            content = re.sub(r"`[^`\n]*`", "", content)
            for match in re.finditer(r"!?\[\[([^\]\n]+)\]\]|!?\[[^\]\n]*\]\(([^)\n]+)\)", content):
                wiki, markdown = match.groups()
                resolve(wiki or markdown.split(' "', 1)[0], source, bool(wiki))
        elif source.suffix.lower() == ".canvas":
            try:
                canvas = json.loads(source.read_text(encoding="utf-8-sig"))
            except (ValueError, OSError):
                continue
            for node in canvas.get("nodes", []):
                if node.get("type") == "file" and isinstance(node.get("file"), str):
                    resolve(node["file"], vault / "_canvas_root")
    return sorted(p.relative_to(vault).as_posix() for p in candidates if p not in linked)


def vault_roots():
    """All registered vaults (VAULTS/vaults.json); the hub first."""
    reg = ROOT / "VAULTS" / "vaults.json"
    if not reg.exists():
        return [VAULT]
    data = json.loads(reg.read_text(encoding="utf-8"))
    return [(reg.parent / v.get("folder", v["name"])).resolve() for v in data["vaults"]]


def check():
    all_files = files(ROOT)
    roots = vault_roots()
    hub = roots[0]
    vault_files = [p for p in all_files if hub in p.resolve().parents]
    names = {r: collections.defaultdict(list) for r in roots}
    owner = {}
    for p in all_files:
        rp = p.resolve()
        r = next((r for r in roots if r in rp.parents), None)
        owner[p] = r or hub
        if r is None:
            continue
        names[r][p.name.casefold()].append(p)
        if p.suffix.lower() == ".md":
            names[r][p.stem.casefold()].append(p)
    issues = []
    count = 0
    for p in all_files:
        if p.suffix.lower() != ".md":
            continue
        vault = owner[p]
        content = re.sub(r"```.*?```|~~~.*?~~~", "", p.read_text(encoding="utf-8-sig"), flags=re.S)
        content = re.sub(r"`[^`\n]*`", "", content)
        for match in re.finditer(r"!?\[\[([^\]\n]+)\]\]|!?\[[^\]\n]*\]\(([^)\n]+)\)", content):
            wiki, markdown = match.groups()
            target = (wiki or markdown).replace("\\|", "|").split("|", 1)[0].strip().strip("<>")
            if not target or target.startswith("#"):
                continue
            if wiki:
                target = unquote(target.split("#", 1)[0]).replace("\\", "/")
                if not target:
                    continue
                count += 1
                if "/" in target:
                    candidates = [vault / target, p.parent / target]
                    candidates += [Path(str(x) + ".md") for x in candidates]
                    found = any(x.exists() for x in candidates)
                else:
                    found = bool(names[vault].get(target.casefold()))
            else:
                target = markdown.split(' "', 1)[0].strip().strip("<>")
                parsed = urlsplit(target)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                count += 1
                found = (p.parent / unquote(parsed.path)).exists()
            if not found:
                issues.append({"file": p.relative_to(ROOT).as_posix(), "target": target, "kind": "wiki" if wiki else "markdown"})
    hashes = collections.defaultdict(list)
    for p in vault_files:
        if p.suffix.lower() == ".md":
            hashes[hashlib.sha256(p.read_bytes()).hexdigest()].append(p.relative_to(ROOT).as_posix())
    return {"links_checked": count, "missing": issues, "identical_notes": [v for v in hashes.values() if len(v) > 1]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    parser.add_argument("--unlinked", action="store_true", help="Include vault files with no observed inbound links")
    args = parser.parse_args()
    result = check()
    if args.unlinked:
        result["unlinked_candidates"] = unlinked_candidates(VAULT)
    data = json.dumps(result, indent=2, ensure_ascii=False)
    if args.output:
        args.output.write_text(data + "\n", encoding="utf-8")
    print(f"Checked {result['links_checked']} links, {len(result['missing'])} missing targets, "
          f"{len(result['identical_notes'])} groups of identical notes")
    for issue in result["missing"]:
        print(f"  missing: {issue['file']} -> {issue['target']}")
    raise SystemExit(1 if result["missing"] else 0)
