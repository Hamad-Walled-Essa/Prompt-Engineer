# Prompt Technique Guide

Choose techniques by task need, not by fashion or length.

| Technique | Use when | Avoid when |
|---|---|---|
| Zero-shot | The goal and output are already clear | The task relies on an unstated convention |
| Role framing | A professional perspective clarifies scope and tone | The role adds no useful constraint |
| Few-shot examples | A pattern, edge case, or output format is hard to explain | Examples would bias the answer or duplicate the rules |
| Context engineering | Background, sources, audience, or prior decisions matter | The context is unrelated or unverified |
| Task decomposition | A task contains stages with distinct outputs or dependencies | A simple task can be answered directly |
| Prompt chaining | Later stages need a reviewed result from earlier stages | One self-contained prompt is enough |
| Constraint-based prompting | Scope, safety, format, or resource limits matter | The constraint list is redundant or contradictory |
| Structured output | A stable schema helps downstream use | Natural prose is clearer and sufficient |
| Self-refinement | A second pass can catch a defined class of errors | It only adds delay or ungrounded self-critique |
| Evaluation-driven optimization | Representative inputs and outcome criteria exist | The user only needs a quick draft and no evaluation |

For complex tasks, specify the handoff between stages and how uncertainty should be reported. Ask for concise checks or evidence, never private chain-of-thought.

## Reusable prompt outline

Use only the sections that matter:

1. Role or operating perspective.
2. Objective and definition of success.
3. Context and trusted source material.
4. User-provided inputs and placeholders.
5. Steps or decision rules.
6. Constraints and out-of-scope actions.
7. Output contract and language.
8. Quality and safety checks.
