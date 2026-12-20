import json
import tempfile
import unittest
from pathlib import Path

from check_workspace_links import unlinked_candidates


class UnlinkedCandidatesTests(unittest.TestCase):
    def test_links_embeds_canvas_and_self_references(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "folder").mkdir()
            tick = chr(96)
            (root / "Home.md").write_text(
                "[[Linked|label]] ![[picture.png]] [page](folder/Other.md)\n"
                + tick + "[[Unused]]" + tick + "\n~~~\n[[Unused]]\n~~~\n",
                encoding="utf-8")
            (root / "Linked.md").write_text("", encoding="utf-8")
            (root / "picture.png").write_bytes(b"")
            (root / "folder/Other.md").write_text("", encoding="utf-8")
            (root / "Unused.md").write_text("[[Unused]]", encoding="utf-8")
            (root / "Canvas target.md").write_text("", encoding="utf-8")
            (root / "Map.canvas").write_text(json.dumps({
                "nodes": [{"type": "file", "file": "Canvas target.md"}]
            }), encoding="utf-8")
            self.assertEqual(unlinked_candidates(root),
                             ["Home.md", "Map.canvas", "Unused.md"])

    def test_ambiguous_names_are_conservative(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "a").mkdir()
            (root / "b").mkdir()
            (root / "a/Shared.md").write_text("", encoding="utf-8")
            (root / "b/Shared.md").write_text("", encoding="utf-8")
            (root / "Home.md").write_text("[[Shared]]", encoding="utf-8")
            self.assertEqual(unlinked_candidates(root), ["Home.md"])


if __name__ == "__main__":
    unittest.main()
