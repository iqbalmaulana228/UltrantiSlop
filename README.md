<div align="center">

<img src="assets/ultrantislop-banner.svg" alt="UltrantiSlop — a modular quality system for coding agents" width="100%" />

# UltrantiSlop

### Keep the signal. Cut the noise. Ship work you can defend.

A modular anti-slop skill suite for coding agents, covering engineering quality, code comments, security, testing, performance, UI craft, accessibility, responsive design, copywriting, and reference-based implementation.

[![CI](https://github.com/iqbalmaulana228/UltrantiSlop/actions/workflows/validate.yml/badge.svg)](https://github.com/iqbalmaulana228/UltrantiSlop/actions/workflows/validate.yml)
[![Version](https://img.shields.io/badge/version-1.0.1-2563eb?style=flat-square)](plugin.json)
[![Skills](https://img.shields.io/badge/skills-11-0f9d78?style=flat-square)](skills/)
[![License](https://img.shields.io/badge/license-MIT-64748b?style=flat-square)](LICENSE)

</div>

---

## What it does

UltrantiSlop is a **quality filter, not a house style**. It helps an agent make deliberate decisions, preserve useful context, avoid generic output, and prove the result before calling the work complete.

| Preserve | Reject | Prove |
|:---:|:---:|:---:|
| User intent, working behavior, real constraints, and product identity | Decorative noise, invented claims, unnecessary complexity, and cargo-cult patterns | Contracts, focused diffs, meaningful tests, accessibility checks, and observable evidence |

## How the system fits together

The `antislop` core sets the operating mode, routes the task to the right specialist, and applies the Delivery Gate. Specialist skills contribute only the rules needed for the current work.

```mermaid
flowchart TD
    A[Task arrives] --> B[Load antislop core]
    B --> C[Resolve mode and scope]
    C --> D{What kind of work?}
    D --> E[Engineering / code]
    D --> F[UI / experience]
    D --> G[Writing / reproduction]
    E --> H[Select focused specialist skills]
    F --> H
    G --> H
    H --> I[Plan and implement within scope]
    I --> J[Run relevant checks]
    J --> K[Delivery Gate]
    K --> L[Report evidence, risks, and limits]
```

## Skill map

<details open>
<summary><strong>01 · Core and engineering quality</strong> — contracts, safe changes, and reliable delivery</summary>

| Skill | Responsibility |
|---|---|
| [`antislop`](skills/antislop/SKILL.md) | Core modes, purpose tests, design direction, craftsmanship, and Delivery Gate |
| [`antislop-engineering`](skills/antislop-engineering/SKILL.md) | Repository discovery, root-cause fixes, scope control, compatibility, and review discipline |
| [`antislop-security`](skills/antislop-security/SKILL.md) | Identity, authorization, untrusted input, secrets, uploads, network boundaries, and privacy |
| [`antislop-testing`](skills/antislop-testing/SKILL.md) | Independent test oracles, regression integrity, deterministic tests, fixtures, and CI |
| [`antislop-performance`](skills/antislop-performance/SKILL.md) | Measurement-first optimization for runtime, data, network, memory, and rendering |

</details>

<details open>
<summary><strong>02 · Interface and human experience</strong> — usable, accessible, responsive products</summary>

| Skill | Responsibility |
|---|---|
| [`antislop-ui`](skills/antislop-ui/SKILL.md) | Visual identity, hierarchy, color, components, interaction, motion, and UI performance |
| [`antislop-human`](skills/antislop-human/SKILL.md) | Contrast, keyboard access, focus, semantics, forms, states, zoom, and motion preferences |
| [`antislop-layoutmobile`](skills/antislop-layoutmobile/SKILL.md) | Responsive reflow, breakpoints, grids, overflow, tap targets, and mobile navigation |

</details>

<details open>
<summary><strong>03 · Code communication and visual fidelity</strong> — clear comments, copy, and reference work</summary>

| Skill | Responsibility |
|---|---|
| [`antislop-code`](skills/antislop-code/SKILL.md) | Comment hygiene with a strict comments-only edit boundary and preservation of tooling directives |
| [`antislop-copywriting`](skills/antislop-copywriting/SKILL.md) | Natural product copy, evidence-backed claims, voice, rhythm, and Markdown hygiene |
| [`antislop-pixel`](skills/antislop-pixel/SKILL.md) | Reference website reproduction or measured design-system extraction from screenshots, recordings, and live links |

</details>

## Pick the smallest useful skill set

| Your task | Load |
|---|---|
| Review or change an existing codebase | `antislop` + `antislop-engineering` + the relevant specialist |
| Edit comments only | `antislop` + `antislop-code` |
| Add authentication, uploads, or external integrations | `antislop` + `antislop-engineering` + `antislop-security` + relevant tests |
| Build a web interface | `antislop` + `antislop-ui` + `antislop-human` + `antislop-layoutmobile` |
| Diagnose a slow application | `antislop` + `antislop-performance` + `antislop-engineering` |
| Write product or marketing copy | `antislop` + `antislop-copywriting` |
| Reproduce a visual reference | `antislop` + `antislop-pixel` |

The core remains the source of truth for mode selection and delivery. Specialists do not replace it.

## Delivery standard

```mermaid
flowchart LR
    A[Understand contract] --> B[Make the smallest coherent change]
    B --> C[Verify expected behavior]
    C --> D[Review the diff]
    D --> E{Evidence supports delivery?}
    E -- Yes --> F[Deliver with proof and known limits]
    E -- No --> G[Fix or report NOT VERIFIED]
    G --> C
```

A green test run is useful evidence, not a universal warranty. Reports must distinguish **PASS**, **NOT RUN**, **NOT VERIFIED**, and **UNKNOWN** accurately.

## Repository validation

Run the package validator from the repository root:

```bash
python scripts/validate_package.py
```

The validator uses the Python standard library. GitHub Actions runs it on pushes and pull requests.

## Repository structure

```text
.
├── .codex-plugin/
│   └── plugin.json
├── .github/workflows/
│   └── validate.yml
├── assets/
│   └── ultrantislop-banner.svg
├── scripts/
│   └── validate_package.py
├── skills/
│   ├── antislop/
│   ├── antislop-code/
│   ├── antislop-copywriting/
│   ├── antislop-engineering/
│   ├── antislop-human/
│   ├── antislop-layoutmobile/
│   ├── antislop-performance/
│   ├── antislop-pixel/
│   ├── antislop-security/
│   ├── antislop-testing/
│   └── antislop-ui/
├── plugin.json
└── README.md
```

## Design principles

- **Purpose over fashion.** A technique stays when it serves a real goal, not because it is trending or commonly generated.
- **Evidence over confidence.** Never invent test results, metrics, citations, user stories, or visual measurements.
- **Preservation over churn.** Protect behavior and user work; keep changes inside the agreed scope.
- **Accessibility as product quality.** Keyboard use, contrast, focus, and responsive behavior are part of the interface contract.
- **Modularity over blanket loading.** Start with the core and load only the relevant specialists.

## License

MIT. See the [LICENSE file](https://github.com/iqbalmaulana228/UltrantiSlop/blob/main/LICENSE).

<div align="center">

**UltrantiSlop · v1.0.1**  
[Repository](https://github.com/iqbalmaulana228/UltrantiSlop) · [Issues](https://github.com/iqbalmaulana228/UltrantiSlop/issues) · [Skills](skills/)

</div>
