# YC Paxel // Builder Profile Dossier

> **Source:** Y Combinator Paxel Telemetry Analysis (`https://paxel.ycombinator.com/results/woyaqhga`)  
> **Evaluated Window:** 87 Total Sessions across Antigravity, Claude Code, and Codex (51 Analyzed Episodes, 108 Engineering Hours)  
> **Status:** Verified Active Profile

---

## 1. Builder Archetype & Narrative
- **Primary Archetype:** **The Architect** (51% of sessions include deep structural and system design discussions)
- **Secondary Superpower:** **Product Thinker** (56% of sessions explicitly challenge product value, user journey, and edge cases)
- **Core Summary:**
  > *"You steer agents toward private, low-cost tools, challenge risky implementation choices, and insist on evidence before calling work done. You cut products to their useful core, challenge AI assumptions, and protect existing data, but need clearer proof before shipping."*

---

## 2. Key Telemetry Benchmarks
- **Concurrent Scale:** Up to **13 active agent sessions** running in parallel.
- **Deepest Stretch:** **15h 0m** uninterrupted single problem-solving session with an agent.
- **Working Dynamic:** **"A thinking partner"** — context-rich, substantive prompts averaging **250 words**.
- **Agent Interactivity:** **19 prompts per session**; stops and redirects agents mid-task **2% of the time**.
- **Cryptic Prompt Award:** *"already published the 002 cup was not patie..."* (agent decoded intent immediately).

---

## 3. How You Use AI
| Mode | Trait Description | Empirical Evidence Points |
| :--- | :--- | :--- |
| **Frame Breaker** | Refuses the menu. Rewrites the question before answering it. | 5 evidence points |
| **Dances with Robots** | Riffs with the AI like a jam session. Ideas bounce back and forth dynamically. | 78 evidence points |

---

## 4. Validated Engineering Strengths
1. **Challenging Convincing but Incomplete AI Claims:**
   - Repeatedly reported failing IDE states after claimed AI fixes.
   - Rejected claimed 100/100 assessments with concrete architectural objections.
2. **Scope Protection Without Losing the Core Need:**
   - Kept Dubai property underwriting PoC strictly single-user with local DuckDB snapshots.
   - Redirected automated X posting into a reviewed queue when paid APIs threatened $0 cost constraints.
3. **Translating Safety Concerns into Enforceable Rules:**
   - Embedded Vyra workout history protections and BDI review-before-deletion gates.
   - Enforced directory and credential allowlists in `AGENTS.md`.

---

## 5. YC Diagnosed Growth Edges & Concrete Remediations

### Growth Edge 1: Make Completion Checks Visible Before Delivery (Verification Deficit)
- **YC Finding:** Agent completion reports were not consistently followed by visible human confirmation before delivery.
- **Actionable Harness Guardrail:**
  ```markdown
  ### Rule: No Completion Without Visual Proof
  - Never mark a task or feature complete based on agent claims alone.
  - Require explicit proof: output passing test output, live HTTP/CLI status, or visual screenshot check.
  ```

### Growth Edge 2: Direction-Change Constraint Contract
- **YC Finding:** Direction changes (e.g. FirstYearWheel validation freeze -> Rust-port) require explicit logging of replaced constraints and justifying outcomes.
- **Actionable Harness Guardrail:**
  ```markdown
  ### Rule: Direction-Change Contract
  - Before approving an in-flight pivot or architectural rewrite, document:
    `[PIVOT] Replacing constraint: <X> | Justified by target outcome: <Y>`
  ```
