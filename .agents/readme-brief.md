# README Brief: `yc-paxel`

## 1. Product Positioning & Value Proposition
- **Project Name:** `yc-paxel`
- **Archetype:** AI Agent / Skill Bundle (Open Agent Skills Standard)
- **Primary Bottleneck:** Default `upload.sh` from YC Paxel (`paxel.ycombinator.com`) fails cryptically on Windows PowerShell due to pipe syntax, breaks when Docker Desktop is stopped without actionable diagnostics, risks leaking proprietary commit history from sensitive client repos, and leaves users with raw profile text without translating feedback into actionable agent rules.
- **Value Proposition:** Zero-friction Y Combinator Paxel builder analytics for AI coding agents across Google Antigravity, Claude Code, Gemini CLI, OpenAI Codex, and Cursor with deterministic pre-flights, strict privacy isolation, and actionable Growth Edge rule synthesis.

## 2. Target Harnesses
- Google Antigravity (`~/.agents/skills/yc-paxel` or `~/.gemini/config/skills/yc-paxel`)
- Claude Code (`~/.claude/skills/yc-paxel`)
- Gemini CLI (`~/.gemini/config/skills/yc-paxel`)
- OpenAI Codex CLI (`~/.codex/skills/yc-paxel`)
- Cursor / Windsurf (`.agents/skills/yc-paxel` / `.cursor/rules/`)

## 3. Verified Technical Facts
- **Runtimes:** Python 3.8+ (Zero external dependencies; uses only `argparse`, `json`, `os`, `pathlib`, `platform`, `shutil`, `subprocess`, `sys`).
- **Scripts:** `scripts/paxel_runner.py`, `scripts/verify_paxel_env.py`, `scripts/install.py`, `scripts/skill_evaluator.py`.
- **Installers:** `setup.sh` (POSIX) and `setup.ps1` (Windows PowerShell).
- **Test Suite:** `tests/test_paxel_runner.py`, `tests/test_installer.py`, `tests/test_evaluator.py` (100% pass rate).
- **Security & Quality:** NVIDIA SkillEvaluator & SkillSpector Tier 1, 2, 3 verified (`BENCHMARK.md`).
- **Visual Assets:** `assets/logo-dark.svg`, `assets/logo-light.svg`, `assets/terminal-preview.svg`, `assets/demo.gif`, `assets/demo.tape`.
