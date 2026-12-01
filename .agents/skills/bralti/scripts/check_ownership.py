#!/usr/bin/env python3
"""Deterministic File Ownership conflict validator for BRALTI Wave planning.

Usage:
  py -3 check_ownership.py <plan.json>
  echo '[{"task_id":"T-1","owned_files":["src/a/"]},{"task_id":"T-2","owned_files":["src/b/"]}]' | py -3 check_ownership.py

Exits 0 with JSON {"ok": true, "conflicts": []} when strictly disjoint,
or exits 1 with JSON {"ok": false, "conflicts": [...]} if any paths overlap.
"""

from __future__ import annotations

import json
import posixpath
import sys
from pathlib import Path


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


def validate_shards(shards: list[dict]) -> list[str]:
    conflicts: list[str] = []
    entries: list[tuple[str, list[str]]] = []
    for idx, s in enumerate(shards):
        tid = str(s.get("task_id") or f"shard-{idx + 1}")
        owned = [norm_path(p) for p in (s.get("owned_files") or []) if norm_path(p)]
        if not owned:
            conflicts.append(f"{tid}: missing owned_files")
            continue
        entries.append((tid, owned))

    for i in range(len(entries)):
        tid_a, paths_a = entries[i]
        for j in range(i + 1, len(entries)):
            tid_b, paths_b = entries[j]
            for pa in paths_a:
                for pb in paths_b:
                    if paths_overlap(pa, pb):
                        conflicts.append(f"{tid_a} ({pa}) overlaps {tid_b} ({pb})")
    return conflicts


def main() -> int:
    try:
        if len(sys.argv) > 1 and sys.argv[1] != "-":
            raw = Path(sys.argv[1]).read_text(encoding="utf-8")
        else:
            raw = sys.stdin.read()
        data = json.loads(raw)
        shards = data.get("shards", data) if isinstance(data, dict) else data
        if not isinstance(shards, list):
            raise ValueError("Input must be a JSON list of shards or an object containing 'shards'.")
    except Exception as exc:
        print(json.dumps({"ok": False, "conflicts": [f"Invalid input: {exc}"]}))
        return 2

    conflicts = validate_shards(shards)
    print(json.dumps({"ok": len(conflicts) == 0, "conflicts": conflicts}, indent=2))
    return 0 if not conflicts else 1


if __name__ == "__main__":
    raise SystemExit(main())
