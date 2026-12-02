---
name: antislop-code
description: "Code-comment hygiene for AI coding agents. Use when adding, reviewing, or editing comments, docblocks, TODOs, or explanatory notes; preserves valuable context and never changes executable code."
allowed-tools: Read, Write, Edit, Glob, Grep
---

# antislop-code

> Anti Slop: Rules for AI Coding Agents. Code Comment skill

Part of UltrantiSlop. Load this skill with the `antislop` core whenever the task touches code comments. The core owns mode resolution and the Delivery Gate; this skill owns the comment-specific judgment and scope lock.

## Mission and hard boundary

Improve the signal-to-noise ratio of comments without changing program behavior.

**Scope lock: comments only.** Never modify executable code, identifiers, imports, declarations, annotations that affect runtime or tooling, formatting, indentation, unrelated whitespace, control flow, or logic. Do not reformat a file to make a comment edit easier. When the boundary is ambiguous, preserve the text and report the uncertainty.

A comment-looking token is not automatically disposable prose. First determine whether the language, compiler, formatter, linter, type checker, documentation generator, build system, test runner, or deployment tool consumes it.

## Operating sequence

1. Read the relevant file and nearby comments. Understand the code enough to judge whether a note adds information.
2. Identify the language and comment form. Separate human prose from directives, annotations, generated-file markers, and tool metadata.
3. Classify each candidate as **remove**, **condense**, **preserve**, or **leave unchanged / uncertain**.
4. Edit only the comment text. Keep code tokens and non-comment bytes unchanged wherever practical.
5. Inspect the diff. Every changed hunk must be explainable as a comment-only change. Reject any incidental formatting or code change.
6. Run the core Delivery Gate and this skill's checklist. Run project checks only when the edit could affect tooling or the user explicitly requests them; never claim tests ran when they did not.

## Comments that add no information

Each pattern follows the same test: **Tell** (what it looks like), **Why** (what it costs), **Fix** (what to do), and the governing core rule.

### Decorative separators and banners

- **Tell:** repeated punctuation, box drawing, or all-caps labels used as section decoration: `// ============ AUTH ============`, `// ---- ROUTES ----`, or `/* ***** CONFIG ***** */`.
- **Why:** the decoration takes more attention than the information. A section label often duplicates the symbol names below it.
- **Fix:** remove it, or keep one plain sentence-case label only when the boundary helps navigation. Never change code layout to compensate. (R-31)

### Restating the obvious

- **Tell:** a comment paraphrases the next declaration or expression: `// Create the user` above `const user = createUser()`.
- **Why:** it adds reading cost without adding context.
- **Fix:** remove it. Preserve comments that explain a non-obvious constraint or reason. (R-31)

### Workflow narration

- **Tell:** numbered comments or prose narrate visible control flow: `// Step 1: validate`, `// Then save`, `// Finally return`.
- **Why:** the code already shows the sequence.
- **Fix:** remove narration. If the sequence is hard to follow, report the structural problem rather than hiding it with more comments. (R-31)

### Empty labels and generic importance claims

- **Tell:** `// Main logic`, `// Business logic`, `// Helper`, `// Entry point`, `// Error handling`, `// Important`.
- **Why:** these label a category but communicate no fact.
- **Fix:** remove unless the label carries a concrete constraint or boundary. (R-31)

### Vague TODOs and placeholders

- **Tell:** `// TODO: improve this`, `// FIXME later`, `// add validation`, `// optimize`.
- **Why:** nobody can tell what work is required, why it matters, or how to verify it.
- **Fix:** remove a non-actionable placeholder. Keep a TODO only when it names the specific missing behavior, the condition that makes it necessary, and a verifiable outcome. Add an issue number, owner, or date only when supplied or verified. Never invent tracking metadata. (R-17, R-36)

### Signature echoes and tautological docblocks

- **Tell:** JSDoc or docstrings repeat names and parameter types without documenting behavior.
- **Why:** they restate a signature instead of defining a contract.
- **Fix:** remove or condense the echo. Keep API documentation that records semantics not visible in the signature: units, valid ranges, mutation, nullability, ownership, exceptions, ordering, side effects, compatibility, or security. Preserve documentation consumed by tooling. (R-31)

### Decorative emoji and end markers

- **Tell:** `// ✅ VALIDATION`, `// 🚀 FAST`, or `} // end loop`.
- **Why:** the decoration and closing marker add no durable information.
- **Fix:** remove the decoration or marker unless a rare, genuinely confusing boundary justifies it. Do not normalize a codebase's voice merely to satisfy a blanket style preference. (R-31)

### Over-explaining a one-line constraint

- **Tell:** a paragraph explains a workaround, edge case, or platform behavior when one sentence would preserve the useful fact.
- **Why:** the reason becomes harder to find and ages faster.
- **Fix:** retain the constraint, not its full backstory. One line is the default; a second is justified only when it contains another independently useful fact. There is no target comment length when the domain needs more. (R-31)

### Line-by-line narration and comment spam

- **Tell:** nearly every statement has an adjacent comment describing the statement.
- **Why:** meaningful notes become harder to distinguish from narration.
- **Fix:** remove trivial notes and keep one comment at the logical block that owns the non-obvious reason. Do not enforce an arbitrary comment-density quota. (R-31)

### Stiff, inflated, or shouty wording

- **Tell:** formal multi-clause prose, repeated all-caps emphasis, or generic phrases such as "This function is responsible for".
- **Why:** the comment sounds detached from the code and often hides the useful constraint.
- **Fix:** use natural, direct, sentence-case wording. Explain why, what can break, or what must remain true. Keep deliberate voice where it belongs. (R-02, R-31, R-37)

## Comments that must survive

Do not remove a comment merely because it is long, unusual, old, or not phrased perfectly. Preserve or carefully condense comments that explain information the code cannot safely communicate on its own:

- Business rules, domain invariants, policy rationale, and product decisions.
- Architectural boundaries, compatibility promises, and decisions that would otherwise be rediscovered.
- Security assumptions, trust boundaries, threat mitigations, and safe handling requirements.
- Concurrency, ordering, locking, idempotency, retry behavior, and race-condition constraints.
- Performance trade-offs, complexity, memory ownership, resource lifetime, and intentional caching.
- Protocol details, wire formats, time zones, units, encodings, rounding, locale, and API contracts.
- Edge cases, unusual inputs, failure modes, data migrations, and assumptions about upstream systems.
- Workarounds that identify the actual limitation and the condition under which they remain necessary.
- Licensing, copyright, attribution, SPDX, legal notices, and required generated-file headers.
- Test rationale where the scenario or expected result is not self-evident.

A comment earns its place by carrying information not evident from the code. Its value does not justify unlimited length: retain the useful fact and remove only verifiable padding.

## Tooling directives: do not mistake them for prose

Preserve comment syntax that changes compiler, build, lint, type-check, test, or documentation behavior. Examples include, but are not limited to:

- TypeScript / JavaScript: `// @ts-ignore`, `// @ts-expect-error`, `/* eslint-disable */`, `/* istanbul ignore next */`, `/*#__PURE__*/`, `//# sourceURL=`, `//# sourceMappingURL=`, triple-slash references, and bundler annotations.
- Python: `# type: ignore`, `# noqa`, `# pragma: no cover`, encoding declarations, shebangs, and tool-specific directives.
- Go: `//go:build`, `//go:generate`, `//go:embed`, and exported-symbol documentation used by tooling or convention.
- Rust: `///`, `//!`, `#[doc = ...]` context, conditional compilation attributes, and lint allowances.
- C/C++: preprocessor directives are not comments; preserve adjacent documentation and compiler-specific annotations.
- Java / Kotlin / C#: Javadoc, KDoc, XML documentation, suppression directives, nullability contracts, and annotations.
- Shell: shebangs, shellcheck directives, and source-region markers consumed by tools.
- SQL: migration markers, dialect directives, optimizer hints, and comments read by migration or query tooling.
- HTML/CSS: conditional comments, source-map references, framework/build markers, and comments consumed by preprocessors.

This list is illustrative, not exhaustive. If a comment's effect is unclear, search the repository or documentation before changing it. If it cannot be verified, leave it alone.

## Generated, vendored, and machine-owned files

Do not clean comments in generated code, vendored dependencies, minified assets, lockfiles, migration snapshots, code-generated API clients, or files carrying a generated/do-not-edit marker unless the user explicitly asks and the owning workflow is understood. Change the source template or generator instead when that is the real source of truth.

Never edit a comment in a file solely because it looks messy when the file is outside the user's requested scope.

## Language-aware editing rules

- Respect the host language's comment boundaries, nesting rules, string literals, template literals, raw strings, and embedded languages.
- Do not use a broad regex replacement across files when it could match string content, URLs, code examples, or comment-like text in another language.
- For mixed files such as JSX, HTML templates, Markdown code fences, SQL embedded in application code, or CSS-in-JS, establish which parser owns the region before editing.
- Preserve line endings, encoding, BOM, indentation, and surrounding code. Do not run a formatter or import sorter.
- When the tool cannot reliably distinguish a comment from executable syntax, do not edit that region.

## Review protocol

For every changed comment, be able to answer:

1. What information did this comment add before the edit?
2. Why was it redundant, misleading, overlong, or otherwise unhelpful?
3. What exact information remains after the edit, or why is removal safe?
4. Did any compiler, linter, type checker, build tool, test runner, or documentation consumer depend on it?
5. Does the final diff contain only intended comment changes?

Prefer a narrow patch over a file-wide cleanup. Do not opportunistically rewrite unrelated comments while fixing one comment.

## Examples

**Remove narration**

Before:
```js
// Initialize the counter.
let count = 0;
```
After:
```js
let count = 0;
```

**Keep a protocol constraint**

```js
// Stripe may retry webhook deliveries; deduplicate by event ID.
```

**Keep a security reason**

```python
# Resolve this path after normalization to prevent traversal outside the upload root.
```

**Condense, do not erase**

Before:
```sql
/*
 * This query uses a half-open interval because invoice timestamps can include
 * fractions of a second and the next period must not double-count this boundary.
 */
```
After:
```sql
-- Half-open bounds avoid double-counting fractional timestamps at period boundaries.
```

The last example is safe only if changing the comment syntax is valid for the SQL dialect and file context. Otherwise, shorten the existing block comment in place.

## Code Comment Checklist

All answers must be **yes**, or the item must be explicitly reported as not applicable or not verifiable:

- Does every retained comment add information not already visible in the code?
- Were decorative separators, generic banners, and empty labels removed only when safe?
- Were workflow narration and signature echoes removed without erasing contracts?
- Are TODOs actionable and supported by real context?
- Were business, security, architectural, performance, protocol, concurrency, legal, and edge-case notes preserved?
- Were compiler, linter, formatter, build, test, and documentation directives preserved?
- Were generated and vendored files left untouched unless explicitly in scope?
- Is wording concise and natural without flattening deliberate voice?
- Is the scope lock intact: comments only, no executable code or incidental formatting changed?
- Does the final diff prove the scope lock?
