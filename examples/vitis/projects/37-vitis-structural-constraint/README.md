# 37. Protein-structure-aware constraint on coding variation in grapevine

中文：基于蛋白质结构的葡萄编码变异约束

> **Novelty audit (2027-01-02).** Open. Grapevine load studies measure deleterious variants without protein structure. The Nature Communications 2025 study of reproductive systems ([10.1038/s41467-025-56817-7](https://doi.org/10.1038/s41467-025-56817-7)) compares deleterious and structural burdens among crossing, selfing and cloning, and the Vitis arizonica study (New Phytologist 2025, [10.1111/nph.70238](https://doi.org/10.1111/nph.70238)) estimates mutational load across a species range. Neither abstract uses predicted protein structures. A structure-aware study of natural variation exists in yeast and across eukaryotes (bioRxiv 2025, [10.64898/2025.12.19.695599](https://doi.org/10.64898/2025.12.19.695599)). No proteome-wide structural constraint analysis in grapevine was found.
> **新颖性审查（2027-01-02）。** 开放。葡萄的负荷研究在不使用蛋白质结构的情况下衡量有害变异：Nature Communications 2025 关于繁殖方式的研究（[10.1038/s41467-025-56817-7](https://doi.org/10.1038/s41467-025-56817-7)）比较杂交、自交和无性繁殖下的有害负荷和结构变异负荷，Vitis arizonica 的研究（New Phytologist 2025，[10.1111/nph.70238](https://doi.org/10.1111/nph.70238)）估计物种分布范围内的突变负荷。两篇摘要都没有使用预测的蛋白质结构。基于结构的自然变异研究见于酵母和跨真核生物的比较（bioRxiv 2025，[10.64898/2025.12.19.695599](https://doi.org/10.64898/2025.12.19.695599)）。没有找到葡萄全蛋白质组的结构约束分析。

把群体错义变异映射到预测的蛋白质结构上，用外类群极化的 R_X/Y 比较负荷，并把杂合遮蔽负荷与纯合暴露负荷分开，同时按结构来源和 pLDDT 分层。

Not scored · Layer: new Q1 direction (2026-12-28) · Origin: new · Status: plan, 2026-12-28 · Progress: [STATUS.md](STATUS.md)

## Question

Grapevine load studies mostly use linear sequence annotation. Mapping missense variants onto predicted structures gives a finer view of constraint. The grapevine-specific question is how structure-aware load is split between masked heterozygous load and realised homozygous load in wild outcrossing, sexually bred and long-lived clonal material.

## Hypotheses

- H1 (primary): outgroup-polarised R_X/Y for structurally constrained missense variants differs between wild and cultivated groups.
- H2: clonal cultivars carry a larger masked (heterozygous) share of structure-aware load relative to realised (homozygous) load.
- H3 (exploratory): variants at predicted interaction interfaces show different constraint from other surface residues.

## Target journals

Genome Biology; Molecular Biology and Evolution; The Plant Journal. These are suggestions based on scope and where similar work appeared; confirm the current Q1 ranking before submission [to confirm].

## Reference studies and figure architecture

- Jakobson 2025 (bioRxiv, [doi:10.64898/2025.12.19.695599](https://doi.org/10.64898/2025.12.19.695599)): solvent accessibility and local packing complexity predict coding variation. Figures cover structural constraint, structural and functional basis, selection in wild yeast and cross-eukaryote prediction.
- Long 2026 (bioRxiv, [doi:10.64898/2026.03.18.712733](https://doi.org/10.64898/2026.03.18.712733)): deleterious mutations in sugar beet defined by SIFT, PlantCaduceus and family-level evolutionary rates.
- Aalborg 2026 (PLoS Genet, [doi:10.1371/journal.pgen.1012271](https://doi.org/10.1371/journal.pgen.1012271)): load at constrained and hypervariable sites in tetraploid potato.

## Overlap check (2026-12-28)

Only single-protein structure cases ([IVES 45322](https://ives-openscience.eu/45322/), 2024) and a protein-language-model search for defence gene networks (Behnamian 2026 (Research Square, [doi:10.21203/rs.3.rs-9187511/v1](https://doi.org/10.21203/rs.3.rs-9187511/v1))) were found. No proteome-wide structural constraint analysis in grapevine was found. Rerun the search before starting; preprints are provisional evidence.

## Public data

Reference: [GCF_030704535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030704535.1/) (PN_T2T).

| Accession | Type | Use |
|---|---|---|
| [UP001227230](https://www.uniprot.org/proteomes/UP001227230) | proteome | 33,207 proteins; 2,404 have AlphaFold DB cross-references |
| [AF-A7NVX9-F1](https://alphafold.ebi.ac.uk/entry/A7NVX9) | structure | Example AlphaFold DB model |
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
| [ColabFold](https://github.com/sokrypton/ColabFold) | GPU required; about 2,000 residues on a 16 GB GPU. Local database search can need 768 GB to 1 TB RAM. Fold only the preregistered target set. |
| [Foldseek](https://github.com/steineggerlab/foldseek) | Structure search. |
| [ESM](https://github.com/Biohub/esm) | Lightweight zero-shot variant scores; GPU recommended. |
| [pop-gen-structure](https://github.com/cjakobson/pop-gen-structure) | Reference code for structural constraint. |
| [PlantCAD2](https://github.com/plantcad/plantcad) | GPU required; check training-set leakage first. |
| [SIFT4G](https://github.com/rvaser/sift4g) | Sequence-based missense scoring. |

## Cross-repository links

These are references and starting points, not production dependencies. See [CROSS_REPO_INTEGRATION.md](../../../../docs/CROSS_REPO_INTEGRATION.md).

- [gene-function-annotation/book/chapters/14-protein-3d-structure.md](https://github.com/Xuzhen-Li/gene-function-annotation/blob/main/book/chapters/14-protein-3d-structure.md) (reference notes)
- [gene-function-annotation/docs/notes/deepfri.md](https://github.com/Xuzhen-Li/gene-function-annotation/blob/main/docs/notes/deepfri.md) (reference notes)
- [gene-function-annotation/pipeline/F0_clean_proteins.py](https://github.com/Xuzhen-Li/gene-function-annotation/blob/main/pipeline/F0_clean_proteins.py) (starter annotation wrappers / notes)
- [vitis-popgen/docs/ideas/05_pgs_and_load.md](https://github.com/Xuzhen-Li/vitis-popgen/blob/main/docs/ideas/05_pgs_and_load.md) (reference notes)
- [paper-viz/figures/genome/protein-lollipop](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/genome/protein-lollipop) (plotting template)

## Cursor roadmap

Start from the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md). The pre-filled [manifest.yaml](manifest.yaml), [gates.yaml](gates.yaml) and [stop_rules.yaml](stop_rules.yaml) sit in this folder. Depends on [project 08](../08-harmonised-sample-panel/README.md), [project 28](../28-hq-genome-inclusion-panels/README.md).

1. `00_preflight`: Fix the target protein set and GPU budget before folding.
2. `01_structures`: Collect the 2,404 AlphaFold DB models and fold the preregistered remainder with ColabFold; record the source of each model.
3. `02_features`: Compute solvent accessibility and local packing complexity.
4. `03_variants`: Map missense variants from `panel_single_callset` onto residues.
5. `04_score`: Combine structural features, PlantCAD2 and family-level conservation with unsupervised standardisation or chromosome-held-out cross-validation. Never fit weights on the same SFS later used to test load.
6. `05_load`: Compute outgroup-polarised R_X/Y with chromosome block-jackknife CIs on `panel_unrelated_2nd`, split into masked heterozygous and realised homozygous load, and stratify by AFDB versus ColabFold and by pLDDT (>= 70 versus < 70).

## Go/No-Go gates

| Gate | Metric | Pass if | Basis | If failed |
|---|---|---|---|---|
| G1 | `models_with_mean_plddt_ge_70_fraction` | >= 0.6 | proposed; lock before running | STOP |
| G2 | `score_training_test_overlap_chromosomes` | == 0 | set in review | STOP |
| G3 | `unrelated_samples_per_group` | >= 20 | proposed; lock before running | DESCRIPTIVE_ONLY |

Lock every threshold in the preregistration before looking at pilot results.

## Expected main figures

- Fig. 1: Structural coverage by source and confidence
- Fig. 2: Structural features and variant frequency
- Fig. 3: Comparison of scoring schemes
- Fig. 4: Masked versus realised load across reproductive groups
- Fig. 5: Candidate loci

## Risks and boundaries

- Higher constraint of buried residues is expected; the contribution rests on the masked/realised split.
- No grapevine deep mutational scanning data are available for validation.
- Boundary: [project 16](../16-graph-sv-load/README.md) covers SVs; this project covers coding missense variants.
