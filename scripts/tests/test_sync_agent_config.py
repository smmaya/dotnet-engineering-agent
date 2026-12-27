#!/usr/bin/env python3

import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


SOURCE_SCRIPT = Path(__file__).resolve().parents[1] / "sync-agent-config.py"


class SyncAgentConfigTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.source = self.root / "source"
        self.script = self.source / "scripts" / "sync-agent-config.py"
        self.source_files = {
            ".github/agents/dotnet-developer.agent.md": "agent v1\n",
            ".github/skills/sample/SKILL.md": "skill v1\n",
            ".github/instructions/dotnet-engineering.instructions.md": "instructions v1\n",
        }

        self.script.parent.mkdir(parents=True)
        shutil.copy2(SOURCE_SCRIPT, self.script)
        for relative, content in self.source_files.items():
            path = self.source / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def make_target(self, name: str) -> Path:
        target = self.root / name
        target.mkdir()
        (target / ".git").mkdir()
        return target

    def run_sync(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["python3", str(self.script), *args],
            capture_output=True,
            text=True,
            check=False,
        )

    def install(self, target: Path) -> None:
        result = self.run_sync(str(target))
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_dry_run_does_not_write_files_or_manifest(self) -> None:
        target = self.make_target("app")

        result = self.run_sync("--dry-run", str(target))

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Dry run only", result.stdout)
        self.assertFalse((target / ".github/agents/dotnet-developer.agent.md").exists())
        self.assertFalse((target / ".github/.dotnet-engineering-manifest.json").exists())

    def test_installs_files_and_preserves_project_instructions(self) -> None:
        target = self.make_target("app")
        (target / ".github").mkdir()
        project_instructions = target / ".github" / "copilot-instructions.md"
        project_instructions.write_text("project guidance\n", encoding="utf-8")
        agents_file = target / "AGENTS.md"
        agents_file.write_text("project agent guidance\n", encoding="utf-8")

        self.install(target)

        for relative, content in self.source_files.items():
            self.assertEqual((target / relative).read_text(encoding="utf-8"), content)
        self.assertEqual(project_instructions.read_text(encoding="utf-8"), "project guidance\n")
        self.assertEqual(agents_file.read_text(encoding="utf-8"), "project agent guidance\n")
        self.assertTrue((target / ".github/.dotnet-engineering-manifest.json").is_file())

    def test_updates_files_unchanged_since_previous_sync(self) -> None:
        target = self.make_target("app")
        self.install(target)
        source_agent = self.source / ".github/agents/dotnet-developer.agent.md"
        source_agent.write_text("agent v2\n", encoding="utf-8")

        self.install(target)

        self.assertEqual(
            (target / ".github/agents/dotnet-developer.agent.md").read_text(encoding="utf-8"),
            "agent v2\n",
        )

    def test_local_edit_aborts_all_targets_without_force(self) -> None:
        edited = self.make_target("edited")
        untouched = self.make_target("untouched")
        self.install(edited)
        (edited / ".github/skills/sample/SKILL.md").write_text("local edit\n", encoding="utf-8")
        (self.source / ".github/skills/sample/SKILL.md").write_text("skill v2\n", encoding="utf-8")

        result = self.run_sync(str(edited), str(untouched))

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("No files were changed", result.stderr)
        self.assertEqual(
            (edited / ".github/skills/sample/SKILL.md").read_text(encoding="utf-8"),
            "local edit\n",
        )
        self.assertFalse((untouched / ".github/agents/dotnet-developer.agent.md").exists())

    def test_force_overwrites_modified_current_file(self) -> None:
        target = self.make_target("app")
        self.install(target)
        installed_agent = target / ".github/agents/dotnet-developer.agent.md"
        installed_agent.write_text("local edit\n", encoding="utf-8")
        (self.source / ".github/agents/dotnet-developer.agent.md").write_text(
            "agent v2\n", encoding="utf-8"
        )

        result = self.run_sync("--force", str(target))

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(installed_agent.read_text(encoding="utf-8"), "agent v2\n")

    def test_removes_unchanged_obsolete_file(self) -> None:
        target = self.make_target("app")
        self.install(target)
        source_skill = self.source / ".github/skills/sample/SKILL.md"
        source_skill.unlink()

        self.install(target)

        self.assertFalse((target / ".github/skills/sample/SKILL.md").exists())

    def test_force_preserves_modified_obsolete_file(self) -> None:
        target = self.make_target("app")
        self.install(target)
        installed_skill = target / ".github/skills/sample/SKILL.md"
        installed_skill.write_text("local skill\n", encoding="utf-8")
        (self.source / ".github/skills/sample/SKILL.md").unlink()

        result = self.run_sync("--force", str(target))

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(installed_skill.read_text(encoding="utf-8"), "local skill\n")
        self.assertIn("Preserving locally modified obsolete file", result.stdout)

    def test_rejects_non_project_directory(self) -> None:
        target = self.root / "not-a-project"
        target.mkdir()

        result = self.run_sync(str(target))

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("does not look like a repository or .NET project root", result.stderr)

    def test_rejects_target_symlinks(self) -> None:
        target = self.make_target("app")
        outside = self.root / "outside"
        outside.mkdir()
        (target / ".github").symlink_to(outside, target_is_directory=True)

        result = self.run_sync(str(target))

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("refusing to follow target symlink", result.stderr)

    def test_repository_skills_have_matching_metadata(self) -> None:
        skills_root = SOURCE_SCRIPT.parents[1] / ".github" / "skills"
        skills = sorted(skills_root.glob("*/SKILL.md"))
        self.assertTrue(skills)

        for path in skills:
            lines = path.read_text(encoding="utf-8").splitlines()
            with self.subTest(skill=path.parent.name):
                self.assertEqual(lines[:2], ["---", f"name: {path.parent.name}"])
                self.assertTrue(lines[2].startswith("description: "))
                self.assertTrue(lines[2][13:].strip())
                self.assertEqual(lines[3], "---")


if __name__ == "__main__":
    unittest.main()
