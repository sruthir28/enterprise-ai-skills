"""Tests for check_packaging.py. Run: python3 -m unittest scripts/test_check_packaging.py -v"""

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_packaging as cp  # noqa: E402

SCHEMA_URL = "https://agent-plugins.org/schemas/1.1.0/plugin.schema.json"
NAME = "enterprise-ai-skills"


def write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def skill_md(name: str, description: str = "Does a thing. Use it.") -> str:
    return f"---\nname: {name}\ndescription: {description}\n---\n\n# {name}\n"


def make_valid_root(root: Path) -> None:
    """A small repo that passes every check."""
    write(root, "plugin.json", json.dumps({"$schema": SCHEMA_URL, "name": NAME, "version": "1.0.0"}))
    write(root, "gemini-extension.json", json.dumps({"name": NAME, "version": "1.0.0"}))
    market = {"name": NAME, "owner": {"name": "A"}, "plugins": [{"name": NAME, "source": "./"}]}
    for rel in (
        ".claude-plugin/marketplace.json",
        ".agents/plugins/marketplace.json",
        ".cursor-plugin/marketplace.json",
    ):
        write(root, rel, json.dumps(market))
    write(root, "skills/alpha/SKILL.md", skill_md("alpha"))
    write(root, "README.md", "# Title\n\nInstall: `owner1/enterprise-ai-skills`\n\n[alpha](skills/alpha/SKILL.md)\n")


class FrontmatterTests(unittest.TestCase):
    def test_frontmatter_reads_crlf_and_bom(self):
        text = "\ufeff---\r\nname: a\r\ndescription: b\r\n---\r\nbody\r\n"
        self.assertEqual(cp.parse_frontmatter(text), {"name": "a", "description": "b"})

    def test_frontmatter_unclosed_returns_none(self):
        self.assertIsNone(cp.parse_frontmatter("---\nname: a\ndescription: b\n"))


class SkillTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)

    def test_description_boundary(self):
        write(self.root, "skills/a/SKILL.md", skill_md("a", "x" * 1024))
        self.assertEqual(cp.check_skills(self.root / "skills"), [])
        write(self.root, "skills/a/SKILL.md", skill_md("a", "x" * 1025))
        errors = cp.check_skills(self.root / "skills")
        self.assertEqual(len(errors), 1)
        self.assertIn("description", errors[0])

    def test_multiline_description_is_reported(self):
        write(self.root, "skills/a/SKILL.md", "---\nname: a\ndescription: >\n  first part\n  second part\n---\n")
        errors = cp.check_skills(self.root / "skills")
        self.assertEqual(len(errors), 1)
        self.assertIn("one line", errors[0])

    def test_name_must_match_folder(self):
        write(self.root, "skills/a/SKILL.md", skill_md("b"))
        errors = cp.check_skills(self.root / "skills")
        self.assertEqual(len(errors), 1)
        self.assertIn("name", errors[0])

    def test_folder_without_skill_md_is_reported(self):
        (self.root / "skills" / "empty").mkdir(parents=True)
        errors = cp.check_skills(self.root / "skills")
        self.assertEqual(len(errors), 1)
        self.assertIn("empty", errors[0])


class PluginFieldTests(unittest.TestCase):
    def test_unknown_plugin_field_reported(self):
        errors = cp.check_plugin_fields({"$schema": SCHEMA_URL, "name": "x", "hooks": {}})
        self.assertEqual(len(errors), 1)
        self.assertIn("hooks", errors[0])

    def test_allowed_fields_pass(self):
        self.assertEqual(cp.check_plugin_fields({"$schema": SCHEMA_URL, "name": "x", "keywords": []}), [])


class RepoTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)
        make_valid_root(self.root)

    def test_valid_root_passes(self):
        self.assertEqual(cp.main([str(self.root)]), 0)

    def test_version_drift_reported(self):
        write(self.root, "gemini-extension.json", json.dumps({"name": NAME, "version": "1.0.1"}))
        errors = cp.check_manifests(self.root)
        self.assertTrue(any("version" in e for e in errors), errors)
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(cp.main([str(self.root)]), 1)
        self.assertIn("version differs", out.getvalue())

    def test_mixed_owners_reported(self):
        write(self.root, "plugin.json", json.dumps(
            {"$schema": SCHEMA_URL, "name": NAME, "version": "1.0.0",
             "repository": "https://github.com/owner2/enterprise-ai-skills"}))
        errors = cp.check_slug(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("owner2", errors[0])

    def test_missing_version_reported(self):
        write(self.root, "gemini-extension.json", json.dumps({"name": NAME}))
        errors = cp.check_manifests(self.root)
        self.assertTrue(any("gemini-extension.json" in e and "version" in e for e in errors), errors)
        write(self.root, "gemini-extension.json", json.dumps({"name": NAME, "version": "1.0.0"}))
        write(self.root, "plugin.json", json.dumps({"$schema": SCHEMA_URL, "name": NAME}))
        errors = cp.check_manifests(self.root)
        self.assertTrue(any("plugin.json" in e and "version" in e for e in errors), errors)

    def test_link_with_fragment_and_folder_ok(self):
        write(self.root, "skills/beta/SKILL.md", skill_md("beta"))
        write(self.root, "skills/alpha/SKILL.md",
              skill_md("alpha") + "\n[a](../beta/SKILL.md#intro) [b](../beta/) [c](https://x.test) [d](#top)\n")
        self.assertEqual(cp.check_links(self.root), [])
        write(self.root, "skills/alpha/SKILL.md", skill_md("alpha") + "\n[gone](../missing/SKILL.md)\n")
        errors = cp.check_links(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("missing", errors[0])

    def test_links_checked_in_examples_and_other_markdown(self):
        write(self.root, "examples/demo/01.md", "[x](../../skills/missing/SKILL.md)\n")
        write(self.root, "docs/plan.md", "[ignored](nowhere.md)\n")
        errors = cp.check_links(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("examples/demo/01.md", errors[0])

    def test_readme_missing_skill_reported(self):
        write(self.root, "skills/beta/SKILL.md", skill_md("beta"))
        errors = cp.check_readme_lists_skills(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("beta", errors[0])


if __name__ == "__main__":
    unittest.main()
