# Skill Specification: `yc-paxel`

## 1. Bottleneck & Problem Statement
- **Domain:** Developer Productivity / AI Agent Analytics / Founder Profiling
- **Target Failure Mode:** Developers wanting to run Y Combinator's Paxel builder analytics (`paxel.ycombinator.com/upload.sh`) encounter stopped Docker engines, broken pipes in Windows PowerShell, missing transcript paths across multiple agent harnesses, and lack of actionable workflow translation once the profile is generated.
- **Before vs. After Delta:**
  - *Before:* Running `curl ... | bash` in PowerShell errors out immediately; Docker failures yield dead pipes; no privacy check for confidential repos.
  - *After:* `py scripts/paxel_runner.py --preflight` checks Docker, Bash, SQLite3, and transcripts in <500ms; auto-resolves Windows Git Bash; enforces privacy modes; translates "Crash Outs" into `AGENTS.md` rules.

## 2. Standard Compliance
- **Standard:** Open Agent Skills Standard v1.0
- **Line Count:** `SKILL.md` strictly < 200 lines (progressive disclosure via `references/`).
- **Dependencies:** 0 third-party packages (Python 3 stdlib only).
- **Harnesses:** Google Antigravity, Claude Code, Gemini CLI, OpenAI Codex CLI, Cursor.

## 3. Tooling & Evaluation
- **Launcher:** `scripts/paxel_runner.py`
- **Installer:** `scripts/install.py`, `setup.sh`, `setup.ps1`
- **CI / Verification:** `scripts/verify_paxel_env.py`
- **Evaluator:** `scripts/skill_evaluator.py` (NVIDIA SkillEvaluator 3-tier protocol)
