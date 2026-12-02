# Workshop Record Templates

Use these templates inside the target project's **`.workshop/`** directory for **Standard** and **Full** tiers. Omit any file or section not justified by the task tier.

---

## 0. `.workshop/STACK_PROFILE.md`

```markdown
# Stack & Idioms Profile

**Detected From:** `<manifest, lockfile, and config paths inspected>`
**Last Verified:** <YYYY-MM-DD>

## 1. Detected Technologies & Exact Versions
<List only layers/domains actually present in this project; omit non-applicable ones.>
- **Languages & Runtimes:** `<detected languages and exact versions>`
- **Frameworks & Core Libraries:** `<detected frameworks/libraries and exact versions>`
- **Data / Storage / Messaging:** `<detected engines, schemas, or N/A>`
- **Infra / Build / Runtime Environment:** `<OS, container, IaC, CI, or hardware target>`

## 2. Established Repo Conventions
- **Project Structure & Pattern:** `<observed directory layout and architectural style>`
- **Key Libraries & Coding Conventions:** `<styling, state, ORM, DI, logging, error style already used>`
- **Verified Project Commands:**
  - Build / Compile: `<exact command or N/A>`
  - Lint / Static Analysis: `<exact command or N/A>`
  - Test: `<exact command or N/A>`

## 3. Mandatory Stack Idioms & Anti-Patterns
- **Follow:** `<canonical idioms for the exact detected framework/language versions>`
- **Avoid:** `<deprecated APIs or anti-patterns that conflict with the detected stack/repo>`
```

---

## 1. `.workshop/STATE.md`

```markdown
# Workshop State

**Project:** <Project Name>
**Tier:** Standard | Full
**Workshop Git Policy:** Local-only (.gitignore) | Tracked in Git
**Current Phase:** <Phase 1–6 | Completed | Paused>
**Overall Status:** Active | Awaiting Approval | Blocked | Completed
**Last Updated:** <YYYY-MM-DD HH:MM>

## Quality Gates
| Gate | Status | Reviewer | Remediation Count | Notes / Evidence |
|---|---|---|---|---|
| 1. Problem Analysis | Pending | — | 0/2 | |
| 2. Research | Pending | — | 0/2 | |
| 3. Architecture | Pending | — | 0/2 | |
| 4. Implementation | Pending | — | 0/2 | |
| 5. Testing | Pending | — | 0/2 | |
| 6. Evaluation | Pending | — | 0/2 | |

## Task Tracker
| Task ID | Phase | Owner | Status | File Ownership | Evidence / Deliverable | Retries |
|---|---|---|---|---|---|---|
| T-001 | 1 | bralti-problem-analyst | Pending | Read-only | `.workshop/analysis/PROBLEM_ANALYSIS.md` | 0/2 |

## Active Blockers & Pending Approvals
- None

## Open Action Items (from PASS WITH ACTIONS)
- None

## Material Risks
| Risk | Impact | Likelihood | Mitigation |
|---|---|---|---|
| <Risk> | Low/Med/High | Low/Med/High | <Mitigation> |

## Next Action (For Resume)
- <Exact next step to execute if session resumes here>
```

---

## 2. `.workshop/PLAN.md`

```markdown
# Execution Plan

**Project:** <Project Name>
**Tier:** Standard | Full
**Brief Reference:** `.workshop/PROJECT_BRIEF.md`

## 1. Team & Role Selection
| Logical Role | Assigned Agent | Justification |
|---|---|---|
| Orchestrator | Main Agent (`/bralti go`) | Central coordination and gate control |
| <Role> | `<TypeName or Specialist>` | <Why needed for this project> |

## 2. Phase & Task Breakdown
### Phase <N>: <Phase Name>
- **T-001** — `<Objective>`
  - **Owner:** `<Agent>`
  - **Depends On:** None | `<Task IDs>`
  - **File Ownership:** `<paths or Read-only>`
  - **Deliverable:** `<expected output>`
  - **Acceptance Criteria:** `<concise measurable criteria>`

## 3. Parallelism & Integration Strategy
- <Which tasks run in parallel, why independent, and how outputs integrate>

## 4. Approval Checkpoints
- <Known points requiring explicit user approval per Section 7 of commands/go.md>
```

---

## 3. `.workshop/decisions/ADR-NNN-short-title.md`

```markdown
# ADR-<NNN>: <Decision Title>

**Date:** <YYYY-MM-DD>
**Status:** Proposed | Accepted | Superseded by ADR-XXX
**Author:** bralti-system-architect (or Lead)
**Related Requirements:** <FR-1, NFR-2, etc.>

## Context
<Technical problem, constraints, and verified facts forcing this decision.>

## Alternatives Considered
1. **Option A — <Name>:** <Pros, cons, risks>
2. **Option B — <Name>:** <Pros, cons, risks>

## Decision
<Clear statement of the chosen option.>

## Rationale
<Evidence-based reasoning linking back to requirements, research, simplicity, security, and maintainability.>

## Consequences
- **Positive:** <Benefits gained>
- **Trade-offs / Risks:** <Costs, limitations, and mitigations>
```

---

## 4. `.workshop/reports/FINAL_REPORT.md`

```markdown
# Final Engineering Report — <Project Name>

**Date:** <YYYY-MM-DD>
**Tier:** Standard | Full
**Final Outcome:** Achieved | Partially Achieved | Not Achieved

## 1. Executive Summary
<Concise summary of problem, delivered solution, verification outcome, and key limitations.>

## 2. Original Problem & Objectives
<Reference `.workshop/PROJECT_BRIEF.md` and list each objective with final status.>

## 3. Research & Architecture Summary
- **Key Findings:** <Summary + links to `.workshop/research/`>
- **Architecture & ADRs:** <Summary + links to `.workshop/architecture/` and `.workshop/decisions/`>

## 4. Implementation Summary
- **Changed / Created Files:** <Exact file paths>
- **Recorded Deviations from Plan:** <Any justified deviations or "None">

## 5. Verification & Testing Evidence
- **Executed Checks & Tests:** <Exact commands run and observed pass/fail outputs>
- **Independent Review Summary:** <Key `bralti-reviewer` gate verdicts>
- **Untested Areas & Environment Limits:** <Explicit disclosure of anything not tested>
- **Unproven Trust Boundaries & Mandatory Live Smoke Tests:** <Any production security/OS/privilege guard disabled or mocked in tests + exact runnable live smoke-test command(s), or "None">

## 6. Evaluation Against Objectives
| Objective / Criterion | Status | Observed Evidence |
|---|---|---|
| <Criterion 1> | Met / Partial / Unmet | <Concrete evidence> |

## 7. Known Limitations & Unresolved Issues
- <Honest list of remaining gaps, risks, or action items>

## 8. Recommendations (Future Work)
- <Clearly separated future improvements — NOT counted as completed work>
```
