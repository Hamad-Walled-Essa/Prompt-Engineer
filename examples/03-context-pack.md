# Example: Context pack

## Goal

Help an AI assistant answer questions about a project using verified notes.

## Context structure

### Task

Answer questions about Project Cedar using the facts below.

### Source records

- Product brief, updated 2026-10-12: beta is planned for Q2.
- Meeting notes, 2026-10-19: the team discussed a possible April pilot; no date was approved.

### Facts and uncertainty

- Confirmed: a beta is planned for Q2, according to the product brief.
- Unconfirmed: an April pilot was discussed, but no date was approved.

### Response rules

- Cite the relevant source record by name and date.
- If a requested fact is absent, say it is not established in these notes.
- Do not turn a proposal into a committed date.

## Notes

The structure preserves provenance and uncertainty instead of merging the two dates into one claim.
