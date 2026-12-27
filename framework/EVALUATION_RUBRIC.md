# Evaluation rubric: F, N and E scores

Written on 2026-11-21 (UTC+8) from the scoring rules developed for the grapevine example in [examples/vitis/RANKING.md](../examples/vitis/RANKING.md). [中文](EVALUATION_RUBRIC.zh.md)

A direction is scored only once its [gap audit](../templates/GAP_AUDIT_TEMPLATE.md) has been completed. All scores are assigned on a single date and then frozen, and any subsequent revision must be logged in the adjustment register.

## Three axes, each scored 1 to 3

Feasibility (F) assesses whether a direction can be carried out with public data now. A score of 3 means all inputs are public and their accessions have been checked through archive APIs. A score of 2 means the inputs are public, but some require manual curation, are only partly suitable (for example, gapped assemblies or calibration data from a single sample), or carry accessions that have not yet been verified. A score of 1 means the work depends on data that may not be public, such as phenotypes, recorded sex, or documented dates. Feasibility is evaluated on the main paper of each direction; inputs needed only for a follow-up paper are noted in the paper split.

Novelty (N) is scored after the literature checks are complete. A score of 3 means no corresponding study was found in the species, 2 means the problem is partly covered with a clear narrower gap remaining, and 1 means it is mostly covered with only a small or technical gap left. Novelty is judged strictly within the target species; a precedent in another species does not lower the score.

Effort (E) is oriented so that higher values indicate less effort. Each direction gives an estimated effort range, and the upper end of that range sets the score.

| Upper end of the estimated effort | E | Tier |
|---|---|---|
| 6 weeks or less for one person | 3 | Quick |
| more than 6 weeks, up to 4 months | 2 | Medium |
| more than 4 months, or a step with a stated high risk of having to start again (calibration, GPU training) | 1 | Large |

## Order

Directions are ranked from highest to lowest by the sum F + N + E rather than the product. Ties are broken in three steps: (a) lower E first, placing the direction with higher F + N ahead of the faster one; (b) higher N; and (c) a fixed prior ordering stored in its own column so that the order can be verified.

## Independent second scoring

1. A second scorer evaluates every direction on the same three axes before viewing the initial scores.
2. For each direction, the second scorer reads only the gap statement, datasets, and analysis steps, without seeing the effort estimates.
3. Inter-rater agreement is reported per axis using both exact agreement and quadratic-weighted kappa. Because kappa becomes sensitive to a small number of directions when most scores cluster at 2, it is reported for reference only.
4. Each discrepancy is either adopted or retained as originally scored, with the rationale documented. Every adopted change is recorded in the adjustment register.

## Adjustment register

Each score change made after the freeze date is logged as a single row:

| Date | Direction | Axis | Old | New | Reason | Results seen? |
|---|---|---|---|---|---|---|

The "Results seen?" column records whether any analysis output for that direction existed or had been inspected at the time of the change.

## Downgrading and leaving out

Downgrade a direction by retaining its folder while gating execution on a stated condition when its core question is already addressed and the remaining gap relies on scarce data, or when a hard prerequisite such as a public phenotype inventory has not passed.

Leave out a direction when an opened literature record already covers it or when public sample sizes cannot support the analysis. Record every omitted direction alongside the covering publications in the species not-kept list (for grapevine, [examples/vitis/NOT_KEPT.md](../examples/vitis/NOT_KEPT.md)).

Any proposal to merge, downgrade, or leave out a direction stays marked [to confirm] until the maintainer decides, and frozen scores remain unchanged until then.
