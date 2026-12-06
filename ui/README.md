# YC Paxel IDE Studio UI

This directory contains the standalone, zero-dependency interactive UI preview for the **YC Paxel Cross-Harness IDE Plugin** (Google Antigravity, Claude Code, OpenAI Codex CLI / Cursor).

Designed using **Google Stitch MCP** and strictly adhering to the **`/anti-generic-ux`** design manifesto.

## File Manifest

- `index.html`: Complete, self-contained interactive webview interface featuring:
  - **Top Telemetry Bar:** Real-time Docker daemon health (`v29.0.1`), token custody (`~/.paxel/token`), session count, and agent switcher.
  - **Scope & Privacy Switcher:** 3-way tactile selector (*Active Workspace*, *Founder Pulse: All Repos*, *Zero-Repo Privacy*).
  - **YC Builder Profile Dossier:** Monospace 5-axis SVG radar pentagram (*Steering, Planning, Velocity, Rigor, Product Instinct*) and Archetype badge (*The Velocity Machine*).
  - **The 'YC Patch' Diff Studio:** Real-time diff viewer showing Paxel Growth Edge diagnosis mapped to synthesized `AGENTS.md` guardrail rules, with interactive diff modes (*Unified*, *Split*, *Raw*) and one-click `[ Apply YC Patch to AGENTS.md ]` injection.

## How to Preview

Open `index.html` directly in any web browser or IDE webview:

```bash
# Windows
start ui/index.html

# macOS
open ui/index.html

# Linux
xdg-open ui/index.html
```
