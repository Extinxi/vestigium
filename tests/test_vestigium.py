"""Everything runs in a temporary folder. python -m unittest discover -s tests"""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent / "plugin"
sys.path.insert(0, str(PLUGIN / "scripts"))
import vestigium as v


class World(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.top = Path(self.tmp.name).resolve()
        self.env = {**os.environ, "VESTIGIUM_HOME": str(self.top), "PYTHONIOENCODING": "utf-8"}
        self.env.pop("VESTIGIUM_VAULT", None)
        before = dict(os.environ)
        self.addCleanup(lambda: (os.environ.clear(), os.environ.update(before)))
        os.environ["VESTIGIUM_HOME"] = str(self.top)
        os.environ.pop("VESTIGIUM_VAULT", None)
        self.root = v.new("My notes", self.top)

    def note(self, place, text):
        v.put(self.root / place, text)
        return self.root / place

    def run_it(self, *words, given="", cwd=None):
        return subprocess.run([sys.executable, str(PLUGIN / "scripts/vestigium.py"), *words], input=given, capture_output=True, text=True, encoding="utf-8", env=self.env, cwd=cwd or self.top)


class Vault(World):
    def test_new_never_touches_what_is_there(self):
        self.assertTrue((self.root / v.HOW).is_file())
        with self.assertRaises(SystemExit):
            v.new("My notes", self.top)
        for name in ("../out", "a/b", "con", ""):
            with self.assertRaises(SystemExit):
                v.new(name, self.top)

    def test_universe(self):
        root = v.new("Stars", self.top, universe=True)
        self.assertEqual(json.loads((root / ".obsidian/plugins/vestigium-universe/vault.json").read_text())["name"], "Stars")

    def test_where(self):
        self.assertEqual(self.run_it("where").stdout.strip(), str(self.root))
        other = self.top / "old"
        other.mkdir()
        self.assertEqual(self.run_it("use", str(other)).returncode, 0)
        self.assertEqual(self.run_it("where").stdout.strip(), str(other))
        self.assertEqual(list(other.iterdir()), [])
        self.assertEqual(self.run_it("where", cwd=self.root / "Notes").stdout.strip(), str(self.root))


class Notes(World):
    def test_find(self):
        self.note("Notes/Boat engine.md", "# Boat engine\n\nThe spark plug is changed every spring.")
        self.note("Notes/Garden.md", "Plant the roses in spring.")
        self.note("Private/Diary.md", "the engine secret")
        self.note("Notes/Closed.md", "---\nprivate: true\n---\nengine")
        hits, hidden = v.find(self.root, "when do I change the spark plugs in the engine")
        self.assertEqual((hits[0]["path"], hits[0]["line"], hidden), ("Notes/Boat engine.md", 3, 2))
        self.assertEqual(v.find(self.root, "zebra")[0], [])
        self.assertIn("2 private notes weren't searched", self.run_it("find", "engine").stdout)

    def test_show(self):
        self.note("Notes/A.md", "the whole note")
        self.note("Private/B.md", "secret")
        self.note("Notes/C.md", "---\nprivate: true\n---\nsecret")
        v.put(self.top / "out.md", "outside")
        self.assertEqual(v.show(self.root, "Notes/A.md"), "the whole note")
        for place in ("Private/B.md", "Notes/../Private/B.md", "Notes/C.md", "../out.md", str(self.top / "out.md"), ".obsidian/app.json", "Notes/None.md"):
            with self.assertRaises(SystemExit):
                v.show(self.root, place)

    def test_add(self):
        self.assertIn("Saved", v.add(self.root, "Likes short answers", "said by the user"))
        self.assertIn("there already", v.add(self.root, "Likes short answers.", "said by the user"))
        v.add(self.root, "The exam in physics is on Monday", "said by the user")
        self.assertIn("Monday", v.add(self.root, "The exam in physics is on Friday", "said by the user"))
        text = (self.root / v.MEMORY).read_text(encoding="utf-8")
        self.assertEqual(len(re.findall("^- ", text, re.M)), 3)
        self.assertIn(f"- {date.today()} Likes short answers (source: said by the user)", text)
        for secret in ("my password is hunter22", "ghp_" + "a" * 30, "card 4111 1111 1111 1111"):
            with self.assertRaises(SystemExit):
                v.add(self.root, secret, "x")

    def test_today(self):
        day = date(2027, 1, 10)
        self.note("Projects/Boat.md", "---\ntype: project\nstatus: active\n---\n## Next steps\n- [x] Buy paint\n- [ ] Paint the hull 2027-01-12\n- [ ] Pay the harbour 2027-01-02\n- [ ] Sell it 2027-06-01")
        self.note("Projects/Old.md", "---\ntype: project\nstatus: finished\n---\n")
        v.add(self.root, "The exam is on 2027-01-20", "said by the user")
        got = v.today(self.root, day)
        self.assertIn("The exam is on 2027-01-20", got)
        self.assertNotIn("The exam", v.today(self.root, date(2027, 1, 21)))
        self.assertIn("Boat (Projects/Boat.md): Paint the hull", got)
        self.assertLess(got.index("LATE Pay the harbour"), got.index("2027-01-12 Paint the hull"))
        self.assertNotIn("Old", got)
        self.assertNotIn("Sell it", got)

    def test_check_changes_nothing(self):
        self.note("Notes/A.md", "[[Nowhere]] [[Home]] [[My picture.png]] `[[code]]`")
        self.note("Notes/My picture.png", "x")
        self.note("Projects/A.md", "password: hunter22")
        before = {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        got = v.check(self.root)
        self.assertIn("[[Nowhere]] in Notes/A.md", got)
        self.assertNotIn("[[Home]]", got)
        self.assertNotIn("picture", got)
        self.assertNotIn("[[code]]", got)
        self.assertIn("Two notes with one name", got)
        self.assertIn("Projects/A.md. Move it", got)
        self.assertNotIn("hunter22", got)
        self.assertEqual(before, {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()})


class Guard(World):
    def says(self, tool, **given):
        found = v.judge(tool, given, self.root)
        return found and found[0]

    def test_commands(self):
        for order in ("rm -rf build", "rm -r x", "sudo rm --recursive x", "Remove-Item x -Recurse -Force", "del /s x", "git reset --hard", "git push --force", "git push origin +main", "git clean -fd", "gh repo create x --public",
                      "gh repo edit --visibility public", "npm publish", "gh release create v1", "cat ~/.ssh/id_rsa", "type .env", "cat a/.env.local", "find . -name x -delete"):
            self.assertEqual(self.says("Bash", command=order), "ask", order)
        for order in ("ls -la", "rm file.txt", "git push", "git push origin main", "npm test", "cat .env.example", "git reset HEAD~1", "python environment.py", "gh repo view x", "echo form a:b", "git checkout main", "npm run format"):
            self.assertIsNone(self.says("Bash", command=order), order)

    def test_private_and_secret_files(self):
        diary, closed = self.note("Private/Diary.md", "x"), self.note("Notes/Closed.md", "---\nprivate: true\n---\nx")
        for path in (diary, closed, self.root / "notes/../Private/Diary.md", self.top / ".env", self.top / ".ssh/config"):
            self.assertEqual(self.says("Read", file_path=str(path)), "deny", str(path))
        self.assertIsNone(self.says("Read", file_path=str(self.root / "Home.md")))
        self.assertIsNone(self.says("Read", file_path=str(self.top / "code/private/x.py")))  # outside the vault it is an ordinary folder
        self.assertEqual(self.says("Grep", pattern="x", path=str(self.root)), "deny")
        self.assertEqual(self.says("Bash", command=f'cat "{self.root}/Private/Diary.md"'), "deny")
        self.assertIsNone(self.says("Grep", pattern="x", path=str(self.root / "Projects")))
        orders = ("cat Private/Diary.md", "cat 'Private/Diary.md'", "ls Private", "cat Notes/Closed.md", f'cd "{self.root}" && cat Notes/Closed.md', "Get-Content -Path Private\\Diary.md", "cat Private/*")
        before = os.getcwd()
        self.addCleanup(os.chdir, before)
        os.chdir(self.root)
        for order in orders:
            self.assertEqual(self.says("Bash", command=order), "deny", order)
        self.assertIsNone(self.says("Bash", command="cat Home.md"))
        self.assertIsNone(self.says("Bash", command='echo "private things"'))

    def test_no_secret_is_written(self):
        self.assertEqual(self.says("Write", file_path=str(self.root / "Notes/a.md"), content="the API key: abcdef123"), "deny")
        self.assertIsNone(self.says("Write", file_path=str(self.root / "Notes/a.md"), content="Change the password every year"))

    def test_as_claude_code_calls_it(self):
        ask = lambda tool, **given: self.run_it("hook", "guard", given=json.dumps({"tool_name": tool, "tool_input": given, "cwd": str(self.top)}))
        got = ask("Bash", command="rm -rf x")
        self.assertEqual(json.loads(got.stdout)["hookSpecificOutput"]["permissionDecision"], "ask")
        self.assertEqual((ask("Bash", command="ls").stdout, ask("Bash", command="ls").returncode), ("", 0))
        for broken in ("", "not json", "[]", "{}"):
            self.assertEqual(self.run_it("hook", "guard", given=broken).returncode, 0)
        self.assertIn(str(self.root), self.run_it("hook", "start", given="{}").stdout)
        self.env["VESTIGIUM_HOME"] = str(self.top / "nobody")
        self.assertEqual(self.run_it("hook", "start", given="{}").stdout, "")


class Files(unittest.TestCase):
    def test_parts_fit_together(self):
        versions = {json.loads((PLUGIN / p).read_text(encoding="utf-8"))["version"] for p in (".claude-plugin/plugin.json", ".codex-plugin/plugin.json")}
        self.assertEqual(len(versions), 1)
        self.assertIn(f"## {versions.pop()} ", (PLUGIN.parent / "CHANGELOG.md").read_text(encoding="utf-8"))
        names = {p.parent.name for p in PLUGIN.glob("skills/*/SKILL.md")} | {p.stem for p in PLUGIN.glob("agents/*.md")}
        readme = (PLUGIN.parent / "README.md").read_text(encoding="utf-8")
        for p in [*PLUGIN.glob("skills/*/SKILL.md"), *PLUGIN.glob("agents/*.md")]:
            top = v.head(p.read_text(encoding="utf-8"))
            self.assertEqual(top["name"], p.parent.name if p.name == "SKILL.md" else p.stem)
            self.assertLess(len(top["description"]), 1024)
            self.assertIn(f"`{top['name']}`", readme)
        self.assertEqual(len(names), 12)


if __name__ == "__main__":
    unittest.main()
