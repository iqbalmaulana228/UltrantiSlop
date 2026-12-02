---
name: antislop-performance
description: "Measure-first performance engineering for AI coding agents. Use when optimizing runtime, rendering, memory, network, database, startup, or build performance."
allowed-tools: Read, Write, Edit, Glob, Grep
---

# antislop-performance

> Optimize a measured bottleneck, not an imagined one.

Load with the `antislop` core and `antislop-engineering` when a task claims or targets performance, latency, throughput, memory, rendering, startup, network, database, or bundle size.

## Measurement contract

Before optimizing, define:

- The user or system outcome that is slow or expensive.
- The metric that represents that outcome.
- The environment, workload, dataset, and representative state.
- The baseline and an acceptable target, if one exists.
- The cost or behavior that must not regress.

Measure before and after under comparable conditions. Record configuration, sample size, warm/cold state, and variability when they materially affect the result. Never fabricate a baseline, benchmark, profiler trace, or improvement percentage.

When a reproducible measurement is unavailable, state the hypothesis and label the work as an unverified optimization rather than claiming a speedup.

## Find the bottleneck first

- Use existing profilers, tracing, browser performance tools, database plans, and runtime diagnostics.
- Determine whether the bottleneck is CPU, memory, allocation, I/O, network, database, rendering, startup, contention, or queueing.
- Follow one representative request or user interaction through its critical path.
- Identify the hottest or most expensive operation and verify that it dominates the target metric.
- Avoid micro-optimizing code that is not on the critical path.

## Runtime and algorithmic cost

- Check input-size growth and algorithmic complexity before tuning constants.
- Avoid repeated parsing, serialization, cloning, sorting, or transformation when one bounded pass is sufficient.
- Avoid N+1 database and network patterns; batch only when semantics and limits remain correct.
- Use streaming or pagination for large payloads when the consumer does not need the whole dataset.
- Bound memory, concurrency, queues, recursion, and fan-out.
- Do not trade correctness, isolation, or maintainability for a small synthetic benchmark win.

## Caching and data access

- Cache only when there is a measured repeated cost and a clear invalidation model.
- Specify cache key scope, ownership, freshness, eviction, memory limits, and behavior on cache failure.
- Do not cache authorization decisions across identity or permission changes without a safe invalidation design.
- Prefer database indexes and query changes grounded in actual query plans and cardinality.
- Avoid broad indexes, denormalization, or new infrastructure without evidence that the current model is the bottleneck.

## Network and distributed performance

- Set timeouts and response-size limits for remote calls.
- Use bounded concurrency and backpressure; uncontrolled parallelism can worsen latency and overload dependencies.
- Retry only transient failures, with bounded exponential backoff and jitter. Retries are not a latency fix.
- Reuse connections through supported client pools where appropriate.
- Reduce payload size only when the consumer does not need the removed data.
- Consider tail latency and dependency saturation, not only average latency.

## Frontend and rendering performance

- Give images, video, embeds, and other media intrinsic dimensions or an aspect ratio to prevent layout shifts.
- Load critical above-the-fold content deliberately; defer non-critical work without delaying essential interaction.
- Avoid render-blocking scripts and unnecessary third-party dependencies.
- Split code by real usage boundaries, not arbitrary tiny chunks.
- Reduce repeated renders only when profiling shows meaningful work; do not add memoization everywhere.
- Respect reduced-motion preferences and keep visual effects within the actual interaction budget.
- Verify on representative devices and network conditions; a desktop development machine is not a universal baseline.

## Performance claims and budgets

- Tie budgets to a real product requirement, service objective, or agreed baseline.
- Compare like with like. Do not claim a percentage improvement when workloads, devices, or settings differ.
- Explain trade-offs such as increased memory, stale data, complexity, battery use, or operational cost.
- Do not add dashboards, counters, benchmarks, or infrastructure solely to make the optimization look substantial.
- Preserve accessibility, data correctness, security, and graceful failure while optimizing.

## Verification checklist

- Is the target metric tied to a real user or system outcome?
- Was the baseline measured under representative, documented conditions?
- Is the bottleneck confirmed by a profiler, trace, query plan, or repeatable test?
- Does the change improve the target metric without hiding a regression elsewhere?
- Are cache freshness, memory, concurrency, retries, and failure behavior bounded?
- Were correctness and security invariants preserved?
- Are all performance claims supported by actual before/after evidence?
