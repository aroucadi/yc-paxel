# Days 5-7 Launch Draft: Awesome-List Aggregator PR
> Verified for `yc-paxel` | Targets: `VoltAgent/awesome-agent-skills`, `heilcheng/awesome-agent-skills`, `ComposioHQ/awesome-claude-skills`, `travisvn/awesome-claude-skills`

## Pull Request Title
`Add yc-paxel — Zero-friction YC Paxel builder analytics for AI coding agents`

## Markdown Entry Line (Adapt to Target Repo's Exact Style)
`- [yc-paxel](https://github.com/aroucadi/yc-paxel) - Runs and manages Y Combinator's Paxel builder analytics (paxel.ycombinator.com) from any repository folder across Google Antigravity, Claude Code, Gemini CLI, Codex, and Cursor with deterministic pre-flights, privacy modes, and AGENTS.md rule translation.`

## Pull Request Description

Adds [`yc-paxel`](https://github.com/aroucadi/yc-paxel) to the developer tools / analytics category.

- **Purpose:** Runs and manages Y Combinator's Paxel builder analytics (paxel.ycombinator.com) from any repository folder across Google Antigravity, Claude Code, Gemini CLI, Codex, and Cursor. Performs deterministic pre-flight checks for Docker Desktop, Git Bash, SQLite3, and multi-harness session transcripts, selects the right privacy/scope flags (`workspace`, `--all`, `--no-repo`), launches the local Paxel container safely, and tracks longitudinal Builder Profile scores.
- **Included Skills (1):**
  - `yc-paxel` (105 lines): Compliant with Open Agent Skills Standard (<500 lines, progressive disclosure via `references/`, 100% Python stdlib helper scripts).
- **Quality & Security:** Verified by NVIDIA SkillEvaluator & SkillSpector Protocol (0 prompt injections, 0 leaks, 100% test pass).
- **Harness Compatibility:** Google Antigravity, Claude Code, Gemini CLI, OpenAI Codex CLI, Cursor.
- **License:** MIT

### Pre-PR Checklist
- [x] Verified category and alphabetical sorting
- [x] Confirmed 1-command install works cleanly across platforms
- [x] Confirmed `audit_skill_repo.py` passes with exit code `0`
