# PQS Rubric

PQS is an estimate from visible prompt text. Use data/pqs-rubric.json as the machine-readable source of truth.

## Formula

For each applicable criterion, choose an evidence-based score S from 0 to 5. Multiply its weight W by S divided by 5, then sum the results. If a criterion is truly not applicable, omit it, proportionally normalize the remaining weights to 100, and disclose that choice.

## Weights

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

## Scale

| Score | Anchor |
|---:|---|
| 0 | Absent, contradictory, or materially unsafe |
| 1 | Very weak; most of the criterion is missing |
| 2 | Materially incomplete; important details must be inferred |
| 3 | Adequate with limited ambiguity |
| 4 | Strong and mostly testable |
| 5 | Explicit, coherent, and testable |

## Bands

| Total | Label |
|---:|---|
| 0–39 | Incomplete |
| 40–59 | Major gaps |
| 60–74 | Usable with gaps |
| 75–89 | Strong specification |
| 90–100 | Clear and test-ready specification |

## Response format

Include the estimate disclaimer, total and band, criterion scores with evidence, strengths, gaps, recommendations, and a separate safety flag when applicable. Do not describe a rubric score as an execution result.
