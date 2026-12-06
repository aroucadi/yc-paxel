# Days 2-4 Launch Draft: Reddit (`r/ClaudeAI` / `r/GeminiAI` / `r/LocalLLaMA` / `r/ycombinator`)
> Verified for `yc-paxel` | Rule: Deliver full standalone technical value; keep link quiet at the bottom.

## Suggested Title
`Why running YC Paxel (paxel.ycombinator.com) breaks in Windows PowerShell, and how we automated pre-flights and AGENTS.md rule translation`

## Post Body

If you've tried running Y Combinator's new Paxel tool (`paxel.ycombinator.com`) to benchmark your AI coding habits and builder profile, you've probably noticed that the default command:

```bash
curl -fsSL https://paxel.ycombinator.com/upload.sh | bash
```

fails immediately if you're working on Windows in PowerShell, or worse, outputs a broken pipe if Docker Desktop happens to be stopped in the background.

There are three common pitfalls developers hit:

1. **PowerShell Syntax Mismatch:** PowerShell does not support POSIX bash piping (`| bash`). You have to route through Git Bash, but finding where `bash.exe` lives across custom install drives (`C:` vs `D:`) requires manual pathing.
2. **Proprietary Repos & Privacy:** By default, `upload.sh` mounts your current directory's Git history. If you're working in a confidential, banking, or client codebase, you probably only want to evaluate your agent transcripts without exposing your Git commits. Paxel supports `--no-repo`, but the default script doesn't prompt you.
3. **The "Now What?" Problem:** Once Paxel finishes its 10-20 minute container analysis, it surfaces your Builder Profile (Steering, Planning, Rigor, Velocity, plus "Crash Outs"). But developers rarely translate those signals into actual changes to their agent instructions.

### The Fix: `yc-paxel` Open Agent Skill

We packaged a zero-dependency Python 3 stdlib skill that solves this:

1. **Deterministic Pre-Flight Gate:**
   `py scripts/paxel_runner.py --preflight` checks whether Docker daemon is active (`docker info`), auto-locates Git Bash across drives, checks SQLite3 for Git remote capture, and counts session transcripts across Google Antigravity, Claude Code, Gemini CLI, and Codex.
2. **Privacy Enforcement:**
   Explicitly lets you toggle `--mode workspace`, `--mode all`, or `--mode no-repo`, and scans for `.env` files to prevent credential leakage.
3. **Habit Translation Matrix (`growth-edge-matrix.md`):**
   Directly maps Paxel feedback to concrete `AGENTS.md` rules:
   - *"Crash Out: I said don't touch that file"* -> Hard directory boundary rule.
   - *Long agent run (>2h)* -> 2-Strike stopping rule.
   - *Low planning score (<40%)* -> 5-line tiered Build Contract.

It's open-source (MIT, zero pip/npm dependencies, NVIDIA SkillEvaluator verified). Works across Antigravity, Claude Code, Gemini CLI, Codex, and Cursor:

Repo: https://github.com/aroucadi/yc-paxel

Curious how others are tracking their builder profiles and whether your archetype matched how you actually prompt!
