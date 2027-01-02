# 36. Context-dependent mutation spectra and methylation-associated mutagenesis in grapevine

中文：葡萄序列背景依赖的突变谱与甲基化相关突变

> **Novelty audit (2027-01-02).** Open. Searches of grapevine with mutation spectrum, mutation rate, de novo mutation or mutagenesis from 2023 to 2027 returned grapevine clonal-diversity studies, not methylation-associated spectra. The cross-eukaryote study of methylation-associated mutagenesis (PNAS 2026, [10.1073/pnas.2516368123](https://doi.org/10.1073/pnas.2516368123)) covers 108 species; its abstract does not name grapevine, and the full text on PubMed Central contains no mention of Vitis or grape. Wang 2026 (bioRxiv, [10.64898/2026.11.23.768609](https://doi.org/10.64898/2026.11.23.768609)) modelled trinucleotide composition from mutation spectra in 25 plants, without a grapevine-specific methylation test in the abstract.
> **新颖性审查（2027-01-02）。** 开放。2023 年至 2027 年以葡萄加突变谱、突变率、新生突变或诱变检索，得到的是葡萄无性系多样性研究，不是甲基化相关突变谱。跨真核生物的甲基化相关突变研究（PNAS 2026，[10.1073/pnas.2516368123](https://doi.org/10.1073/pnas.2516368123)）覆盖 108 个物种；摘要没有提到葡萄，PubMed Central 上的全文也没有出现 Vitis 或 grape。Wang 2026（bioRxiv，[10.64898/2026.11.23.768609](https://doi.org/10.64898/2026.11.23.768609)）用 25 种植物的突变谱建模三核苷酸组成，摘要中没有针对葡萄的甲基化检验。

以葡萄自身 WGBS 的局部 CG/CHG 甲基化预测基因组内突变率为主假设，按可调用位点数归一化，用 DAC=1 与 DAC=2–3 对照排除测序误差，并用中性体细胞或家系新发突变校准基因区突变偏好。

Not scored · Layer: new Q1 direction (2026-12-28) · Origin: new · Status: plan, 2026-12-28 · Progress: [STATUS.md](STATUS.md)

## Question

Mutation spectra vary within genomes and among species. This project tests whether local CG and CHG methylation in V. vinifera predicts the within-genome mutation rate of each sequence context, and how methylation-driven deamination and gBGC together shape Vitis substitution spectra.

## Hypotheses

- H1 (primary): local CG/CHG methylation from V. vinifera WGBS predicts context-specific mutation rates within the V. vinifera genome.
- H2 (secondary): genic mutation bias remains after calibration with neutral somatic or trio de novo mutations and after separating gBGC.
- H3 (exploratory): cross-species methylation differences track cross-species spectrum differences. This is descriptive and outside the primary test family.

## Target journals

Molecular Biology and Evolution; Genome Biology; New Phytologist. These are suggestions based on scope and where similar work appeared; confirm the current Q1 ranking before submission [to confirm].

## Reference studies and figure architecture

- Ramos-Almodóvar 2025 (bioRxiv, [doi:10.1101/2025.05.28.656604](https://doi.org/10.1101/2025.05.28.656604)): pentanucleotide spectra of 108 eukaryotes. Figures cover the data overview, PCA of pentanucleotide probabilities, CpG methylation and mutation, plant CHG methylation and mutation, and signature decomposition.
- Pinhasi 2026 (bioRxiv, [doi:10.64898/2026.02.02.703326](https://doi.org/10.64898/2026.02.02.703326)): CORAL infers branch-specific substitutions from pseudo-reads.
- Monroe 2025 (bioRxiv, [doi:10.1101/2025.11.01.686053](https://doi.org/10.1101/2025.11.01.686053)): separating mutation bias from selection during plant development.
- Katori 2026 (bioRxiv, [doi:10.64898/2026.01.30.702885](https://doi.org/10.64898/2026.01.30.702885)): predicting within-genome mutation-rate variation from epigenomic data.
- Wang 2026 (bioRxiv, [doi:10.64898/2026.11.23.768609](https://doi.org/10.64898/2026.11.23.768609)): mutation spectra and gBGC jointly determine trinucleotide composition.

## Overlap check (2026-12-28)

Searches combining grapevine with mutation spectrum or mutation bias returned nothing. Clonal somatic studies such as Callipo 2026 (Genome Biol, [doi:10.1186/s13059-026-04184-x](https://doi.org/10.1186/s13059-026-04184-x)), Alañón-Sánchez 2026 (BMC Plant Biol, [doi:10.1186/s12870-026-08212-7](https://doi.org/10.1186/s12870-026-08212-7)) and Callipo 2025 (Theor Appl Genet, [doi:10.1007/s00122-025-04986-w](https://doi.org/10.1007/s00122-025-04986-w)) address clonal divergence rather than methylation-associated spectra. Rerun the search before starting; preprints are provisional evidence.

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
| [PRJNA1244791](https://www.ebi.ac.uk/ena/browser/view/PRJNA1244791) | bisulfite | 9 Bisulfite-Seq runs from the Cabernet Sauvignon trio; primary V. vinifera methylation |
| [PRJNA1174706](https://www.ebi.ac.uk/ena/browser/view/PRJNA1174706) | bisulfite | 15 berry Bisulfite-Seq runs; V. vinifera, analysed per tissue |
| [PRJNA1178252](https://www.ebi.ac.uk/ena/browser/view/PRJNA1178252) | bisulfite | 4 Bisulfite-Seq runs including V. vinifera, V. retordii and V. piasezkii; exploratory |
| [PRJNA316109](https://www.ebi.ac.uk/ena/browser/view/PRJNA316109) | bisulfite | Cross-angiosperm leaf data; exploratory |
| [PRJNA322330](https://www.ebi.ac.uk/ena/browser/view/PRJNA322330) | bisulfite | Cross-angiosperm data including Cissus quadrangularis; exploratory |

### Population panels

Use the three population panels from [project 08](../08-harmonised-sample-panel/README.md): `panel_dedup_clone` (KING kinship < 0.354), `panel_unrelated_2nd` (KING kinship < 0.0884, the primary panel for SFS, selection and recombination work) and `panel_single_callset` (variants re-called from raw reads with one pipeline). Never merge the pre-called [PRJEB123002](https://www.ebi.ac.uk/ena/browser/view/PRJEB123002) set (filtered at MAF >= 0.05; 429 of its 547 accessions reuse Dong 2023 reads) with re-called WGS for SFS, rare-variant, load, STR or CNV analyses.

Compare populations with hypergeometric projection or equal-size sampling and report 1–5 Mb block-jackknife intervals. Individual-level models include a GRM or at least 10 genetic PCs, `study_id`, `mean_depth` and `missing_rate`.

## Software

| Tool | Notes |
|---|---|
| [CORAL](https://github.com/MaruvkaLab/CORAL) | Branch-specific substitution spectra. |
| [MutationSpectraEvolutionAcrossEukaryotes](https://github.com/framos99/MutationSpectraEvolutionAcrossEukaryotes) | Reference code for pentanucleotide spectra. |
| [At_devel_sel](https://github.com/greymonroe/At_devel_sel) | Reference code for the Monroe 2025 framework. |
| [Ancestree](https://github.com/Sendrowski/Ancestree) | Polarisation shared with project 35. |
| [Bismark](https://github.com/FelixKrueger/Bismark) | Bisulfite alignment. |
| [MethylDackel](https://github.com/dpryan79/MethylDackel) | Methylation calling. |

## Cross-repository links

These are references and starting points, not production dependencies. See [CROSS_REPO_INTEGRATION.md](../../../../docs/CROSS_REPO_INTEGRATION.md).

- [vitis-popgen/scripts/01_vcf_qc.py](https://github.com/Xuzhen-Li/vitis-popgen/blob/main/scripts/01_vcf_qc.py) (toy or documentation script / workflow notes)
- [vitis-popgen/scripts/02_filter_variants.py](https://github.com/Xuzhen-Li/vitis-popgen/blob/main/scripts/02_filter_variants.py) (toy or documentation script / workflow notes)
- [genomics-theory-book/theories/mutation-accumulation](https://github.com/Xuzhen-Li/genomics-theory-book/tree/main/theories/mutation-accumulation) (background reading)
- [genomics-theory-book/theories/drift-barrier-hypothesis](https://github.com/Xuzhen-Li/genomics-theory-book/tree/main/theories/drift-barrier-hypothesis) (background reading)
- [paper-viz/figures/genome/mutation-spectrum](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/genome/mutation-spectrum) (plotting template)
- [paper-viz/figures/genome/metagene-heatmap](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/genome/metagene-heatmap) (plotting template)

## Cursor roadmap

Start from the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md). The pre-filled [manifest.yaml](manifest.yaml), [gates.yaml](gates.yaml) and [stop_rules.yaml](stop_rules.yaml) sit in this folder. Depends on [project 08](../08-harmonised-sample-panel/README.md), [project 28](../28-hq-genome-inclusion-panels/README.md), [project 13](../13-somatic-mutation-spectra-across-cultivars/README.md), [project 35](../35-vitis-gene-conversion/README.md).

1. `00_preflight`: Build the GenMap mappability mask and callable-site table per context.
2. `01_branch`: Run CORAL only in syntenic single-copy windows whose local topology matches the species tree, excluding high-introgression regions.
3. `02_poly`: Estimate the within-species spectrum from one high-depth `panel_single_callset` cohort. Normalise every rate by `callable_sites(context)` and keep sites at 0.5×–2× median depth. Compare DAC=1 with DAC=2–3; if DAC=1 carries a distinct error signature, use DAC=2–5.
4. `03_methyl`: Process WGBS uniformly and keep tissues separate.
5. `04_model`: Test whether V. vinifera CG/CHG methylation predicts within-genome context rates. Use 5-mers only if the expected-count gate passes, otherwise 3-mers. Cross-species comparisons use PGLS or Dirichlet-multinomial models with block jackknife and stay exploratory.
6. `05_genic`: Calibrate genic bias with neutral (four-fold degenerate) somatic mutations from [project 13](../13-somatic-mutation-spectra-across-cultivars/README.md) or trio de novo mutations, and control gBGC by rechecking W→W and S→S classes. Without enough de novo mutations, drop the genic-bias claim.

## Go/No-Go gates

| Gate | Metric | Pass if | Basis | If failed |
|---|---|---|---|---|
| G1 | `dac1_vs_dac23_cosine_similarity` | >= 0.98 | proposed; lock before running | SWITCH_TO_DAC_2_5 |
| G2 | `fraction_5mer_contexts_expected_ge_5` | >= 0.95 | set in review | FALLBACK_3MER |
| G3 | `wgbs_conversion_rate` | >= 0.99 | proposed; lock before running | DROP_SAMPLE |
| G4 | `neutral_de_novo_calibration_mutations` | >= 500 | proposed; lock before running | DROP_GENIC_CLAIM |

Lock every threshold in the preregistration before looking at pilot results.

## Expected main figures

- Fig. 1: Within-genome mutation spectrum of V. vinifera with error controls
- Fig. 2: Methylation context and mutation rate
- Fig. 3: Genome-wide predicted mutation-rate map
- Fig. 4: Calibrated genic bias after separating gBGC
- Fig. 5: Exploratory spectra across Vitis

## Risks and boundaries

- Polymorphism and substitution spectra have already passed through selection and gBGC.
- Cross-species WGBS covers only a few species and is confounded with study and tissue.
- Boundary: [project 13](../13-somatic-mutation-spectra-across-cultivars/README.md) studies layer fixation and somatic selection; this project borrows only neutral somatic mutations for calibration.
