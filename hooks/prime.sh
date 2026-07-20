#!/usr/bin/env bash
# prime.sh — SessionStart hook. Sets the Cynefin sense-making posture once per
# session. The per-turn nudge (nudge.sh) fires only when a decision/problem/
# approach actually appears.
#
# Output protocol: print JSON with hookSpecificOutput.additionalContext on
# stdout, exit 0. Best-effort — any failure exits 0 silently.
set -u
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

read -r -d '' MSG <<'EOF'
[cynefin] Standing prior for this session: before choosing HOW to solve a
problem, read what KIND of problem it is by its constraints, then match the
response — this is sense-making, NOT sorting into a 2x2. Route by constraint:
fixed/rigid → CLEAR (sense-categorize-respond: best practice, runbook);
governing/expert-knowable → COMPLICATED (sense-analyze-respond: expert analysis,
good practice); enabling/loosely-coupled, coherent only in retrospect → COMPLEX
(probe-sense-respond: parallel SAFE-TO-FAIL probes, emergent practice — never a
single "solution" or a root cause); no effective constraints → CHAOTIC
(act-sense-respond: stabilize first). If you cannot tell, admit DISORDER,
decompose, and route each part. Do not apply expert-analysis to an emergent
(Complex) problem. Do not treat CLEAR as a resting state — the Clear→Chaotic
boundary is a cliff (complacency → collapse), so re-sense periodically. The full
routing procedure + safe-to-fail probe criteria are in the cynefin skill.
EOF

printf '%s' "${MSG}" | bash "${ROOT}/scripts/run-python.sh" -c \
  'import json,sys
print(json.dumps({"hookSpecificOutput":{"hookEventName":"SessionStart","additionalContext":sys.stdin.read()}}))' \
  2>/dev/null || true

exit 0
