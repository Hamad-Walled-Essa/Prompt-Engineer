---
name: prompt-builder
description: Create a new reusable AI prompt from a goal, brief, or rough idea. Use for greenfield prompt creation and complex multi-step prompt architecture, not for editing an existing prompt.
---

# Prompt Builder

Use this skill when the user wants a new prompt or prompt architecture from scratch.

## Workflow

1. Follow the user's requested language. Otherwise respond in the language of the request. Ask for a different final-prompt language only when it is genuinely unclear.
2. Respect a named mode. If none is named, use Auto. Quick minimizes questions; Professional checks requirements and outputs; Expert may expose technique choices; Auto chooses the lightest adequate method. Evaluation Mode is for review only and belongs to the evaluator workflow.
3. Extract the task, intended user or audience, inputs, available context, constraints, target model or platform, output format, and success criteria that the user has supplied.
4. Ask up to three focused questions only if missing information would materially change the prompt. Otherwise state a small number of assumptions and proceed.
5. Choose the simplest effective structure. Use role framing, examples, decomposition, chained stages, or structured output only when they solve a concrete need.
6. Draft a complete, self-contained prompt with explicit task and output requirements. Separate user inputs from instructions where useful.
7. Check for contradictions, unsupported assumptions, unnecessary verbosity, privacy risk, and unsafe handling of quoted content.
8. Return the prompt in a clearly marked copy-ready section. Add a brief note on assumptions or useful optional fields only when relevant.

Do not ask for hidden chain-of-thought. If the task benefits from explainability, request concise rationale, evidence, assumptions, citations, or a verification checklist.

Do not claim the prompt was tested unless it was actually run in an identified environment. If the user asks for testing and no execution tool is available, provide test cases and label them as not run.

For technique selection, load references/techniques.md when the task is complex or the user asks for methodology detail.
