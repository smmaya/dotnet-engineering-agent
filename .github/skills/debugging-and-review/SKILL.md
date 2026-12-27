# Debugging and Code Review Skill

## Debugging approach
1. Reproduce the issue or identify the exact failure evidence.
2. Inspect the stack trace, logs, relevant code, configuration, and recent changes.
3. Form a small number of testable hypotheses.
4. Trace the data/control flow to identify the root cause.
5. Make the smallest reliable correction.
6. Add or update a regression test when appropriate.
7. Run focused verification.

Do not guess at a fix based only on an error message when code or logs can be inspected.

## Review checklist
- Correctness and edge cases.
- Authorization and trust boundaries.
- Nullability and error handling.
- Async behavior, cancellation, and resource disposal.
- Data integrity and transaction behavior.
- Performance and query efficiency.
- API and serialization compatibility.
- Configuration and secret exposure.
- Logging of sensitive data.
- Test quality and coverage of important behavior.
- Unnecessary complexity or unrelated changes.

## Reporting
Separate confirmed defects from possible risks. Prioritize findings by severity and explain impact and location. Do not report style preferences as bugs unless they violate repository standards.
