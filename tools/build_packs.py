"""Build the VESTIGIUM skill packs from the full plugin.

The full plugin in plugin/ is the single source of truth. Each pack in
packs/packs.json is a smaller, standalone Claude plugin made of a subset of
its skills and agents. This script copies those files into packs/<name>/,
writes each pack's plugin.json and README, and keeps the marketplace file in
step, so a pack can never drift from the full plugin.

Usage:
    python tools/build_packs.py           # rebuild every pack
    python tools/build_packs.py --check   # exit 1 if any pack is out of date
"""

from __future__ import annotations

import argparse
import filecmp
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugin"
PACKS_DIR = ROOT / "packs"
CONFIG = PACKS_DIR / "packs.json"
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"
REPO = "Extinxi/vestigium"


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def frontmatter_description(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    match = re.search(r"^description:\s*(.+)$", text, re.MULTILINE)
    return match.group(1).strip().strip('"') if match else ""


def validate_config(config: dict) -> list[str]:
    """Return problems with the pack config; an empty list means it is valid."""
    problems = []
    all_skills = {p.name for p in (PLUGIN / "skills").iterdir() if p.is_dir()}
    all_agents = {p.stem for p in (PLUGIN / "agents").glob("*.md")}
    used_skills = set(config.get("core_skills", []))
    used_agents: set[str] = set()
    names = set()
    for pack in config["packs"]:
        name = pack["name"]
        if name in names or name == "vestigium":
            problems.append(f"duplicate or reserved pack name: {name}")
        names.add(name)
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
            problems.append(f"{name}: name must be kebab-case")
        for skill in pack["skills"]:
            if skill not in all_skills:
                problems.append(f"{name}: unknown skill {skill}")
        for agent in pack["agents"]:
            if agent not in all_agents:
                problems.append(f"{name}: unknown agent {agent}")
        used_skills.update(pack["skills"])
        used_agents.update(pack["agents"])
    for skill in sorted(all_skills - used_skills):
        problems.append(f"skill {skill} is in no pack")
    for agent in sorted(all_agents - used_agents):
        problems.append(f"agent {agent} is in no pack")
    return problems


def pack_readme(pack: dict, skills: list[str], version: str) -> str:
    name = pack["name"]
    lines = [
        f"# {pack['displayName']}",
        "",
        f"A skill pack from [VESTIGIUM](https://github.com/{REPO}). {pack['description']}",
        "",
        "## Install",
        "",
        "```",
        f"/plugin marketplace add {REPO}",
        f"/plugin install {name}@vestigium",
        "```",
        "",
        "Install either the full `vestigium` plugin or the packs you want, not both: the full plugin already holds every pack.",
        "",
    ]
    if pack.get("needs_vault"):
        lines += [
            "This pack reads and writes an Obsidian vault. Use the VESTIGIUM vault template (`VAULTS/Vestigium` in the main repository) or point Claude at your own vault folder.",
            "",
        ]
    else:
        lines += [
            "This pack works on its own. If a VESTIGIUM vault is open, its skills also use it for memory and filing.",
            "",
        ]
    lines += ["## Skills", "", "| Skill | Use |", "| --- | --- |"]
    for skill in skills:
        desc = frontmatter_description(PLUGIN / "skills" / skill / "SKILL.md")
        lines.append(f"| `/{name}:{skill}` | {desc} |")
    lines += ["", "## Agents", "", "| Agent | Use |", "| --- | --- |"]
    for agent in pack["agents"]:
        desc = frontmatter_description(PLUGIN / "agents" / f"{agent}.md")
        lines.append(f"| `{name}:{agent}` | {desc} |")
    lines += [
        "",
        "`nucleus` is the shared core in every pack: it holds the VESTIGIUM operating method and approval rules that the other skills refer to.",
        "",
        f"Version {version}, generated from the full plugin by `tools/build_packs.py`. Do not edit these files by hand.",
        "",
        "## License",
        "",
        "VESTIGIUM Personal Use License: free to use and change for yourself; no re-uploading, selling or claiming it as your own. See [LICENSE.md](LICENSE.md).",
        "",
    ]
    return "\n".join(lines)


def adapt_agent(text: str, pack_name: str, skills: list[str]) -> str:
    """Point an agent's skill references at the pack it ships in.

    The full plugin names skills as `vestigium:<skill>`. Inside a pack that
    prefix is wrong: a skill in the pack becomes `<pack>:<skill>`, and a skill
    the pack does not carry loses the prefix and is marked as coming from
    elsewhere.
    """

    def swap(match: re.Match) -> str:
        skill = match.group(1)
        if skill in skills:
            return f"{pack_name}:{skill}"
        return f"{skill} (not in this pack)"

    text = re.sub(r"\bvestigium:([a-z0-9-]+)", swap, text)
    note = (
        f"\n\nThis agent ships in the `{pack_name}` pack. A VESTIGIUM skill named above "
        "that this pack does not include comes from the full `vestigium` plugin or another "
        "VESTIGIUM pack; skip it if it is not installed.\n"
    )
    return text.rstrip("\n") + note


def build_pack(pack: dict, config: dict, base: dict, dest: Path) -> None:
    skills = list(config.get("core_skills", []))
    skills += [s for s in pack["skills"] if s not in skills]
    if dest.exists():
        shutil.rmtree(dest)
    (dest / ".claude-plugin").mkdir(parents=True)
    for skill in skills:
        shutil.copytree(PLUGIN / "skills" / skill, dest / "skills" / skill)
    (dest / "agents").mkdir()
    for agent in pack["agents"]:
        source = (PLUGIN / "agents" / f"{agent}.md").read_text(encoding="utf-8")
        (dest / "agents" / f"{agent}.md").write_text(
            adapt_agent(source, pack["name"], skills), encoding="utf-8"
        )
    shutil.copy2(PLUGIN / "LICENSE.md", dest / "LICENSE.md")
    icon = PLUGIN / ".claude-plugin" / "icon.png"
    if icon.exists():
        shutil.copy2(icon, dest / ".claude-plugin" / "icon.png")
    manifest = {
        "name": pack["name"],
        "displayName": pack["displayName"],
        "version": base["version"],
        "description": pack["description"],
        "author": base["author"],
        "keywords": pack["keywords"],
    }
    (dest / ".claude-plugin" / "plugin.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    (dest / "README.md").write_text(pack_readme(pack, skills, base["version"]), encoding="utf-8")


def marketplace_for(config: dict, current: dict) -> dict:
    full = [p for p in current["plugins"] if p["name"] == "vestigium"]
    entries = full + [
        {
            "name": pack["name"],
            "source": f"./packs/{pack['name']}",
            "description": pack["description"],
            "category": pack["category"],
        }
        for pack in config["packs"]
    ]
    return {**current, "plugins": entries}


def dirs_equal(a: Path, b: Path) -> bool:
    cmp = filecmp.dircmp(a, b)
    if cmp.left_only or cmp.right_only or cmp.funny_files:
        return False
    _, mismatch, errors = filecmp.cmpfiles(a, b, cmp.common_files, shallow=False)
    if mismatch or errors:
        return False
    return all(dirs_equal(a / d, b / d) for d in cmp.common_dirs)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="only report whether packs are up to date")
    args = parser.parse_args(argv)

    config = load_json(CONFIG)
    problems = validate_config(config)
    if problems:
        for problem in problems:
            print(f"config: {problem}", file=sys.stderr)
        return 1
    base = load_json(PLUGIN / ".claude-plugin" / "plugin.json")
    market = marketplace_for(config, load_json(MARKETPLACE))

    if args.check:
        stale = []
        with tempfile.TemporaryDirectory() as tmp:
            for pack in config["packs"]:
                built = Path(tmp) / pack["name"]
                build_pack(pack, config, base, built)
                target = PACKS_DIR / pack["name"]
                if not target.exists() or not dirs_equal(built, target):
                    stale.append(pack["name"])
        if load_json(MARKETPLACE) != market:
            stale.append(".claude-plugin/marketplace.json")
        if stale:
            print("out of date: " + ", ".join(stale) + " (run python tools/build_packs.py)", file=sys.stderr)
            return 1
        print(f"{len(config['packs'])} packs up to date")
        return 0

    for pack in config["packs"]:
        build_pack(pack, config, base, PACKS_DIR / pack["name"])
        print(f"built packs/{pack['name']}")
    MARKETPLACE.write_text(json.dumps(market, indent=2) + "\n", encoding="utf-8")
    print("updated .claude-plugin/marketplace.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
