import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOL = Path(__file__).with_name("vault_send.py")


class VaultSendTest(unittest.TestCase):
    def send(self, note: bytes) -> str:
        """Send a note between two vaults in a throwaway workspace."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "tools").mkdir()
            (root / "tools" / "vault_send.py").write_bytes(TOOL.read_bytes())
            for name in ("Hub", "Topic"):
                (root / "VAULTS" / name / "90_INBOX").mkdir(parents=True)
            registry = {
                "exchangeLog": "Hub/90_INBOX/log.md",
                "vaults": [{"name": n, "folder": n, "inbox": "90_INBOX"} for n in ("Hub", "Topic")],
            }
            (root / "VAULTS" / "vaults.json").write_text(json.dumps(registry), encoding="utf-8")
            (root / "VAULTS" / "Hub" / "note.md").write_bytes(note)
            subprocess.run(
                [sys.executable, str(root / "tools" / "vault_send.py"), "VAULTS/Hub/note.md", "--to", "Topic"],
                check=True, capture_output=True,
            )
            return (root / "VAULTS" / "Topic" / "90_INBOX" / "note.md").read_bytes().decode("utf-8")

    def test_windows_line_endings_keep_one_frontmatter_block(self):
        sent = self.send(b"---\r\ntype: note\r\n---\r\n\r\nText\r\n")
        self.assertEqual(sent.split("\n").count("---"), 2)
        self.assertIn("from_vault: Hub", sent)
        self.assertIn("type: note", sent)
        self.assertNotIn("\r", sent)

    def test_note_without_frontmatter_gets_one_block(self):
        sent = self.send(b"Text\n")
        self.assertEqual(sent.split("\n").count("---"), 2)
        self.assertTrue(sent.endswith("Text\n"))


if __name__ == "__main__":
    unittest.main()
