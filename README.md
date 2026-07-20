<div align="center">

# Cynefin

**Route any decision or problem through the Cynefin framework for Claude Code + Grok — read the constraints, place the domain, apply the matching response. Sense-making, never a 2x2.**

[![plugin-validate](https://github.com/88plug/cynefin/actions/workflows/plugin-validate.yml/badge.svg)](https://github.com/88plug/cynefin/actions/workflows/plugin-validate.yml)
[![License: FSL-1.1-ALv2](https://img.shields.io/badge/license-FSL--1.1--ALv2-blue?style=flat)](LICENSE)
[![Docs](https://img.shields.io/badge/docs-online-blue?style=flat)](https://88plug.github.io/cynefin/)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-8A2BE2?style=flat)](https://github.com/88plug/claude-code-plugins)
[![DeepWiki](https://deepwiki.com/badge.svg)](https://deepwiki.com/88plug/cynefin)

</div>

Cynefin (Welsh, "habitat") is Dave Snowden's framework for matching your
**response** to the **kind** of problem you face. The whole value is upstream of
solving: pick the wrong domain and the right technique for a different domain
fails. This plugin fires the routing discipline at the moment you decide an
approach, diagnose a problem, plan work, or handle an incident.

The one rule that voids everything if broken: **Cynefin is sense-making, not a
2×2 matrix.** You read the system's real data and constraints first, let the
domain emerge, then act — you never sort into a pre-drawn quadrant.

## Install

### Claude Code

```text
/plugin marketplace add 88plug/claude-code-plugins
/plugin install cynefin@88plug
```

### Grok Build

```text
grok plugin marketplace add 88plug/claude-code-plugins
grok plugin install cynefin@88plug --trust
```

The hooks and the bundled skill load automatically from the manifest. No MCP
server, no database, no dependencies beyond `python3` (already present with
Claude Code). `install.sh` is a no-op.

## What it does

| Hook | Event | What it does |
|---|---|---|
| `prime.sh` | `SessionStart` | Sets the Cynefin sense-making posture once per session |
| `nudge.sh` | `UserPromptSubmit` | Fires **only when** the prompt is a decision, problem, incident, or planning turn; silent on mechanical requests |

Detection lives in `hooks/lib/detect.py` — a broad claim-shape match on
decision/problem/design/uncertainty language. False positives cost one line of
reminder; a miss lets the wrong-domain technique ship.

## The five domains

Route by the **type of constraint** governing the system — the rigorous, current
definition (Snowden, post-2014), not just "ordered vs unordered".

| Domain | Constraint / cause-effect | Response | What to do |
|---|---|---|---|
| **Clear** | fixed/rigid; obvious | sense → categorize → respond | runbook, checklist, automation |
| **Complicated** | governing; expert-knowable | sense → analyze → respond | expert review, design docs |
| **Complex** | enabling; coherent only in retrospect | probe → sense → respond | parallel safe-to-fail probes |
| **Chaotic** | none effective | act → sense → respond | stabilize first, then re-sense |
| **Disorder** | you don't know which | — | decompose, route each part |

## The dynamics it watches

- **The Clear→Chaotic cliff** — Clear looks safe, breeds complacency, then
  collapses; recovery is far slower than the fall. Clear is never a resting state.
- **Liminal zones** — thresholds between domains: hold a broad one, treat a narrow
  one as a costly-to-undo commitment.
- **Safe-to-fail probes** (Complex) — each must be coherent, reversible, with an
  amplify strategy, a dampen strategy, and a positive/negative signal defined
  *before* running. Run several in parallel; some must be able to fail.

## Composes with

- **scientific-method** — a Complex-domain probe is a pre-registered, safe-to-fail experiment.
- **break-dogma** — "we must do X" is often a Clear/Complicated fix mis-applied to a Complex problem.
- **world-first** — invention lives in Complex/Chaotic; the removed-constraint move needs a probe, not a best practice.

## Test

```bash
bash tests/smoke.sh                # prime injects; nudge fires on decision/problem language, silent on mechanical
python3 .ci/validate_plugin.py .   # manifest, keywords, hook paths, skill frontmatter
```

## Credits

The framework is Dave Snowden's and the Cynefin Company's. This plugin packages
their published work (Kurtz & Snowden 2003; Snowden & Boone, *HBR* 2007; the
Cynefin Company's current liminal/constraint form) as a routing discipline — see
the skill's Sources section.

## License

FSL-1.1-ALv2.
