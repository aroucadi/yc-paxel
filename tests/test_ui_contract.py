import unittest
import re
from pathlib import Path

class TestUIContract(unittest.TestCase):
    """Test suite validating the Swiss Telemetry Monolith UI contract and structure."""

    def setUp(self):
        self.workspace_root = Path(__file__).resolve().parent.parent
        self.app_html_path = self.workspace_root / "ui" / "app.html"
        self.index_html_path = self.workspace_root / "ui" / "index.html"
        self.assertTrue(self.app_html_path.is_file(), "ui/app.html must exist")
        self.assertTrue(self.index_html_path.is_file(), "ui/index.html must exist")
        self.app_html = self.app_html_path.read_text(encoding="utf-8")
        self.index_html = self.index_html_path.read_text(encoding="utf-8")

    def test_typography_contract(self):
        """Must use Newsreader serif and Spline Sans Mono without generic fonts."""
        for name, html in [("app.html", self.app_html), ("index.html", self.index_html)]:
            with self.subTest(file=name):
                self.assertIn("Newsreader", html, f"{name} must load and use Newsreader font")
                self.assertIn("Spline+Sans+Mono", html, f"{name} must load and use Spline Sans Mono font")
                # Ensure no generic default font fallbacks as primary
                self.assertNotIn("font-family: Inter", html)
                self.assertNotIn("font-family: Roboto", html)
                self.assertNotIn("font-family: Arial", html)
                self.assertNotIn("Space Grotesk", html)

    def test_analog_gauges_presence(self):
        """Must include the 5 circular analog SVG diagnostic gauges."""
        required_gauge_labels = [
            "DOCKER DAEMON",
            "MEMORY HEADROOM",
            "GIT BASH",
            "TOKEN CUSTODY",
            "TRANSCRIPTS"
        ]
        for label in required_gauge_labels:
            self.assertTrue(
                re.search(re.escape(label), self.app_html, re.IGNORECASE),
                f"Missing diagnostic gauge: {label}"
            )

    def test_17_step_loom_matrix(self):
        """Must include the 17-step patchbay mission control loom."""
        for step in ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17"]:
            self.assertTrue(
                re.search(rf"\b{step}\b", self.app_html),
                f"Missing step {step} in 17-step loom"
            )

    def test_5_axis_crucible_radar(self):
        """Must include the 5-axis Builder Crucible SVG radar with the 5 dimensions."""
        axes = ["STEERING", "PLANNING", "VELOCITY", "RIGOR", "INSTINCT"]
        for axis in axes:
            self.assertTrue(
                re.search(re.escape(axis), self.app_html, re.IGNORECASE),
                f"Missing radar axis: {axis}"
            )
        self.assertIn("<polygon", self.app_html, "Radar must include polygon element")

    def test_hardware_tactile_interaction(self):
        """Must include hardware-btn with physical depression styles."""
        self.assertIn(".hardware-btn", self.app_html)
        self.assertIn("box-shadow: 0 4px 0", self.app_html)
        self.assertIn("translateY(3px)", self.app_html)
        self.assertIn("apply-patch-btn", self.app_html)

    def test_mcp_protocol_contract(self):
        """Must include JSON-RPC host communication endpoints."""
        self.assertIn("paxel_preflight", self.app_html)
        self.assertIn("paxel_apply_patch", self.app_html)
        self.assertIn("jsonrpc", self.app_html)

if __name__ == "__main__":
    unittest.main()
