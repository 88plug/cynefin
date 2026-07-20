<div align="center">

# Cynefin

**Route any decision or problem through the Cynefin framework — read the constraints, place the domain, apply the matching response. Sense-making, never a 2x2.**

[![plugin-validate](https://github.com/88plug/cynefin/actions/workflows/plugin-validate.yml/badge.svg)](https://github.com/88plug/cynefin/actions/workflows/plugin-validate.yml)
[![License: FSL-1.1-ALv2](https://img.shields.io/badge/license-FSL--1.1--ALv2-blue?style=flat)](https://github.com/88plug/cynefin/blob/main/LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-8A2BE2?style=flat)](https://github.com/88plug/claude-code-plugins)
[![DeepWiki](https://deepwiki.com/badge.svg)](https://deepwiki.com/88plug/cynefin)

</div>

Cynefin (Dave Snowden) matches your **response** to the **kind** of problem you
face. The value is upstream of solving: pick the wrong domain and the right
technique for a different one fails. This plugin fires the routing discipline at
the moment you decide an approach, diagnose a problem, or plan work.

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

The hooks and the bundled `cynefin` skill load automatically from the manifest.
`install.sh` is a no-op — no status-line or settings step.

## The five domains

Route by the **type of constraint**, not by sorting into a box.

| Domain | Constraint | Response | Do |
|---|---|---|---|
| Clear | fixed/rigid | sense → categorize → respond | best practice, runbook |
| Complicated | governing, expert-knowable | sense → analyze → respond | expert analysis, good practice |
| Complex | enabling, retrospect-only | probe → sense → respond | parallel safe-to-fail probes |
| Chaotic | none | act → sense → respond | stabilize first |
| Disorder | unknown which | — | decompose, route each part |

## What it does

| Hook | Event | What it does |
|---|---|---|
| `prime.sh` | `SessionStart` | Sets the sense-making posture once per session |
| `nudge.sh` | `UserPromptSubmit` | Fires only when a decision/problem/incident appears; silent on mechanical requests |

The full routing procedure, the safe-to-fail probe criteria, the Clear→Chaotic
cliff, and the anti-patterns are in the bundled **`cynefin` skill**.

## License

FSL-1.1-ALv2.
