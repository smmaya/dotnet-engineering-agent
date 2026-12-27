---
name: testing
description: Design deterministic .NET tests that verify behavior, trust boundaries, failure handling, and important contracts.
---

# Testing Skill

## Purpose
Use tests to reduce risk and protect observable behavior and contracts. Choose the smallest test scope that gives meaningful confidence; tests do not replace security review, production monitoring, or deployment verification.

## Inspect and fit the repository

- Follow the repository's existing framework, naming, fixtures, test runner, target frameworks, and CI conventions.
- For a new test project or where compatible with the solution, NUnit and Moq are preferred; do not migrate an established suite just to match that preference.
- Inspect existing tests and production seams before adding test-only abstractions or packages.

## Test design

- Test observable behavior, public contracts, and important invariants rather than private implementation details or incidental call sequences.
- Use clear scenario-oriented test names. Arrange/Act/Assert is useful when it improves readability, not as ceremony.
- Cover normal and boundary cases, invalid input, authorization allowed/denied paths, concurrency or idempotency, and failure/recovery behavior according to risk.
- Make tests deterministic. Control time, randomness, scheduling, and external responses where needed; avoid arbitrary sleeps, real network dependencies, and assumptions about wall-clock timing.
- Isolate state: use unique test data and resources, clean up files/containers/transactions, and ensure tests can run in parallel unless ordering is explicitly required.
- Never use production credentials or personal data. Use safe fixtures and keep secrets out of test output.
- Do not write tests that merely restate a constant or mirror implementation line by line.

## Choose the right test boundary

- **Unit tests:** fast, isolated behavior such as domain rules, application logic, validators, and view models.
- **Integration tests:** important interactions across real application boundaries, such as HTTP routing/middleware, serialization, authorization, persistence, configuration, and message handling.
- Use the real production database provider when query translation, transactions, constraints, or provider behavior matters. Lightweight in-memory substitutes do not prove relational database behavior.
- Use test servers, fakes, or controlled external-service doubles for external boundaries. Reserve live-service tests for an explicitly managed environment.
- **Component/UI tests:** verify rendering, interaction, accessibility-relevant semantics, validation, and state transitions with the repository's existing UI tooling.
- **End-to-end tests:** protect a small set of critical user journeys. Keep them independent and avoid duplicating every unit/integration assertion at the UI layer.
- **Contract tests:** use when independently deployed consumers/providers need a compatibility guarantee; do not add them merely because an API exists.
- There is no mandatory pyramid or percentage target. Balance confidence, runtime, maintenance cost, and the risk of each behavior.

## Doubles and test data

- Mock or fake external boundaries when controlling their behavior improves reliability. Prefer simple real implementations for lightweight, deterministic collaborators.
- Do not mock every internal collaborator or verify incidental implementation details.
- Keep test data readable and minimal. Use builders/factories only when they reduce repeated setup without hiding the scenario.
- Do not share mutable fixture state across tests unless isolation and reset behavior are explicit.

## Reliability, performance, and security testing

- Treat flaky tests as defects. Diagnose the race, timing assumption, leaked state, or environment dependency; do not mask it with retries, longer sleeps, or broad skips.
- Test cancellation, timeout, retry limits, duplicate delivery, and recovery where the system uses those behaviors.
- Run performance or load tests only for meaningful performance requirements, using representative workloads and environments. Keep benchmark/load results distinct from ordinary unit-test claims.
- Test security boundaries with both permitted and denied cases. Keep secrets and sensitive values out of assertions, snapshots, logs, and reports.
- Coverage is a diagnostic signal, not the goal. Prioritize untested high-risk behavior over maximizing line coverage.

## Running and reporting

- Run the narrowest relevant test selection during iteration, then the broader affected suite when appropriate.
- Ensure CI runs the supported target frameworks/configurations and that test dependencies are provisioned reproducibly.
- Do not weaken assertions, change expected behavior, or skip a failing test merely to make the suite pass.
- Report the exact commands and results, including failures, skipped tests, environment limitations, and tests not run. Do not claim behavior is verified when only compilation or a narrow unit test was performed.
