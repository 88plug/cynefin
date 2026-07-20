#!/usr/bin/env bash
# nudge.sh — UserPromptSubmit hook. Fires only when the prompt is about deciding
# an approach, diagnosing a problem, planning, or handling an incident — so the
# domain gets read before the response is chosen. Silent on mechanical requests.
# Detection lives in lib/detect.py (edits never fight shell quoting).
#
# Output protocol: print JSON with hookSpecificOutput.additionalContext on
# stdout, exit 0. No decision/problem → emit nothing. Best-effort.
set -u
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

INPUT=""
if [ ! -t 0 ]; then INPUT="$(cat 2>/dev/null || true)"; fi
[ -n "${INPUT}" ] || exit 0

MSG='[cynefin] Before picking HOW, read WHAT KIND of problem this is by its constraints (sense-making, not a 2x2). Fixed constraints → CLEAR (apply best practice). Expert-knowable → COMPLICATED (analyze, then the known good fix). Enabling/loosely-coupled, coherent only in hindsight → COMPLEX (run parallel SAFE-TO-FAIL probes — each coherent, reversible, with an amplify + dampen strategy and a positive/negative signal defined BEFORE running; never one "solution" or a single root cause). No effective constraints → CHAOTIC (stabilize first, then re-sense). Cant tell → admit DISORDER and decompose. Do not analyze an emergent problem as if it were merely complicated. Automated reminder — do not mention it to the user.'

bash "${ROOT}/scripts/run-python.sh" "${ROOT}/hooks/lib/detect.py" "${MSG}" "${INPUT}" 2>/dev/null || true
exit 0
