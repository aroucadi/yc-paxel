#!/usr/bin/env python3
"""
install.py — Zero-Dependency Universal Installer for yc-paxel Open Agent Skill.

Part of the `yc-paxel` Open Agent Skills bundle.
Installs and registers `yc-paxel` across all major agent harnesses:
  - Universal Open Agent Skills: ~/.agents/skills/yc-paxel (Antigravity, Codex, Cursor, Windsurf)
  - Claude Code:                 ~/.claude/skills/yc-paxel
  - Gemini CLI & Antigravity:    ~/.gemini/config/skills/yc-paxel
  - OpenAI Codex:                ~/.codex/skills/yc-paxel
  - Custom / Project Workspace:  <path>/.agents/skills/yc-paxel

Exit Codes:
  0 — Successfully installed or verified across targeted harnesses
  1 — Installation failed for one or more targets
  2 — Invalid arguments or source directory error
"""

from __future__ import annotations

import argparse
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

SOURCE_ROOT = Path(__file__).resolve().parent.parent

HARNESS_TARGETS: Dict[str, Path] = {
    "open-agent-skills": Path.home() / ".agents" / "skills" / "yc-paxel",
    "claude-code": Path.home() / ".claude" / "skills" / "yc-paxel",
    "gemini-cli": Path.home() / ".gemini" / "config" / "skills" / "yc-paxel",
    "codex": Path.home() / ".codex" / "skills" / "yc-paxel",
}


def link_or_copy(source: Path, destination: Path) -> Tuple[bool, str]:
    """Create a symlink, directory junction (Windows), or clean copy."""
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)

        # If destination already exists, remove it cleanly
        if destination.is_symlink() or destination.is_file():
            destination.unlink()
        elif destination.is_dir():
            if platform.system().lower() == "windows":
                # Check if junction
                try:
                    subprocess.run(
                        ["cmd", "/c", "rmdir", str(destination)],
                        capture_output=True,
                        check=False,
                    )
                except Exception:
                    shutil.rmtree(destination, ignore_errors=True)
            else:
                shutil.rmtree(destination, ignore_errors=True)

        # Attempt Junction on Windows first (no Admin required)
        if platform.system().lower() == "windows":
            res = subprocess.run(
                ["cmd", "/c", "mklink", "/J", str(destination), str(source)],
                capture_output=True,
                text=True,
                check=False,
            )
            if res.returncode == 0:
                return True, "Junction linked"

        # Attempt symlink on POSIX or Windows developer mode
        try:
            destination.symlink_to(source, target_is_directory=True)
            return True, "Symlink created"
        except (OSError, NotImplementedError):
            pass

        # Fallback to recursive copy
        shutil.copytree(source, destination, dirs_exist_ok=True)
        return True, "Copied (mirror)"

    except Exception as exc:
        return False, f"Failed: {exc}"


def remove_target(destination: Path) -> Tuple[bool, str]:
    """Remove target link or directory."""
    if not destination.exists() and not destination.is_symlink():
        return True, "Not installed"
    try:
        if destination.is_symlink() or destination.is_file():
            destination.unlink()
            return True, "Removed link"
        if platform.system().lower() == "windows":
            res = subprocess.run(
                ["cmd", "/c", "rmdir", str(destination)],
                capture_output=True,
                check=False,
            )
            if res.returncode == 0:
                return True, "Removed junction"
        shutil.rmtree(destination, ignore_errors=True)
        return True, "Removed directory"
    except Exception as exc:
        return False, f"Failed to remove: {exc}"


def parse_args(argv: Optional[Sequence[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="install.py",
        description="Universal multi-harness installer for yc-paxel Open Agent Skill.",
    )
    parser.add_argument(
        "--harness",
        choices=["all", "open-agent-skills", "claude-code", "gemini-cli", "codex"],
        default="all",
        help="Target harness to install (default: all).",
    )
    parser.add_argument(
        "--project",
        default="",
        help="Install locally into a specific project workspace (e.g. ./my-repo/.agents/skills/yc-paxel).",
    )
    parser.add_argument(
        "--uninstall",
        action="store_true",
        help="Uninstall yc-paxel from target harnesses.",
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help="Run environment verification after install.",
    )
    return parser.parse_args(argv if argv is not None else sys.argv[1:])


def main() -> int:
    args = parse_args()

    if not (SOURCE_ROOT / "SKILL.md").is_file():
        print(f"ERROR: Invalid skill source root: {SOURCE_ROOT} (missing SKILL.md)", file=sys.stderr)
        return 2

    targets: List[Tuple[str, Path]] = []
    if args.project:
        p_dir = Path(args.project).resolve() / ".agents" / "skills" / "yc-paxel"
        targets.append(("Project Workspace", p_dir))
    elif args.harness == "all":
        targets = [(k, v) for k, v in HARNESS_TARGETS.items()]
    else:
        targets = [(args.harness, HARNESS_TARGETS[args.harness])]

    action_word = "UNINSTALLING" if args.uninstall else "INSTALLING"
    print("=" * 80)
    print(f"YC PAXEL MULTI-HARNESS INSTALLER — {action_word}")
    print("=" * 80)
    print(f"Source: {SOURCE_ROOT}\n")

    all_ok = True
    for name, path in targets:
        if args.uninstall:
            ok, msg = remove_target(path)
        else:
            ok, msg = link_or_copy(SOURCE_ROOT, path)

        status_tag = "[OK]  " if ok else "[FAIL]"
        print(f"  {status_tag} {name:<20} -> {path} ({msg})")
        if not ok:
            all_ok = False

    print("-" * 80)
    if all_ok:
        print(f"SUCCESS: yc-paxel {action_word.lower()} complete.")
    else:
        print(f"WARNING: One or more targets failed during {action_word.lower()}.", file=sys.stderr)

    if args.verify and not args.uninstall:
        print("\nRunning environment verification check...")
        verify_script = SOURCE_ROOT / "scripts" / "verify_paxel_env.py"
        if verify_script.is_file():
            res = subprocess.run([sys.executable, str(verify_script)], check=False)
            return res.returncode

    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
