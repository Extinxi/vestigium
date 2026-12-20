import tempfile
import unittest
from pathlib import Path
from build_context import build_context


class ContextTests(unittest.TestCase):
    def test_summary_prefers_marked_section(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            folder = root / "02_SCIENTIA"
            folder.mkdir()
            (folder / "Review.md").write_text(
                "<!-- tldr:start -->\nShort review.\n<!-- tldr:end -->\nLong appendix.",
                encoding="utf-8")
            result = build_context(root, "research", "review", summary=True)
            self.assertIn("Short review.", result)
            self.assertNotIn("Long appendix.", result)

    def test_scoped_ranked_and_bounded(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            folder = root / "02_SCIENTIA"
            folder.mkdir()
            (folder / "Galaxy.md").write_text("Galaxy " * 200, encoding="utf-8")
            (root / "Other.md").write_text("Galaxy outside scope", encoding="utf-8")
            result = build_context(root, "research", "galaxy", max_chars=500)
            self.assertIn("02_SCIENTIA/Galaxy.md", result)
            self.assertNotIn("Other.md", result)
            self.assertLessEqual(len(result), 500)

    def test_empty_query_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                build_context(Path(directory), "research", "")
