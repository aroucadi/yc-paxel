# YC Paxel // Day Zero Onboarding & Environmental Crucible Architecture

> *"Onboarding is not a tour; it is the fastest, lowest-friction bridge between a builder's intent and their first experience of realized value."* — `onboarding-excellence` & `anti-generic-ux` Manifesto

---

## 1. Executive Discovery & Psychological Framing

### The Day Zero Builder Persona (ICP)
- **Role:** Autonomous AI Software Engineer, Technical Founder, or Multi-Agent Architect.
- **Tools:** Google Antigravity, Claude Code, OpenAI Codex CLI, or Cursor.
- **Initial Emotional State:** Eager to measure real velocity and agent steering efficiency, but skeptical of complex Docker setups, configuration roadblocks, or obscure terminal crashes.
- **The Core Job-to-be-Done (JTBD):**
  > **When** I develop software using autonomous AI coding agents,  
  > **I want to** benchmark my steering, velocity, planning, and rigor against YC S24 batch standards without wrestling with Docker, WSL2 memory limits, or CLI path quirks,  
  > **So I can** immediately expose my agent "Crash Outs" and install concrete, auto-remediated guardrails into `AGENTS.md`.
- **The Quantifiable Aha Moment:**
  The exact moment the builder views their **5-Axis Radar Pentagram**, learns their **Builder Archetype** (*e.g., The Velocity Machine, Top 8%*), diagnoses their top **Growth Edge** (*e.g., 4 Aborts over unrequested schema edits*), and applies an executable **YC Patch** to `AGENTS.md` in one click.
- **Target Time-to-Value (TTV):** **< 180 seconds** from running `/yc-paxel` to benchmark launch.

---

## 2. The 6-Element Pre-Flight Crucible (Deterministic Auto-Heal)

On Day Zero, a user typically has partial or unconfigured local tooling. Rather than failing with cryptic exit codes, Paxel executes a strict fail-fast inspection and offers deterministic 1-click remedies:

```
┌────────────────────────────────────────────────────────────────────────┐
│                   DAY ZERO PRE-FLIGHT READINESS HUD                    │
├─────────────────────┬───────────────────┬──────────────────────────────┤
│ Diagnostic Element  │ Health Threshold  │ Auto-Heal Action             │
├─────────────────────┼───────────────────┼──────────────────────────────┤
│ 1. Docker Engine    │ Daemon responding │ Windows: --start-docker      │
│                     │ via `docker info` │ Linux/Mac: Service launch    │
├─────────────────────┼───────────────────┼──────────────────────────────┤
│ 2. Memory Headroom  │ >= 2.5 GB RAM     │ Windows WSL2: --fix-memory   │
│                     │ (Prevents OOM)    │ writes 4GB RAM + 4GB swap    │
├─────────────────────┼───────────────────┼──────────────────────────────┤
│ 3. Bash Runtime     │ Git Bash or POSIX │ Candidate search across D:\, │
│                     │ bash on PATH      │ C:\ Program Files & usr\bin  │
├─────────────────────┼───────────────────┼──────────────────────────────┤
│ 4. SQLite3 Custody  │ CLI binary found  │ Graceful fallback to         │
│                     │ on PATH           │ transcript-based matching    │
├─────────────────────┼───────────────────┼──────────────────────────────┤
│ 5. Transcripts      │ >= 1 session      │ Scans Antigravity, Claude,   │
│                     │ across 5 harnesses│ Codex, Gemini CLI, Cursor    │
├─────────────────────┼───────────────────┼──────────────────────────────┤
│ 6. Scope Matching   │ Directory matches │ Fail-closed isolation: halts │
│                     │ session paths     │ clean folders with exit 1 to │
│                     │                   │ prevent cross-project leaks  │
└─────────────────────┴───────────────────┴──────────────────────────────┘
```

---

## 3. Four-Stage Reforge Growth Loop Journey

```
┌─────────────────────────┐     ┌─────────────────────────┐
│  Stage 1: Setup         │ ──▶ │  Stage 2: Aha Bridge    │
│  Zero-Friction Readiness│     │  1-Click Device Auth    │
└─────────────────────────┘     └─────────────────────────┘
             │                               │
             ▼                               ▼
┌─────────────────────────┐     ┌─────────────────────────┐
│  Stage 3: Telemetry     │ ──▶ │  Stage 4: Habit Loop    │
│  Live 17-Step Mission   │     │  YC Patch Remediation   │
└─────────────────────────┘     └─────────────────────────┘
```

### Stage 1: Setup (Zero-Friction Environmental Gate)
- Run `py scripts/paxel_runner.py --preflight --format table` or inspect `paxel_preflight` in MCP.
- If memory < 2.5GB: surface warning and execute `--fix-memory` to allocate 4GB RAM + 4GB swap in `~/.wslconfig`.
- If Docker stopped: trigger `--start-docker` and poll daemon health.

### Stage 2: Aha Bridge (1-Click Device Auth & Scope Selection)
- **Breaking the "Silent Wait" Deadlock:** When run through an AI agent or background task, stdout buffering and silent subshell browser launch failures often trap users in an invisible deadlock at Step `[2/17]`. `paxel_runner.py` eliminates this by running an active stdout stream consumer: the instant regex `https://paxel\.ycombinator\.com/auth/cli\?code=([A-Z0-9]+)` is matched, it calls Python's native host OS `webbrowser.open()` to pop the browser in the foreground and displays a high-contrast banner.
- **Headless Forever:** Authorizing once writes the token to `~/.paxel/token`, rendering Step `[2/17]` 100% headless on all subsequent runs.
- **Fail-Closed Workspace Isolation:** Automatically detects workspace session matches. If 0 sessions match the active folder, strictly halts execution with exit code 1 to ensure zero cross-project data leakage. Never silently expands to `--mode all`.

### Stage 3: Real-Time 17-Step Mission Control
- Visual progress bar across the 17 container steps (prerequisites, git history, transcript parsing, cloud Haiku/gpt-6-sol summarization, decision extraction, L1 quality scoring, and report assembly).
- Live memory gauge and real-time terminal output stream.

### Stage 4: Habit Formation (YC Patch Auto-Remediation)
- Display calibrated 5-axis profile (Steering, Planning, Velocity, Rigor, Instinct).
- Surface diagnosed Growth Edges with real transcript evidence.
- Render executable unified diff and provide 1-click application to `AGENTS.md` via `paxel_apply_patch`.
- Log snapshot to `.agents/paxel-history.md` for longitudinal tracking across sprints.

---

## 4. Anti-Generic UI/UX Design System (`anti-generic-ux`)

Built with Google Stitch MCP (`projects/9163632271639533884`), the YC Paxel Studio UI eliminates generic AI slop:

- **Surface Architecture:** Deep obsidian base (`#0c0e14`), subtle carbon elevated cards (`#111319`), and high-contrast tactile borders (`#282a30`).
- **Telemetry Palette:**
  - *Terminal Green (`#4edea3`):* Active daemons, healthy memory headroom, verified transcripts.
  - *YC International Orange (`#ff6600`):* Brand anchor, primary CTAs, active switchers.
  - *Amber Warning (`#ffb95f`):* Low memory alerts, unlinked tokens, dry-run advisories.
- **Typography:**
  - *Telemetry & Code:* `JetBrains Mono` with uppercase tracking (`letter-spacing: 0.05em`).
  - *Headlines & Controls:* `Space Grotesk` and `Inter` with optical kerning.
- **8-State Completeness:**
  - Idle, Hover, Focus, Active/Pressed, Loading/Pending, Success, Warning/Error, Disabled.
  - Zero fake mockup buttons — every badge, switcher, and trigger connects directly to host RPC or native CLI commands.

---

## 5. Automated Verification Checklist

- [x] **WSL2 Memory Auto-Heal:** `C:\Users\rouca\.wslconfig` updated to `memory=4GB` and `swap=4GB`; Docker reports 3.8GB RAM.
- [x] **Preflight Memory Radar:** `paxel_runner.py` and `server.cjs` inspect `docker info --format '{{.MemTotal}}'` and warn if < 2.5GB.
- [x] **Fail-Closed Workspace Isolation:** Detects when active workspace has 0 matching sessions and halts with exit code 1, preventing data leakage across repositories.
- [x] **Headless Token Custody:** Verified `~/.paxel/token` custody with masked display.
- [x] **MCP Server Health:** All JSON-RPC tools (`paxel_preflight`, `paxel_studio`, `paxel_run`, `paxel_get_dossier`, `paxel_apply_patch`, `paxel_set_token`) pass 100% deterministic tests.
- [x] **Interactive UI Preview:** Updated `ui/app.html` with Memory Headroom radar card and live preflight telemetry.
