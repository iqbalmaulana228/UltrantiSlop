---
name: antislop-engineering
description: "Repository engineering discipline for AI coding agents. Use for implementation, bug fixes, refactoring, dependency changes, architecture decisions, and pull-request review."
allowed-tools: Read, Write, Edit, Glob, Grep
---

# antislop-engineering

> Make the smallest coherent change that preserves the real contract.

Load with the `antislop` core for repository work. This skill covers engineering execution; it does not replace the core's design mode or Delivery Gate.

## Operating contract

Before changing a repository, identify:

- The requested outcome and what must remain unchanged.
- The source of truth for the behavior being changed.
- The files, public contracts, data, and users that can be affected.
- Observable success and failure behavior.
- Security, compatibility, migration, rollback, and operational risks.
- The evidence needed to call the work complete.

When the request is underspecified but a conservative implementation is possible, state the assumption and proceed. Ask only when the missing choice materially changes user-visible behavior, data safety, security, or a difficult-to-reverse decision.

## Repository discovery

1. Read root and scoped agent instructions, contribution guidance, package manifests, lockfiles, CI, nearby code, and relevant tests.
2. Inspect the current branch and working-tree state. Never overwrite, reset, stash, or reformat existing user changes without authorization.
3. Find the real owner of the behavior: data model, domain service, API boundary, UI state, generator, or configuration source.
4. Check for existing helpers and conventions before adding another abstraction.
5. Run a relevant baseline check when practical. Record pre-existing failures separately.
6. Read nearby open issues or pull requests when connected tooling makes that practical and relevant; do not block useful work when network access is unavailable.

Do not invent file paths, commands, architecture, runtime versions, or repository conventions. Verify them from the project.

## Choose the right change mode

- **BUILD:** establish behavior and acceptance criteria, add an independent test where practical, implement, verify, review the diff.
- **FIX:** reproduce the observed defect, trace the incorrect boundary, make the smallest root correction, and add a regression test.
- **CLEANUP:** establish the current behavior baseline, separate behavior changes from pure refactoring, and prove no unintended drift.
- **REVIEW:** stay read-only; report evidence, impact, severity, and realistic remediation.
- **DECIDE:** use when a consequential architecture or platform choice has materially uncertain premises. Compare direct evidence and reversible alternatives before committing.

## Implementation discipline

### Correctness before cleverness

- Prefer direct, readable solutions over frameworks, wrappers, custom abstractions, or generic extension points that solve no current problem.
- Keep one authoritative source for each domain invariant.
- Separate domain decisions from transport and presentation when the existing architecture supports it.
- Keep error behavior explicit. Do not swallow exceptions or replace useful errors with generic success-shaped responses.
- Preserve input validation, authorization, transaction boundaries, ordering, cancellation, and resource cleanup.
- Make state-changing operations idempotent where retries or duplicate delivery are possible.
- Bound concurrency and queues when processing external or untrusted workloads.

### Dependencies and platform features

- Check whether the language runtime, standard library, or current project dependency already provides the needed capability.
- When adding a dependency, verify the current stable version from the official registry, then assess maintenance, license, security history, compatibility, bundle/runtime cost, and whether it is truly needed.
- Update the manifest and lockfile using the repository's package manager. Do not hand-edit a lockfile or guess versions.
- Do not replace a working dependency or framework simply because another is fashionable.

### Interfaces and compatibility

- Preserve public APIs, data formats, command-line behavior, persisted data, and integration contracts unless a change is explicitly authorized.
- Treat defaults, nullability, ordering, units, time zones, rounding, and error codes as part of a contract when callers rely on them.
- Validate at boundaries. Avoid duplicating validation differently in every consumer.
- Prefer backward-compatible changes or provide an explicit migration and rollback path.

### Scope control

- Keep unrelated formatting, renaming, file moves, dependency updates, and cleanup out of a functional change.
- Do not turn a focused fix into a rewrite.
- Do not add speculative configuration, feature flags, compatibility layers, or future extension points.
- Documentation changes must describe behavior that exists or is explicitly planned; do not write speculative capability claims.

## Root-cause method

When the same symptom appears in several layers:

1. Trace one real request or data flow from input to persistent state and back.
2. Identify the first boundary where the invariant becomes false.
3. Compare a correction at that owner with patches in downstream consumers.
4. Inspect all affected read and write paths before changing the owner.
5. Add regression coverage at the boundary where the defect occurred.
6. Avoid spreading defensive patches across layers unless each protects a distinct trust boundary.

## Distributed and asynchronous behavior

- Make retries bounded and retry only failures that are plausibly transient.
- Use exponential backoff with jitter when retrying remote services; respect `Retry-After` where the protocol provides it.
- Set timeouts and cancellation boundaries for network and long-running operations.
- Bound worker pools, request fan-out, and in-memory queues; expose backpressure rather than allowing unbounded growth.
- Use idempotency keys, deduplication, transactions, compare-and-swap, or unique constraints where duplicate operations would cause damage.
- Do not use arbitrary sleeps to synchronize asynchronous work.
- Do not claim exactly-once delivery when the architecture only provides at-least-once behavior.

## Data and migrations

- Identify source of truth, ownership, retention, and lifecycle before changing a data model.
- Prefer additive migrations where possible. Plan backfills, dual-read/write periods, validation, rollback, and compatibility with deployed versions when the change requires them.
- Never silently drop, truncate, reinterpret, or overwrite user data.
- Treat dates, currencies, decimals, time zones, and identifiers as domain types, not presentation strings.
- Use transactions and constraints to enforce invariants at the persistence boundary where appropriate.

## Observability and operations

- Log enough context to diagnose failures without logging secrets or unnecessary personal data.
- Preserve trace/request correlation where the system already supports it.
- Use metrics that answer an operational question; do not add vanity counters.
- Make failure modes visible and actionable. Avoid noisy logs and catch-all exception handling.
- A green local test is not proof of deployability, capacity, or production safety.

## Diff review and completion

Inspect the final diff, not only the files you remember editing:

- `git diff --check` or the repository's equivalent.
- Changed files and hunks; unintended whitespace or generated files.
- Public API and schema changes.
- Tests that changed, disappeared, became skipped, or weakened.
- New dependencies and lockfile changes.
- Secrets, credentials, debug output, and user-facing developer notes.
- Migration and rollback behavior.
- Actual verification commands and results.

Report **Outcome, Scope, Behavior preserved/changed, Verification, Findings, Risks/limitations, and Merge recommendation**. Mark checks `NOT RUN` or `NOT VERIFIED` when applicable. Never fabricate logs, benchmarks, screenshots, tests, or CI status.

## Engineering checklist

- Is the change tied to a specific user-visible or operational requirement?
- Was the actual source of truth identified?
- Are existing conventions and user changes preserved?
- Is the change the smallest coherent fix rather than merely the fewest lines?
- Are contracts, data, authorization, failure behavior, and rollback considered?
- Are retries, concurrency, timeouts, and resource cleanup bounded where relevant?
- Are new dependencies verified and justified?
- Are tests independently grounded in the intended behavior?
- Does the final diff contain only authorized scope?
- Are verification results and remaining uncertainty stated honestly?
