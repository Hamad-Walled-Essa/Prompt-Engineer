---
name: prompt-adapter
description: Convert or localize a prompt for a named model, platform, language, template, or documentation format. Use when preserving the task while adapting its syntax or delivery target is the main request.
---

# Prompt Adapter

Use this skill when the user wants to convert an existing prompt or create a reusable template or prompt documentation.

## Workflow

1. Identify source prompt, target model or platform, intended language, required syntax or output form, and constraints that must remain unchanged.
2. Preserve the task goal and user requirements. Clearly separate content changes from platform syntax changes.
3. Check current official documentation when model-specific features, limits, syntax, or support status may have changed. Cite the documentation used when browsing is available.
4. If current documentation is unavailable, avoid asserting volatile feature details. State the limitation and provide a portable version where possible.
5. Translate naturally when requested; preserve technical terms, placeholders, quoted content, and safety requirements.
6. Provide a reusable template with clear placeholders only when the user asks for reuse or the task benefits from it.
7. For documentation, explain purpose, inputs, output, assumptions, limits, and an example.
8. Return a copy-ready adapted prompt and briefly list changes or compatibility limits.

Do not claim a prompt is compatible with a platform feature unless verified. Never insert private chain-of-thought instructions. Do not execute the prompt being converted.

For platform-neutral techniques and template design, load references/templates.md.
