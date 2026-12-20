"""Create a new structured Obsidian inbox note from a supplied JSON record."""
import argparse
import json
import re
from pathlib import Path

VAULT = Path(__file__).resolve().parents[1] / "VAULTS/Vestigium"
TYPES = {"research", "decision", "handoff", "lesson", "project", "workflow"}


def write_note(record: dict, vault: Path = VAULT) -> Path:
    title = record.get("title", "").strip()
    kind = record.get("type", "")
    body = record.get("body", "").strip()
    sources = record.get("sources", [])
    if not title or not body or kind not in TYPES:
        raise ValueError("Provide a title, body and supported type.")
    if not isinstance(sources, list) or not all(isinstance(s, str) for s in sources):
        raise ValueError("Sources must be a list of strings.")
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", title).strip("-")[:80]
    if not slug:
        raise ValueError("Title must contain a letter or number.")
    folder = vault / "90_INBOX"
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / (slug + ".md")
    content = (
        "---\ntype: " + kind + "\nstatus: inbox\ntitle: "
        + json.dumps(title, ensure_ascii=False) + "\n---\n# " + title
        + "\n\n[[VESTIGIUM Home]]\n\n" + body + "\n"
    )
    if sources:
        content += "\n## Sources\n\n" + "\n".join("- " + s for s in sources) + "\n"
    with path.open("x", encoding="utf-8") as stream:
        stream.write(content)
    return path


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("record", type=Path, help="JSON record to import")
    args = parser.parse_args()
    print(write_note(json.loads(args.record.read_text(encoding="utf-8-sig"))))
