# BRALTI Engineering Workshop

An Antigravity **Plugin & Self-Contained Skill** accessed through a single unified command — **`/bralti`** — that transforms your AI assistant into a disciplined, multi-agent engineering workshop.

---

## Architecture Overview

Everything for `/bralti` lives cleanly inside **`skills/bralti/`** so the skill is 100% self-contained, portable, and lazy-loaded via Progressive Disclosure:

```text
Bralti-skill/
├── .agents/
│   └── skills.json                                   # Auto-discovers /bralti in this workspace
├── bin/
│   └── cli.js                                        # Zero-dependency npx installer (full plugin + OS-aware hooks)
├── package.json                                      # npm / npx GitHub CLI manifest (v1.2.1)
├── plugin.json                                       # Antigravity plugin manifest (v1.2.1)
├── hooks.json                                        # Antigravity plugin-root hooks manifest
├── LICENSE                                           # MIT License
├── README.md                                         # User documentation
└── skills/
    └── bralti/                                       # 100% self-contained unified entrypoint: /bralti
        ├── SKILL.md                                  # Lean command router (~24 lines)
        ├── commands/
        │   ├── brain.md                              # Loaded ONLY on `/bralti brain`
        │   └── go.md                                 # Loaded ONLY on `/bralti go` (Workshop Orchestrator)
        ├── agents/                                   # 7 permanent engineering role prompts (loaded on demand)
        │   ├── bralti-problem-analyst.md             # Phase 1: Problem Analysis (Read + Web)
        │   ├── bralti-research-lead.md               # Phase 2: Research (Read + Web)
        │   ├── bralti-system-architect.md            # Phase 3: Architecture (Read + Web)
        │   ├── bralti-dev-lead.md                    # Phase 4: Implementation (Read + Write + Shell + Web)
        │   ├── bralti-qa-lead.md                     # Phase 5: QA / Testing (Tests + Shell)
        │   ├── bralti-eval-lead.md                   # Phase 6: Evaluation (Read + Shell + Web)
        │   └── bralti-reviewer.md                    # Independent Gate Reviewer (Strict Read-only)
        ├── references/
        │   ├── quality-gates.md                      # 6 Gate checklists + independent review
        │   ├── delegation-protocol.md                # Task contract, Waves, resume & drift detection
        │   ├── roles/                                # 7 on-demand deep rubrics (1 per permanent role)
        │   └── specialists/                          # _base-charter, _registry, + 14 domain playbooks
        ├── templates/
        │   ├── project-brief-template.md             # Template for .workshop/PROJECT_BRIEF.md
        │   └── workshop-templates.md                 # STACK_PROFILE, STATE, PLAN, ADR, FINAL_REPORT
        ├── scripts/
        │   ├── parallel_research.py                  # Phase 2 parallel research fan-out (run_workflow)
        │   ├── parallel_wave.py                      # Phase 4 Wave 2 sharded execution + ownership audit
        │   └── check_ownership.py                    # Standalone disjoint File Ownership CLI validator
        └── hooks/
            ├── safety_guard.py                       # Forces user approval on destructive shell commands
            └── state_guard.py                        # Prevents silent exit while Active tasks remain IN_PROGRESS
```

---

## Commands

### 1. `/bralti brain` or `/bralti brain <problem description>`
- Operates strictly in the **Problem Space** (leaves deep codebase discovery to `/bralti go`).
- Evaluates clarity against a **5-Axis Problem Readiness Gate** (Core Problem, Observable Success, Scope & Non-Goals, Hard Constraints, Critical Risks).
- Asks **3–5 targeted questions** only for unclear axes (max 2 rounds) and produces a standalone **`.workshop/PROJECT_BRIEF.md`**.

### 2. `/bralti go`
- Reads `.workshop/PROJECT_BRIEF.md` (or resumes cleanly from `.workshop/STATE.md` with Git drift detection) and builds `.workshop/STACK_PROFILE.md` so every agent writes idiomatic code for your exact stack/versions.
- Classifies work into **Lite / Standard / Full** tiers.
- Coordinates permanent Leads (`agents/`), Wave 0–3 parallel Specialists (`references/specialists/`), independent quality gates (`bralti-reviewer`), user approval checkpoints, and a 2-attempt remediation circuit breaker.

---

## Installation in Antigravity

### Option 1: One-Command Full Plugin Install via `npx` (Recommended — `/bralti` + `plugin.json` + `hooks.json`)
Automatically installs the complete plugin and configures `hooks.json` for your OS Python 3 runtime (`py -3` on Windows, `python3` on macOS/Linux):

```bash
# Install for the current project (.agents/plugins/bralti-workshop/)
npx github:bralti/bralti-workshop install

# Install globally for ALL projects (~/.gemini/config/plugins/bralti-workshop/)
npx github:bralti/bralti-workshop install --global

# Uninstall anytime
npx github:bralti/bralti-workshop uninstall
npx github:bralti/bralti-workshop uninstall --global
```

### Option 2: Antigravity CLI (`agy`)
If you have the standalone `agy` CLI on `PATH`:
```bash
agy plugin install https://github.com/bralti/bralti-workshop
```

### Option 3: Standalone Skill Only (No Hooks)
```bash
npx github:bralti/bralti-workshop install --skill-only
# or via skills.sh:
npx skills add bralti/bralti-workshop --skill bralti --agent antigravity
```

### Local Workspace Discovery
`.agents/skills.json` automatically registers `skills/bralti/` when this repository is opened in Antigravity.

> **Platform Note (`run_workflow`):**
> - The installer auto-configures `hooks.json` for `py -3` or `python3` automatically.
> - Antigravity's `run_workflow` invokes `python3` on `PATH`. On Windows, disable the Microsoft Store `python3.exe` App Execution Alias (Settings → Apps → Advanced app settings → App execution aliases) and add your Python install directory to `PATH` if `python3 --version` does not resolve.
