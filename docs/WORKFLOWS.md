# Workflows and user experience

## Shared decision flow

1. Identify whether the user wants creation, improvement, context design, evaluation, adaptation, or a safety review.
2. Respect an explicitly selected mode. If no mode is named, use Auto.
3. Detect the input language and use it by default. Use the requested final-prompt language when one is specified.
4. Extract the goal, audience, task, inputs, constraints, target, output contract, and success criteria that are present.
5. Ask a concise clarification only when a missing fact would materially change the prompt. Ask no more than three questions in one round.
6. Choose the simplest technique that satisfies the task.
7. Draft or review the prompt, check for contradictions, unsupported assumptions, and security concerns.
8. Return the requested artifact in a copy-ready form and briefly explain material changes.
9. If scoring is appropriate, label PQS as an estimate. If testing is requested but unavailable, provide a test plan and say it was not run.

## Modes

- Auto: select the focused skill and the lightest adequate workflow.
- Quick: minimize questions and explanation; keep the prompt complete enough to use.
- Professional: check requirements, context, output structure, and likely edge cases.
- Expert: allow explicit choice of decomposition, few-shot examples, structured outputs, and evaluation design when useful.
- Evaluation: diagnose and score without changing the submitted prompt.

## Technique selection

Use zero-shot for clear, simple tasks. Add examples only when they resolve a concrete format or edge-case ambiguity. Use task decomposition or prompt chaining when stages have distinct inputs or outputs. Use structured output when downstream use depends on a stable shape. Do not add roles, long checklists, or multi-stage reasoning by default.

Never ask for private chain-of-thought. When useful, request a concise rationale, assumptions, citations, verification results, or a short checklist instead.
