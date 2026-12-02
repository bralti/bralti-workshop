---
name: bralti
description: >-
  Unified entrypoint for the BRALTI Engineering Workshop. Use whenever the user
  invokes /bralti, /bralti brain [problem], or /bralti go [--lite|--standard|--full],
  asks to clarify a technical problem into .workshop/PROJECT_BRIEF.md, or wants
  to launch/resume the multi-agent engineering workshop workflow.
---

# BRALTI Engineering Workshop — Command Router

Route the request strictly by subcommand using **Progressive Disclosure**—load **only** the command file for the active mode so the context window stays clean.

| Invocation | Mode | Action |
|---|---|---|
| `/bralti brain` or `/bralti brain <problem>` | **Brain (Discovery)** | Read [brain.md](./commands/brain.md) only. Do **not** load `go.md`. |
| `/bralti go [--lite \| --standard \| --full]` | **Go (Workshop Execution)** | Read [go.md](./commands/go.md) only. Honor any explicit tier flag (`--lite`, `--standard`, `--full`). Do **not** load `brain.md` unless `go.md` routes an ambiguous request back to Brain. |
| `/bralti` (no subcommand) | **Auto-Detect** | Check if `.workshop/STATE.md` or `.workshop/PROJECT_BRIEF.md` exists. If neither exists, start **Brain** (`./commands/brain.md`). If one exists, ask briefly whether to run `/bralti go` (execute/resume) or `/bralti brain` (new/update brief). |

## Non-Negotiable Routing & Context Rules

1. **Lazy loading only:** Never read all files under `commands/`, `agents/`, `references/`, or `templates/` upfront. Load each file strictly when the active mode or phase requires it.
2. **Preserve the Brain → Go contract:** `/bralti brain` stays in the **Problem Space** (user intent → `.workshop/PROJECT_BRIEF.md`). `/bralti go` owns codebase inspection, team coordination, implementation, and verification.
3. **Inline skill guidance—never make subagents hunt for skill paths:** Resolve `<SKILL_ROOT>` once from this `SKILL.md` file's own absolute path. When registering a subagent via `define_subagent`, embed the role prompt and any needed rubric/gate excerpt directly inside `SystemPrompt` rather than telling the subagent to find files inside `<SKILL_ROOT>`.
4. **Concrete file paths only in task prompts:** Never pass unexpanded globs (like `src/**` or `tests/*.cs`) in a subagent's `Read First` list—resolve and pass exact project file paths so subagents never waste turns on `file does not exist` lookups.
