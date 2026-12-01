#!/usr/bin/env python3
"""BRALTI PreToolUse safety guard for run_command.

Inspects shell commands before execution and enforces Antigravity `force_ask`
on potentially destructive or hard-to-reverse operations per BRALTI Approval
Policy. Non-destructive commands return `{}` to preserve normal permission flow.
"""

from __future__ import annotations

import json
import re
import sys

DESTRUCTIVE_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("recursive force delete (rm -rf)", re.compile(r"\brm\s+-[a-zA-Z]*r[a-zA-Z]*f|\brm\s+-[a-zA-Z]*f[a-zA-Z]*r", re.I)),
    ("PowerShell recursive force delete", re.compile(r"\b(?:Remove-Item|ri|rm)\b(?=.*-Recurse)(?=.*-Force)", re.I)),
    ("Windows recursive directory delete", re.compile(r"\b(?:rmdir|rd)\b[^\n]*(?:/s\b[^\n]*/q\b|/q\b[^\n]*/s\b)", re.I)),
    ("git force push", re.compile(r"\bgit\s+push\b[^\n]*(?:--force\b|--force-with-lease\b|\s-f\b)", re.I)),
    ("git hard reset", re.compile(r"\bgit\s+reset\s+--hard\b", re.I)),
    ("git clean force", re.compile(r"\bgit\s+clean\s+-[a-zA-Z]*f", re.I)),
    ("SQL DROP TABLE/DATABASE/SCHEMA", re.compile(r"\bDROP\s+(?:TABLE|DATABASE|SCHEMA)\b", re.I)),
    ("SQL TRUNCATE TABLE", re.compile(r"\bTRUNCATE\s+TABLE\b", re.I)),
    ("IaC destroy (terraform/tofu)", re.compile(r"\b(?:terraform|tofu)\s+destroy\b", re.I)),
    ("Kubernetes resource deletion", re.compile(r"\bkubectl\s+delete\b", re.I)),
    ("Docker prune/volume removal", re.compile(r"\bdocker\s+(?:system\s+prune|volume\s+(?:rm|prune))\b", re.I)),
    ("low-level disk wipe/format", re.compile(r"\b(?:mkfs(?:\.[a-z0-9]+)?|dd\s+if=|format\s+[a-z]:)", re.I)),
]


def inspect_command(command: str) -> str | None:
    """Return the matched hazard label if the command looks destructive."""
    for label, pattern in DESTRUCTIVE_PATTERNS:
        if pattern.search(command):
            return label
    return None


def main() -> int:
    try:
        raw = sys.stdin.read()
        payload = json.loads(raw) if raw.strip() else {}
    except Exception:
        print("{}")
        return 0

    tool_call = payload.get("toolCall") or {}
    args = tool_call.get("args") or {}
    cmd = args.get("CommandLine") or args.get("commandLine") or ""
    if not isinstance(cmd, str) or not cmd.strip():
        print("{}")
        return 0

    hazard = inspect_command(cmd)
    if hazard:
        out = {
            "decision": "force_ask",
            "reason": (
                f"BRALTI Safety Guard: Detected potentially destructive/irreversible operation "
                f"({hazard}). Explicit user approval is required per BRALTI Approval Policy."
            ),
        }
        print(json.dumps(out))
    else:
        print("{}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
