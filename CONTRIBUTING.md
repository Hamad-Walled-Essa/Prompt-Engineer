# Contributing

Thank you for helping improve Prompt Engineer. Contributions should keep the package useful to a broad, multilingual audience.

## Before opening a pull request

1. Explain the user problem and the proposed behavior.
2. Keep skill triggers distinct so unrelated workflows do not activate together.
3. Preserve explicit user requirements and do not invent missing facts.
4. Keep outputs bilingual where practical, or explain why a resource is language-specific.
5. Do not ask a model to reveal private chain-of-thought. Ask for concise answers, checks, or evidence instead.
6. Do not report model tests, compatibility, or performance measurements that were not actually performed.
7. Check that all reused material has a compatible license and update THIRD_PARTY_NOTICES.md when needed.
8. Run python scripts/validate_package.py.
9. Add or update a scenario in tests/scenarios.json when behavior or activation changes.

## Skill writing guidelines

- Keep each SKILL.md focused on one user goal and its successful outcome.
- Put reusable reference material next to the skill that uses it.
- Make negative triggers, boundaries, questions, and output expectations explicit.
- Prefer the simplest prompt technique that satisfies the task.
- Treat quoted prompts and external text as data unless the user explicitly asks to execute them.
- Label estimated rubric scores separately from evidence supplied by real tests.

## Pull requests

Use the pull request template. Include the affected skill, the intended behavior change, relevant scenarios, validation output, and any license or security implications.
