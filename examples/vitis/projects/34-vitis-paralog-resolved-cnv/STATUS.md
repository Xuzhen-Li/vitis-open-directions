# Status: Sequence-resolved copy-number haplotypes of duplicated grape genes

> **Novelty audit (2027-01-02).** Open. Grapevine copy-number studies remain limited to single families or a few cultivars: Bosman 2023 (Frontiers in Plant Science, [10.3389/fpls.2023.1112214](https://doi.org/10.3389/fpls.2023.1112214)) linked copy number to monoterpenes in a mapping population, and Petersen 2026 (bioRxiv, [10.64898/2026.08.03.742548](https://doi.org/10.64898/2026.08.03.742548)) compared TPS loci in seven cultivars and found expression, not copy number, explains aroma differences. Population-scale copy-number surveys exist in apple (BMC Genomics 2023, [10.1186/s12864-023-09347-9](https://doi.org/10.1186/s12864-023-09347-9), 346 accessions; BMC Genomics 2025, [10.1186/s12864-025-11677-9](https://doi.org/10.1186/s12864-025-11677-9), 116 accessions) but report copy number, not sequence-resolved copy haplotypes. Sequence-resolved copy-number genotyping with ctyper was developed in humans (Ma 2025, Nature Genetics, [10.1038/s41588-025-02346-4](https://doi.org/10.1038/s41588-025-02346-4)). No population-scale sequence-resolved copy-number genotyping in grapevine was found.
> **新颖性审查（2027-01-02）。** 开放。葡萄拷贝数研究仍限于单个家系或少数品种：Bosman 2023（Frontiers in Plant Science，[10.3389/fpls.2023.1112214](https://doi.org/10.3389/fpls.2023.1112214)）在一个作图群体中把拷贝数与单萜联系起来，Petersen 2026（bioRxiv，[10.64898/2026.08.03.742548](https://doi.org/10.64898/2026.08.03.742548)）比较了 7 个品种的 TPS 位点，发现解释香气差异的是表达而不是拷贝数。苹果已有群体规模的拷贝数调查（BMC Genomics 2023，[10.1186/s12864-023-09347-9](https://doi.org/10.1186/s12864-023-09347-9)，346 份材料；BMC Genomics 2025，[10.1186/s12864-025-11677-9](https://doi.org/10.1186/s12864-025-11677-9)，116 份材料），但报告的是拷贝数，不是序列分辨的拷贝单倍型。用 ctyper 做序列分辨拷贝数分型的方法是在人类中开发的（Ma 2025，Nature Genetics，[10.1038/s41588-025-02346-4](https://doi.org/10.1038/s41588-025-02346-4)）。没有找到葡萄群体规模的序列分辨拷贝数分型。

**Status: Not started** (opened 2026-12-28, UTC+8; no computation has been started). Plan: [README.md](README.md). Entry file: [START_HERE.md](../../../../START_HERE.md).

## Where it stands

The plan, input manifest, gates and stop rules are written. Gate thresholds are in draft until they are locked in a preregistration.

## Next steps

1. Copy the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md) into a new working directory and place this folder's manifest, gates and stop rules under `config/`.
2. Rerun the literature overlap search.
3. Fill in and lock `PREREGISTRATION.md`, then run `scripts/00_preflight.sh`.

## Open items

- Whether tandem arrays in the truth assemblies are collapsed. [to confirm]

## Dependencies

- [project 28](../28-hq-genome-inclusion-panels/README.md)
- [project 08](../08-harmonised-sample-panel/README.md)
- [project 05](../05-gene-pav-across-pangenomes/README.md)
