# Prompt Engineer

A bilingual, open-source skill package for creating, improving, evaluating, adapting, and securing prompts. It is packaged as a portable OpenAI Agent Plugin with skills only. It has no backend, external service connection, or runtime dependencies.

## What it does

- Creates a reusable prompt from a goal, rough brief, or structured requirements.
- Analyzes, improves, refines, or debugs an existing prompt while preserving its intent.
- Designs context packs and separates trusted instructions from quoted or untrusted material.
- Estimates prompt quality with a transparent 0–100 Prompt Quality Score (PQS).
- Compares prompt versions and designs test cases without claiming tests were run.
- Adapts prompts, templates, and documentation for a requested language or target platform.
- Reviews prompt-specific security and reliability concerns.

The package supports Arabic and English, follows the user's language by default, and accepts a different requested output language. It does not assume a personal profile or hidden preferences.

## Modes

- Auto chooses the smallest workflow that fits the request.
- Quick minimizes questions and returns a concise, copy-ready result.
- Professional checks requirements, context, constraints, and output format.
- Expert exposes advanced choices when they are useful.
- Evaluation reviews without editing the prompt.

## PQS limits

PQS is an estimate produced by a language model from the visible prompt text. The weights and scoring anchors are public in data/pqs-rubric.json and docs/PQS.md. PQS is not a performance benchmark. A higher score does not establish that a model will perform better. This skills-only package cannot execute a prompt against an external model or compute a deterministic benchmark.

When test inputs or model outputs are supplied, the skills can analyze those materials and label the evidence. Otherwise, they can design a test plan and must say it was not run.

## Package contents

- plugin.json: portable Agent Plugin manifest and OpenAI listing metadata.
- skills/: six focused workflows, each with a SKILL.md entry point.
- assets/: the current candidate logo, its variants, brand palette, and GitHub social preview.
- data/pqs-rubric.json: machine-readable PQS weights, scale, and bands.
- docs/: architecture, usage, compatibility, evaluation, testing, branding, and publication guidance.
- tests/: representative activation, language, safety, and edge-case scenarios.
- scripts/: dependency-free static validation and ZIP packaging.
- .github/: issue forms, pull request template, and validation workflow.

## Install and test

1. Review the package and run the local structural checks:

       python scripts/validate_package.py

2. Build an installable ZIP:

       python scripts/package_plugin.py

3. Install or connect the package using the current OpenAI plugin guide. The plugin contains skills only, so it has no MCP endpoint, credentials, or server to configure.

See [OpenAI's current connect and test guide](https://developers.openai.com/plugins/deploy/connect-chatgpt) and [package format](https://developers.openai.com/plugins/build/plugins). The precise interface may change; follow the current official instructions.

## Development checks

The static validator checks the portable manifest, skill metadata, referenced files, image dimensions, brand color contrast, and the PQS weight total. The manual scenarios in tests/scenarios.json require evaluation in a compatible ChatGPT environment; the local validator does not simulate model behavior.

GitHub Actions runs the same static check. No Python packages are required.

## Project status

Version 0.1.0 is the first skills-only release candidate. The logo is included as a candidate asset based on the user's provided palette. Public distribution, verified publisher identity, and final brand approval remain separate release decisions.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), and [docs/TESTING.md](docs/TESTING.md). The main documentation is English, with an Arabic companion at [README.ar.md](README.ar.md).

## License

MIT. See [LICENSE](LICENSE) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
