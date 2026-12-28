# 31. Genome-wide short tandem repeat variation in grapevine: mutation spectra, population structure and allele-specific effects

中文：葡萄全基因组短串联重复变异：突变谱、群体结构与等位特异效应

用长读长建立葡萄 STR 目录，在 72 对长短读长样本上按基序和长度分层校准短读长分型，比较克隆与有性繁殖下的 STR 突变谱特征，并在杂合个体内用 β-二项模型检验等位特异表达。

Not scored · Layer: new Q1 direction (2026-12-28) · Origin: new · Status: plan, 2026-12-28 · Progress: [STATUS.md](STATUS.md)

## Question

Grapevine SSRs have mostly served as a handful of identity markers. STRs mutate fast and are weakly linked to SNPs, so they may carry variation that SNP analyses miss. This project builds a long-read STR catalogue, genotypes it in resequencing panels only where calibration holds, and compares the features of STR mutation under clonal and sexual reproduction.

## Hypotheses

- H1 (primary): clonal somatic STR mutations and sexual-population STR polymorphisms differ in step-size distribution, expansion/contraction bias and motif preference.
- H2: STR-based population structure recovers the SNP-based structure on calibrated loci.
- H3 (supporting): heterozygous STR length differences are associated with allele-specific expression of nearby genes.

## Target journals

Genome Biology; Genome Research; Horticulture Research. These are suggestions based on scope and where similar work appeared; confirm the current Q1 ranking before submission [to confirm].

## Reference studies and figure architecture

- Zhang 2025 (Genome Biol, [doi:10.1186/s13059-025-03720-5](https://doi.org/10.1186/s13059-025-03720-5)): Arabidopsis STRs. Figures cover the STR mutation landscape in mutation-accumulation lines, within- and between-species landscapes, functional impact on expression and splicing, and trait heritability.
- Xia 2026 (bioRxiv, [doi:10.64898/2026.10.21.760403](https://doi.org/10.64898/2026.10.21.760403)): 117,119 polymorphic STRs in 212 olive accessions. Figures cover the analysis framework, STR landscape, population structure, embedding perturbation and trait association.
- Tan 2025 (J Genet Genomics, [doi:10.1016/j.jgg.2025.03.005](https://doi.org/10.1016/j.jgg.2025.03.005)): polymorphic and expression-associated STRs in rice.

## Overlap check (2026-12-28)

Searches returned only conventional SSR marker studies such as Cipriani 2008 (BMC Plant Biol, [doi:10.1186/1471-2229-8-127](https://doi.org/10.1186/1471-2229-8-127)) and gene-family annotations. No genome-wide grapevine STR length-variation study was found. Adjacent regulatory context: Peng 2026 (Adv Sci, [doi:10.1002/advs.202521838](https://doi.org/10.1002/advs.202521838)). Tool choice follows Aliyev 2026 (Genome Biol, [doi:10.1186/s13059-026-04210-y](https://doi.org/10.1186/s13059-026-04210-y)). Rerun the search before starting; preprints are provisional evidence.

## Public data

Reference: [GCF_030704535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030704535.1/) (PN_T2T).

| Accession | Type | Use |
|---|---|---|
| [PRJNA1021789](https://www.ebi.ac.uk/ena/browser/view/PRJNA1021789) | paired_long_short | 72 samples with both PacBio and Illumina WGS; calibration set |
| [PRJNA1219332](https://www.ebi.ac.uk/ena/browser/view/PRJNA1219332) | paired_long_short | 26 samples with both PacBio and Illumina WGS |
| [PRJEB100755](https://www.ebi.ac.uk/ena/browser/view/PRJEB100755) | long_read_bam | Plastivigne PacBio HiFi, 9 samples in 15 runs |
| [PRJEB106155](https://www.ebi.ac.uk/ena/browser/view/PRJEB106155) | long_read_bam | 24 Pinot noir clones in 25 runs; clonal long-read set |
| [PRJNA393611](https://www.ebi.ac.uk/ena/browser/view/PRJNA393611) | raw_wgs | 476 samples; DS10 resequencing panel |
| [PRJNA994294](https://www.ebi.ac.uk/ena/browser/view/PRJNA994294) | raw_wgs | 324 samples; DS02 Grapepan resequencing |
| [PRJEB95058](https://www.ebi.ac.uk/ena/browser/view/PRJEB95058) | raw_wgs | 205 samples in 206 runs; merge runs per BioSample |
| [PRJNA1244791](https://www.ebi.ac.uk/ena/browser/view/PRJNA1244791) | trio_rnaseq | Cabernet Sauvignon trio; 3 independent genotypes |
| [PRJEB107006](https://www.ebi.ac.uk/ena/browser/view/PRJEB107006) | rnaseq | Plastivigne RNA-seq, 72 samples from 16 cultivars |

### Population panels

Use the three population panels from [project 08](../08-harmonised-sample-panel/README.md): `panel_dedup_clone` (KING kinship < 0.354), `panel_unrelated_2nd` (KING kinship < 0.0884, the primary panel for SFS, selection and recombination work) and `panel_single_callset` (variants re-called from raw reads with one pipeline). Never merge the pre-called [PRJEB123002](https://www.ebi.ac.uk/ena/browser/view/PRJEB123002) set (filtered at MAF >= 0.05; 429 of its 547 accessions reuse Dong 2023 reads) with re-called WGS for SFS, rare-variant, load, STR or CNV analyses.

Compare populations with hypergeometric projection or equal-size sampling and report 1–5 Mb block-jackknife intervals. Individual-level models include a GRM or at least 10 genetic PCs, `study_id`, `mean_depth` and `missing_rate`.

## Software

| Tool | Notes |
|---|---|
| [TRGT](https://github.com/PacificBiosciences/trgt) | HiFi targeted STR genotyping (Dolzhenko 2024 (Nature biotechnology, [doi:10.1038/s41587-023-02057-3](https://doi.org/10.1038/s41587-023-02057-3))). |
| [inquiSTR](https://github.com/wdecoster/inquiSTR) | Long-read length genotyping (De Coster 2026 (bioRxiv, [doi:10.64898/2026.06.09.731080](https://doi.org/10.64898/2026.06.09.731080))). |
| [TRumut](https://github.com/erkim11/TRumut) | Alignment-free long-read tandem-repeat mutation calling (Kim 2026 (bioRxiv, [doi:10.64898/2026.11.23.762899](https://doi.org/10.64898/2026.11.23.762899))). |
| [ConSTRain](https://github.com/acg-team/ConSTRain) | Short-read STR genotyping (Verbiest 2025 (Commun Biol, [doi:10.1038/s42003-025-08837-8](https://doi.org/10.1038/s42003-025-08837-8))); needs raw reads or BAMs, not a pre-called VCF. |
| [TRTools](https://github.com/gymrek-lab/TRTools) | STR VCF handling. |
| [Olive_STRs](https://github.com/acg-team/Olive_STRs) | Reference code for the olive study. |
| [PlantCAD2](https://github.com/plantcad/plantcad) | Optional supplementary scoring only; GPU required and training-set leakage must be checked. |

## Cross-repository links

These are references and starting points, not production dependencies. See [CROSS_REPO_INTEGRATION.md](../../../../docs/CROSS_REPO_INTEGRATION.md).

- [TE-Lib/docs/types/non_te_repeats.md](https://github.com/Xuzhen-Li/TE-Lib/blob/main/docs/types/non_te_repeats.md) (reference notes)
- [vitis-popgen/scripts/04_pca.py](https://github.com/Xuzhen-Li/vitis-popgen/blob/main/scripts/04_pca.py) (toy or documentation script / workflow notes)
- [vitis-popgen/scripts/05_run_admixture.sh](https://github.com/Xuzhen-Li/vitis-popgen/blob/main/scripts/05_run_admixture.sh) (toy or documentation script / workflow notes)
- [qbar/docs/choosing-alignment-method.md](https://github.com/Xuzhen-Li/qbar/blob/main/docs/choosing-alignment-method.md) (plotting tool docs)
- [paper-viz/figures/population-genetics/admixture-bar](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/population-genetics/admixture-bar) (plotting template)
- [paper-viz/figures/distribution/ridgeline](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/distribution/ridgeline) (plotting template)

## Cursor roadmap

Start from the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md). The pre-filled [manifest.yaml](manifest.yaml), [gates.yaml](gates.yaml) and [stop_rules.yaml](stop_rules.yaml) sit in this folder. Depends on [project 08](../08-harmonised-sample-panel/README.md), [project 28](../28-hq-genome-inclusion-panels/README.md), [project 13](../13-somatic-mutation-spectra-across-cultivars/README.md).

1. `00_preflight`: Confirm the paired PacBio/Illumina list in PRJNA1021789 and count usable clonal and family long-read samples in PRJEB106155, PRJEB100755 and PRJNA1244791.
2. `01_catalog`: Build the STR catalogue on PN_T2T (GCF_030704535.1).
3. `02_longread`: Genotype long reads with TRGT and inquiSTR to form the truth set.
4. `03_shortread`: Genotype short reads with ConSTRain and calibrate on the 72 paired samples, stratified by motif length (2–6 bp) and total allele length. Admit a stratum only if held-out genotype concordance and allele-length r² pass and there is no batch association with read length or depth.
5. `04_structure`: Compare STR and SNP population structure on `panel_unrelated_2nd` within `panel_single_callset`.
6. `05_clonal`: Call somatic STR mutations with TRumut in clonal long reads. Compare spectrum features with sexual polymorphisms, never raw mutation rates.
7. `06_expression`: Within-heterozygote beta-binomial ASE using a personalised reference and WASP. Report the number of independent genotypes. No cross-sample OLS.
8. `07_model_optional`: Supplementary only: DNA-model scores against 1:1 matched non-repeat indels (length, GC, TSS distance, annotation).

## Go/No-Go gates

| Gate | Metric | Pass if | Basis | If failed |
|---|---|---|---|---|
| G1 | `paired_calibration_samples` | >= 72 | set in review | STOP |
| G2 | `stratum_genotype_concordance` | >= 0.9 | proposed; lock before running | DROP_STRATUM |
| G3 | `stratum_allele_length_r2` | >= 0.9 | proposed; lock before running | DROP_STRATUM |
| G4 | `admitted_locus_fraction` | >= 0.5 | proposed; lock before running | FALLBACK_LONG_READ_ONLY |
| G5 | `clonal_longread_samples` | >= 10 | proposed; lock before running | DROP_CLONAL_ARM |

Lock every threshold in the preregistration before looking at pilot results.

## Expected main figures

- Fig. 1: STR landscape and motif/length-stratified genotyping calibration
- Fig. 2: STR versus SNP population structure
- Fig. 3: Clonal versus sexual STR mutation spectra (step size, direction, motif)
- Fig. 4: Within-heterozygote allele-specific expression at candidate STRs
- Fig. 5: Candidate regulatory STR loci

## Risks and boundaries

- Short-read genotyping suffers allelic dropout in a 1–2% heterozygous genome; failure of calibration leaves a long-read-only study.
- PRJEB106155 is mostly ONT, so clonal calls need platform-matched controls.
- Expression evidence is supporting only because independent genotypes are few.
- Boundary: [project 13](../13-somatic-mutation-spectra-across-cultivars/README.md) covers somatic SNPs and indels; [project 27](../27-model-based-te-and-tandem-repeats/README.md) hands short tandem repeats to this project.
