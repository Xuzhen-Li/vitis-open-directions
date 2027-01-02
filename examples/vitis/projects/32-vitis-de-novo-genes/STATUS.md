# Status: De novo gene birth and turnover across the genus Vitis

> **Novelty audit (2027-01-02).** Open. Searches of grapevine with de novo gene, orphan gene and taxonomically restricted gene from 2023 to 2027 returned no grapevine de novo gene study. The closest plant studies are in Brassicaceae: Owoyemi 2026 (bioRxiv, [10.64898/2026.10.13.758884](https://doi.org/10.64898/2026.10.13.758884)) traced de novo genes across 21 Brassicaceae genomes, and Patiou 2025 (bioRxiv, [10.1101/2025.09.04.674254](https://doi.org/10.1101/2025.09.04.674254)) studied translation of intergenic ORFs and de novo gene emergence in Arabidopsis. These are method precedents, not grapevine results.
> **新颖性审查（2027-01-02）。** 开放。2023 年至 2027 年以葡萄加 de novo gene、orphan gene、taxonomically restricted gene 检索，没有找到葡萄从头起源基因研究。最接近的植物研究在十字花科：Owoyemi 2026（bioRxiv，[10.64898/2026.10.13.758884](https://doi.org/10.64898/2026.10.13.758884)）在 21 个十字花科基因组中追踪从头起源基因，Patiou 2025（bioRxiv，[10.1101/2025.09.04.674254](https://doi.org/10.1101/2025.09.04.674254)）研究拟南芥基因间 ORF 的翻译和从头起源基因的出现。这些是方法先例，不是葡萄的结果。

**Status: Not started** (opened 2026-12-28, UTC+8; no computation has been started). Plan: [README.md](README.md). Entry file: [START_HERE.md](../../../../START_HERE.md).

## Where it stands

The plan, input manifest, gates and stop rules are written. Gate thresholds are in draft until they are locked in a preregistration.

## Next steps

1. Copy the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md) into a new working directory and place this folder's manifest, gates and stop rules under `config/`.
2. Rerun the literature overlap search.
3. Fill in and lock `PREREGISTRATION.md`, then run `scripts/00_preflight.sh`.

## Open items

- Final species list with RNA-seq coverage. [to confirm]
- Availability of public grapevine proteomics or Ribo-seq data. [to confirm]

## Dependencies

- [project 05](../05-gene-pav-across-pangenomes/README.md)
- [project 28](../28-hq-genome-inclusion-panels/README.md)
- [project 08](../08-harmonised-sample-panel/README.md)
