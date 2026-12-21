import json
import unittest
from pathlib import Path

import build_packs


class PackTests(unittest.TestCase):
    def test_config_covers_every_skill_and_agent(self):
        config = build_packs.load_json(build_packs.CONFIG)
        self.assertEqual(build_packs.validate_config(config), [])

    def test_packs_are_in_sync_with_plugin(self):
        self.assertEqual(build_packs.main(["--check"]), 0)

    def test_marketplace_lists_full_plugin_and_every_pack(self):
        market = json.loads(build_packs.MARKETPLACE.read_text(encoding="utf-8"))
        names = [p["name"] for p in market["plugins"]]
        config = build_packs.load_json(build_packs.CONFIG)
        self.assertEqual(names, ["vestigium"] + [p["name"] for p in config["packs"]])
        for entry in market["plugins"][1:]:
            manifest = json.loads((build_packs.ROOT / entry["source"] / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["name"], entry["name"])

    def test_every_pack_has_core_skill_and_license(self):
        config = build_packs.load_json(build_packs.CONFIG)
        for pack in config["packs"]:
            folder = build_packs.PACKS_DIR / pack["name"]
            self.assertTrue((folder / "skills" / "nucleus" / "SKILL.md").exists())
            self.assertTrue((folder / "LICENSE.md").exists())

    def test_pack_files_use_their_own_namespace(self):
        config = build_packs.load_json(build_packs.CONFIG)
        for pack in config["packs"]:
            folder = build_packs.PACKS_DIR / pack["name"]
            for path in folder.rglob("*.md"):
                text = path.read_text(encoding="utf-8")
                self.assertNotRegex(text, r"\bvestigium:[a-z]", f"{path} still uses the full plugin's namespace")

    def test_adapt_agent_rewrites_skill_references(self):
        text = "Use when they fit the task: vestigium:build; vestigium:recall."
        out = build_packs.adapt_agent(text, "vestigium-routing", ["nucleus", "build"])
        self.assertIn("vestigium-routing:build", out)
        self.assertIn("recall (not in this pack)", out)
        self.assertNotIn("vestigium:", out)


if __name__ == "__main__":
    unittest.main()
