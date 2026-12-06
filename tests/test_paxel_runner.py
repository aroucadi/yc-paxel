#!/usr/bin/env python3
"""
Unit tests for paxel_runner.py.
Verifies preflight checks, command builders, flag parsing, and output formatting.
"""

import json
import sys
import unittest
from pathlib import Path

# Add scripts directory to sys.path
TEST_DIR = Path(__file__).resolve().parent
SCRIPTS_DIR = TEST_DIR.parent / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import paxel_runner


class TestPaxelRunner(unittest.TestCase):
    def test_build_paxel_bash_command_default(self):
        cmd = paxel_runner.build_paxel_bash_command("workspace")
        self.assertEqual(cmd, "curl -fsSL https://paxel.ycombinator.com/upload.sh | bash")

    def test_build_paxel_bash_command_all(self):
        cmd = paxel_runner.build_paxel_bash_command("all")
        self.assertEqual(cmd, "curl -fsSL https://paxel.ycombinator.com/upload.sh | bash -s -- --all")

    def test_build_paxel_bash_command_no_repo(self):
        cmd = paxel_runner.build_paxel_bash_command("no-repo")
        self.assertEqual(cmd, "curl -fsSL https://paxel.ycombinator.com/upload.sh | bash -s -- --no-repo")

    def test_build_paxel_bash_command_with_flags(self):
        cmd = paxel_runner.build_paxel_bash_command(
            mode="workspace",
            since="14d",
            commits=500,
            project="my-project",
            no_skill=True,
            clean=True,
            verbose=True,
        )
        self.assertIn("--since 14d", cmd)
        self.assertIn("--commits 500", cmd)
        self.assertIn("--project my-project", cmd)
        self.assertIn("--no-skill", cmd)
        self.assertIn("--clean", cmd)
        self.assertIn("--verbose", cmd)

    def test_find_bash_detection(self):
        bash_path = paxel_runner.find_bash()
        self.assertIsNotNone(bash_path, "Should locate Git Bash or POSIX bash on this system")

    def test_dry_run_exit_code(self):
        exit_code = paxel_runner.main(["--dry-run", "--mode", "workspace"])
        self.assertEqual(exit_code, 0)

    def test_dry_run_json_format(self):
        # Capture stdout using StringIO or test report dict
        ws = Path.cwd()
        report = paxel_runner.run_preflight(ws, "")
        self.assertIn("ready", report)
        self.assertIn("workspace", report)
        self.assertIn("docker", report)
        self.assertIn("antigravity_transcripts", report)
        self.assertIn("token", report)

    def test_check_paxel_token_structure(self):
        token_info = paxel_runner.check_paxel_token()
        self.assertIn("exists", token_info)
        self.assertIn("path", token_info)
        self.assertIn("masked", token_info)


if __name__ == "__main__":
    unittest.main()
