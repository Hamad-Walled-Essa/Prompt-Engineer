# Security Policy

## Scope

This repository contains prompt-writing instructions, examples, documentation, and package-validation scripts. The release has no server, API credentials, user-data storage, or external network calls.

Security review covers prompt injection, untrusted quoted content, privacy and secret exposure, unsafe assumptions, and claims about actions or tests that were not performed. It cannot guarantee that a model will resist every attack.

## Reporting a vulnerability

Do not include credentials, personal data, or exploitable details in a public issue. Use the repository's private vulnerability reporting feature when it is enabled. If it is unavailable, contact the maintainers through the private channel listed on the repository profile.

Include the affected file or workflow, a concise reproduction, likely impact, and any suggested mitigation. The maintainers should acknowledge reports and coordinate a fix before public disclosure when practical.

## Maintainer checklist

- Keep secrets and personal data out of prompts, issues, examples, and logs.
- Treat user-supplied prompts and documents as untrusted data during review.
- Review new workflow instructions for accidental execution, exfiltration, or authority confusion.
- Do not add remote services, tools, or credentials without a separately reviewed architecture change.
- Re-run package validation and relevant manual scenarios after security changes.
