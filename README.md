# BRALTI Engineering Workshop

A self-contained Antigravity **AI Agent Skill** accessed through a single unified command — **`/bralti`** — that turns your AI assistant into a disciplined, multi-agent engineering team.

---

## Structure

Everything lives inside **`.agents/skills/bralti/`** (auto-discovered natively by Antigravity) and loads strictly on demand via **Progressive Disclosure**:

```text
bralti-workshop/
├── .agents/
│   └── skills/
│       └── bralti/                                   # Self-contained unified entrypoint: /bralti
│           ├── SKILL.md                              # Lean command router (~24 lines)
│           ├── commands/
│           │   ├── brain.md                          # Loaded ONLY on `/bralti brain`
│           │   └── go.md                             # Loaded ONLY on `/bralti go` (Workshop Orchestrator)
│           ├── agents/                               # 7 permanent engineering leads (loaded on demand)
│           │   ├── bralti-problem-analyst.md         # Phase 1: Problem Analysis (Read + Web)
│           │   ├── bralti-research-lead.md           # Phase 2: Research (Read + Web)
│           │   ├── bralti-system-architect.md        # Phase 3: Architecture (Read + Web)
│           │   ├── bralti-dev-lead.md                # Phase 4: Implementation (Read + Write + Shell + Web)
│           │   ├── bralti-qa-lead.md                 # Phase 5: QA / Testing (Tests + Shell)
│           │   ├── bralti-eval-lead.md               # Phase 6: Evaluation (Read + Shell + Web)
│           │   └── bralti-reviewer.md                # Independent Gate Reviewer (Strict Read-only)
│           ├── references/
│           │   ├── quality-gates.md                  # 6 Gate checklists + independent review
│           │   ├── delegation-protocol.md            # Task contract, Waves, resume & drift detection
│           │   ├── roles/                            # 7 on-demand deep rubrics (1 per permanent role)
│           │   └── specialists/                      # _base-charter, _registry, + 14 domain playbooks
│           ├── templates/
│           │   ├── project-brief-template.md         # Template for .workshop/PROJECT_BRIEF.md
│           │   └── workshop-templates.md             # STACK_PROFILE, STATE, PLAN, ADR, FINAL_REPORT
│           └── scripts/
│               ├── parallel_research.py              # Phase 2 parallel research fan-out (run_workflow)
│               ├── parallel_wave.py                  # Phase 4 Wave 2 sharded execution + ownership audit
│               └── check_ownership.py                # Standalone disjoint File Ownership CLI validator
├── bin/
│   └── cli.js                                        # Zero-dependency npx skill installer
├── package.json                                      # npm package (`bralti`)
├── LICENSE                                           # MIT License
└── README.md
```

---

## Commands

### 1. `/bralti brain` or `/bralti brain <problem description>`
- Operates strictly in the **Problem Space** (leaves deep codebase discovery to `/bralti go`).
- Evaluates clarity against a **5-Axis Problem Readiness Gate** (Core Problem, Observable Success, Scope & Non-Goals, Hard Constraints, Critical Risks).
- Asks **3–5 targeted questions** only for unclear axes (max 2 rounds) and writes a standalone **`.workshop/PROJECT_BRIEF.md`**.

### 2. `/bralti go [--lite | --standard | --full]`
- Reads `.workshop/PROJECT_BRIEF.md` (or resumes cleanly from `.workshop/STATE.md` with Git drift detection and `429` quota checkpointing) and builds `.workshop/STACK_PROFILE.md` (including greenfield support).
- Supports explicit tier flags:
  - `--lite` — fast, low-quota flow (no `.workshop/` directory).
  - `--standard` *(default)* — balanced 6-phase flow with **2 consolidated `bralti-reviewer` gates** and smart model tiering (`flash` for light lookups).
  - `--full` — full 6-phase rigor with per-gate independent reviews, ADRs, and `FINAL_REPORT.md`.
- Injects role prompts & rubrics inline at `define_subagent` time and passes concrete file lists (no unexpanded globs) to eliminate subagent missing-file lookups.
- Flags any production security/OS/privilege guard disabled or mocked in tests as an **`Unproven Trust Boundary`** requiring a concrete **Live Post-Install Smoke Test** before awarding `Achieved`.

---

## Installation (Antigravity)

### Via `npx` (Recommended — installs into `.agents/skills/bralti/`)
```bash
# Once published to npm:
npx bralti install
npx bralti install --global

# Or directly from GitHub right now:
npx --yes github:bralti/bralti-workshop install
npx --yes github:bralti/bralti-workshop install --global
```

### Via `skills.sh`
```bash
npx skills add bralti/bralti-workshop --skill bralti --agent antigravity
```

### Uninstall
```bash
npx bralti uninstall
npx bralti uninstall --global
```
