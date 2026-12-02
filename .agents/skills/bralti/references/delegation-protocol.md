# Delegation Protocol, Agent Roster & Resume Mechanics

Defines how `/bralti go` (`commands/go.md`) assigns tasks, registers permanent Leads from `../agents/` and dynamic Specialists from `./specialists/`, keeps context compressed, runs safe parallelism, and resumes interrupted sessions.

---

## 1. Permanent Agent Roster, Inline Rubric Injection & Quota Tiering

Register each needed permanent role once per session via `define_subagent`, **embedding** its `../agents/bralti-*.md` body **plus** the relevant concise rubric from `./roles/*.md` (on Standard/Full) or active Gate section from `./quality-gates.md` (for `bralti-reviewer`) directly inside `SystemPrompt`. Never ask a subagent to locate files inside `<SKILL_ROOT>`.

| Role File (`../agents/`) | `Name` | `EnableWriteTools` | Recommended `Model` | Mutates Code? | Primary Use |
|---|---|---:|---|---|---|
| [bralti-problem-analyst.md](../agents/bralti-problem-analyst.md) | `bralti-problem-analyst` | `false` | `flash` (Lite) / `inherit` | **No** | Codebase-grounded problem analysis, ISO 29148 requirements, gap & ambiguity audit |
| [bralti-research-lead.md](../agents/bralti-research-lead.md) | `bralti-research-lead` | `false` | `flash` / `inherit` | **No** | Technical/scientific research, alternative comparisons, cited recommendations |
| [bralti-system-architect.md](../agents/bralti-system-architect.md) | `bralti-system-architect` | `false` | `inherit` | **No** | System architecture, component/API/DB design, traceable ADRs |
| [bralti-dev-lead.md](../agents/bralti-dev-lead.md) | `bralti-dev-lead` | `true` | `inherit` | **Yes** | Implementation planning, specialist breakdown, coding, builds |
| [bralti-qa-lead.md](../agents/bralti-qa-lead.md) | `bralti-qa-lead` | `true` | `inherit` | **Tests only** | Test strategy, test authoring, executed test verification, defect reports |
| [bralti-eval-lead.md](../agents/bralti-eval-lead.md) | `bralti-eval-lead` | `true` (read-only checks only) | `inherit` | **No** | Outcome verification, benchmarks, objective-vs-result evaluation |
| [bralti-reviewer.md](../agents/bralti-reviewer.md) | `bralti-reviewer` | `false` | `inherit` | **No (Strict)** | Independent quality gate & deliverable verification |

> **Why read-only Leads omit write tools:** Structural separation ensures analytical and review agents physically cannot modify source code. They quarantine noisy exploration inside their isolated context and return a condensed, structured Markdown digest for the Orchestrator to persist into `.workshop/`.

---

## 2. Mandatory Task Assignment Contract (Concrete Paths & Context Hygiene)

Every subagent starts with a **fresh, isolated context window**. Pass **concrete, verified file paths** (never unexpanded globs like `src_app/**` in `Authoritative Context Files`, because `read_file` expects exact file paths; reserve globs strictly for `File Ownership` scope rules):

```markdown
### Task Assignment
- **Task ID:** T-001
- **Assigned Agent:** <TypeName or Specialist Role>
- **Phase:** <Phase 1–6 or Gate Review>
- **Objective:** <Single clear outcome to achieve>
- **Authoritative Context Files (Exact Concrete Paths — NO Globs!):**
  - `.workshop/PROJECT_BRIEF.md`
  - `.workshop/STACK_PROFILE.md` (mandatory for Phase 3–5 & coding/infra/design specialists)
  - `<exact file path 1, e.g. src/auth/handler.ts>`
  - `<exact file path 2, e.g. src/auth/security.test.ts>`
- **Scope (In Scope):** <Exact work to perform>
- **Out of Scope:** <Explicit boundaries not to cross>
- **Dependencies:** <Completed Task IDs and exact output paths>
- **File Ownership:** <Exact files or directory prefixes agent may create/edit; "Read-only" if none>
- **Expected Deliverables:** <Exact Markdown sections or file changes required>
- **Acceptance Criteria:**
  1. <Observable, verifiable criterion>
- **Constraints:** <Technical, security, tool, or style rules>
- **Return Budget:** Condensed high-signal digest only—discard raw exploration traces; cite exact file paths and observed command outputs.
```

---

## 3. Antigravity Specialist Dispatch & Wave Coordination

Consult [specialists/_registry.md](./specialists/_registry.md) to pick the matching domain playbook(s). Every dynamic specialist **must** be instantiated from [specialists/_base-charter.md](./specialists/_base-charter.md) + its domain playbook—never from an improvised ad-hoc prompt.

### How to Spawn Specialists in Antigravity
1. **Lead Plans Waves & Breakdown:** The phase Lead (`bralti-dev-lead`, `bralti-research-lead`, `bralti-qa-lead`, or `bralti-system-architect`) proposes the **Wave Plan** and **Specialist Breakdown** with justification, Task IDs, dependencies, and **strictly disjoint `File Ownership`**.
2. **Compose SystemPrompt & Register (`define_subagent`):**
   - Combine `_base-charter.md` + the chosen domain playbook (e.g., `specialists/frontend.md`) + any project-specific stack rule from `.workshop/STACK_PROFILE.md`.
   - Set `EnableWriteTools: false` for read-only specialists (`ui-ux`, `security`, `domain-researcher`) and `EnableWriteTools: true` for build/test specialists (`backend`, `frontend`, `database`, `devops-infra`, etc.).
   - Keep `EnableSubagentTools: false` by default (enable only for a dedicated Domain Sub-Lead on large Full projects within a strict directory boundary).
3. **Dispatch in Waves (`invoke_subagent` or `run_workflow`):**
   - **Wave 0 (Contracts & UI Spec):** Run `ui-ux` (produces `.workshop/architecture/UI_DESIGN_SPEC.md`) and lock API/DB/shared type contracts *before* parallel feature coding starts.
   - **Wave 1 (Shared Foundation):** Build shared UI primitives/theme tokens, DB base schema, and shared types/clients once.
   - **Wave 2 (Parallel Sharded Workers):** Launch multiple workers of the same specialty concurrently on disjoint feature/route slices (e.g., `frontend-auth`, `frontend-catalog`, `frontend-checkout`) via parallel `invoke_subagent` calls (validate disjoint ownership with [check_ownership.py](../scripts/check_ownership.py) first, and use `Workspace="share"` when concurrent edits/builds could collide), or use Antigravity `run_workflow` with [parallel_wave.py](../scripts/parallel_wave.py) (which programmatically audits `File Ownership` before launch and after return) or [parallel_research.py](../scripts/parallel_research.py) for Phase 2 multi-angle fan-outs.
   - **Wave 3 (Land, Integrate & Gate):** If any Wave 2 worker ran in `Workspace="share"` or `"branch"`, merge/land its changes into the main workspace *before* integration or terminating the subagent. Then route integrated code to `bralti-dev-lead` for wiring + full build verification, and to `bralti-reviewer` for Gate 4.

---

## 4. Safe Parallel Execution Rules

Run tasks in parallel **only** when all four conditions hold:
1. Upstream dependencies are `DONE` and verified.
2. Tasks do not depend on each other's in-flight outputs.
3. For code-modifying tasks: `File Ownership` is strictly disjoint, **or** concurrent writers use isolated workspaces (`workspace="share"` / `"branch"`) with an explicit integration step.
4. Concurrency stays within platform limits.

---

## 5. Checkpointing & Resume Protocol (Drift Detection)

### Checkpointing
Update `.workshop/STATE.md` (Standard/Full) after:
- Creating `PLAN.md`,
- Every completed task (`Task ID`, `Status`, `Evidence Path`, `Retries`),
- Every Quality Gate decision,
- Any pause for user approval or escalation.

### Resuming an Interrupted Session (`/bralti go` with existing `.workshop/STATE.md`)
1. Read `.workshop/STATE.md`, `.workshop/PROJECT_BRIEF.md`, and `.workshop/PLAN.md`.
2. **Drift Detection:** Run `git status` / `git log -n 5` (when Git exists) and verify that `DONE` deliverables still exist and match expectations. Flag any manual edits made by the user while paused and check if they affect pending tasks or earlier Gates.
3. **Resume From the Exact Frontier:**
   - Skip tasks marked `DONE` whose artifacts remain valid.
   - Resume or restart `IN_PROGRESS` tasks (inspecting partial edits first to preserve valid work).
   - If `BLOCKED` on user approval, check whether the user's latest message resolves it, update `STATE.md`, and proceed.
