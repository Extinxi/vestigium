"""Build a bounded local context pack from selected VESTIGIUM vault areas."""
import argparse
import re
from pathlib import Path

VAULT = Path(__file__).resolve().parents[1] / "VAULTS/Vestigium"
SCOPES = {
    "memory": ("01_MEMORIA",),
    "research": ("02_SCIENTIA",),
    "projects": ("04_OPERA",),
    "workflows": ("05_ARS",),
    "core": ("00_NUCLEUS",),
    "handoffs": ("07_HISTORIA", "90_INBOX"),
    "ai": ("10_AGENTES", "00_NUCLEUS", "05_ARS"),
    "all": (".",),
}


def build_context(vault: Path, scope: str, query: str, limit: int = 5,
                  max_chars: int = 12000, summary: bool = False) -> str:
    if scope not in SCOPES or not 1 <= limit <= 20 or max_chars < 500:
        raise ValueError("Invalid scope or context limits.")
    terms = set(re.findall(r"\w+", query.casefold()))
    if not terms:
        raise ValueError("Provide at least one search term.")
    rows = []
    for folder in SCOPES[scope]:
        for path in (vault / folder).rglob("*.md"):
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8-sig")
            title = path.stem.casefold()
            words = set(re.findall(r"\w+", content.casefold()))
            title_hits = len(terms & set(re.findall(r"\w+", title)))
            score = 8 * title_hits + len(terms & words)
            if query.casefold().strip() in title:
                score += 10
            if score:
                rows.append((score, path.relative_to(vault).as_posix(), content))
    rows.sort(key=lambda row: (-row[0], row[1]))
    parts = ["# VESTIGIUM context\n"]
    remaining = max_chars - len(parts[0])
    for _, path, content in rows[:limit]:
        if summary:
            match = re.search(r"<!-- tldr:start -->(.*?)<!-- tldr:end -->", content, re.S | re.I)
            content = (match.group(1).strip() if match else content[:1200].strip())
        header = "\n## " + path + "\n\n"
        if remaining <= len(header) + 20:
            break
        available = remaining - len(header)
        excerpt = content if len(content) <= available else content[:available - 12] + "\n[Truncated]"
        parts.append(header + excerpt)
        remaining -= len(header) + len(excerpt)
    return "".join(parts)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--scope", required=True, choices=SCOPES)
    parser.add_argument("--query", required=True)
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--max-chars", type=int, default=12000)
    parser.add_argument("--summary", action="store_true", help="Prefer source TL;DR sections or short excerpts")
    args = parser.parse_args()
    print(build_context(VAULT, args.scope, args.query, args.limit, args.max_chars, args.summary))
