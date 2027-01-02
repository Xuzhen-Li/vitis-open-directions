# 32. De novo gene birth and turnover across the genus Vitis

中文：葡萄属从头起源基因的产生与周转

> **Novelty audit (2027-01-02).** Open. Searches of grapevine with de novo gene, orphan gene and taxonomically restricted gene from 2023 to 2027 returned no grapevine de novo gene study. The closest plant studies are in Brassicaceae: Owoyemi 2026 (bioRxiv, [10.64898/2026.10.13.758884](https://doi.org/10.64898/2026.10.13.758884)) traced de novo genes across 21 Brassicaceae genomes, and Patiou 2025 (bioRxiv, [10.1101/2025.09.04.674254](https://doi.org/10.1101/2025.09.04.674254)) studied translation of intergenic ORFs and de novo gene emergence in Arabidopsis. These are method precedents, not grapevine results.
> **新颖性审查（2027-01-02）。** 开放。2023 年至 2027 年以葡萄加 de novo gene、orphan gene、taxonomically restricted gene 检索，没有找到葡萄从头起源基因研究。最接近的植物研究在十字花科：Owoyemi 2026（bioRxiv，[10.64898/2026.10.13.758884](https://doi.org/10.64898/2026.10.13.758884)）在 21 个十字花科基因组中追踪从头起源基因，Patiou 2025（bioRxiv，[10.1101/2025.09.04.674254](https://doi.org/10.1101/2025.09.04.674254)）研究拟南芥基因间 ORF 的翻译和从头起源基因的出现。这些是方法先例，不是葡萄的结果。

在约 15 个有 RNA-seq 覆盖的葡萄属物种上，依托项目 05 的统一注释与组装错误掩膜识别从头起源的转录 ORF，用局部基因树过滤约 14% 的种间渗入，并以类别聚合的 ΣπN/ΣπS 检验其群体选择状态。

Not scored · Layer: new Q1 direction (2026-12-28) · Origin: new · Status: plan, 2026-12-28 · Progress: [STATUS.md](STATUS.md)

## Question

De novo genes are a source of new functions but need many closely related genomes to be identified reliably. Vitis has many shallowly diverged species and a domesticated population, which allows both the rate of new-gene emergence and the selective state of young genes to be studied. Without translation evidence, candidates are reported as de novo transcribed ORFs (proto-genes).

## Hypotheses

- H1 (primary): high-confidence de novo ORFs show lower class-aggregated ΣπN/ΣπS than matched neutral ORFs.
- H2: birth and loss rates differ among lineages after normalising for RNA-seq depth and assembly completeness.
- H3 (exploratory): the selective state of young ORFs differs between cultivated and wild populations.

## Target journals

Molecular Biology and Evolution; Genome Biology; New Phytologist. These are suggestions based on scope and where similar work appeared; confirm the current Q1 ranking before submission [to confirm].

## Reference studies and figure architecture

- Owoyemi 2026 (bioRxiv, [doi:10.64898/2026.10.13.758884](https://doi.org/10.64898/2026.10.13.758884)): de novo genes in 21 Brassicaceae genomes. Figures cover the family catalogue, alignment coverage and enabling mutations, birth and loss rates, neighbourhood and orientation, life-history and population-genetic determinants, and expression specificity.
- Patiou 2025 (bioRxiv, [doi:10.1101/2025.09.04.674254](https://doi.org/10.1101/2025.09.04.674254)): translation of intergenic ORFs and de novo gene emergence in Arabidopsis.

## Overlap check (2026-12-28)

No grapevine de novo gene study was found. Yang 2009 (Genomics, [doi:10.1016/j.ygeno.2009.01.002](https://doi.org/10.1016/j.ygeno.2009.01.002)) used grapevine only as a filtering reference. Rerun the search before starting; preprints are provisional evidence.

## Public data

Reference: [GCF_030704535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030704535.1/) (PN_T2T).

| Accession | Type | Use |
|---|---|---|
| [zenodo.10846425](https://doi.org/10.5281/zenodo.10846425) | haplotype_assemblies | Nine T2T diploid grapevines |
| [zenodo.13982444](https://doi.org/10.5281/zenodo.13982444) | haplotype_assemblies | 72-accession Vitis super-pangenome |
| [PRJEB88780](https://www.ebi.ac.uk/ena/browser/view/PRJEB88780) | assemblies | Vitaceae chromosome-level assemblies; GCA_965260645 excluded |
| [figshare 10.6084/m9.figshare.33329247](https://doi.org/10.6084/m9.figshare.33329247) | annotations | Vitaceae annotations, CC BY 4.0 |
| [zenodo.8065808](https://doi.org/10.5281/zenodo.8065808) | assemblies | North American wild Vitis super-pangenome |
| [PRJNA565689](https://www.ebi.ac.uk/ena/browser/view/PRJNA565689) | rnaseq | 475 RNA-seq samples across several Vitis species and hybrids |
| [PRJNA984685](https://www.ebi.ac.uk/ena/browser/view/PRJNA984685) | mixed | Includes 7 FL-cDNA runs |
| [PRJNA1457451](https://www.ebi.ac.uk/ena/browser/view/PRJNA1457451) | snrnaseq | Pixie single-nucleus atlas; expression context only |
| [PRJNA393611](https://www.ebi.ac.uk/ena/browser/view/PRJNA393611) | raw_wgs | 476 samples; DS10 resequencing panel |
| [PRJNA994294](https://www.ebi.ac.uk/ena/browser/view/PRJNA994294) | raw_wgs | 324 samples; DS02 Grapepan resequencing |
| [PRJEB95058](https://www.ebi.ac.uk/ena/browser/view/PRJEB95058) | raw_wgs | 205 samples in 206 runs; merge runs per BioSample |

### Population panels

Use the three population panels from [project 08](../08-harmonised-sample-panel/README.md): `panel_dedup_clone` (KING kinship < 0.354), `panel_unrelated_2nd` (KING kinship < 0.0884, the primary panel for SFS, selection and recombination work) and `panel_single_callset` (variants re-called from raw reads with one pipeline). Never merge the pre-called [PRJEB123002](https://www.ebi.ac.uk/ena/browser/view/PRJEB123002) set (filtered at MAF >= 0.05; 429 of its 547 accessions reuse Dong 2023 reads) with re-called WGS for SFS, rare-variant, load, STR or CNV analyses.

Compare populations with hypergeometric projection or equal-size sampling and report 1–5 Mb block-jackknife intervals. Individual-level models include a GRM or at least 10 genetic PCs, `study_id`, `mean_depth` and `missing_rate`.

## Software

| Tool | Notes |
|---|---|
| [LINGUA](https://github.com/CasolaLab/LINGUA) | De novo gene detection; requires a Progressive Cactus HAL alignment. |
| [Cactus](https://github.com/ComparativeGenomicsToolkit/cactus) | Progressive Cactus alignment shared with projects 35 and 36. Pilot one chromosome and budget memory and disk before the full run. |
| [HAL](https://github.com/ComparativeGenomicsToolkit/hal) | Alignment format tools. |
| [IGOR](https://github.com/Ludtson/IGOR) | Intergenic ORF analysis. |
| [SeqMetrics](https://github.com/Ludtson/SeqMetrics) | Sequence metrics for candidate ORFs. |
| [MMseqs2](https://github.com/soedinglab/MMseqs2) | Homology filtering. |
| [HH-suite](https://github.com/soedinglab/hh-suite) | Remote homology filtering. |
| [ASTER](https://github.com/chaoszhang/ASTER) | Species and local tree inference. |
| [salmon](https://github.com/COMBINE-lab/salmon) | Expression quantification. |

## Cross-repository links

These are references and starting points, not production dependencies. See [CROSS_REPO_INTEGRATION.md](../../../../docs/CROSS_REPO_INTEGRATION.md).

- [gene-structure-annotation/pipeline/structure_qa/run_structure_qa.py](https://github.com/Xuzhen-Li/gene-structure-annotation/blob/main/pipeline/structure_qa/run_structure_qa.py) (starter QA scripts / workflow notes)
- [gene-structure-annotation/pipeline/structure_qa/qa08_te_overlap.py](https://github.com/Xuzhen-Li/gene-structure-annotation/blob/main/pipeline/structure_qa/qa08_te_overlap.py) (starter QA scripts / workflow notes)
- [gene-structure-annotation/book/chapters/10-non-coding-rna-and-pseudogene-loci.md](https://github.com/Xuzhen-Li/gene-structure-annotation/blob/main/book/chapters/10-non-coding-rna-and-pseudogene-loci.md) (reference notes)
- [gene-function-annotation/pipeline/F1_diamond.sh](https://github.com/Xuzhen-Li/gene-function-annotation/blob/main/pipeline/F1_diamond.sh) (starter annotation wrappers / notes)
- [gene-function-annotation/pipeline/F3_interproscan.sh](https://github.com/Xuzhen-Li/gene-function-annotation/blob/main/pipeline/F3_interproscan.sh) (starter annotation wrappers / notes)
- [paper-viz/figures/phylogeny/phylo-tree](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/phylogeny/phylo-tree) (plotting template)
- [paper-viz/figures/genome/gene-structure](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/genome/gene-structure) (plotting template)
- [paper-viz/figures/genome/msa](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/genome/msa) (plotting template)

## Cursor roadmap

Start from the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md). The pre-filled [manifest.yaml](manifest.yaml), [gates.yaml](gates.yaml) and [stop_rules.yaml](stop_rules.yaml) sit in this folder. Depends on [project 05](../05-gene-pav-across-pangenomes/README.md), [project 28](../28-hq-genome-inclusion-panels/README.md), [project 08](../08-harmonised-sample-panel/README.md).

1. `00_preflight`: Select about 15 species that have a high-quality assembly and RNA-seq or FL-cDNA coverage; confirm that the [project 05](../05-gene-pav-across-pangenomes/README.md) harmonised annotation and error mask exist.
2. `01_harmonise`: Apply one annotation protocol to every species and assemble transcripts independently per species, because liftoff alone cannot find genes absent from the reference.
3. `02_wga`: Use the shared Progressive Cactus alignment, one haplotype per species.
4. `03_lingua`: Run LINGUA to detect enabling mutations.
5. `04_filter`: Remove TE-overlapping ORFs, assembly-error regions and remote homologues; check both haplotypes so that haplotype-specific loss or collapse is not read as a new gene.
6. `05_local_trees`: Build a local gene tree per candidate and exclude loci discordant with the species tree or inside high D-statistic introgressed regions (about 14% of the genome on average, Wang 2026 (PNAS, [doi:10.1073/pnas.2607754123](https://doi.org/10.1073/pnas.2607754123))).
7. `06_rates`: Estimate birth and loss rates after downsampling RNA-seq depth and including assembly completeness as a covariate; repeat on the local-tree-concordant subset.
8. `07_popgen`: Compute class-aggregated ΣπN/ΣπS with genomic block bootstrap or jackknife 95% CIs against length-, GC- and expression-matched conserved short genes. Also report the share of premature-stop and frameshift polymorphisms. Never average per-gene ratios.
9. `08_expression`: Tissue and cell-type specificity.

## Go/No-Go gates

| Gate | Metric | Pass if | Basis | If failed |
|---|---|---|---|---|
| G1 | `species_with_rnaseq_coverage` | >= 12 | proposed; lock before running | STOP |
| G2 | `high_confidence_candidates` | >= 50 | proposed; lock before running | STOP |
| G3 | `local_tree_concordant_fraction` | >= 0.5 | proposed; lock before running | STOP |
| G4 | `class_synonymous_sites` | >= 1000 | proposed; lock before running | DESCRIPTIVE_ONLY |

Lock every threshold in the preregistration before looking at pilot results.

## Expected main figures

- Fig. 1: Catalogue of de novo ORFs on the species tree
- Fig. 2: Evidence for enabling mutations
- Fig. 3: Turnover rates before and after introgression filtering
- Fig. 4: Genomic location and orientation
- Fig. 5: Class-aggregated selection and expression

## Risks and boundaries

- No public Ribo-seq or proteomics evidence is listed; claims stay at the proto-gene level unless such evidence is found.
- Annotation differences are the main false-positive source, so this project waits for [project 05](../05-gene-pav-across-pangenomes/README.md).
