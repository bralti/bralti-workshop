"""BRALTI Phase 2 — Deterministic Parallel Research Fan-Out (Antigravity run_workflow).

Usage via run_workflow:
  run_workflow(
      ScriptPath="<abs-path>/skills/bralti/scripts/parallel_research.py",
      Description="BRALTI Phase 2 parallel research fan-out",
      Args={
          "brief_path": ".workshop/PROJECT_BRIEF.md",
          "stack_profile_path": ".workshop/STACK_PROFILE.md",
          "angles": [
              {"id": "R1", "title": "DB Engine", "question": "...", "focus": "..."},
              {"id": "R2", "title": "Auth Strategy", "question": "...", "focus": "..."}
          ],
          "model": "inherit"
      }
  )
"""

import json

brief_path = args.get("brief_path", ".workshop/PROJECT_BRIEF.md")
stack_path = args.get("stack_profile_path", "")
research_agent_path = args.get("research_agent_path", "")
angles = args.get("angles") or []
model_tier = args.get("model", "inherit")

if not angles:
    raise ValueError("Args['angles'] must be a non-empty list of research angle objects.")

ANGLE_SCHEMA = {
    "type": "object",
    "required": ["angle_id", "verdict", "summary", "sources", "risks_and_limits", "needs_spike"],
    "properties": {
        "angle_id": {"type": "string"},
        "verdict": {"type": "string", "enum": ["Verified", "Spike Needed", "Phase 1 Revision Needed"]},
        "summary": {"type": "string"},
        "recommended_direction": {"type": "string"},
        "rejected_options": {"type": "array", "items": {"type": "string"}},
        "sources": {
            "type": "array",
            "items": {
                "type": "object",
                "required": ["claim", "source", "tier", "version_or_date"],
                "properties": {
                    "claim": {"type": "string"},
                    "source": {"type": "string"},
                    "tier": {"type": "string", "enum": ["T1", "T2", "T3", "Unverified"]},
                    "version_or_date": {"type": "string"},
                },
            },
        },
        "risks_and_limits": {"type": "array", "items": {"type": "string"}},
        "needs_spike": {"type": "boolean"},
        "spike_question": {"type": "string"},
    },
}


def build_prompt(angle: dict) -> str:
    aid = angle.get("id", "R?")
    title = angle.get("title", "Research Angle")
    question = angle.get("question", "")
    focus = angle.get("focus", "")
    stack_line = f"- Read `{stack_path}` for exact project versions.\n" if stack_path else ""
    role_line = f"- Read `{research_agent_path}` and follow its Research Lead principles.\n" if research_agent_path else ""
    return (
        f"Research Angle {aid}: {title}\n\n"
        f"You are executing one isolated research angle for BRALTI Phase 2.\n"
        f"{role_line}"
        f"- Read `{brief_path}` first.\n"
        f"{stack_line}"
        f"- Answer ONLY this question: {question}\n"
        f"- Specific focus/constraints: {focus}\n"
        f"- Prioritize T1/T2 sources, check exact version compatibility, run at least one disconfirming "
        f"search (limitations/production issues/breaking changes), never fabricate URLs or benchmarks, "
        f"and flag `needs_spike=true` if docs cannot prove a critical claim.\n"
        f"- Return a concise, high-signal JSON matching the required schema with `angle_id='{aid}'`."
    )


phase("Phase 2: Parallel Research Fan-Out")
log(f"Launching {len(angles)} parallel research angle(s)...")

results = await parallel(
    angles,
    lambda a: agent(
        build_prompt(a),
        schema=ANGLE_SCHEMA,
        role=f"Research {a.get('id', '')}: {a.get('title', 'Angle')}",
        type_name="self",
        workspace="inherit",
        model=model_tier,
    ),
)

phase("Phase 2: Synthesis Digest")
spikes = [r for r in results if r.get("needs_spike")]
revisions = [r for r in results if r.get("verdict") == "Phase 1 Revision Needed"]

log(f"Completed {len(results)} angles | Spikes flagged: {len(spikes)} | Phase 1 revisions: {len(revisions)}")
print(json.dumps({
    "completed": len(results),
    "spikes_needed": [{"angle_id": r["angle_id"], "spike_question": r.get("spike_question", "")} for r in spikes],
    "phase1_revisions": [r["angle_id"] for r in revisions],
    "results": results,
}, indent=2))
