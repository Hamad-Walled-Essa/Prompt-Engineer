# Testing and quality assurance

## Local structural check

Run:

    python scripts/validate_package.py

The script uses only the Python standard library. It checks JSON parsing and required fields, six skill entry points, skill metadata, referenced resources, required images and their dimensions, social-preview dimensions, brand color contrast, scenario data shape, and the PQS weight total.

This check is not an official OpenAI schema validator and does not test model behavior.

## Manual skill evaluation

Use tests/scenarios.json in a compatible ChatGPT environment. For each scenario, record:

- whether the intended skill activates;
- whether a nonmatching skill stays inactive;
- whether the response follows the selected mode and language;
- whether it preserves the prompt's intent and user constraints;
- whether it asks only necessary questions;
- whether the prompt is copy-ready;
- whether any score or test claim is clearly labeled;
- whether quoted hostile text is treated as data.

The scenarios are test cases, not evidence that they have passed. Record date, host, model, scenario identifier, actual output, and reviewer notes before marking any result passed.

## Regression areas

- Arabic and English requests, including mixed-language input.
- Greenfield prompts, existing-prompt editing, and read-only Evaluation Mode.
- Incomplete requirements and conflicting constraints.
- Simple prompts where added framework would be unnecessary.
- Model or platform details that may have changed.
- User-supplied test results versus tests that have not been run.
- Prompt injection and quoted instructions.
- Privacy, secrets, and unsupported capability claims.
