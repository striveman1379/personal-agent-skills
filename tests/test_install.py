import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = {
    "code-review", "diagnosing-bugs", "focused-coding", "grill-me", "handoff",
    "improve-codebase-architecture", "test-design", "to-spec", "to-tickets",
}
DOC_RULES = Path("grill-me/references/documentation.md")


class InstallTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name) / "临时 user"
        self.project = self.home / "my project"
        self.project.mkdir(parents=True)
        self.shared = self.home / ".agents/skills"
        self.codex = self.home / ".codex"

    def install(self, *args, check=True):
        env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home),
                   CODEX_HOME=str(self.codex), PYTHONUTF8="1")
        return subprocess.run(
            [sys.executable, str(ROOT / "install.py"), *args],
            env=env, cwd=self.project, capture_output=True, check=check,
        )

    def test_preview_and_invalid_project_write_nothing(self):
        self.install("--dry-run", "--update", "--project", str(self.project))
        failed = self.install("--project", "missing", check=False)
        self.assertNotEqual(failed.returncode, 0)
        self.assertEqual(list(self.home.iterdir()), [self.project])
        self.assertFalse(list(self.project.iterdir()))

    def assert_installed(self, base):
        self.assertEqual({p.parent.name for p in base.glob("*/SKILL.md")}, SKILLS)
        self.assertEqual((base / DOC_RULES).read_bytes(), (ROOT / "skills" / DOC_RULES).read_bytes())

    def test_shared_install_and_repeat(self):
        self.install("--project", str(self.project))
        self.assert_installed(self.shared)
        self.assertTrue((self.shared / "test-design/agents/openai.yaml").is_file())
        self.assertTrue((self.shared / "focused-coding/agents/openai.yaml").is_file())
        skill = self.shared / "handoff/SKILL.md"
        skill.write_bytes(b"local version")
        self.install()
        self.assertEqual(skill.read_bytes(), b"local version")

    def test_claude_and_rules(self):
        self.install("--target", "claude", "--project", str(self.project))
        base = self.home / ".claude/skills"
        self.assert_installed(base)
        self.assertFalse(list(base.glob("*/agents")))
        self.assertEqual((self.project / "CLAUDE.md").read_bytes().strip(), b"@AGENTS.md")
        self.assertTrue((self.project / "AGENTS.md").is_file())

    def test_update_adds_and_backs_up_reference_without_removing_local_files(self):
        skill = self.shared / "grill-me"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_bytes(b"old skill")
        rules = self.shared / DOC_RULES
        self.install("--update")
        self.assert_installed(self.shared)

        rules.write_bytes(b"local rules")
        notes = rules.with_name("notes.md")
        notes.write_bytes(b"personal notes")
        self.install("--update")
        self.assert_installed(self.shared)
        backups = (self.home / ".personal-agent-skills/backups").glob("*/" + DOC_RULES.as_posix())
        self.assertEqual([p.read_bytes() for p in backups], [b"local rules"])
        self.assertEqual(notes.read_bytes(), b"personal notes")

    def test_update_backs_up_old_content_and_preserves_rules(self):
        old = self.codex / "skills/handoff/SKILL.md"
        old.parent.mkdir(parents=True)
        old.write_bytes(b"old")
        rules = self.project / "AGENTS.md"
        rules.write_bytes(b"custom rules")
        self.install("--update", "--project", str(self.project))
        backups = list((self.home / ".personal-agent-skills/backups").glob("*/handoff/SKILL.md"))
        self.assertEqual([p.read_bytes() for p in backups], [b"old"])
        self.assertEqual(old.read_bytes(), (ROOT / "skills/handoff/SKILL.md").read_bytes())
        self.assertFalse((self.shared / "handoff").exists())
        self.assertEqual(rules.read_bytes(), b"custom rules")


if __name__ == "__main__":
    unittest.main()
