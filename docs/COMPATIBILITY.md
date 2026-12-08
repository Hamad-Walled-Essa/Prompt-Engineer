# Compatibility

## Package format

This release uses the portable Agent Plugin format with a root plugin.json and a root skills directory. The current OpenAI documentation describes plugins as packages that can contain skills, MCP servers, or both. A skills-only package is appropriate when reusable instructions and packaged resources are enough.

No legacy ChatGPT Plugins API, Custom GPT configuration, Apps SDK UI, MCP server, or private account integration is included.

## Host behavior

The package targets compatible ChatGPT plugin and skill surfaces. Skill loading, local installation, and directory review are controlled by the host. Static package checks do not prove acceptance by a host or public listing.

Prompt conversion guidance is model- and platform-aware only when the user supplies a target or current authoritative documentation is available. Avoid hard-coding volatile model versions, token limits, or feature claims.

## Official references checked

- Plugin concepts: https://developers.openai.com/plugins/concepts/plugins
- Skill format and testing: https://developers.openai.com/plugins/build/skills
- Portable package structure: https://developers.openai.com/plugins/build/plugins
- Connect and test: https://developers.openai.com/plugins/deploy/connect-chatgpt
- Submission metadata and icons: https://developers.openai.com/plugins/deploy/submission

Checked on 2026-12-08. Re-check the official docs before a public upload because package and directory requirements can change.
