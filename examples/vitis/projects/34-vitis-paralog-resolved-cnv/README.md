# 34. Sequence-resolved copy-number haplotypes of duplicated grape genes

中文：葡萄重复基因的序列分辨拷贝数单倍型

> **Novelty audit (2027-01-02).** Open. Grapevine copy-number studies remain limited to single families or a few cultivars: Bosman 2023 (Frontiers in Plant Science, [10.3389/fpls.2023.1112214](https://doi.org/10.3389/fpls.2023.1112214)) linked copy number to monoterpenes in a mapping population, and Petersen 2026 (bioRxiv, [10.64898/2026.08.03.742548](https://doi.org/10.64898/2026.08.03.742548)) compared TPS loci in seven cultivars and found expression, not copy number, explains aroma differences. Population-scale copy-number surveys exist in apple (BMC Genomics 2023, [10.1186/s12864-023-09347-9](https://doi.org/10.1186/s12864-023-09347-9), 346 accessions; BMC Genomics 2025, [10.1186/s12864-025-11677-9](https://doi.org/10.1186/s12864-025-11677-9), 116 accessions) but report copy number, not sequence-resolved copy haplotypes. Sequence-resolved copy-number genotyping with ctyper was developed in humans (Ma 2025, Nature Genetics, [10.1038/s41588-025-02346-4](https://doi.org/10.1038/s41588-025-02346-4)). No population-scale sequence-resolved copy-number genotyping in grapevine was found.
> **新颖性审查（2027-01-02）。** 开放。葡萄拷贝数研究仍限于单个家系或少数品种：Bosman 2023（Frontiers in Plant Science，[10.3389/fpls.2023.1112214](https://doi.org/10.3389/fpls.2023.1112214)）在一个作图群体中把拷贝数与单萜联系起来，Petersen 2026（bioRxiv，[10.64898/2026.08.03.742548](https://doi.org/10.64898/2026.08.03.742548)）比较了 7 个品种的 TPS 位点，发现解释香气差异的是表达而不是拷贝数。苹果已有群体规模的拷贝数调查（BMC Genomics 2023，[10.1186/s12864-023-09347-9](https://doi.org/10.1186/s12864-023-09347-9)，346 份材料；BMC Genomics 2025，[10.1186/s12864-025-11677-9](https://doi.org/10.1186/s12864-025-11677-9)，116 份材料），但报告的是拷贝数，不是序列分辨的拷贝单倍型。用 ctyper 做序列分辨拷贝数分型的方法是在人类中开发的（Ma 2025，Nature Genetics，[10.1038/s41588-025-02346-4](https://doi.org/10.1038/s41588-025-02346-4)）。没有找到葡萄群体规模的序列分辨拷贝数分型。

把 ctyper 的序列分辨拷贝数分型迁移到葡萄串联基因阵列，在去亲缘留出的 72 对长短读长样本上设 R² ≥ 0.85 的硬门槛；不通过则改为直接用长读长单倍型解析 NLR、STS、TPS 和 MYB 阵列。

Not scored · Layer: new Q1 direction (2026-12-28) · Origin: new · Status: plan, 2026-12-28 · Progress: [STATUS.md](STATUS.md)

## Question

Many trait-related grapevine genes sit in tandem arrays, where standard PAV and SV analyses give only presence or total copy number. Sequence-resolved genotyping asks whether different copy haplotypes with the same copy number have different population distributions and expression consequences.

## Hypotheses

- H1 (primary): copy haplotypes with equal total copy number differ in population frequency and in the ratio of intact to truncated copies.
- H2 (supporting): copy-haplotype composition is associated with expression after accounting for genotype.

## Target journals

Genome Biology; Nature Communications; Molecular Biology and Evolution. These are suggestions based on scope and where similar work appeared; confirm the current Q1 ranking before submission [to confirm].

## Reference studies and figure architecture

- Ma 2025 (Nat Genet, [doi:10.1038/s41588-025-02346-4](https://doi.org/10.1038/s41588-025-02346-4)): ctyper. Figures cover the method overview, the pangenome allele database, genotyping benchmarks, allele-specific copy-number diversity across populations and effects on gene expression.
- Wei 2025 (MBE, [doi:10.1093/molbev/msaf191](https://doi.org/10.1093/molbev/msaf191)): CNVs and ecological adaptation in wild tomato populations.
- Xiong 2026 (bioRxiv, [doi:10.64898/2026.09.10.750634](https://doi.org/10.64898/2026.09.10.750634)): DNA copies expand faster than intact coding copies accumulate in NLR neighbourhoods.

## Overlap check (2026-12-28)

Existing grapevine CNV studies cover single families or a few cultivars (Bosman 2023 (Front Plant Sci, [doi:10.3389/fpls.2023.1112214](https://doi.org/10.3389/fpls.2023.1112214)), Aversano 2024 (BMC Plant Biol, [doi:10.1186/s12870-024-04778-2](https://doi.org/10.1186/s12870-024-04778-2)), Petersen 2026 (bioRxiv, [doi:10.64898/2026.08.03.742548](https://doi.org/10.64898/2026.08.03.742548))). Background: Liu 2024 (Nat Genet, [doi:10.1038/s41588-024-01967-5](https://doi.org/10.1038/s41588-024-01967-5)). No population-scale sequence-resolved copy-number genotyping in grapevine was found. Rerun the search before starting; preprints are provisional evidence.

## Public data

Reference: [GCF_030704535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030704535.1/) (PN_T2T).

| Accession | Type | Use |
|---|---|---|
| [zenodo.10846425](https://doi.org/10.5281/zenodo.10846425) | haplotype_assemblies | Nine T2T diploid grapevines |
| [zenodo.13982444](https://doi.org/10.5281/zenodo.13982444) | haplotype_assemblies | 72-accession Vitis super-pangenome |
| [zenodo.8065808](https://doi.org/10.5281/zenodo.8065808) | assemblies | North American wild Vitis; fallback long-read analysis |
| [PRJNA1021789](https://www.ebi.ac.uk/ena/browser/view/PRJNA1021789) | paired_long_short | 72 samples with both PacBio and Illumina WGS |
| [PRJNA984685](https://www.ebi.ac.uk/ena/browser/view/PRJNA984685) | mixed | 7 FL-cDNA runs for copy-specific expression in the fallback |
| [PRJNA393611](https://www.ebi.ac.uk/ena/browser/view/PRJNA393611) | raw_wgs | 476 samples; DS10 resequencing panel |
| [PRJNA994294](https://www.ebi.ac.uk/ena/browser/view/PRJNA994294) | raw_wgs | 324 samples; DS02 Grapepan resequencing |
| [PRJEB95058](https://www.ebi.ac.uk/ena/browser/view/PRJEB95058) | raw_wgs | 205 samples in 206 runs; merge runs per BioSample |
| [PRJNA1244791](https://www.ebi.ac.uk/ena/browser/view/PRJNA1244791) | trio_rnaseq | 3 independent genotypes |
| [PRJEB107006](https://www.ebi.ac.uk/ena/browser/view/PRJEB107006) | rnaseq | 16 cultivars |

### Population panels

Use the three population panels from [project 08](../08-harmonised-sample-panel/README.md): `panel_dedup_clone` (KING kinship < 0.354), `panel_unrelated_2nd` (KING kinship < 0.0884, the primary panel for SFS, selection and recombination work) and `panel_single_callset` (variants re-called from raw reads with one pipeline). Never merge the pre-called [PRJEB123002](https://www.ebi.ac.uk/ena/browser/view/PRJEB123002) set (filtered at MAF >= 0.05; 429 of its 547 accessions reuse Dong 2023 reads) with re-called WGS for SFS, rare-variant, load, STR or CNV analyses.

Compare populations with hypergeometric projection or equal-size sampling and report 1–5 Mb block-jackknife intervals. Individual-level models include a GRM or at least 10 genetic PCs, `study_id`, `mean_depth` and `missing_rate`.

## Software

| Tool | Notes |
|---|---|
| [ctyper](https://github.com/Walfred-MA/Ctyper) | Install from the GitHub source; the README reports a version conflict in the conda package. Developed on human data. |
| [PATs](https://github.com/Walfred-MA/PATs) | Required to build a custom ctyper database from haplotype-resolved assemblies and a target-gene BED. The ctyper README suggests contacting the authors before building one. |
| [HMM-Flagger](https://github.com/mobinasri/flagger) | Needs reads aligned to each assembly; flags collapsed arrays. |
| [miniprot](https://github.com/lh3/miniprot) | Protein-to-genome alignment. |
| [mosdepth](https://github.com/brentp/mosdepth) | Depth-based copy number baseline. |
| [Varigraph](https://github.com/JiaoLab2021/varigraph) | Graph genotyping comparison. |
| [syntelogfinder](https://github.com/NIB-SI/syntelogfinder) | Syntenic orthologue detection. |

## Cross-repository links

These are references and starting points, not production dependencies. See [CROSS_REPO_INTEGRATION.md](../../../../docs/CROSS_REPO_INTEGRATION.md).

- [gene-function-annotation/catalog/F7_multi_genome/README.md](https://github.com/Xuzhen-Li/gene-function-annotation/blob/main/catalog/F7_multi_genome/README.md) (reference notes)
- [gene-function-annotation/pipeline/F8_run.sh](https://github.com/Xuzhen-Li/gene-function-annotation/blob/main/pipeline/F8_run.sh) (starter annotation wrappers / notes)
- [gene-structure-annotation/pipeline/A3_proteins_from_gff.sh](https://github.com/Xuzhen-Li/gene-structure-annotation/blob/main/pipeline/A3_proteins_from_gff.sh) (starter QA scripts / workflow notes)
- [paper-viz/figures/heatmap/cnv-heatmap](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/heatmap/cnv-heatmap) (plotting template)
- [paper-viz/figures/phylogeny/gene-family-cafe](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/phylogeny/gene-family-cafe) (plotting template)

## Cursor roadmap

Start from the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md). The pre-filled [manifest.yaml](manifest.yaml), [gates.yaml](gates.yaml) and [stop_rules.yaml](stop_rules.yaml) sit in this folder. Depends on [project 28](../28-hq-genome-inclusion-panels/README.md), [project 08](../08-harmonised-sample-panel/README.md), [project 05](../05-gene-pav-across-pangenomes/README.md).

1. `00_preflight`: Install ctyper from source with PATs and check target arrays for haplotype collapse with HMM-Flagger.
2. `01_targets`: Define copy-variable gene arrays on T2T haplotypes and stratify them by divergence (low/moderate divergence versus highly variable NLR arrays).
3. `02_db`: Build the grapevine allele database with PATs.
4. `03_benchmark`: Leave-family-out validation on the 72 paired samples: no training sample may have KING kinship >= 0.0884 with a held-out sample. Report admission per array and per divergence stratum.
5. `04_population`: Genotype admitted arrays in `panel_unrelated_2nd` from raw reads of `panel_single_callset`.
6. `05_expression`: Linear mixed model with `genotype_id` as a random effect and tissue/condition as fixed effects, or within-haplotype ASE. Supporting evidence only while independent genotypes are below 30.
7. `06_fallback`: If the benchmark fails, drop short-read genotyping and analyse NLR, STS, TPS and MYB arrays directly on long-read haplotypes: array structure, intact versus truncated copies and copy-specific long-read expression.

## Go/No-Go gates

| Gate | Metric | Pass if | Basis | If failed |
|---|---|---|---|---|
| G1 | `holdout_max_kinship` | <= 0.0883 | set in review | STOP |
| G2 | `array_copy_number_r2` | >= 0.85 | set in review | DROP_ARRAY |
| G3 | `intact_vs_pseudogene_accuracy` | >= 0.8 | set in review | DROP_ARRAY |
| G4 | `admitted_array_fraction` | >= 0.3 | proposed; lock before running | FALLBACK_LONG_READ_DIRECT |

Lock every threshold in the preregistration before looking at pilot results.

## Expected main figures

- Fig. 1: Target arrays and allele database
- Fig. 2: Kinship-filtered benchmark by divergence stratum
- Fig. 3: Population distribution of copy haplotypes
- Fig. 4: Intact versus incomplete copies
- Fig. 5: Expression association

## Risks and boundaries

- ctyper was built for human heterozygosity; grapevine arrays may break k-mer separability.
- The allele database may not represent wild haplotypes in the resequencing panels.
- Short-read RNA-seq multi-maps among similar paralogues.
- Boundary: [project 05](../05-gene-pav-across-pangenomes/README.md) studies annotation error; this project studies copy haplotypes within arrays.
