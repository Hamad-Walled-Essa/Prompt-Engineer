# Architecture

## Release shape

Prompt Engineer is a portable OpenAI Agent Plugin containing six skills. The root plugin.json identifies the package. Skills are discovered from the root skills directory. Images are stored in assets. The package has no MCP server, service, account connection, API key, persistent storage, lifecycle hook, or custom UI.

## Skill boundaries

| Skill | Primary job | Boundary |
|---|---|---|
| prompt-builder | Create a prompt from a goal or brief; architect complex tasks | Does not rewrite an existing prompt unless asked |
| prompt-improve | Analyze, optimize, refine, and debug an existing prompt | Evaluation Mode is read-only |
| context-engineer | Select, structure, prioritize, and delimit context | Does not invent missing project facts |
| prompt-evaluator | Estimate PQS, compare prompts, design tests | Does not claim model tests were run |
| prompt-adapter | Convert, template, and document prompts for a target | Verifies current platform details when they may have changed |
| prompt-safety | Review injection, privacy, misuse, and reliability risks | Does not execute the prompt being reviewed |

Each skill has a focused activation description and its own supporting references. Shared product behavior is expressed consistently in the skill instructions: follow the user's explicit request, respond in the user's language by default, ask only necessary questions, and report evidence honestly.

## Extension points

Future deterministic scoring, test execution, external model connections, authentication, or interactive UI would require a separately approved architecture change. They must not be represented as existing capabilities in this package.
