# Status: Context-dependent mutation spectra and methylation-associated mutagenesis in grapevine

> **Novelty audit (2027-01-02).** Open. Searches of grapevine with mutation spectrum, mutation rate, de novo mutation or mutagenesis from 2023 to 2027 returned grapevine clonal-diversity studies, not methylation-associated spectra. The cross-eukaryote study of methylation-associated mutagenesis (PNAS 2026, [10.1073/pnas.2516368123](https://doi.org/10.1073/pnas.2516368123)) covers 108 species; its abstract does not name grapevine, and the full text on PubMed Central contains no mention of Vitis or grape. Wang 2026 (bioRxiv, [10.64898/2026.11.23.768609](https://doi.org/10.64898/2026.11.23.768609)) modelled trinucleotide composition from mutation spectra in 25 plants, without a grapevine-specific methylation test in the abstract.
> **新颖性审查（2027-01-02）。** 开放。2023 年至 2027 年以葡萄加突变谱、突变率、新生突变或诱变检索，得到的是葡萄无性系多样性研究，不是甲基化相关突变谱。跨真核生物的甲基化相关突变研究（PNAS 2026，[10.1073/pnas.2516368123](https://doi.org/10.1073/pnas.2516368123)）覆盖 108 个物种；摘要没有提到葡萄，PubMed Central 上的全文也没有出现 Vitis 或 grape。Wang 2026（bioRxiv，[10.64898/2026.11.23.768609](https://doi.org/10.64898/2026.11.23.768609)）用 25 种植物的突变谱建模三核苷酸组成，摘要中没有针对葡萄的甲基化检验。

**Status: Not started** (opened 2026-12-28, UTC+8; no computation has been started). Plan: [README.md](README.md). Entry file: [START_HERE.md](../../../../START_HERE.md).

## Where it stands

The plan, input manifest, gates and stop rules are written. Gate thresholds are in draft until they are locked in a preregistration.

## Next steps

1. Copy the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md) into a new working directory and place this folder's manifest, gates and stop rules under `config/`.
2. Rerun the literature overlap search.
3. Fill in and lock `PREREGISTRATION.md`, then run `scripts/00_preflight.sh`.

## Open items

- Number of neutral somatic or trio de novo mutations available. [to confirm]

## Dependencies

- [project 08](../08-harmonised-sample-panel/README.md)
- [project 28](../28-hq-genome-inclusion-panels/README.md)
- [project 13](../13-somatic-mutation-spectra-across-cultivars/README.md)
- [project 35](../35-vitis-gene-conversion/README.md)
