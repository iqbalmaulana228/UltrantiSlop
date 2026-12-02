# UltrantiSlop

A modular anti-slop skill suite for AI coding agents. Start with the `antislop` core and load only the specialist skill that matches the task.

## Skills

| Skill | Scope |
|---|---|
| `antislop` | Core modes, purpose tests, design direction, craftsmanship, and Delivery Gate |
| `antislop-code` | Comments and docblocks; comments-only edits, preserving tool directives and valuable context |
| `antislop-engineering` | Repository discovery, root-cause implementation, compatibility, data changes, and review |
| `antislop-security` | Identity, authorization, untrusted input, secrets, uploads, network boundaries, and privacy |
| `antislop-testing` | Independent test oracles, regression integrity, deterministic tests, fixtures, snapshots, and CI |
| `antislop-performance` | Measurement-first runtime, database, network, memory, and rendering optimization |
| `antislop-ui` | Visual identity, hierarchy, components, interactions, motion, and UI performance |
| `antislop-human` | Contrast, keyboard, focus, semantics, labels, states, zoom, and motion preferences |
| `antislop-layoutmobile` | Responsive reflow, breakpoints, grids, overflow, tap targets, and mobile navigation |
| `antislop-copywriting` | Natural copy, evidence, voice, rhythm, claims, and Markdown hygiene |
| `antislop-pixel` | Reference reproduction and measured design-system extraction |

## Principles

- Preserve user intent, existing behavior, useful identity, and repository conventions.
- Remove generic patterns only when they fail a purpose test.
- Never invent facts, metrics, users, citations, test results, or visual evidence.
- Keep changes inside the requested scope and protect existing work.
- Verify with actual evidence; report what was not run or could not be verified.

## Validate

```bash
python scripts/validate_package.py
```

The validator uses only the Python standard library. GitHub Actions runs it on pushes and pull requests.
