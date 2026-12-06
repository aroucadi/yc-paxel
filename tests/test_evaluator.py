#!/usr/bin/env python3
"""
Unit tests for skill_evaluator.py.
Verifies NVIDIA SkillEvaluator Tier 1, Tier 2, and Tier 3 validation checks.
"""

import sys
import unittest
from pathlib import Path

# Add scripts directory to sys.path
TEST_DIR = Path(__file__).resolve().parent
SCRIPTS_DIR = TEST_DIR.parent / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import skill_evaluator


class TestSkillEvaluator(unittest.TestCase):
    def test_tier_1_validation(self):
        res = skill_evaluator.evaluate_tier_1_validation(skill_evaluator.REPO_ROOT)
        self.assertTrue(res["passed"], f"Tier 1 findings: {res['findings']}")
        self.assertGreater(res["scanned_files"], 0)

    def test_tier_2_deduplication(self):
        res = skill_evaluator.evaluate_tier_2_deduplication(skill_evaluator.REPO_ROOT)
        self.assertTrue(res["passed"], f"Tier 2 findings: {res['findings']}")
        self.assertEqual(res["skill_namespace"], "yc-paxel")

    def test_tier_3_ablation(self):
        res = skill_evaluator.evaluate_tier_3_ablation(skill_evaluator.REPO_ROOT)
        self.assertTrue(res["passed"])
        self.assertGreaterEqual(len(res["ablation_matrix"]), 5)


if __name__ == "__main__":
    unittest.main()
