# 35. Allelic and ectopic gene conversion in grapevine genomes

中文：葡萄基因组中的等位与异位基因转换

> **Novelty audit (2027-01-02).** Open. A search of grapevine or Vitaceae with gene conversion from 2023 to 2027 returned no grapevine gene-conversion study, and an abstract search for gene conversion in grapevine returned none. Plant precedents are in other groups: Jiang 2026 (Nature Communications, [10.1038/s41467-026-75279-z](https://doi.org/10.1038/s41467-026-75279-z)) reported GC-biased gene conversion in rice, and a Planta 2026 survey of 495 angiosperm genomes ([10.1007/s00425-026-05005-y](https://doi.org/10.1007/s00425-026-05005-y)) linked GC content to GC-biased gene conversion across families.
> **新颖性审查（2027-01-02）。** 开放。2023 年至 2027 年以葡萄或葡萄科加基因转换检索，没有找到葡萄基因转换研究；在摘要中检索葡萄与基因转换也没有结果。植物先例在其他类群：Jiang 2026（Nature Communications，[10.1038/s41467-026-75279-z](https://doi.org/10.1038/s41467-026-75279-z)）报告了水稻中的 GC 偏好基因转换，Planta 2026 对 495 个被子植物基因组的调查（[10.1007/s00425-026-05005-y](https://doi.org/10.1007/s00425-026-05005-y)）在科一级把 GC 含量与 GC 偏好基因转换联系起来。

在野生异交葡萄群体和葡萄属物种树上检验减数分裂 GC 偏向基因转换，用四类突变联合极大似然模型同时估计转换强度与祖先状态误判率，并在 T2T 单倍型上检测串联旁系基因间的异位转换。

Not scored · Layer: new Q1 direction (2026-12-28) · Origin: new · Status: plan, 2026-12-28 · Progress: [STATUS.md](STATUS.md)

## Question

GC-biased gene conversion (gBGC) is a by-product of meiotic double-strand break repair and can mimic selection. In grapevine its signal accumulated in wild outcrossing lineages over the history of the genus. Clonal propagation largely suspends meiosis, so this project studies meiotic gBGC in wild outcrossing populations and on the Vitis species tree, and ectopic conversion between tandem paralogues on T2T haplotypes. Mitotic LOH within clones is handled by [project 13](../13-somatic-mutation-spectra-across-cultivars/README.md) and [project 16](../16-graph-sv-load/README.md).

## Hypotheses

- H1 (primary): gBGC strength B = 4Ne·b is positive in wild outcrossing Vitis after jointly estimating mispolarisation, and increases with recombination rate.
- H2: equilibrium GC* differs among Vitis branches under a non-homogeneous model.
- H3: tandem paralogue arrays show mosaic divergence consistent with ectopic conversion.

## Target journals

Molecular Biology and Evolution; Genome Biology and Evolution; Genome Biology. These are suggestions based on scope and where similar work appeared; confirm the current Q1 ranking before submission [to confirm].

## Reference studies and figure architecture

- Jiang 2026 (Nat Commun, [doi:10.1038/s41467-026-75279-z](https://doi.org/10.1038/s41467-026-75279-z)): gBGC in rice. Figures cover GC content and gradients, GC versus recombination, GC versus expression and translation efficiency, GC change among wild relatives, post-divergence GC change and an integrated model.
- Pfalz 2025 (MBE, [doi:10.1093/molbev/msaf086](https://doi.org/10.1093/molbev/msaf086)): ectopic gene conversion generating quantitative trait variation.
- Schäfer 2025 (bioRxiv, [doi:10.1101/2025.10.29.685298](https://doi.org/10.1101/2025.10.29.685298)): conversion between tandem paralogues producing mosaic divergence.
- Chandra 2026 (GBE, [doi:10.1093/gbe/evag310](https://doi.org/10.1093/gbe/evag310)): pitfalls in interpreting GC differences of polymorphic sites between populations.

## Overlap check (2026-12-28)

No relevant 2025–2026 grapevine gene-conversion study was found. Pessia 2012 (GBE, [doi:10.1093/gbe/evs052](https://doi.org/10.1093/gbe/evs052)) included grapevine in a coarse cross-eukaryote survey. Rerun the search before starting; preprints are provisional evidence.

## Public data

Reference: [GCF_030704535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030704535.1/) (PN_T2T).

| Accession | Type | Use |
|---|---|---|
| [zenodo.10846425](https://doi.org/10.5281/zenodo.10846425) | haplotype_assemblies | Nine T2T diploid grapevines |
| [zenodo.13982444](https://doi.org/10.5281/zenodo.13982444) | haplotype_assemblies | 72-accession Vitis super-pangenome |
| [PRJEB88780](https://www.ebi.ac.uk/ena/browser/view/PRJEB88780) | assemblies | Vitaceae chromosome-level assemblies; GCA_965260645 excluded |
| [figshare 10.6084/m9.figshare.33329247](https://doi.org/10.6084/m9.figshare.33329247) | annotations | Vitaceae annotations, CC BY 4.0 |
| [zenodo.8065808](https://doi.org/10.5281/zenodo.8065808) | assemblies | North American wild Vitis super-pangenome |
| [PRJNA393611](https://www.ebi.ac.uk/ena/browser/view/PRJNA393611) | raw_wgs | 476 samples; DS10 resequencing panel |
| [PRJNA994294](https://www.ebi.ac.uk/ena/browser/view/PRJNA994294) | raw_wgs | 324 samples; DS02 Grapepan resequencing |
| [PRJEB95058](https://www.ebi.ac.uk/ena/browser/view/PRJEB95058) | raw_wgs | 205 samples in 206 runs; merge runs per BioSample |

### Population panels

Use the three population panels from [project 08](../08-harmonised-sample-panel/README.md): `panel_dedup_clone` (KING kinship < 0.354), `panel_unrelated_2nd` (KING kinship < 0.0884, the primary panel for SFS, selection and recombination work) and `panel_single_callset` (variants re-called from raw reads with one pipeline). Never merge the pre-called [PRJEB123002](https://www.ebi.ac.uk/ena/browser/view/PRJEB123002) set (filtered at MAF >= 0.05; 429 of its 547 accessions reuse Dong 2023 reads) with re-called WGS for SFS, rare-variant, load, STR or CNV analyses.

Compare populations with hypergeometric projection or equal-size sampling and report 1–5 Mb block-jackknife intervals. Individual-level models include a GRM or at least 10 genetic PCs, `study_id`, `mean_depth` and `missing_rate`.

## Software

| Tool | Notes |
|---|---|
| [Ancestree](https://github.com/Sendrowski/Ancestree) | Per-site ancestral allele posteriors (Sendrowski 2026 (bioRxiv, [doi:10.64898/2026.09.11.750934](https://doi.org/10.64898/2026.09.11.750934))); use fixed-tree mode and compare with est-sfs. |
| [pyrho](https://github.com/popgenmethods/pyrho) | Wild-population LD recombination map from project 24. |
| [Interlocus_gene_conversion_modeling](https://github.com/y-zheng/Interlocus_gene_conversion_modeling) | Ectopic conversion modelling. |
| [HyPhy](https://github.com/veg/hyphy) | Non-homogeneous substitution models. |
| [IQ-TREE 3](https://github.com/iqtree/iqtree3) | Species tree. |
| [SeqKit](https://github.com/shenwei356/seqkit) | Sequence handling. |

## Cross-repository links

These are references and starting points, not production dependencies. See [CROSS_REPO_INTEGRATION.md](../../../../docs/CROSS_REPO_INTEGRATION.md).

- [genomics-theory-book/theories/gc-biased-gene-conversion](https://github.com/Xuzhen-Li/genomics-theory-book/tree/main/theories/gc-biased-gene-conversion) (background reading)
- [genomics-theory-book/theories/gene-conversion](https://github.com/Xuzhen-Li/genomics-theory-book/tree/main/theories/gene-conversion) (background reading)
- [genomics-theory-book/theories/concerted-evolution](https://github.com/Xuzhen-Li/genomics-theory-book/tree/main/theories/concerted-evolution) (background reading)
- [vitis-popgen/scripts/02_filter_variants.py](https://github.com/Xuzhen-Li/vitis-popgen/blob/main/scripts/02_filter_variants.py) (toy or documentation script / workflow notes)
- [paper-viz/figures/population-genetics/sfs](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/population-genetics/sfs) (plotting template)
- [paper-viz/figures/correlation/scatter-marginal](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/correlation/scatter-marginal) (plotting template)
- [paper-viz/figures/genome/msa](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/genome/msa) (plotting template)

## Cursor roadmap

Start from the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md). The pre-filled [manifest.yaml](manifest.yaml), [gates.yaml](gates.yaml) and [stop_rules.yaml](stop_rules.yaml) sit in this folder. Depends on [project 08](../08-harmonised-sample-panel/README.md), [project 23](../23-family-parentage/README.md), [project 24](../24-recombination-maps/README.md), [project 28](../28-hq-genome-inclusion-panels/README.md).

1. `00_preflight`: Confirm that the wild pyrho map and the pedigree map from [project 24](../24-recombination-maps/README.md) and [project 23](../23-family-parentage/README.md) exist and that at least two outgroups are aligned.
2. `01_polarise`: Probabilistic polarisation with at least two outgroups (Muscadinia rotundifolia plus Ampelopsis or Parthenocissus). Use est-sfs as primary and Ancestree as the check; test sensitivity at all sites, posterior >= 0.95 and >= 0.99.
3. `02_gbgc`: On wild outcrossing samples of `panel_unrelated_2nd` within `panel_single_callset`, fit a four-class maximum-likelihood model (W→S, S→W, W→W, S→S) that jointly estimates demographic nuisance parameters r_i, B = 4Ne·b and mispolarisation rates ε_WS and ε_SW.
4. `03_controls`: W→W versus S→S negative control (B expected near 0); refit on non-CpG/non-CHG sites; test the trend of B across recombination quantiles of both the wild LD map and the pedigree map with chromosome block-jackknife CIs, controlling local GC, exon density and mappability.
5. `04_gc_evolution`: Estimate branch equilibrium GC* with a non-homogeneous model on the fixed species tree and test cross-species associations by PGLS.
6. `05_arrays`: Detect mosaic divergence in tandem paralogue arrays such as NLR, STS and TPS on T2T haplotypes.
7. `06_simulate`: Fit conversion models and quantify false-positive inflation of selection scans.

## Go/No-Go gates

| Gate | Metric | Pass if | Basis | If failed |
|---|---|---|---|---|
| G1 | `outgroup_count` | >= 2 | set in review | STOP |
| G2 | `wild_unrelated_samples` | >= 20 | proposed; lock before running | STOP |
| G3 | `negative_control_ci_covers_zero` | == 1 | set in review | STOP |
| G4 | `ld_vs_pedigree_map_correlation` | >= 0.5 | proposed; lock before running | STOP |

Lock every threshold in the preregistration before looking at pilot results.

## Expected main figures

- Fig. 1: GC landscape and wild recombination
- Fig. 2: gBGC in the four-class polarised SFS with negative controls
- Fig. 3: GC evolution across Vitis
- Fig. 4: Ectopic conversion in tandem arrays
- Fig. 5: Effect on selection scans

## Risks and boundaries

- Ancestral misassignment can create false gBGC; the joint model and negative control are mandatory.
- Wild sylvestris samples are available only as short reads.
- Boundary: shares polarised data with [project 36](../36-vitis-mutation-spectra/README.md) but answers only conversion questions.
