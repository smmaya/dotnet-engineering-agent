# Testing Skill

## Purpose
Create reliable tests that verify behavior and protect important contracts.

## Framework preferences
- Follow the test framework already used by the repository.
- For new projects or when consistent with the solution, prefer NUnit and Moq.
- With NUnit, prefer `Assert.That`.
- Do not migrate an existing test suite just to match this preference.

## Test design
- Use Arrange / Act / Assert when it makes the test clear.
- Test observable behavior, not private implementation details.
- Cover normal cases, boundary conditions, validation, authorization, and failure paths.
- Keep tests deterministic and independent.
- Avoid arbitrary sleeps, shared mutable state, and order-dependent tests.
- Use descriptive test names that explain scenario and expected behavior.

## Test levels
- Unit tests: isolated domain/application logic and view models.
- Integration tests: API endpoints, persistence, serialization, authentication, and external boundaries.
- E2E tests: critical user journeys where the cost is justified.

## Mocking
- Mock external boundaries, not every internal collaborator by default.
- Prefer real lightweight implementations when they make tests clearer.
- Do not verify incidental call order unless it is part of the contract.
- Avoid excessive setup and brittle mocks.

## Quality
- Do not change assertions to make a broken implementation pass.
- Do not add tests that merely mirror implementation line by line.
- Run focused tests first, then broader relevant suites.
- Report skipped, failed, or unexecuted tests honestly.
