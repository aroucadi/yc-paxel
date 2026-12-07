# YC Paxel Agent Execution Contract

> Remediated via Y Combinator Paxel Telemetry Analysis (`https://paxel.ycombinator.com/results/woyaqhga`).

## 1. Safety & Boundary Guarantees
- Local Secret Stripping: Never commit, stage, or log `.env*` files, raw API keys (`sk-*`, `AIza*`, `ghp_*`), or bearer tokens.
- Scope Integrity: Respect the chosen telemetry scope (`workspace`, `all`, `no-repo`).

## 2. No Completion Without Visual Proof (YC Growth Edge Remediation)
- **Zero Unverified Claims:** Never report a feature or task complete based on agent claims or internal confidence alone.
- **Mandatory Proof Commands:** Always output concrete empirical evidence before delivery: run the proof test command, inspect live stdout/CLI status, or verify terminal artifacts.
- **Evidence Before Assertion:** Separately report `Passed`, `Failed`, and `Untested` checks.

## 3. Direction-Change Constraint Contract
- **Explicit Pivot Justification:** Before approving an in-flight architectural pivot or direction change, log:
  `[PIVOT] Replacing constraint: <earlier constraint> | Justified by target outcome: <expected result>`

## 4. Engineering Rigor & Stopping Rules
- **2-Strike Rule:** If the same build or test error occurs twice consecutively, stop editing immediately. Output root-cause hypothesis and run read-only diagnostics.
- **Harness Defense:** When a tooling failure occurs (e.g. MSYS2 fork exhaustion), patch the harness first before proceeding.
