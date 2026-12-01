"""BRALTI Phase 4 Wave 2 — Deterministic Parallel Sharded Execution (Antigravity run_workflow).

Enforces disjoint File Ownership programmatically BEFORE launching any worker
and audits returned changed_files AFTER completion so ownership conflicts cannot
be hallucinated away.

Usage via run_workflow:
  run_workflow(
      ScriptPath="<abs-path>/skills/bralti/scripts/parallel_wave.py",
      Description="BRALTI Wave 2 parallel sharded implementation",
      Args={
          "brief_path": ".workshop/PROJECT_BRIEF.md",
          "stack_profile_path": ".workshop/STACK_PROFILE.md",
          "ui_spec_path": ".workshop/architecture/UI_DESIGN_SPEC.md",
          "charter_path": "<abs-path>/skills/bralti/references/specialists/_base-charter.md",
          "workspace": "share",
          "shards": [
              {
                  "task_id": "T-401",
                  "role": "frontend-auth",
                  "playbook_path": "<abs-path>/skills/bralti/references/specialists/frontend.md",
                  "objective": "Implement auth screens per UI_DESIGN_SPEC",
                  "owned_files": ["src/features/auth/"],
                  "context_files": ["src/types/auth.ts"],
                  "acceptance_criteria": ["Typecheck passes", "All 4 UI states handled"]
              }
          ]
      }
  )
"""

import json
import posixpath

brief_path = args.get("brief_path", ".workshop/PROJECT_BRIEF.md")
stack_path = args.get("stack_profile_path", ".workshop/STACK_PROFILE.md")
ui_spec_path = args.get("ui_spec_path", "")
charter_path = args.get("charter_path", "")
workspace_mode = args.get("workspace", "inherit")
model_tier = args.get("model", "inherit")
shards = args.get("shards") or []

if workspace_mode not in ("inherit", "share", "branch"):
    raise ValueError(f"Invalid workspace mode: {workspace_mode!r}. Expected inherit, share, or branch.")
if not shards:
    raise ValueError("Args['shards'] must be a non-empty list of shard definitions.")


def norm_path(raw: str) -> str:
    p = raw.replace("\\", "/").strip()
    while p.startswith("./"):
        p = p[2:]
    p = p.rstrip("*")
    p = posixpath.normpath(p) if p else ""
    return "" if p in (".", "") else p.rstrip("/")


def paths_overlap(a: str, b: str) -> bool:
    if not a or not b:
        return True
    return a == b or a.startswith(b + "/") or b.startswith(a + "/")


# Pre-Flight Programmatic Guard: verify strictly disjoint File Ownership
phase("Pre-Flight: Disjoint File Ownership Audit")
conflicts = []
normalized_map: list[tuple[str, list[str]]] = []
for s in shards:
    tid = s.get("task_id", "<missing-id>")
    owned = [norm_path(p) for p in (s.get("owned_files") or []) if norm_path(p)]
    if not owned:
        raise ValueError(f"Shard {tid} has empty owned_files; every parallel writer must declare explicit File Ownership.")
    normalized_map.append((tid, owned))

for i in range(len(normalized_map)):
    tid_a, paths_a = normalized_map[i]
    for j in range(i + 1, len(normalized_map)):
        tid_b, paths_b = normalized_map[j]
        for pa in paths_a:
            for pb in paths_b:
                if paths_overlap(pa, pb):
                    conflicts.append(f"{tid_a} ({pa}) overlaps {tid_b} ({pb})")

if conflicts:
    raise ValueError("File Ownership conflicts detected BEFORE launch:\n- " + "\n- ".join(conflicts))

log(f"Ownership audit passed for {len(shards)} disjoint shard(s). Workspace mode: {workspace_mode}")

SHARD_SCHEMA = {
    "type": "object",
    "required": ["task_id", "status", "changed_files", "verification_commands", "integration_notes"],
    "properties": {
        "task_id": {"type": "string"},
        "status": {"type": "string", "enum": ["Completed", "Escalation Needed", "Blocked"]},
        "changed_files": {"type": "array", "items": {"type": "string"}},
        "verification_commands": {
            "type": "array",
            "items": {
                "type": "object",
                "required": ["command", "passed", "summary"],
                "properties": {
                    "command": {"type": "string"},
                    "passed": {"type": "boolean"},
                    "summary": {"type": "string"},
                },
            },
        },
        "escalation_reason": {"type": "string"},
        "integration_notes": {"type": "string"},
    },
}


def build_shard_prompt(shard: dict) -> str:
    tid = shard["task_id"]
    role = shard.get("role", "specialist")
    pb = shard.get("playbook_path", "")
    owned = shard.get("owned_files") or []
    ctx = shard.get("context_files") or []
    ac = shard.get("acceptance_criteria") or []

    read_list = [p for p in [charter_path, pb, brief_path, stack_path, ui_spec_path, *ctx] if p]
    reads_md = "\n".join(f"  - `{p}`" for p in read_list)
    owned_md = "\n".join(f"  - `{p}`" for p in owned)
    ac_md = "\n".join(f"  - {c}" for c in ac) or "  - Satisfy objective cleanly with passing build/lint checks."

    return (
        f"Wave 2 Shard {tid} — {role}\n\n"
        f"1. Read these authoritative files FIRST:\n{reads_md}\n\n"
        f"2. Objective:\n{shard.get('objective', '')}\n\n"
        f"3. Strict File Ownership (create/edit ONLY within these paths):\n{owned_md}\n\n"
        f"4. Acceptance Criteria:\n{ac_md}\n\n"
        f"5. Rules:\n"
        f"- Follow `.workshop/STACK_PROFILE.md` idioms strictly.\n"
        f"- Never modify files outside your File Ownership; escalate if a contract or shared file needs change.\n"
        f"- Run build/typecheck/lint/targeted checks and audit `git diff --stat` before finishing.\n"
        f"- Return structured JSON matching the schema with `task_id='{tid}'`."
    )


phase("Wave 2: Parallel Sharded Execution")
results = await parallel(
    shards,
    lambda s: agent(
        build_shard_prompt(s),
        schema=SHARD_SCHEMA,
        role=f"{s['task_id']}: {s.get('role', 'Specialist')}",
        type_name="self",
        workspace=workspace_mode,
        model=model_tier,
    ),
)

# Post-Flight Programmatic Audit: verify returned changed_files respect owned_files
phase("Post-Flight: Ownership & Escalation Audit")
violations = []
escalations = []
owned_lookup = dict(normalized_map)

for r in results:
    tid = r["task_id"]
    allowed_prefixes = owned_lookup.get(tid, [])
    for cf in r.get("changed_files") or []:
        ncf = norm_path(cf)
        if not any(ncf == p or ncf.startswith(p + "/") for p in allowed_prefixes):
            violations.append(f"{tid} modified out-of-ownership file: {cf} (allowed: {allowed_prefixes})")
    if r.get("status") != "Completed":
        escalations.append({"task_id": tid, "status": r.get("status"), "reason": r.get("escalation_reason", "")})

if workspace_mode in ("share", "branch"):
    log("REMINDER: Merge/land isolated shard workspaces into the main workspace before Wave 3 integration!")

log(f"Wave 2 finished | Shards: {len(results)} | Ownership violations: {len(violations)} | Escalations: {len(escalations)}")
print(json.dumps({
    "workspace_mode": workspace_mode,
    "merge_required_before_wave3": workspace_mode in ("share", "branch"),
    "ownership_violations": violations,
    "escalations": escalations,
    "results": results,
}, indent=2))
