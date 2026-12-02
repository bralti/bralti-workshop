# BRALTI Engineering Workshop

[![npm version](https://img.shields.io/npm/v/bralti)](https://www.npmjs.com/package/bralti)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)

A self-contained **AI Agent Skill for Google Antigravity** accessed through a single unified command — **`/bralti`** — that turns your AI assistant into a disciplined, multi-agent engineering team.

Instead of jumping straight into unverified code edits, **BRALTI** separates problem discovery from delivery, detects your exact tech stack and idioms first, dispatches specialized engineering leads and domain specialists in safe parallel waves, enforces independent quality gates, flags mocked security boundaries for live smoke testing, and checkpoints progress to disk so long projects can pause and resume cleanly.

---

## Installation

### Recommended (`npx`)
```bash
# Install into the current project (.agents/skills/bralti/)
npx bralti install

# Install globally for ALL projects (~/.gemini/config/skills/bralti/)
npx bralti install --global

# Update to the latest version
npx --yes bralti@latest install --global
```

### Alternative (`skills.sh`)
```bash
npx skills add bralti/bralti-workshop --skill bralti --agent antigravity
```

### Uninstall
```bash
npx bralti uninstall
npx bralti uninstall --global
```

> After installing, open a new Antigravity chat and type `/bralti` to start.

---

## Commands & Daily Usage

### 1. `/bralti brain` — Problem Discovery & Scoping
Clarifies what you want **before** any engineering team touches code.

```text
/bralti brain
/bralti brain Build a multi-tenant webhook delivery service with retries and dead-letter queues
```

**How it works:**
- Operates strictly in the **Problem Space** (user intent, goals, constraints, non-goals, observable success criteria)—does not waste time auditing code prematurely.
- Evaluates clarity against a **5-Axis Problem Readiness Gate** (*Core Problem*, *Observable Success*, *Scope & Non-Goals*, *Hard Constraints*, *Critical Risks*).
- Asks **3–5 targeted questions** only for missing or ambiguous axes (maximum 2 rounds) and records remaining technical unknowns explicitly as `TBD`.
- Outputs a standalone, conversation-independent **`.workshop/PROJECT_BRIEF.md`** that `/bralti go` can execute in the same chat or a brand-new session.

---

### 2. `/bralti go [--lite | --standard | --full]` — Workshop Execution & Resume
Launches the **Workshop Orchestrator** to plan, coordinate, build, test, and evaluate the solution.

```text
# Default balanced workflow (recommended for most features & fixes)
/bralti go
/bralti go --standard

# Fast, low-quota workflow for small bugs or isolated refactors
/bralti go --lite Fix pagination off-by-one bug in GET /orders

# Full 6-phase enterprise rigor for greenfield systems or high-risk changes
/bralti go --full

# Resume an interrupted or 429-paused session (auto-detects .workshop/STATE.md)
/bralti go
```

---

## Sizing Tiers (`--lite` vs. `--standard` vs. `--full`)

Choose your tier explicitly with a flag, or let `/bralti go` classify automatically (defaults to **Standard** when uncertain, and asks confirmation before auto-escalating to **Full**):

| Dimension | `--lite` | `--standard` *(Default)* | `--full` |
|---|---|---|---|
| **Best For** | Small bug fixes, isolated edits, minor refactors, tight quota | Medium features, APIs, DB changes, multi-component fixes | Greenfield systems, complex architecture, deep research, high-risk infra/migrations |
| **Workflow** | Focused analysis → implementation → proportionate testing | Lean 6-phase flow (combines Phase 1+2 or 5+6 when proportionate) | All 6 phases with full depth and deliverables |
| **Independent Reviews (`bralti-reviewer`)** | Only when touching security, auth, OS/privilege, data, or concurrency | **2 consolidated high-leverage reviews** (Post-Architecture + Combined Implementation/QA) | Formal independent review at **every Gate (1–6)** |
| **Quota / Agent Budget** | **Very Low** (1–2 subagents max) | **Balanced** (uses `flash` for lightweight lookups, `inherit` for core roles) | **High** (full team, parallel specialists, ADRs, final report) |
| **`.workshop/` Artifacts** | **None** (concise summary in chat only) | Lean records (`PROJECT_BRIEF`, `STACK_PROFILE`, `STATE`, `PLAN`) | Complete records + `ADRs` + `FINAL_REPORT.md` |

> **Non-Negotiable Across Every Tier (Including `--lite`):** Safety, user approval triggers, honest executed verification, and **`Unproven Trust Boundary`** live smoke-test warnings are **never** waived.

---

## The 6 Engineering Phases & 7 Permanent Leads

Each permanent lead is registered on demand via `define_subagent` with **inline rubric injection** (zero permanent parent-context tax when `/bralti` is idle, and zero missing-file lookups inside target projects):

| Phase | Permanent Lead | Core Standards & Principles | Tool Profile |
|---|---|---|---|
| **1. Problem Analysis** | `bralti-problem-analyst` | ISO/IEC/IEEE 29148 (atomic, unambiguous, prioritized `[Must\|Should]`, verifiable), Wiegers Problem-vs-Solution separation, negative paths & `TBD` ownership | Read-only + Web |
| **2. Research** | `bralti-research-lead` | Evidence-Based Software Engineering (EBSE), Source Authority Tiers (`T1/T2/T3`), Criteria-First Weighted Matrix with Baseline, disconfirming search, XP Spike triggers | Read-only + Web |
| **3. Architecture Design** | `bralti-system-architect` | Richards & Ford Trade-Off Laws & Fitness Functions, C4 Model (L1–L3 only), MADR ADRs, proportionate STRIDE threat modeling, FMEA & rollback planning | Read-only + Web |
| **4. Implementation** | `bralti-dev-lead` | Google Engineering Practices (small surgical increments, defensive fail-early errors), Stack-idiomatic coding, Wave 0–3 specialist decomposition, `git diff --stat` scope audit | Read + Write + Shell + Web |
| **5. Testing** | `bralti-qa-lead` | ISTQB risk-based design (EP, 3-value BVA, State Transition), Testing Pyramid/Trophy, F.I.R.S.T. / AAA, mutation-quality checks, **Unproven Trust Boundary** detection | Tests + Shell *(never edits prod code)* |
| **6. Evaluation** | `bralti-eval-lead` | IEEE 1012 Validation vs. Verification, Basili Goal-Question-Metric (GQM), Brendan Gregg tail benchmarking (`p50/p95/p99`, USE Method), failure-slice attribution | Read + Shell + Web *(no code edits)* |
| **Cross-Cutting Gates** | `bralti-reviewer` | IV&V falsification mindset, Evidence-First (anti-sycophancy / anti-verbosity bias), Google Blocking-vs-Nit discipline, Prod-vs-Test Parity auditing | **Strictly Read-only** + Web |

---

## Dynamic Specialists & Wave 0–3 Parallel Execution

When a project spans multiple domains or benefits from parallel feature workers, `bralti-dev-lead` (or the phase lead) plans a **Wave Breakdown** and the Orchestrator dispatches specialists from `.agents/skills/bralti/references/specialists/` (zero context cost until needed):

* **Wave 0 — Contracts & UI Spec:** Lock shared API/DB/type contracts. For UI projects, **`ui-ux`** runs *before* parallel frontend coding to produce `.workshop/architecture/UI_DESIGN_SPEC.md`.
* **Wave 1 — Shared Foundation:** One owner builds shared tokens, base UI primitives, schemas, and shared types/clients.
* **Wave 2 — Parallel Sharded Workers:** Multiple workers of the *same* specialty (e.g., `frontend-auth`, `frontend-catalog`, `backend-orders`, `backend-billing`) execute concurrently on strictly **disjoint `File Ownership`** (using `Workspace="share"` when concurrent builds could collide).
* **Wave 3 — Land & Integrate:** Merge isolated workspaces (if used), wire shared entrypoints, and run full build/lint/smoke checks under `bralti-dev-lead`.

### Included Specialist Playbooks (14 Domains + `_base-charter` & `_registry`)
* **Interface & Client:** `ui-ux` (Atomic Design, Nielsen Heuristics, WCAG POUR, 4 UI states), `frontend` (Composition, State Colocation, Core Web Vitals, XSS), `mobile` (Offline-First, lifecycle/battery, HIG/Material, Keychain/Keystore)
* **Core & Data:** `backend` (SOLID, Hexagonal, 12-Factor, Idempotency, N+1), `database` (3NF/BCNF, CAP, Expand-and-Contract migrations, rollback SQL, `EXPLAIN`), `data-engineering` (Idempotent `MERGE`/`UPSERT`, Data Contracts, Medallion, backfill safety)
* **AI & Systems:** `ai-ml` (Google Rules of ML, zero data leakage & training-serving skew, schema guardrails), `embedded-systems` (Deterministic memory, ISR isolation, HAL, Watchdog/Fail-Safe), `network` (Zero-Trust, TLS/timeouts, OSI diagnosis, anti-lockout rollback)
* **Infra, Security & Perf:** `devops-infra` (Idempotent IaC, plan/dry-run before apply, 12-Factor secrets, SRE Golden Signals), `security` (Defense-in-Depth, OWASP ASVS/Top 10, BOLA/IDOR — read-only), `performance` (Measure-first profiling, Amdahl's Law, Golden Signals + USE Method)
* **Parallel Phase Extensions:** `domain-researcher` (Phase 2 fan-out), `test-automation` (Phase 5 parallel suites)

---

## Core Engineering Guardrails

1. **Automatic Stack & Idioms Detection (`.workshop/STACK_PROFILE.md`):** Before designing or coding, `/bralti go` inspects repo manifests, configs, and sample files to capture exact languages, framework versions, commands, and idioms (or marks `Greenfield` on empty repos and populates right after Gate 3).
2. **Inline Rubric Injection & Concrete File Lists:** Role prompts, rubrics, and Gate checklists are embedded directly into subagent `SystemPrompt` at `define_subagent` time, and `Read First` lists use concrete verified paths (no unexpanded globs like `src/**`)—preventing wasted `file does not exist` loops.
3. **Mock / Bypassed-Guard Detection (`Unproven Trust Boundary`):** If any test disables or mocks a production security, privilege, OS/Session-0, or ACL guard (e.g., `requireOwnerCheck: false`), QA and Reviewer must flag it as an **`Unproven Trust Boundary`** with a runnable **Live Post-Install Smoke Test**, and Phase 6 cannot award `Achieved` until it is executed.
4. **Explicit User Approval Policy:** Routine phase progression runs autonomously, while high-impact actions pause for explicit approval: major scope/constraint changes, fundamental architecture/stack shifts, destructive or hard-to-reverse operations, production infra risk, security/privacy trade-offs, or paid services.
5. **2-Attempt Remediation Circuit Breaker:** At most **2 substantive remediation cycles** per failed task or Gate—if the second fails, the workstream stops cleanly and escalates concrete options to you.
6. **`429` Quota Checkpointing & Git Drift Resume:** On rate/quota exhaustion (`429 RESOURCE_EXHAUSTED`), the Orchestrator never retries blindly or fakes skipped checks—it checkpoints `.workshop/STATE.md` (`Paused`), reports honestly, and resumes cleanly on the next `/bralti go` (verifying `git status` for any manual edits made while paused).

---

## Workspace Records (`.workshop/`)

Created only for **Standard** and **Full** tiers (never for **Lite**). On first creation in a Git repo, `/bralti` asks once whether `.workshop/` should remain **local-only (`.gitignore`)** or be **tracked in Git**:

- `.workshop/PROJECT_BRIEF.md` — Authoritative problem definition & acceptance criteria
- `.workshop/STACK_PROFILE.md` — Detected languages, versions, commands, and framework idioms
- `.workshop/STATE.md` — Live phase, tasks, Gate verdicts, retries, blockers, and next resume action
- `.workshop/PLAN.md` — Task graph, leads/specialists, dependencies, and disjoint file ownership
- `.workshop/architecture/UI_DESIGN_SPEC.md` — Shared design tokens & UI spec (UI projects)
- `.workshop/decisions/ADR-NNN-*.md` — Immutable MADR Architecture Decision Records
- `.workshop/reports/FINAL_REPORT.md` — Evidence-backed final report separating verified outcomes, `Unproven Trust Boundaries`, and future recommendations

---

## Repository Structure

```text
bralti-workshop/
├── .agents/
│   └── skills/
│       └── bralti/                                   # Self-contained unified skill (/bralti)
│           ├── SKILL.md                              # Lean command router (Progressive Disclosure)
│           ├── commands/
│           │   ├── brain.md                          # /bralti brain (Problem Discovery)
│           │   └── go.md                             # /bralti go (Workshop Orchestrator)
│           ├── agents/                               # 7 permanent engineering role prompts
│           ├── references/
│           │   ├── quality-gates.md                  # 6 Gate checklists + independent review rules
│           │   ├── delegation-protocol.md            # Task contract, inline injection, Waves & resume
│           │   ├── roles/                            # 7 deep role rubrics
│           │   └── specialists/                      # _base-charter, _registry, + 14 domain playbooks
│           ├── templates/
│           │   ├── project-brief-template.md         # Template for .workshop/PROJECT_BRIEF.md
│           │   └── workshop-templates.md             # STACK_PROFILE, STATE, PLAN, ADR, FINAL_REPORT
│           └── scripts/
│               ├── parallel_research.py              # Deterministic Phase 2 fan-out (run_workflow)
│               ├── parallel_wave.py                  # Deterministic Wave 2 execution + ownership audit
│               └── check_ownership.py                # Standalone disjoint File Ownership CLI validator
├── bin/
│   └── cli.js                                        # Zero-dependency `npx bralti` installer
├── package.json                                      # npm package (`bralti`)
├── LICENSE                                           # MIT License
└── README.md
```

---

## License

[MIT](./LICENSE) © 2026 IBRAHEEM MOKHALALATI
