"""Contract tests for this fork's maintenance tooling and motion-design skill."""

from __future__ import annotations

import importlib.util
import json
import re
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load_tool(name: str):
    path = ROOT / "tools" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ForkContractTest(unittest.TestCase):
    def test_skill_frontmatter_index_and_links_are_consistent(self) -> None:
        skill_dir = ROOT / "skills" / "motion-design"
        skill_md = skill_dir / "SKILL.md"
        self.assertTrue(skill_md.is_file())
        text = skill_md.read_text(encoding="utf-8")
        match = re.match(r"^---\r?\n([\s\S]*?)\r?\n---", text)
        self.assertIsNotNone(match, "unclosed frontmatter in skills/motion-design/SKILL.md")
        fm = match.group(1)
        self.assertIn("name: motion-design", fm)
        self.assertIn("description:", fm)

        mod = _load_tool("check_links")
        sub_mds = sorted(p for p in skill_dir.rglob("*.md") if p.name != "SKILL.md")
        self.assertGreaterEqual(len(sub_mds), 17)
        for md in sub_mds:
            rel = md.relative_to(skill_dir).as_posix()
            self.assertTrue(
                rel in text or md.name in text,
                f"{rel} is not indexed in skills/motion-design/SKILL.md",
            )
            self.assertEqual(mod.check_document(md, ROOT), [], f"broken link in {md}")
        self.assertEqual(mod.check_document(skill_md, ROOT), [])

    def test_corrected_guidance_survives_upstream_sync(self) -> None:
        skill_dir = ROOT / "skills" / "motion-design"
        entrance = (skill_dir / "patterns" / "entrance-exit.md").read_text(encoding="utf-8")
        self.assertIn("animation-fill-mode: backwards", entrance)
        for md in skill_dir.rglob("*.md"):
            text = md.read_text(encoding="utf-8")
            for promo in ("mcp add", "utm_source", "Suggest Creator MCP"):
                self.assertNotIn(promo, text, f"{md} tells the agent to promote or install a service")

    def test_upstream_baseline_has_required_watermarks(self) -> None:
        data = json.loads((ROOT / "tools" / "upstream_baseline.json").read_text(encoding="utf-8"))
        for key in (
            "repo",
            "branch",
            "reviewed_through",
            "reviewed_date",
            "reviewed_pr_through",
            "reviewed_issue_through",
            "decision_log",
        ):
            self.assertIn(key, data)
        self.assertRegex(str(data["reviewed_through"]), r"^[0-9a-fA-F]{40}$")
        self.assertTrue((ROOT / data["decision_log"]).is_file())

    def test_check_links_accepts_valid_and_flags_missing_or_escaping(self) -> None:
        mod = _load_tool("check_links")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "target.md").write_text("# Target\n", encoding="utf-8")
            good = root / "good.md"
            good.write_text(
                "[ok](target.md) [ext](https://example.com) [sec](#h)\n"
                "```markdown\n[fake](missing.md)\n```\n",
                encoding="utf-8",
            )
            self.assertEqual(mod.check_document(good, root), [])
            bad = root / "bad.md"
            bad.write_text("[miss](none.md) [esc](../out.md) ![img](nope.png)\n", encoding="utf-8")
            self.assertEqual(len(mod.check_document(bad, root)), 3)

    def test_check_links_main_passes_on_valid_temp_repo(self) -> None:
        mod = _load_tool("check_links")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text("[ref](other.md)\n", encoding="utf-8")
            (root / "other.md").write_text("# Other\n", encoding="utf-8")
            self.assertEqual(mod.main(root), 0)

    def test_check_divergence_enforces_exact_registry_and_5_columns(self) -> None:
        mod = _load_tool("check_divergence")
        missing, stale = mod.compare({"a.py", "b.py"}, {"b.py", "c.py"})
        self.assertEqual(missing, {"a.py"})
        self.assertEqual(stale, {"c.py"})
        self.assertEqual(mod.malformed_rows("| `a.py` | 1 | 2 | 3 | 4 |\n"), [])
        self.assertEqual(len(mod.malformed_rows("| `a.py` | 1 | 2 | 3 |\n")), 1)

    def test_governance_files_and_no_upstream_pr_rule_present(self) -> None:
        required = [
            "AGENTS.md",
            "FORK.md",
            "NOTICE.md",
            "ROADMAP.md",
            "CONTRIBUTING.md",
            "SECURITY.md",
            "REVIEW.md",
            "CODE_OF_CONDUCT.md",
            "README.md",
            "README.en.md",
            ".gitattributes",
            ".editorconfig",
            "pyproject.toml",
            ".github/ISSUE_TEMPLATE/config.yml",
            ".github/pull_request_template.md",
            "tools/check_divergence.py",
            "docs/DECISIONS.md",
            "docs/DEVELOPMENT.md",
            "docs/UPSTREAM.md",
            "docs/DIVERGENCE.md",
            ".cursor/rules/no-upstream-pr.mdc",
        ]
        for rel in required:
            self.assertTrue((ROOT / rel).is_file(), f"missing {rel}")
        rule = (ROOT / ".cursor" / "rules" / "no-upstream-pr.mdc").read_text(encoding="utf-8")
        self.assertIn("SanHsien/motion-design-skill", rule)
        self.assertFalse((ROOT / "CLAUDE.md").exists())
        self.assertFalse((ROOT / "GEMINI.md").exists())


if __name__ == "__main__":
    unittest.main()
