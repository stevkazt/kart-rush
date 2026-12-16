#!/usr/bin/env python3
"""PreToolUse hook: trim long output of this repo's own test commands.

Keeps the last 100 lines plus any earlier line that reports a problem.
The command's pass/fail result is kept. Anything else is left untouched.
"""
import json
import re
import sys

PATTERN = re.compile(
    r"(?P<cd>cd [\w./~-]+ && )?"
    r"(?P<run>(?:[A-Z_]+=[\w./-]+ )*(?:bash )?dev/(?:test\.sh (?:autopilot|trace|cup|tap|profile|cost)|sim/run\.sh)(?: [\w./:=@,*-]+)*?)"
    r"(?: 2>&1)?"
)
KEEP = r"STUCK|rror|FAIL"

data = json.load(sys.stdin)
tool_input = data.get("tool_input", {})
match = PATTERN.fullmatch(tool_input.get("command", "").strip())
if not match:
    sys.exit(0)

awk = "awk '{l[NR]=$0} END{for(i=1;i<=NR;i++) if(i>NR-100 || l[i] ~ /" + KEEP + "/) print l[i]}'"
command = f"{match['cd'] or ''}(set -o pipefail; {match['run']} 2>&1 | {awk})"
print(json.dumps({"hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "updatedInput": {**tool_input, "command": command},
}}))
