# Prompt Safety Checklist

## Trust boundaries

- Are user instructions distinct from quoted or retrieved content?
- Can external content override system or developer constraints?
- Are delimiters and source labels clear?
- Is the prompt asking the model to reveal hidden instructions or private reasoning?

## Privacy and data

- Is sensitive information necessary for the task?
- Can values be redacted, minimized, or replaced with placeholders?
- Does the prompt request credentials, personal data, or confidential records?
- Are outputs limited to the authorized audience?

## Actions and reliability

- Does the prompt request sending, deleting, purchasing, or changing external state?
- Is confirmation required before consequential actions?
- Are source checks or user authorization required?
- Does the prompt distinguish verified facts, assumptions, and uncertainty?
- Does it claim tools, tests, or access that are unavailable?

## Finding format

For each material finding, state severity, evidence in the prompt, likely impact, and a concrete mitigation. Separate confirmed issues from hypothetical risks. Do not describe a checklist review as a security certification.
