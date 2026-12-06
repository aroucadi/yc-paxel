<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/logo-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/logo-light.svg" />
  <img alt="YC Paxel" src="./assets/logo-dark.svg" width="600" />
</picture>

<h3>Zero-friction Y Combinator Paxel builder analytics for AI coding agents across Google Antigravity, Claude Code, Gemini CLI, OpenAI Codex, and Cursor.</h3>

<p>
  <a href="https://github.com/google-deepmind/antigravity">
    <img src="https://img.shields.io/badge/standard-Open%20Agent%20Skills-4285F4?style=flat-square" alt="Open Agent Skills" />
  </a>
  <a href="./BENCHMARK.md">
    <img src="https://img.shields.io/badge/NVIDIA%20SkillEvaluator-VERIFIED-76B900?style=flat-square" alt="NVIDIA SkillEvaluator Verified" />
  </a>
  <a href="./LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-blue?style=flat-square" alt="MIT License" />
  </a>
  <img src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-brightgreen?style=flat-square" alt="Platforms" />
  <img src="https://img.shields.io/badge/python-3.8+-informational?style=flat-square" alt="Python Version" />
</p>

<p>
  <a href="#quickstart">Quickstart</a> &middot;
  <a href="#why-yc-paxel">Why yc-paxel</a> &middot;
  <a href="#architecture">Architecture</a> &middot;
  <a href="#trigger-matrix">Trigger Matrix</a> &middot;
  <a href="#benchmarks">Benchmarks</a> &middot;
  <a href="./CONTRIBUTING.md">Contributing</a>
</p>

</div>

> [!TIP]
> **Looking for the in-IDE Telemetry Cockpit?** Check out the companion [**`yc-paxel-plugin`**](https://github.com/aroucadi/yc-paxel-plugin) for real-time 5-axis radar charts and 1-click **'YC Patch'** auto-remediation inside Google Antigravity, Claude Code, and OpenAI Codex / Cursor.

---

## ⚡ 60-Second Install

Install `yc-paxel` once to register it globally across your installed coding agents:

```bash
# macOS, Linux, and Git Bash (1-line installer)
curl -fsSL https://raw.githubusercontent.com/aroucadi/yc-paxel/main/setup.sh | bash
```

```powershell
# Windows PowerShell (1-line installer)
irm https://raw.githubusercontent.com/aroucadi/yc-paxel/main/setup.ps1 | iex
```

<details>
<summary><strong>Alternative: Manual Git Clone by Harness</strong></summary>

```bash
# Universal Open Agent Skills Standard (Google Antigravity, Codex, Cursor, Windsurf)
git clone https://github.com/aroucadi/yc-paxel.git ~/.agents/skills/yc-paxel

# Claude Code
git clone https://github.com/aroucadi/yc-paxel.git ~/.claude/skills/yc-paxel

# Gemini CLI / Antigravity User Config
git clone https://github.com/aroucadi/yc-paxel.git ~/.gemini/config/skills/yc-paxel

# OpenAI Codex CLI
git clone https://github.com/aroucadi/yc-paxel.git ~/.codex/skills/yc-paxel
```
</details>

---

<div align="center">
  <img src="assets/demo.gif" alt="Terminal Demo" width="800" />
  <p><em>Deterministic terminal recording generated via <a href="assets/demo.tape">assets/demo.tape</a> using Charm VHS.</em></p>
</div>

---

## 🚀 Quickstart

Run pre-flight checks in any repository to verify Docker, Bash, and session transcript telemetry:

```bash
# macOS & Linux (POSIX launcher)
./paxel.sh --preflight

# Windows PowerShell launcher
.\paxel.ps1 -Preflight

# Cross-platform Python standard library
python3 scripts/paxel_runner.py --preflight
```

```text
========================================================================================
YC PAXEL PRE-FLIGHT & LAUNCHER — READY
========================================================================================
Workspace   : D:\projects\my-app (Git repo: Yes)
Docker      : RUNNING (Docker Engine running.)
Bash        : D:\Program Files\Git\bin\bash.exe
SQLite3     : Available (3.46.1)
Transcripts : 140 sessions across harnesses (Antigravity (139), Gemini CLI (1))
Mode        : workspace
Command     : curl -fsSL https://paxel.ycombinator.com/upload.sh | bash
----------------------------------------------------------------------------------------
PASS: Environment is ready. Run with --run to launch Paxel and complete device sign-in.
========================================================================================
```

To launch Paxel interactively and complete device authentication:
```bash
# macOS & Linux
./paxel.sh --mode workspace --run

# Windows
.\paxel.ps1 -Run -Mode workspace
```

---

## 💡 Why `yc-paxel`?

| Challenge | Default `upload.sh` Pipe | `yc-paxel` Open Agent Skill |
| :--- | :--- | :--- |
| **Windows Shell Compatibility** | Broken pipes and syntax errors inside PowerShell | Native Git Bash auto-resolution across `C:` and `D:` drives |
| **Stopped Docker Daemon** | Cryptic pipe failure after downloading script | Sub-second pre-flight check catches stopped engine and advises fix |
| **Proprietary & Client Privacy** | Blindly mounts active repository Git commits | 3 explicit modes (`workspace`, `all`, `no-repo`) and `.env` detection |
| **Multi-Harness Visibility** | User has no insight into which transcripts are scanned | Live discovery across Antigravity, Claude Code, Gemini, and Codex |
| **Feedback Actionability** | Builder profile text is abandoned in browser tab | Directly translates "Crash Outs" into concrete `AGENTS.md` rules |

---

## 🏗️ Architecture

```mermaid
flowchart TD
    User["Developer Prompt ('run paxel')"] --> Harness["Agent Harness (Antigravity / Claude / Codex / Cursor)"]
    Harness --> Skill["yc-paxel SKILL.md"]
    Skill --> Preflight["paxel_runner.py --preflight"]

    subgraph "Phase 1: Deterministic Pre-Flight Gate"
        Preflight --> CheckDocker["Docker Daemon State"]
        Preflight --> CheckBash["Git Bash / POSIX Bash"]
        Preflight --> CheckTranscripts["Transcripts Across Harnesses"]
        Preflight --> CheckPrivacy["Detect .env & Git State"]
    end

    CheckDocker --> Gate{"Ready?"}
    CheckBash --> Gate
    Gate -- "Blocked" --> Remediation["Auto-Start Docker / Report Path Fix"]
    Gate -- "Pass" --> ScopeSelect["Phase 2: Scope Selection"]

    subgraph "Phase 2 & 3: Safe Container Execution"
        ScopeSelect --> ModeWorkspace["--mode workspace (Active repo + transcripts)"]
        ScopeSelect --> ModeAll["--mode all (All local repos + transcripts)"]
        ScopeSelect --> ModeNoRepo["--mode no-repo (Transcripts only, strict privacy)"]
        ModeWorkspace --> Runner["paxel_runner.py --run"]
        ModeAll --> Runner
        ModeNoRepo --> Runner
        Runner --> Container["YC Container (ghcr.io/yc-software/paxel-client)"]
        Container --> DeviceAuth["Interactive YC Device Sign-In"]
    end

    DeviceAuth --> WebProfile["YC Builder Profile (paxel.ycombinator.com)"]

    subgraph "Phase 4: Longitudinal Habit Transformation"
        WebProfile --> HistoryLog[".agents/paxel-history.md"]
        WebProfile --> GrowthEdge["references/growth-edge-matrix.md"]
        GrowthEdge --> RulePatch["Automated AGENTS.md / rules.md Patch"]
    end
```

---

## 🎯 Trigger Matrix

| User Trigger | Skill Workflow | Deterministic Action | Output / Outcome |
| :--- | :--- | :--- | :--- |
| `"run paxel"` | Environment Gate & Scope Preview | `paxel_runner.py --preflight` | Previews exact Bash command, verifies Docker engine |
| `"check my YC builder profile"` | Interactive Execution | `paxel_runner.py --mode workspace --run` | Surfaces YC device auth code, launches container |
| `"benchmark my AI sessions across all repos"` | Multi-Project Founder Analysis | `paxel_runner.py --mode all --run` | Analyzes all local repos and agent transcripts |
| `"run paxel in no-repo mode"` | Strict Privacy Isolation | `paxel_runner.py --mode no-repo --run` | Transcripts only; does **not** mount Git history |
| `"how do I fix my crash outs from paxel"` | Remediation Synthesis | Loads `references/growth-edge-matrix.md` | Proposes exact `AGENTS.md` rules to eliminate bottlenecks |

---

## ⚙️ Configuration & CLI Flags

`paxel_runner.py` accepts all standard YC Paxel options with safe defaults:

| Flag | Type | Default | Description |
| :--- | :---: | :---: | :--- |
| `--mode` | string | `workspace` | Scope mode: `workspace`, `all` (`--all`), or `no-repo` (`--no-repo`). |
| `--preflight` | flag | `false` | Run zero-dependency environment verification checks only. |
| `--dry-run` | flag | `false` | Preview the exact command to be executed without running it. |
| `--run` | flag | `false` | Verify environment gates and launch Paxel interactively. |
| `--since` | string | `""` | Filter sessions by duration (e.g. `7d`, `30d`, `all`). |
| `--commits` | int | `1000` | Limit maximum Git commits analyzed. |
| `--project` | string | `""` | Restrict analysis to a specific project name. |
| `--start-docker` | flag | `false` | On Windows, attempt to launch Docker Desktop if stopped. |
| `--bash-path` | string | `""` | Explicit path override to Bash executable. |
| `--token` | string | `""` | Save YC Paxel upload token to `~/.paxel/token` for headless automated runs. |
| `--format` | string | `table` | Output format: `table` or `json`. |

---

## 📊 Benchmarks & Quality Standards

`yc-paxel` is verified against the **NVIDIA SkillEvaluator & SkillSpector Protocol**:

- **Tier 1 (Harness Validation & Security):** 0 prompt injections, 0 credential leaks, 0 destructive commands across all files.
- **Tier 2 (Deduplication & Namespace):** Distinct `yc-paxel` namespace with clean triggers and zero system collisions.
- **Tier 3 (Paired Ablation Benchmark):** +100% fail-fast clarity, 0 broken pipes, and verified rule translation.

See the complete evaluation methodology and results in [BENCHMARK.md](./BENCHMARK.md).

---

## 🧪 Verification & Testing

Run the automated test suite locally:

```bash
# Run all unit tests (13 tests across runner, installer, and evaluator)
py -m unittest discover -s tests -p "test_*.py"

# Run standalone environment verification
py scripts/verify_paxel_env.py

# Run NVIDIA SkillEvaluator audit
py scripts/skill_evaluator.py --tier all
```

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. **Fork and Clone:** Clone your fork and create a feature branch.
2. **Deterministic Standards:** Ensure all helper scripts use only the Python 3 standard library and keep `SKILL.md` under 200 lines.
3. **Verify Tests:** Ensure all tests pass (`py -m unittest discover -s tests`) and NVIDIA SkillEvaluator reports 0 findings (`py scripts/skill_evaluator.py`).

See [CONTRIBUTING.md](./CONTRIBUTING.md) for complete guidelines.

---

## 📄 License

This project is licensed under the MIT License. See [LICENSE](./LICENSE) for details.
