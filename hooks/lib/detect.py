#!/usr/bin/env python3
"""Decision/problem-routing detector for the cynefin UserPromptSubmit hook.

Fires when a turn is about to CHOOSE an approach, diagnose a problem, plan, fix
an incident, or decide between options — the moment the domain should be read
before the response is picked. Broad claim-shape match: decision language,
problem/incident language, how/what-approach questions, "stuck", planning, and
explicit uncertainty. A separate file so pattern edits never fight shell quoting.

Usage: detect.py <nudge-message> <hook-payload-json-or-raw-prompt>
Prints hook JSON and exits 0 iff decision/problem language fires; else nothing.
Always exits 0 (best-effort — never block a turn).
"""
import hashlib
import json
import os
import re
import sys

PATTERNS = [
    # deciding / choosing an approach
    r"\b(?:should we|should i|how (?:should|do|would|can) (?:we|i)|what.?s the (?:best|right) (?:way|approach)|which (?:approach|option|way)|decide|decision|choose|pick between|trade[- ]?off|strategy|plan (?:for|to|out)|figure out|approach to)\b",
    # diagnosing / problem / incident
    r"\b(?:problem|issue|bug|incident|outage|failure|root cause|diagnos|troubleshoot|why (?:is|does|did|won.?t|isn.?t)|broken|not working|regression|stuck|blocked)\b",
    # design / architecture decisions
    r"\b(?:design|architect|refactor|migrat|rewrite|restructure|scale|estimat)\w*\b",
    # uncertainty / novelty / emergence signals (Complex/Chaotic tells)
    r"\b(?:uncertain|unknown|unclear|ambiguous|never done|no idea|experiment|explore|prototype|spike|emergent|complex|chaos|unprecedented)\b",
    # explicit framing requests
    r"\b(?:cynefin|which domain|what kind of problem|how to think about|frame this|make sense of)\b",
]
_RE = [re.compile(p) for p in PATTERNS]


def fires(prompt: str) -> bool:
    p = prompt.lower()
    return any(rx.search(p) for rx in _RE)


def _data_dir() -> str:
    base = (os.environ.get("GROK_PLUGIN_DATA")
            or os.environ.get("CLAUDE_PLUGIN_DATA")
            or os.environ.get("XDG_RUNTIME_DIR")
            or "/tmp")
    d = os.path.join(base, "cynefin")
    os.makedirs(d, exist_ok=True)
    return d


def _marker_path(session_id: str) -> str:
    safe = hashlib.sha1(session_id.encode("utf-8", "replace")).hexdigest()[:16]
    return os.path.join(_data_dir(), f"nudge-{safe}.fired")


def cooldown_ok(session_id: str) -> bool:
    """Per-session anti-nag toggle. Suppress a fire only when this same session
    fired on the immediately preceding turn; otherwise fire and record it. Any
    state error falls back to firing (never crash, never block a turn)."""
    try:
        m = _marker_path(session_id)
        if os.path.exists(m):
            os.remove(m)      # fired last turn -> skip now, clear the marker
            return False
        open(m, "w").close()  # first/again -> fire, record it
        return True
    except Exception:
        return True


def main() -> int:
    if len(sys.argv) < 3:
        return 0
    msg, raw = sys.argv[1], sys.argv[2]
    try:
        payload = json.loads(raw)
    except Exception:
        payload = {}
    if not isinstance(payload, dict):
        payload = {}
    prompt = payload.get("prompt") or raw
    if prompt and fires(prompt):
        session_id = payload.get("session_id") or "default"
        if cooldown_ok(session_id):
            print(json.dumps({"hookSpecificOutput": {
                "hookEventName": "UserPromptSubmit", "additionalContext": msg}}))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        sys.exit(0)
