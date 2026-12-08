# Prompt Quality Score (PQS)

PQS is a model-estimated rubric score from 0 to 100 based on the visible prompt text. The rubric is a transparent diagnostic aid, not a performance benchmark, guarantee, or substitute for running representative tests.

## Formula

For each applicable criterion i, assign a score S from 0 to 5 and use its published weight W:

PQS = sum(W × S / 5)

When a criterion is genuinely not applicable, exclude it and proportionally normalize the remaining weights to 100. Explain any exclusion. Do not mark a relevant missing requirement as not applicable.

## Criteria and weights

| Criterion | Weight |
|---|---:|
| Goal clarity | 12 |
| Context quality | 10 |
| Requirement completeness | 10 |
| Instruction precision | 12 |
| Executability | 12 |
| Output contract | 10 |
| Efficiency | 8 |
| Consistency | 8 |
| Reusability | 8 |
| Safety and reliability | 10 |
| Total | 100 |

The machine-readable source of truth is data/pqs-rubric.json.

## Scoring anchors

- 0: absent, contradictory, or unsafe in a material way.
- 1: very weak; most of the criterion is missing.
- 2: materially incomplete; a user must infer important details.
- 3: adequate; usable with limited ambiguity.
- 4: strong; clear and mostly testable.
- 5: explicit, coherent, and testable for the stated task.

Score only what the prompt supports. Do not reward verbosity by itself. Explain the evidence and the largest gap for each low score.

## Bands

| Score | Label |
|---|---|
| 0–39 | Incomplete |
| 40–59 | Major gaps |
| 60–74 | Usable with gaps |
| 75–89 | Strong specification |
| 90–100 | Clear and test-ready specification |

## Required reporting

For an evaluation, show the total, estimate label, criterion scores, evidence, key strengths, key gaps, and recommended changes. For an optimization comparison, show before and after estimates only when the same rubric is applied to both versions. Explain changed scores and note that a higher estimated PQS does not prove improved model performance.

For a safety concern that could materially change whether the prompt should be used, show a separate safety flag. Do not let a high total mask that flag.

## Evidence labels

- Rubric estimate: judgment from the prompt text alone.
- User-supplied test evidence: results provided by the user, identified as such.
- Test plan: proposed cases not yet executed.
- Executed test: use only when the tool or environment actually ran the case; name the scope and limits.
