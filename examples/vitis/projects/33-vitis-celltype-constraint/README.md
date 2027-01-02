# 33. Cell-type-resolved evolutionary constraint in grapevine

中文：葡萄细胞类型分辨的演化约束

> **Novelty audit (2027-01-02).** Open. Grapevine single-cell and single-nucleus studies from 2023 to 2027 describe development and disease, including the multi-organ atlas of Bonarota 2026 (Plant Journal, [10.1111/tpj.71277](https://doi.org/10.1111/tpj.71277)), whose abstract covers cell identity across organs and does not report evolutionary constraint. A search combining grapevine, cell type and evolution, selection or constraint returned no grapevine cell-type constraint study.
> **新颖性审查（2027-01-02）。** 开放。2023 年至 2027 年的葡萄单细胞和单核研究描述发育和病害，包括 Bonarota 2026（Plant Journal，[10.1111/tpj.71277](https://doi.org/10.1111/tpj.71277)）的多器官图谱；其摘要讨论跨器官的细胞身份，没有报告演化约束。把葡萄、细胞类型与进化、选择或约束组合检索，没有找到葡萄细胞类型层面的约束研究。

把 Pixie 多器官单核图谱与群体和比较基因组结合，检验细胞类型特异基因集的演化约束和驯化选择富集。分析以器官×样本伪批量为单位，剔除赤霉素/DELLA 靶基因做敏感性检验，并只用未接种对照叶片复现。

Not scored · Layer: new Q1 direction (2026-12-28) · Origin: new · Status: plan, 2026-12-28 · Progress: [STATUS.md](STATUS.md)

## Question

The multi-organ single-nucleus atlas of Bonarota 2026 (Plant J, [doi:10.1111/tpj.71277](https://doi.org/10.1111/tpj.71277)) covers 9 organs and 46 cell types and found that organ identity explains 65% of regulon-activity variance and cell type 17%. It did not analyse evolution. This project asks whether cell-type-specific gene sets differ in evolutionary constraint and whether domestication selection is enriched in particular cell types. The atlas comes from Pixie, a dwarf line derived from Pinot Meunier that carries the dominant gibberellin-insensitive VvGAI1 (DELLA) mutation, so results describe cell-type-specific gene sets defined in that genotype.

## Hypotheses

- H1 (primary): cell-type specificity is associated with coding constraint after controlling for expression, length, intron length, GC, recombination, duplication class and gene age.
- H2: domestication sweep signal is enriched in specific cell types under circular block-shift permutation.
- H3 (exploratory): cross-organ stability is associated with constraint; this is a single-genotype finding without an independent multi-organ replication.

## Target journals

Genome Biology; The Plant Cell; The Plant Journal. These are suggestions based on scope and where similar work appeared; confirm the current Q1 ranking before submission [to confirm].

## Reference studies and figure architecture

- Yan 2025 (Nat Plants, [doi:10.1038/s41477-025-02106-6](https://doi.org/10.1038/s41477-025-02106-6)): rice single-cell chromatin atlas. Figures cover cell-type identification, location and motifs of cell-type-specific accessible regions, species specificity and cross-species evolution.
- Wang 2026 (Nat Commun, [doi:10.1038/s41467-026-73270-2](https://doi.org/10.1038/s41467-026-73270-2)): conservation and divergence of root cell-type expression in Brassicaceae, with integrated UMAPs, orthologue expression correlations, subcluster comparisons and stress-response divergence.
- Marand 2025 (Science, [doi:10.1126/science.ads6601](https://doi.org/10.1126/science.ads6601)): genetic architecture of cell-type-specific cis-regulation in maize.
- Chopra 2026 (MBE, [doi:10.1093/molbev/msag289](https://doi.org/10.1093/molbev/msag289)): methodological guidance.

## Overlap check (2026-12-28)

Grapevine single-cell studies focus on development and disease resistance (Li 2026 (Plant J, [doi:10.1111/tpj.70804](https://doi.org/10.1111/tpj.70804)), Bonarota 2025 (MPMI, [doi:10.1094/mpmi-08-25-0099-r](https://doi.org/10.1094/mpmi-08-25-0099-r)), Yao 2026 (Genome Biol, [doi:10.1186/s13059-025-03904-z](https://doi.org/10.1186/s13059-025-03904-z)), Liu 2025 (Hortic Res, [doi:10.1093/hr/uhaf228](https://doi.org/10.1093/hr/uhaf228))). Koska 2025 (Commun Biol, [doi:10.1038/s42003-025-07712-w](https://doi.org/10.1038/s42003-025-07712-w)) analysed evolutionary age in bulk transcriptomes of somatic embryogenesis. Hu 2026 (bioRxiv, [doi:10.64898/2026.06.05.730035](https://doi.org/10.64898/2026.06.05.730035)) deconvolves bulk berry RNA-seq by cell type. No grapevine cell-type-level evolutionary constraint study was found. Rerun the search before starting; preprints are provisional evidence.

## Public data

Reference: [GCF_030704535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030704535.1/) (PN_T2T).

| Accession | Type | Use |
|---|---|---|
| [PRJNA1457451](https://www.ebi.ac.uk/ena/browser/view/PRJNA1457451) | snrnaseq | 18 single-nucleus RNA-seq samples, all from Pixie |
| [PRJNA1295527](https://www.ebi.ac.uk/ena/browser/view/PRJNA1295527) | snrnaseq | 33 samples in 39 runs; early powdery-mildew infection of leaves; only uninoculated controls are used for replication |
| [PRJNA565689](https://www.ebi.ac.uk/ena/browser/view/PRJNA565689) | rnaseq | Multi-genotype bulk RNA-seq for cross-cultivar marker conservation |
| [PRJNA393611](https://www.ebi.ac.uk/ena/browser/view/PRJNA393611) | raw_wgs | 476 samples; DS10 resequencing panel |
| [PRJNA994294](https://www.ebi.ac.uk/ena/browser/view/PRJNA994294) | raw_wgs | 324 samples; DS02 Grapepan resequencing |
| [PRJEB95058](https://www.ebi.ac.uk/ena/browser/view/PRJEB95058) | raw_wgs | 205 samples in 206 runs; merge runs per BioSample |
| [zenodo.10846425](https://doi.org/10.5281/zenodo.10846425) | haplotype_assemblies | Nine T2T diploid grapevines |
| [zenodo.13982444](https://doi.org/10.5281/zenodo.13982444) | haplotype_assemblies | 72-accession Vitis super-pangenome |
| [PRJEB88780](https://www.ebi.ac.uk/ena/browser/view/PRJEB88780) | assemblies | Vitaceae chromosome-level assemblies; GCA_965260645 excluded |
| [figshare 10.6084/m9.figshare.33329247](https://doi.org/10.6084/m9.figshare.33329247) | annotations | Vitaceae annotations, CC BY 4.0 |
| [zenodo.8065808](https://doi.org/10.5281/zenodo.8065808) | assemblies | North American wild Vitis super-pangenome |

### Population panels

Use the three population panels from [project 08](../08-harmonised-sample-panel/README.md): `panel_dedup_clone` (KING kinship < 0.354), `panel_unrelated_2nd` (KING kinship < 0.0884, the primary panel for SFS, selection and recombination work) and `panel_single_callset` (variants re-called from raw reads with one pipeline). Never merge the pre-called [PRJEB123002](https://www.ebi.ac.uk/ena/browser/view/PRJEB123002) set (filtered at MAF >= 0.05; 429 of its 547 accessions reuse Dong 2023 reads) with re-called WGS for SFS, rare-variant, load, STR or CNV analyses.

Compare populations with hypergeometric projection or equal-size sampling and report 1–5 Mb block-jackknife intervals. Individual-level models include a GRM or at least 10 genetic PCs, `study_id`, `mean_depth` and `missing_rate`.

## Software

| Tool | Notes |
|---|---|
| [Pixie_snRNAseq_atlas](https://github.com/mariasoleb/Pixie_snRNAseq_atlas) | Authors' atlas workflow. |
| [Scanpy](https://github.com/scverse/scanpy) | Single-cell processing. |
| [scvi-tools](https://github.com/scverse/scvi-tools) | Integration; a GPU speeds training. |
| [SAMap](https://github.com/atarashansky/SAMap) | Cross-species cell-type mapping. |
| [HyPhy](https://github.com/veg/hyphy) | dN/dS estimation. |
| [OrthoFinder](https://github.com/davidemms/OrthoFinder) | Orthology for comparative constraint. |

## Cross-repository links

These are references and starting points, not production dependencies. See [CROSS_REPO_INTEGRATION.md](../../../../docs/CROSS_REPO_INTEGRATION.md).

- [vitis-popgen/scripts/07_diversity_windows.py](https://github.com/Xuzhen-Li/vitis-popgen/blob/main/scripts/07_diversity_windows.py) (toy or documentation script / workflow notes)
- [vitis-popgen/scripts/08_selection_scan.py](https://github.com/Xuzhen-Li/vitis-popgen/blob/main/scripts/08_selection_scan.py) (toy or documentation script / workflow notes)
- [gene-function-annotation/pipeline/F7_orthofinder.sh](https://github.com/Xuzhen-Li/gene-function-annotation/blob/main/pipeline/F7_orthofinder.sh) (starter annotation wrappers / notes)
- [paper-viz/figures/dimension-reduction/umap-tsne](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/dimension-reduction/umap-tsne) (plotting template)
- [paper-viz/figures/heatmap/dot-heatmap](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/heatmap/dot-heatmap) (plotting template)
- [paper-viz/figures/schematic/single-cell-foundation](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/schematic/single-cell-foundation) (plotting template)

## Cursor roadmap

Start from the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md). The pre-filled [manifest.yaml](manifest.yaml), [gates.yaml](gates.yaml) and [stop_rules.yaml](stop_rules.yaml) sit in this folder. Depends on [project 08](../08-harmonised-sample-panel/README.md), [project 28](../28-hq-genome-inclusion-panels/README.md), [project 24](../24-recombination-maps/README.md).

1. `00_preflight`: Lock the gibberellin/DELLA target gene set and identify the uninoculated control samples in PRJNA1295527.
2. `01_atlas`: Rebuild the atlas with the authors' workflow and verify cell-type labels. Aggregate to organ × sample pseudobulk; nuclei are never the unit of inference.
3. `02_specificity`: Compute continuous cell-type specificity (Yanai τ or normalised weights) and cross-organ variance components per gene.
4. `03_constraint`: Compute class-aggregated πN/πS on `panel_unrelated_2nd`, dN/dS and gene age.
5. `04_model`: Fit `constraint_metric ~ cell_type_specificity + cross_organ_stability + ns(log1p(mean_expr), df=4) + log(cds_len) + log1p(intron_len) + gc_content + recomb_rate + dup_class + gene_age` with standard errors clustered by chromosome or 2 Mb block. Report VIF; if VIF > 5, residualise or use matched strata.
6. `05_gai_sensitivity`: Refit after excluding gibberellin/DELLA target genes and inflorescence-development genes.
7. `06_domestication`: Test sweep enrichment per cell type by circular block-shift permutation with at least 5,000 shifts and BH-FDR across the 46 cell types (q < 0.05). No gene-level Fisher test.
8. `07_replicate`: Replicate leaf cell-type constraint on uninoculated control leaves of PRJNA1295527 only; infected samples are exploratory. Check marker conservation across cultivars in PRJNA565689.

## Go/No-Go gates

| Gate | Metric | Pass if | Basis | If failed |
|---|---|---|---|---|
| G1 | `atlas_label_agreement` | >= 0.9 | proposed; lock before running | STOP |
| G2 | `max_vif` | <= 5 | set in review | RESIDUALISE_OR_STRATIFY |
| G3 | `permutation_count` | >= 5000 | set in review | STOP |
| G4 | `control_leaf_samples` | >= 2 | proposed; lock before running | DROP_REPLICATION |
| G5 | `gai_exclusion_effect_sign_agreement` | == 1 | proposed; lock before running | DOWNGRADE_TO_EXPLORATORY |

Lock every threshold in the preregistration before looking at pilot results.

## Expected main figures

- Fig. 1: Atlas and distribution of cell-type specificity
- Fig. 2: Evolutionary constraint by cell type after covariate control
- Fig. 3: Cross-organ stability and constraint, with the GA/DELLA exclusion sensitivity test
- Fig. 4: Cell-type distribution of domestication signal
- Fig. 5: Replication in uninoculated control leaves

## Risks and boundaries

- Only one dwarf mutant genotype is profiled across organs.
- Grapevine has snRNA-seq but no matched scATAC-seq, so constraint is inferred on coding genes.
- Associations between specificity and constraint are not proof of differential selection.
