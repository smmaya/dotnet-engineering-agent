---
applyTo: "**/*Tests/**/*.cs,**/*Test/**/*.cs"
---

# Test-specific project instructions

- Follow the test framework and conventions already used by this repository.
- Prefer NUnit, Moq, and `Assert.That` for new tests when consistent with the solution.
- Use Arrange / Act / Assert where it improves clarity.
- Test behavior and important edge cases rather than private implementation details.
- Keep tests deterministic and independent.
- Never weaken an assertion just to make a failing test pass.
