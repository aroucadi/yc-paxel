# Day 1 Launch Draft: Hacker News (`Show HN`)
> Verified for `yc-paxel` | Target: `https://news.ycombinator.com/show`

## Submission Title (<= 80 chars)
`Show HN: yc-paxel – Run YC Paxel builder analytics without Docker or Bash friction`

## Submission URL
`https://github.com/aroucadi/yc-paxel`

## First Comment (Post Immediately After Submitting)

Hi HN — I built `yc-paxel` to solve a frustrating friction point when running Y Combinator's new Paxel builder analytics (`paxel.ycombinator.com`):

The default `curl -fsSL https://paxel.ycombinator.com/upload.sh | bash` assumes a POSIX shell and a running Docker daemon. On Windows (PowerShell) or inside agent harnesses, users frequently run into:
1. Broken pipe errors when Docker Desktop is stopped (with no hint of why `upload.sh` failed).
2. PowerShell failing on `curl | bash` pipeline syntax.
3. Accidentally mounting confidential enterprise/client repository commit histories instead of running in transcript-only mode (`--no-repo`).
4. Receiving a rich Paxel Builder Profile (with "Crash Outs" and Growth Edges) but having no structured way to turn that feedback into concrete agent rules.

Instead of hacking one-off shell aliases, I packaged `yc-paxel` as a universal Open Agent Skill with zero-dependency Python stdlib pre-flights:

- **Sub-500ms pre-flight check (`paxel_runner.py --preflight`):** Verifies Docker Engine status before piping anything, locates Git Bash across `C:` and `D:` drives, counts transcripts across harnesses (Antigravity, Claude Code, Gemini CLI, Codex, Cursor), and warns if `.env` files are present.
- **Privacy mode enforcement:** Explicitly selects between `workspace` (active repo), `all` (all local repos), and `no-repo` (transcripts only; zero Git history mounted).
- **Longitudinal Growth Edge Matrix:** References that translate Paxel signals (e.g. all-caps "Crash Outs", long unconstrained runs, low planning score) into deterministic `AGENTS.md` rules (2-Strike Rule, File Bounds, Pre-Code Contracts).
- **Universal Multi-Harness Support:** Single-line installer (`setup.sh` / `setup.ps1` / `scripts/install.py`) linking cleanly across Antigravity, Claude Code, Gemini CLI, and OpenAI Codex.
- **Verified by NVIDIA SkillEvaluator:** Passes all Tier 1 (SkillSpector security scan), Tier 2 (Deduplication), and Tier 3 (Paired ablation) quality gates.

Repo, terminal demo, and benchmark: https://github.com/aroucadi/yc-paxel

Feedback on edge cases, additional harness transcript paths, or rule translations is very welcome!
