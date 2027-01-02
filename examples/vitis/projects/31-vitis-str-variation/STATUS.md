# Status: Genome-wide short tandem repeat variation in grapevine: mutation spectra, population structure and allele-specific effects

> **Novelty audit (2027-01-02).** Open; partly scooped. Xia 2026 (bioRxiv, [10.64898/2026.10.21.760403](https://doi.org/10.64898/2026.10.21.760403)) already built a genome-wide STR catalogue in a perennial fruit crop: 117,119 polymorphic STRs in 212 olive accessions, with STR-based population structure compared with SNP ancestry. Genome-wide STR maps also exist for Arabidopsis (Zhang 2025, Genome Biology, [10.1186/s13059-025-03720-5](https://doi.org/10.1186/s13059-025-03720-5)) and rice (Tan 2025, Journal of Genetics and Genomics, [10.1016/j.jgg.2025.03.005](https://doi.org/10.1016/j.jgg.2025.03.005)). Searches of 2023 to 2027 found grapevine SSR marker studies only, and no genome-wide grapevine STR length-variation study. The angle that still works is grapevine itself: the comparison of STR mutations that arise during clonal propagation with STR polymorphisms in sexual populations, and the calibration of short-read STR genotypes against paired long reads. The short-read step compares HipSTR and ConSTRain on the paired samples instead of committing to one tool.
> **新颖性审查（2027-01-02）。** 开放；部分已被抢先。Xia 2026（bioRxiv，[10.64898/2026.10.21.760403](https://doi.org/10.64898/2026.10.21.760403)）已在多年生果树中建立全基因组 STR 目录：212 份橄榄材料中有 117,119 个多态 STR，并把基于 STR 的群体结构与 SNP 祖先成分作了比较。拟南芥（Zhang 2025，Genome Biology，[10.1186/s13059-025-03720-5](https://doi.org/10.1186/s13059-025-03720-5)）和水稻（Tan 2025，Journal of Genetics and Genomics，[10.1016/j.jgg.2025.03.005](https://doi.org/10.1016/j.jgg.2025.03.005)）也已有全基因组 STR 图谱。2023 年至 2027 年的检索只找到葡萄 SSR 标记研究，没有找到葡萄全基因组 STR 长度变异研究。仍可做的角度是葡萄本身：比较无性繁殖过程中产生的 STR 突变与有性群体中分离的 STR 多态，并用配对长读长校准短读长 STR 分型。短读长步骤在配对样本上比较 HipSTR 和 ConSTRain，而不预先选定一个工具。

**Status: Not started** (opened 2026-12-28, UTC+8; no computation has been started). Plan: [README.md](README.md). Entry file: [START_HERE.md](../../../../START_HERE.md).

## Where it stands

The plan, input manifest, gates and stop rules are written. Gate thresholds are in draft until they are locked in a preregistration.

## Next steps

1. Copy the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md) into a new working directory and place this folder's manifest, gates and stop rules under `config/`.
2. Rerun the literature overlap search.
3. Fill in and lock `PREREGISTRATION.md`, then run `scripts/00_preflight.sh`.

## Open items

- Exact list of paired samples and whether each pair comes from the same tissue. [to confirm]
- Whether PlantCAD2 pretraining includes grapevine. [to confirm]

## Dependencies

- [project 08](../08-harmonised-sample-panel/README.md)
- [project 28](../28-hq-genome-inclusion-panels/README.md)
- [project 13](../13-somatic-mutation-spectra-across-cultivars/README.md)
