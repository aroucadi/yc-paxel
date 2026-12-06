#!/usr/bin/env python3
"""
Unit tests for install.py.
Verifies target directory mappings, CLI flag parsing, and link utilities.
"""

import sys
import unittest
from pathlib import Path

# Add scripts directory to sys.path
TEST_DIR = Path(__file__).resolve().parent
SCRIPTS_DIR = TEST_DIR.parent / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import install


class TestInstaller(unittest.TestCase):
    def test_harness_targets_defined(self):
        self.assertIn("open-agent-skills", install.HARNESS_TARGETS)
        self.assertIn("claude-code", install.HARNESS_TARGETS)
        self.assertIn("gemini-cli", install.HARNESS_TARGETS)
        self.assertIn("codex", install.HARNESS_TARGETS)

    def test_source_root_validity(self):
        skill_md = install.SOURCE_ROOT / "SKILL.md"
        self.assertTrue(skill_md.is_file(), f"SKILL.md must exist in source root: {install.SOURCE_ROOT}")

    def test_parse_args_defaults(self):
        args = install.parse_args([])
        self.assertEqual(args.harness, "all")
        self.assertFalse(args.uninstall)
        self.assertFalse(args.verify)


if __name__ == "__main__":
    unittest.main()
