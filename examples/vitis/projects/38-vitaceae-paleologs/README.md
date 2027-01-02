# 38. Retention and domestication of ancient triplication-derived genes across Vitaceae

中文：葡萄科古三倍化来源基因的保留与驯化

> **Novelty audit (2027-01-02).** Open. Wang 2026 (Nature Plants, [10.1038/s41477-026-02442-1](https://doi.org/10.1038/s41477-026-02442-1)) reconstructed karyotype evolution across Vitaceae; its abstract describes chromosome rearrangements and NLR evolution and does not report paleolog retention or enrichment of paleologs among domestication candidates. McKibben 2026 (bioRxiv, [10.64898/2026.03.09.710542](https://doi.org/10.64898/2026.03.09.710542)) tested paleolog enrichment among domestication candidates in 22 crops; the full text names no Vitis species and mentions Vitaceae only as one family in a comparison of paleolog retention. These are precedents, not the same analysis in grape.
> **新颖性审查（2027-01-02）。** 开放。Wang 2026（Nature Plants，[10.1038/s41477-026-02442-1](https://doi.org/10.1038/s41477-026-02442-1)）重建了葡萄科的核型演化；摘要描述染色体重排和 NLR 演化，没有报告古多倍化基因的保留，也没有报告古多倍化基因在驯化候选基因中的富集。McKibben 2026（bioRxiv，[10.64898/2026.03.09.710542](https://doi.org/10.64898/2026.03.09.710542)）在 22 种作物中检验古多倍化基因在驯化候选基因中的富集；全文没有提到任何 Vitis 物种，只在古多倍化基因保留的比较中把葡萄科作为一个科提到。这些是先例，不是在葡萄中做过的同一分析。

先试点量化葡萄科分化后 γ 古三倍化基因的谱系特异丢失，再用 LD 聚簇后的独立选择位点或环形块移位置换检验驯化富集，并控制转录因子等剂量敏感功能类别。

Not scored · Layer: new Q1 direction (2026-12-28) · Origin: new · Status: plan, 2026-12-28 · Progress: [STATUS.md](STATUS.md)

## Question

Vitaceae has no whole-genome duplication after the γ triplication, which makes it a clean system for the fate of paleopolyploid genes. Because γ (about 115–130 million years ago) long predates the Vitaceae crown, most fractionation happened before the family diversified. The project first measures how much lineage-specific loss remains and then asks whether γ-derived genes are more often targets of domestication selection than other duplicates of the same functional class.

## Hypotheses

- H1 (primary): γ-derived genes are enriched in domestication sweeps after controlling for transcription-factor and dosage-sensitive categories, recombination, SNP density, gene length and expression.
- H2: retained γ copies differ from tandem and dispersed duplicates in expression divergence.
- H3 (gated): lineage-specific loss of γ copies after the Vitaceae split is large enough to compare among lineages.

## Target journals

New Phytologist; Molecular Biology and Evolution; Genome Biology. These are suggestions based on scope and where similar work appeared; confirm the current Q1 ranking before submission [to confirm].

## Reference studies and figure architecture

- McKibben 2026 (bioRxiv, [doi:10.64898/2026.03.09.710542](https://doi.org/10.64898/2026.03.09.710542)): tests whether paleopolyploid genes are enriched among domestication candidates in 22 crops. Figures cover the species tree with paleolog proportions, duplicate-type distributions, enrichment heatmaps, cross-species comparison and copy-class controls. This project keeps the question but replaces the gene-level chi-square test.
- Feng 2025 (BMC Genomics, [doi:10.1186/s12864-024-11186-1](https://doi.org/10.1186/s12864-024-11186-1)): whole-genome duplication and cell-type expression in flower development.

## Overlap check (2026-12-28)

Wang 2026 (Nat Plants, [doi:10.1038/s41477-026-02442-1](https://doi.org/10.1038/s41477-026-02442-1)) reconstructed the Vitaceae ancestral karyotype; its preprint text has no analysis of paleolog retention and domestication enrichment. The published full text and supplementary material must be checked before launch [to confirm]. McKibben 2026 v1 and v2 do not mention Vitis. Rerun the search before starting; preprints are provisional evidence.

## Public data

Reference: [GCF_030704535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030704535.1/) (PN_T2T).

| Accession | Type | Use |
|---|---|---|
| [zenodo.10846425](https://doi.org/10.5281/zenodo.10846425) | haplotype_assemblies | Nine T2T diploid grapevines |
| [zenodo.13982444](https://doi.org/10.5281/zenodo.13982444) | haplotype_assemblies | 72-accession Vitis super-pangenome |
| [PRJEB88780](https://www.ebi.ac.uk/ena/browser/view/PRJEB88780) | assemblies | Vitaceae chromosome-level assemblies; GCA_965260645 excluded |
| [figshare 10.6084/m9.figshare.33329247](https://doi.org/10.6084/m9.figshare.33329247) | annotations | Vitaceae annotations, CC BY 4.0 |
| [zenodo.8065808](https://doi.org/10.5281/zenodo.8065808) | assemblies | North American wild Vitis super-pangenome |
| [zenodo.18590277](https://doi.org/10.5281/zenodo.18590277) | ancestral_karyotype | Vitaceae ancestral karyotype |
| [PRJNA393611](https://www.ebi.ac.uk/ena/browser/view/PRJNA393611) | raw_wgs | 476 samples; DS10 resequencing panel |
| [PRJNA994294](https://www.ebi.ac.uk/ena/browser/view/PRJNA994294) | raw_wgs | 324 samples; DS02 Grapepan resequencing |
| [PRJEB95058](https://www.ebi.ac.uk/ena/browser/view/PRJEB95058) | raw_wgs | 205 samples in 206 runs; merge runs per BioSample |
| [PRJNA565689](https://www.ebi.ac.uk/ena/browser/view/PRJNA565689) | rnaseq | Multi-species RNA-seq |
| [PRJNA1457451](https://www.ebi.ac.uk/ena/browser/view/PRJNA1457451) | snrnaseq | Pixie single-nucleus atlas; expression context only |

### Population panels

Use the three population panels from [project 08](../08-harmonised-sample-panel/README.md): `panel_dedup_clone` (KING kinship < 0.354), `panel_unrelated_2nd` (KING kinship < 0.0884, the primary panel for SFS, selection and recombination work) and `panel_single_callset` (variants re-called from raw reads with one pipeline). Never merge the pre-called [PRJEB123002](https://www.ebi.ac.uk/ena/browser/view/PRJEB123002) set (filtered at MAF >= 0.05; 429 of its 547 accessions reuse Dong 2023 reads) with re-called WGS for SFS, rare-variant, load, STR or CNV analyses.

Compare populations with hypergeometric projection or equal-size sampling and report 1–5 Mb block-jackknife intervals. Individual-level models include a GRM or at least 10 genetic PCs, `study_id`, `mean_depth` and `missing_rate`.

## Software

| Tool | Notes |
|---|---|
| [WGDI](https://github.com/SunPengChuan/wgdi) | Synteny and paleopolyploidy detection (Sun 2022 (Mol Plant, [doi:10.1016/j.molp.2022.10.018](https://doi.org/10.1016/j.molp.2022.10.018))). |
| [JCVI](https://github.com/tanghaibao/jcvi) | Synteny. |
| [OrthoFinder](https://github.com/davidemms/OrthoFinder) | Orthology. |
| [HyPhy](https://github.com/veg/hyphy) | Selection models. |

## Cross-repository links

These are references and starting points, not production dependencies. See [CROSS_REPO_INTEGRATION.md](../../../../docs/CROSS_REPO_INTEGRATION.md).

- [gene-function-annotation/pipeline/F7_orthofinder.sh](https://github.com/Xuzhen-Li/gene-function-annotation/blob/main/pipeline/F7_orthofinder.sh) (starter annotation wrappers / notes)
- [gene-function-annotation/pipeline/F9_itak.sh](https://github.com/Xuzhen-Li/gene-function-annotation/blob/main/pipeline/F9_itak.sh) (starter annotation wrappers / notes)
- [gene-function-annotation/book/chapters/08-multi-genome-orthology.md](https://github.com/Xuzhen-Li/gene-function-annotation/blob/main/book/chapters/08-multi-genome-orthology.md) (reference notes)
- [vitis-popgen/scripts/08_selection_scan.py](https://github.com/Xuzhen-Li/vitis-popgen/blob/main/scripts/08_selection_scan.py) (toy or documentation script / workflow notes)
- [genomics-theory-book/theories/fractionation-diploidization-after-wgd](https://github.com/Xuzhen-Li/genomics-theory-book/tree/main/theories/fractionation-diploidization-after-wgd) (background reading)
- [paper-viz/figures/genome/synteny](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/genome/synteny) (plotting template)
- [paper-viz/figures/genome/ks-ltr-age](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/genome/ks-ltr-age) (plotting template)
- [paper-viz/figures/composition/stacked-bar](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/composition/stacked-bar) (plotting template)

## Cursor roadmap

Start from the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md). The pre-filled [manifest.yaml](manifest.yaml), [gates.yaml](gates.yaml) and [stop_rules.yaml](stop_rules.yaml) sit in this folder. Depends on [project 28](../28-hq-genome-inclusion-panels/README.md), [project 08](../08-harmonised-sample-panel/README.md), [project 24](../24-recombination-maps/README.md).

1. `00_preflight`: Read the published Wang 2026 Nat Plants full text and supplement. Exclude unphased polyploid Vitaceae assemblies.
2. `01_synteny`: Identify γ-derived syntenic blocks with WGDI.
3. `02_classes`: Assign genes to paleopolyploid, tandem, dispersed and singleton classes.
4. `03_retention_pilot`: Quantify lineage-specific loss after the Vitaceae split. If it is below the gate, focus on expression divergence and domestication of retained γ copies versus other duplicates. Cross-lineage comparisons use PGLS or a tree-based model.
5. `04_domestication`: Use LD-clumped independent sweep loci or circular block-shift permutation on `panel_unrelated_2nd`. Fit `in_sweep ~ dup_class + log_len + log_expr + recomb_rate + snp_density + is_TF + dosage_sensitive_class` with chromosome-block clustered standard errors, and compare γ and non-γ genes within transcription factors. No gene-level chi-square test.
6. `05_expression`: Compare expression divergence of retained copies.

## Go/No-Go gates

| Gate | Metric | Pass if | Basis | If failed |
|---|---|---|---|---|
| G1 | `published_fulltext_checked` | == 1 | set in review | STOP |
| G2 | `lineage_specific_loss_fraction` | >= 0.05 | proposed; lock before running | REFOCUS_ON_EXPRESSION_AND_DOMESTICATION |
| G3 | `independent_sweep_loci` | >= 30 | proposed; lock before running | DESCRIPTIVE_ONLY |

Lock every threshold in the preregistration before looking at pilot results.

## Expected main figures

- Fig. 1: γ-triplication blocks on the Vitaceae tree
- Fig. 2: Lineage-specific loss and retention
- Fig. 3: Domestication enrichment within functional classes
- Fig. 4: Expression divergence of retained copies
- Fig. 5: Candidate genes

## Risks and boundaries

- A single domestication system has limited power for enrichment.
- γ-retained genes are rich in transcription factors, which domestication also targets (gene-balance hypothesis).
