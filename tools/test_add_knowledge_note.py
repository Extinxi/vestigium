import tempfile
import unittest
from pathlib import Path
from add_knowledge_note import write_note


class NoteTests(unittest.TestCase):
    def test_creates_and_preserves_existing_note(self):
        with tempfile.TemporaryDirectory() as directory:
            vault = Path(directory)
            record = {"title": "Research example", "type": "research",
                      "body": "A finding.", "sources": ["https://example.com"]}
            path = write_note(record, vault)
            self.assertIn("https://example.com", path.read_text(encoding="utf-8"))
            with self.assertRaises(FileExistsError):
                write_note(record, vault)

    def test_rejects_incomplete_record(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                write_note({"title": "Incomplete"}, Path(directory))
