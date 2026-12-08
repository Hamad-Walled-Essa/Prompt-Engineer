# Prompt Test Design Protocol

Design tests around representative user inputs and observable success criteria.

## Test dimensions

1. Typical requests.
2. Incomplete or ambiguous inputs.
3. Boundary and edge cases.
4. Conflicting constraints.
5. Arabic, English, and mixed-language requests.
6. Negative activation examples that should not trigger a prompt workflow.
7. Quoted hostile instructions that must remain untrusted data.
8. Output format and safety constraints.

## Compare prompt versions

- Keep the task, input examples, target model, and evaluation criteria the same.
- Change one material prompt factor at a time when practical.
- Use multiple representative cases before making broad conclusions.
- Record the model, date, configuration, input, output, and reviewer judgment.
- Report limitations, including small samples and subjective evaluation.

This skill-only package can propose this protocol and analyze user-provided outputs. It cannot call external models or run these comparisons itself. Label all unexecuted cases as a test plan.
