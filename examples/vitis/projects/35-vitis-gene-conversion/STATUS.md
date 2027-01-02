# Status: Allelic and ectopic gene conversion in grapevine genomes

> **Novelty audit (2027-01-02).** Open. A search of grapevine or Vitaceae with gene conversion from 2023 to 2027 returned no grapevine gene-conversion study, and an abstract search for gene conversion in grapevine returned none. Plant precedents are in other groups: Jiang 2026 (Nature Communications, [10.1038/s41467-026-75279-z](https://doi.org/10.1038/s41467-026-75279-z)) reported GC-biased gene conversion in rice, and a Planta 2026 survey of 495 angiosperm genomes ([10.1007/s00425-026-05005-y](https://doi.org/10.1007/s00425-026-05005-y)) linked GC content to GC-biased gene conversion across families.
> **新颖性审查（2027-01-02）。** 开放。2023 年至 2027 年以葡萄或葡萄科加基因转换检索，没有找到葡萄基因转换研究；在摘要中检索葡萄与基因转换也没有结果。植物先例在其他类群：Jiang 2026（Nature Communications，[10.1038/s41467-026-75279-z](https://doi.org/10.1038/s41467-026-75279-z)）报告了水稻中的 GC 偏好基因转换，Planta 2026 对 495 个被子植物基因组的调查（[10.1007/s00425-026-05005-y](https://doi.org/10.1007/s00425-026-05005-y)）在科一级把 GC 含量与 GC 偏好基因转换联系起来。

**Status: Not started** (opened 2026-12-28, UTC+8; no computation has been started). Plan: [README.md](README.md). Entry file: [START_HERE.md](../../../../START_HERE.md).

## Where it stands

The plan, input manifest, gates and stop rules are written. Gate thresholds are in draft until they are locked in a preregistration.

## Next steps

1. Copy the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md) into a new working directory and place this folder's manifest, gates and stop rules under `config/`.
2. Rerun the literature overlap search.
3. Fill in and lock `PREREGISTRATION.md`, then run `scripts/00_preflight.sh`.

## Open items

- Number of unrelated wild outcrossing samples after filtering. [to confirm]

## Dependencies

- [project 08](../08-harmonised-sample-panel/README.md)
- [project 23](../23-family-parentage/README.md)
- [project 24](../24-recombination-maps/README.md)
- [project 28](../28-hq-genome-inclusion-panels/README.md)
