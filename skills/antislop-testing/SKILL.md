---
name: antislop-testing
description: "Test quality and regression integrity for AI coding agents. Use when creating or changing tests, fixtures, mocks, snapshots, CI checks, or verification plans."
allowed-tools: Read, Write, Edit, Glob, Grep
---

# antislop-testing

> Tests are evidence about a contract, not decorations around an implementation.

Load with the `antislop` core and `antislop-engineering` whenever the task adds or changes tests, fixtures, mocks, snapshots, test configuration, or CI assertions.

## Test-oracle integrity

A test oracle must be grounded in an independent source: a user requirement, product contract, protocol specification, domain invariant, known regression, or independently verified expected result.

- Do not derive the expected output by copying the implementation's current output.
- Do not change an assertion merely because the implementation fails it.
- Do not delete, skip, xfail, quarantine, weaken, or broadly mock a failing test to get a green run.
- Do not update snapshots blindly. Inspect the diff and establish why the new output is correct.
- A test that asserts the implementation's own assumptions is not independent evidence.
- When a requirement is ambiguous, label the expected behavior as provisional rather than manufacturing certainty.

A test may legitimately change when the authorized behavior contract changes, the old assertion is demonstrably wrong, or a test refactor preserves the same oracle. Record the old contract, new contract, authority, and before/after behavior.

## Test design

### Test the behavior that matters

- Assert externally observable outcomes, state transitions, persisted data, emitted events, user-visible results, and documented errors.
- Avoid coupling every test to private functions, incidental call order, internal component structure, or exact implementation details.
- Use unit tests for pure logic, integration tests for boundaries and persistence, contract tests for APIs and events, and end-to-end tests for high-risk user journeys.
- Test at the layer where the invariant is enforced. A client-only test cannot prove server authorization.

### Cover failure and boundary cases

Choose cases from the actual contract, such as:

- Missing, null, empty, malformed, oversized, and out-of-range inputs.
- Unauthorized identity, wrong resource owner, expired credentials, and invalid state transitions.
- Duplicate delivery, retries, timeouts, cancellation, partial failure, and concurrent updates.
- Date/time boundaries, decimals, rounding, locale, encoding, and ordering.
- Empty, loading, success, and error UI states.
- Migration compatibility and old/new application versions where relevant.

Do not create giant matrices of irrelevant combinations. Every case should protect a requirement or known risk.

### Determinism

- Control time, randomness, network responses, filesystem state, and concurrency at the boundary.
- Use fixed clocks, seeded generators, isolated temporary directories, and explicit test data where they improve reproducibility.
- Do not use arbitrary sleeps to wait for asynchronous behavior. Synchronize on a condition, event, completion signal, or bounded polling with a meaningful timeout.
- Clean up temporary resources and restore modified global state.
- Keep tests independent; test order must not determine success.

### Mocks and fakes

- Mock external systems at stable boundaries, not the domain logic under test.
- Do not mock away the behavior the test claims to prove.
- Prefer a small fake or a real ephemeral service when a mock would make the test tautological.
- Ensure mocks fail loudly when an unexpected call or payload appears if that protects a contract.
- Keep test doubles representative; document important deviations from production behavior.

### Snapshots and fixtures

- Keep fixtures minimal and representative.
- Do not store secrets, personal data, or huge irrelevant blobs in test data.
- Review snapshot changes as product changes, not as formatting chores.
- Avoid brittle snapshots of timestamps, generated IDs, platform-specific paths, or unordered data unless those exact values are part of the contract.

## Regression workflow

1. Inspect existing tests and establish the baseline.
2. Write or identify the expected behavior independently.
3. Reproduce the old defect with a focused failing test when practical.
4. Make the implementation change.
5. Run the focused test, then relevant integration and broader checks.
6. Inspect changed assertions, fixtures, snapshots, and test configuration.
7. Verify that the test would fail for the original defect and pass for the corrected behavior.

When a baseline test already fails, record it before the change and do not attribute it to new work without evidence.

## CI and reporting

- Use the repository's actual CI commands and supported runtime versions.
- Do not relax lint, type-checking, branch protection, coverage, or security checks to accommodate a change.
- Distinguish `PASS`, `FAIL`, `NOT RUN`, and `NOT VERIFIED`.
- Report exact commands, relevant output, baseline differences, and tests that were intentionally not run.
- A green unit suite does not prove that production infrastructure, real identity providers, browser behavior, or external services work.

## Testing checklist

- Is every expected result grounded in an independent contract or source?
- Would the test catch the original defect?
- Are negative, boundary, and failure paths covered according to risk?
- Are tests deterministic and isolated?
- Do mocks preserve the behavior the test intends to prove?
- Were assertions, fixtures, and snapshots changed only for justified contract reasons?
- Were failing tests preserved rather than hidden?
- Are commands and results reported accurately?
