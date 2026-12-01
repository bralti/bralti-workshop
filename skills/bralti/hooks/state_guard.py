#!/usr/bin/env python3
"""BRALTI Stop hook guard for .workshop/STATE.md integrity.

Prevents the Orchestrator from silently terminating a turn while
.workshop/STATE.md still reports `Overall Status: Active` with unfinished
`In Progress` tasks. Completely inert outside active BRALTI workshops and
honors `continuationActive` / non-normal termination reasons to avoid loops.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

STATUS_RE = re.compile(r"^\*\*Overall Status:\*\*\s*(.+?)\s*$", re.I | re.M)
TASK_ROW_RE = re.compile(r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|", re.M)


def find_state_file(payload: dict) -> Path | None:
    candidates: list[str] = []
    cwd = payload.get("cwd")
    if isinstance(cwd, str) and cwd:
        candidates.append(cwd)
    for ws in payload.get("workspacePaths") or []:
        if isinstance(ws, str) and ws and ws not in candidates:
            candidates.append(ws)
    for base in candidates:
        p = Path(base) / ".workshop" / "STATE.md"
        if p.is_file():
            return p
    return None


def check_state_markdown(text: str) -> list[str]:
    """Return list of IN_PROGRESS task IDs if Overall Status is Active."""
    m = STATUS_RE.search(text)
    if not m:
        return []
    overall = m.group(1).strip().lower()
    if overall != "active":
        return []

    in_progress: list[str] = []
    in_tracker = False
    for line in text.splitlines():
        if line.strip().lower().startswith("## task tracker"):
            in_tracker = True
            continue
        if in_tracker and line.strip().startswith("## "):
            break
        if not in_tracker or not line.strip().startswith("|"):
            continue
        row = TASK_ROW_RE.match(line.strip())
        if not row:
            continue
        task_id, _, _, status = [g.strip() for g in row.groups()]
        if task_id.lower() in ("task id", "---") or set(task_id) <= {"-", ":"}:
            continue
        norm = status.lower().replace("_", " ").strip()
        if norm in ("in progress", "running", "active"):
            in_progress.append(task_id)
    return in_progress


def main() -> int:
    try:
        raw = sys.stdin.read()
        payload = json.loads(raw) if raw.strip() else {}
    except Exception:
        print("{}")
        return 0

    # Never trap canceled, errored, or already-continued turns.
    if payload.get("continuationActive"):
        print("{}")
        return 0
    term = payload.get("terminationReason")
    if term and term != "NO_TOOL_CALL":
        print("{}")
        return 0

    state_path = find_state_file(payload)
    if not state_path:
        print("{}")
        return 0

    try:
        text = state_path.read_text(encoding="utf-8")
    except OSError:
        print("{}")
        return 0

    active_tasks = check_state_markdown(text)
    if active_tasks:
        out = {
            "decision": "continue",
            "reason": (
                "BRALTI State Guard: .workshop/STATE.md still shows `Overall Status: Active` "
                f"with unfinished task(s): {', '.join(active_tasks)}. Finish and checkpoint them, "
                "update `Overall Status` to `Awaiting Approval` / `Blocked` / `Paused`, or mark "
                "`Completed` before ending the turn."
            ),
        }
        print(json.dumps(out))
    else:
        print("{}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
