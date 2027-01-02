# Status: Protein-structure-aware constraint on coding variation in grapevine

> **Novelty audit (2027-01-02).** Open. Grapevine load studies measure deleterious variants without protein structure. The Nature Communications 2025 study of reproductive systems ([10.1038/s41467-025-56817-7](https://doi.org/10.1038/s41467-025-56817-7)) compares deleterious and structural burdens among crossing, selfing and cloning, and the Vitis arizonica study (New Phytologist 2025, [10.1111/nph.70238](https://doi.org/10.1111/nph.70238)) estimates mutational load across a species range. Neither abstract uses predicted protein structures. A structure-aware study of natural variation exists in yeast and across eukaryotes (bioRxiv 2025, [10.64898/2025.12.19.695599](https://doi.org/10.64898/2025.12.19.695599)). No proteome-wide structural constraint analysis in grapevine was found.
> **新颖性审查（2027-01-02）。** 开放。葡萄的负荷研究在不使用蛋白质结构的情况下衡量有害变异：Nature Communications 2025 关于繁殖方式的研究（[10.1038/s41467-025-56817-7](https://doi.org/10.1038/s41467-025-56817-7)）比较杂交、自交和无性繁殖下的有害负荷和结构变异负荷，Vitis arizonica 的研究（New Phytologist 2025，[10.1111/nph.70238](https://doi.org/10.1111/nph.70238)）估计物种分布范围内的突变负荷。两篇摘要都没有使用预测的蛋白质结构。基于结构的自然变异研究见于酵母和跨真核生物的比较（bioRxiv 2025，[10.64898/2025.12.19.695599](https://doi.org/10.64898/2025.12.19.695599)）。没有找到葡萄全蛋白质组的结构约束分析。

**Status: Not started** (opened 2026-12-28, UTC+8; no computation has been started). Plan: [README.md](README.md). Entry file: [START_HERE.md](../../../../START_HERE.md).

## Where it stands

The plan, input manifest, gates and stop rules are written. Gate thresholds are in draft until they are locked in a preregistration.

## Next steps

1. Copy the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md) into a new working directory and place this folder's manifest, gates and stop rules under `config/`.
2. Rerun the literature overlap search.
3. Fill in and lock `PREREGISTRATION.md`, then run `scripts/00_preflight.sh`.

## Open items

- Size of the ColabFold target set and available GPU time. [to confirm]

## Dependencies

- [project 08](../08-harmonised-sample-panel/README.md)
- [project 28](../28-hq-genome-inclusion-panels/README.md)
