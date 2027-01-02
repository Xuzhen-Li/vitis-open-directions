# Ranking

## 2026-12-28 update

The catalogue now has 38 projects. The audit classes and the recommended execution order are in [projects/README.md](projects/README.md) and take precedence over the 2026-12-16 layers below.

## How to read this page (2026-12-16)

Read the layer, then the latest dated block on that project's STATUS page. A high score in the appendix is not a signal to start. Projects 23 to 30 are not scored, and this page does not add F/N/E scores for them.

The repository holds **30 projects: 17 active/gated + 13 archived**. No old folder was removed. Layer sizes are 2 + 8 + 7 + 13.

- **Tier 0, data base (2).** [28](projects/28-hq-genome-inclusion-panels/) sets inclusion and panels. [08](projects/08-harmonised-sample-panel/) collapses public short-read clones. Assembly comparisons cite 28. Short-read frequencies cite the population layer of 08.
- **Tier 1, priority line (8).** Dependency order, not score order: [25](projects/25-te-annotation-methods/) then [27](projects/27-model-based-te-and-tandem-repeats/); [17](projects/17-large-inversions-in-populations/) then [14](projects/14-te-insertion-polymorphisms-cultivated/); [05](projects/05-gene-pav-across-pangenomes/) with [06](projects/06-vitis-pan-nlrome/); [29](projects/29-assembly-republish-concordance/); [30](projects/30-rootstock-resistance-haplotypes/).
- **Tier 2, gated (7).** [18](projects/18-vitis-muscadinia-centromeres/), [16](projects/16-graph-sv-load/), [23](projects/23-family-parentage/) then [24](projects/24-recombination-maps/), [03](projects/03-endogenous-florendoviruses/), [13](projects/13-somatic-mutation-spectra-across-cultivars/), [19](projects/19-public-rnaseq-on-t2t/).
- **Archived / Closed (13).** [01](projects/01-telomere-and-interstitial-telomeric-repeats/), [02](projects/02-rdna-arrays/), [04](projects/04-virus-discovery-in-public-data/), [07](projects/07-metabolic-gene-families/), [09](projects/09-berry-colour-locus-graph/), [10](projects/10-arg-domestication-timing/), [11](projects/11-sequence-to-function-models/), [12](projects/12-convergent-domestication-cross-crop/), [15](projects/15-graph-introgression/), [20](projects/20-ancient-seeds-on-graph/), [21](projects/21-gwas-meta-and-cross-ancestry-prediction/), [22](projects/22-sex-region-population-level/), [26](projects/26-mitochondrial-genomes/).

The bullets above are the layer membership. The tables restate each layer with the 2026-12-16 rule. Paths in the bullets and in the tables are the same folders.

## Status decision (2027-01-02) · 状态决定（2027-01-02）

Current status of the 38 projects: 26 open, 11 closed, 1 paused. The status of each project is the last column of the catalogue in [projects/README.md](projects/README.md).

- Reopened: 01, 02 and 10. The 2026-12-28 audit classed them OPEN. Their 2026-12-16 closed markers are kept as records and no longer apply. For 01 the earlier confirmatory scan stays closed as a result, and for 10 direct dating stays closed; the reopened work follows the updated plans.
- Closed, unchanged: 04, 07, 09, 15, 21 and 22. 09 is kept as a teaching example.
- Closed / scooped: 06, the genus-wide NLR catalogue.
- Closed, restart only after reframing: 11, 12, 20 and 26.
- Paused: 18, because TRASH could not be installed.
- 31 is open but partly scooped. Its short-read step compares HipSTR and ConSTRain. The novelty audit of 31–38 is in [NOVELTY_AUDIT_31_38_20270102.md](NOVELTY_AUDIT_31_38_20270102.md).

The 2026-12-16 archived tables below are kept as records. Where they list 01, 02 or 10 as archived, the 2027-01-02 decision above applies.

38 个课题的当前状态：开放 26 个，关闭 11 个，暂停 1 个。每个课题的状态见 [projects/README.md](projects/README.md) 目录的最后一列。

- 重新开放：01、02、10。2026-12-28 的审查把它们归为 OPEN。它们 2026-12-16 的关闭标记作为记录保留，不再适用。01 此前的确认性扫描作为结果仍保持关闭，10 的直接定年仍保持关闭；重新开放的工作按更新后的计划进行。
- 保持关闭：04、07、09、15、21、22。09 作为教学示例保留。
- 已关闭 / 已被抢先：06，葡萄属范围的 NLR 目录。
- 保持关闭，只有在重新定位之后才能重新启动：11、12、20、26。
- 暂停：18，因为 TRASH 未能安装。
- 31 开放但部分已被抢先，其短读长步骤比较 HipSTR 和 ConSTRain。31–38 的新颖性审查见 [NOVELTY_AUDIT_31_38_20270102.md](NOVELTY_AUDIT_31_38_20270102.md)。

下面 2026-12-16 的归档表作为记录保留。其中把 01、02 或 10 列为归档的地方，以上面 2027-01-02 的决定为准。

## Tier 0. Data base

| # | Project | 2026-12-16 role |
| --- | --- | --- |
| 28 | [Inclusion rules and versioned panels for public high-quality Vitaceae genomes](projects/28-hq-genome-inclusion-panels/) | Rule D: 290 assemblies, 6 genera, 48 names (pure-species T1/T2 210, hybrid T1/T2 73, T3 outgroup 7). Gene annotation 205, of which 185 pair to a borrowed coordinate-matched FASTA. T1 TE annotation 18. Protein 17. Primaries 249 and same-slot alternates 41. Panels P1=32, P2=12, P3=49 of the old 51, P4=131. Excludes 69 fragments and 36 assemblies larger than 900 MB that are not *Tetrastigma*. |
| 08 | [A harmonised identity table for public grape resequencing panels](projects/08-harmonised-sample-panel/) | Assembly layer cites 28 (452 public nuclear primaries, then rule D 290, then 249 primaries). Short-read layer collapses clones in DS10, then deduplicated DS12 and DS02, for projects 17, 14 and 23. |

## Tier 1. Priority line

The order is the dependency order.

| # | Project | 2026-12-16 role |
| --- | --- | --- |
| 25 | [Transposable-element annotation methods, library curation and automation](projects/25-te-annotation-methods/) | Before 27 and 14. Benchmark the 18 existing T1 TE annotations. Mask coding sequence with CDS from the 205 paired gene annotations. Freeze a P2 library before any new de novo run on the 249. |
| 27 | [Model-based analysis of transposable elements and tandem repeats across Vitaceae reference genomes](projects/27-model-based-te-and-tandem-repeats/) | The 157-assembly list is retired. Input is the 249 primaries. TE content is counted on T1/T2 only. Six *Tetrastigma* T3 assemblies are a genome-size control. No *Cayratia*, no *Leea*, no chromosome-level *Tetrastigma*. |
| 17 | [Large inversions: discovery in assemblies, population genotyping and suppressed recombination](projects/17-large-inversions-in-populations/) | Discovery: 20 cultivated T1 plus 101 East Asian wild T1/T2, against PN40024, after the P2 pilot of 12. Frequencies from public short reads. *Sylvestris* has no chromosome-level assembly in rule D. Biological sentences wait for 29. |
| 14 | [TE insertion polymorphisms in cultivated grape from graph genotyping](projects/14-te-insertion-polymorphisms-cultivated/) | After 17, using the same short reads. No new full EDTA run. Reuse the library from 25 and the 18 T1 TE annotations. Discovery starts from the 20 cultivated T1 assemblies. |
| 05 | [Gene presence/absence across grape pangenomes under one pipeline](projects/05-gene-pav-across-pangenomes/) | Section 1 of one paper with 06. Panel is the 49 rule D gene-annotation assemblies. Noise floor is 29. |
| 06 | [A genus-wide NLR catalogue with integrated domains and collapse checks](projects/06-vitis-pan-nlrome/) | Section 2 of that paper, on the same 49 assemblies. North American wild coverage is descriptive. Technical replicates are the 29 same-slot pairs. |
| 29 | [Concordance of republished assemblies of the same grape genotype](projects/29-assembly-republish-concordance/) | 26 materials, 40 slots, 81 comparison rows, 41 alternate assemblies. The presence/absence and breakpoint floor for 05, 06 and 17. The preregistration can be written with 05. The comparison uses assemblies already inside rule D. |
| 30 | [Haplotype structure of known resistance loci in chromosome-level grape hybrid rootstocks](projects/30-rootstock-resistance-haplotypes/) | 73 chromosome-level hybrid assemblies, 48 with a gene annotation. Not mixed into the pure-species panels. Runs beside the pure-species line. |

## Tier 2. Gated

Each row is the condition that opens the project. Until that condition is written down and met, the project stays unstarted or paused.

| # | Project | Opens when |
| --- | --- | --- |
| 18 | [Centromeres of Vitis and Muscadinia, and a check of the chr7 fusion point](projects/18-vitis-muscadinia-centromeres/) | N proportion in candidate centromere intervals of 13 muscadine T2 assemblies (12 in rule D, plus Noble) and two public Chardonnay CENH3 ChIP-seq runs from `PRJNA1021789`. Until then, candidate satellites only. |
| 16 | [Inherited and clonal structural variants on a graph: where hemizygous SVs sit and why](projects/16-graph-sv-load/) | The public phased Cabernet Sauvignon trio in DS18 can separate inherited from clonal hemizygous structural variants. The panel after that gate is P4 (131). Not started. The runs-of-homozygosity and load analysis is not part of this page. |
| 23 | [Family parentage and relationship QC on public grape records](projects/23-family-parentage/) | After the public clone-collapsed table from 08, and after a literature trio is named in the preregistration. Private pedigrees stay outside this repository. This round yields to 17. |
| 24 | [Pedigree and linkage-disequilibrium recombination maps in grape](projects/24-recombination-maps/) | Family maps stay closed until 23 returns a usable public family. The linkage-disequilibrium map is not opened before recombination suppression is tested in 17. |
| 03 | [Endogenous florendovirus insertions across grape haplotypes](projects/03-endogenous-florendoviruses/) | Virus-protein seed accessions are locked in a new preregistration, and the P2 pilot of project 17 has not exposed a coordinate failure. Hybrids stay out. Not scheduled this round. |
| 13 | [Somatic mutation spectra across grape cultivars, with rates where clone dates are known](projects/13-somatic-mutation-spectra-across-cultivars/) | Dated, independent clone branches reach the minimum written in the preregistration. Until then the project stays paused. The three explanations of the chromosome 2 loss of heterozygosity stay side by side. |
| 19 | [Cross-species allele-specific expression and cis/trans regulatory divergence](projects/19-public-rnaseq-on-t2t/) | Project 17 or 14 needs an expression check. Only then consider `PRJNA260535` and `PRJNA434655`. Neither is downloaded this round. |

## Archived / Closed

Folders, preregistrations and failure notes stay in place. Each README and STATUS page carries the same 2026-12-16 banner. Results on these pages are lessons or description. They are not confirmatory evidence.

| # | Project | Closed because | Continued by |
| --- | --- | --- | --- |
| 01 | [Telomeres and interstitial telomeric repeats](projects/01-telomere-and-interstitial-telomeric-repeats/) | Confirmatory telomere scan closed. The decoy-motif control failed, and some thresholds were changed after results were seen. | Interstitial-telomere check only, on 18, after that gate. [STATUS](projects/01-telomere-and-interstitial-telomeric-repeats/STATUS.md). |
| 02 | [45S and 5S rDNA arrays](projects/02-rdna-arrays/) | Standalone rDNA paper paused and closed. The pilot never ran, and matched long reads are missing for most assemblies. | No successor. [STATUS](projects/02-rdna-arrays/STATUS.md). |
| 04 | [Virus discovery in public data](projects/04-virus-discovery-in-public-data/) | Whole-library virus discovery left the main line. | No successor. [STATUS](projects/04-virus-discovery-in-public-data/STATUS.md). |
| 07 | [Stilbene and aroma gene families](projects/07-metabolic-gene-families/) | The STS test missed its pre-set threshold. The aroma draft is frozen. | No public successor. [STATUS](projects/07-metabolic-gene-families/STATUS.md). |
| 09 | [Berry colour locus](projects/09-berry-colour-locus-graph/) | Novelty was not enough for a main-line paper. Kept as a graph-genotyping teaching example. | No paper successor. A published colour inversion is checked inside 17 if it appears there. [STATUS](projects/09-berry-colour-locus-graph/STATUS.md). |
| 10 | [ARG domestication timing](projects/10-arg-domestication-timing/) | Dating calibration failed. | No successor. [STATUS](projects/10-arg-domestication-timing/STATUS.md). |
| 11 | [Sequence-to-expression models](projects/11-sequence-to-function-models/) | Left the main line. | No successor. [STATUS](projects/11-sequence-to-function-models/STATUS.md). |
| 12 | [Cross-crop convergent domestication](projects/12-convergent-domestication-cross-crop/) | Left the main line. | No successor. [STATUS](projects/12-convergent-domestication-cross-crop/STATUS.md). |
| 15 | [Graph introgression](projects/15-graph-introgression/) | The wild-to-cultivated graph plan was not started and is closed. | 30, for hybrid rootstock haplotypes only. The introgression plan itself has no successor. [STATUS](projects/15-graph-introgression/STATUS.md). |
| 20 | [Ancient seeds on a graph](projects/20-ancient-seeds-on-graph/) | Left the main line. | No successor. [STATUS](projects/20-ancient-seeds-on-graph/STATUS.md). |
| 21 | [GWAS meta-analysis](projects/21-gwas-meta-and-cross-ancestry-prediction/) | No aligned public phenotype table. Feasibility score was 1. | No successor. [STATUS](projects/21-gwas-meta-and-cross-ancestry-prediction/STATUS.md). |
| 22 | [Sex-determining region](projects/22-sex-region-population-level/) | No reliable public sex records for wild plants. | No successor. [STATUS](projects/22-sex-region-population-level/STATUS.md). |
| 26 | [Mitochondrial genomes and NUMTs](projects/26-mitochondrial-genomes/) | Kept downgraded and closed. The defining question was never chosen. | No successor in this repository. Chloroplast methods stay in grapevine-plastid. [STATUS](projects/26-mitochondrial-genomes/STATUS.md). |

## Appendix: frozen scores of 2026-11-14

Moved here on 2026-12-16. Scores, the independent re-scoring and the adjustment register are unchanged. Projects 23 to 30 remain unscored.


## 2026-12-15 现状对照注记（按各项目 STATUS 核对）

The score table below is the freeze of 2026-11-14 and is not revised here. A high frozen score is not a signal to start. Read the project STATUS page first. Checked against those STATUS pages on 2026-12-15 (UTC+8):

- **01** Telomeres. An earlier scan was closed as descriptive because the decoy-motif negative control did not pass, and some thresholds were changed after results had been seen. Nothing from that run is confirmatory. Restart only as a new study.
- **10** Ancestral recombination graphs. The simulation calibration did not pass, and a later calibration rule was set after that result was seen. This is a completed failure of direct dating, not a risk that might fail later. Real-data dates from that later rule were not found. The methods-paper fallback is the path unless a new preregistered calibration passes.
- **07** Stilbene and aroma families. The STS permutation test did not meet its pre-set threshold and stays exploratory. The aroma (CCD/LOX) draft is paused, and its power simulation was not run.
- **18** Centromeres. Paused. TRASH was never installed successfully, and the CENH3 ChIP-seq download and alignment check are not finished. No satellite result exists.
- **02** rDNA arrays. Matched long reads are missing for most assemblies, so the main test was narrowed and the pilot never ran. FISH site-count controls exist only for species that have them in the Plant rDNA database, which is too few for the planned site-recall comparison.

Projects 23 to 27 are not in the frozen score table. They have README and STATUS pages and are not scored.

Scores were frozen on 2026-11-14 (UTC+8). Each project is scored 1–3 on three axes and ranked by the **sum** F + N + E (not the product). Any later change is recorded in the adjustment register at the end of this page with the date, the old and new values, the reason, and whether any results had been seen.

- **Feasibility (F)**: can it be done with public data now? 3 = all inputs are public and their accessions were checked in the archive APIs; 2 = inputs are public, but some require manual curation, are only partly suitable (for example gapped assemblies, or calibration data from one cultivar), or carry unverified accessions; 1 = depends on data that may not be public (phenotypes, recorded sex, documented dates). F is scored on the project's main paper; data needed only by a follow-up paper are stated in that project's paper split (for example, the rate paper of project 13 requires documented clone dates).
- **Novelty (N)**: after the literature checks. 3 = not found in grape; 2 = partly done, with a clear narrower gap remaining; 1 = mostly done, with only a small or technical gap remaining. Novelty is judged within grape only: a precedent in another species does not lower the score.
- **Effort (E), higher = less effort**: each project's effort range is given in its README under Rough estimates, and a project is assigned by the upper end of that range. 3 = upper end at most 6 weeks for one person; 2 = upper end more than 6 weeks and at most 4 months; 1 = upper end more than 4 months, or a step with a stated high risk of having to start again (calibration, GPU training).

| Upper end of the estimated effort | E | Tier |
|---|---|---|
| 6 weeks or less | 3 | Quick |
| more than 6 weeks, up to 4 months | 2 | Medium |
| more than 4 months, or a high-risk step | 1 | Large |

Projects are sorted by total score, highest first. Equal totals are broken in this order: (a) lower E first, so that the project with higher F + N comes before the faster one; (b) higher N; (c) the project's number in the previous draft (v0.2), given in the Previous # column so the order can be checked.

Scores were set by one integrator from the literature checks and then compared with an independent second scoring (see Independent re-scoring below); every score changed as a result is recorded in the adjustment register.

| # | Project | F | N | E | Total | Tier | Previous # | Why this rank |
|---|---|---|---|---|---|---|---|---|
| 01 | [Telomeres and interstitial telomeric repeats across near-complete grape haplotypes](projects/01-telomere-and-interstitial-telomeric-repeats/) | 3 | 2 | 3 | 8 | Quick | 01 | Assemblies are already public and the scan is cheap; single T2T papers report telomeres, but no cross-haplotype comparison was found. |
| 02 | [45S and 5S rDNA arrays in near-complete grape assemblies](projects/02-rdna-arrays/) | 3 | 2 | 3 | 8 | Quick | 02 | Uses assemblies only; arrays are often truncated, so the product is a careful catalogue with completeness flags. |
| 03 | [Endogenous florendovirus insertions across grape haplotypes](projects/03-endogenous-florendoviruses/) | 3 | 2 | 2 | 7 | Medium | 03 | Requires assemblies only and small compute, but the estimated effort is 1–2 months, so E = 2; insertion presence/absence across haplotypes was not found. |
| 04 | [Virus discovery across public grape RNA-seq and unmapped reads](projects/04-virus-discovery-in-public-data/) | 3 | 2 | 2 | 7 | Medium | 04 | Data are public but large (all public grape RNA-seq runs), and the estimated effort is 1–2 months, so E = 2 and the tier is Medium, not Quick. |
| 05 | [Gene presence/absence across grape pangenomes under one pipeline](projects/05-gene-pav-across-pangenomes/) | 3 | 2 | 2 | 7 | Medium | 06 | All inputs are public; pangenomes report PAV with different pipelines, and a unified comparison was not found. |
| 06 | [A genus-wide NLR catalogue with integrated domains and collapse checks](projects/06-vitis-pan-nlrome/) | 3 | 2 | 2 | 7 | Medium | 07 | Public haplotypes span cultivated, North American, Asian and *Muscadinia* lineages; a genus-wide catalogue with integrated domains was not found. |
| 07 | [Copy number and birth–death of stilbene and aroma gene families (STS, TPS, CCD, LOX)](projects/07-metabolic-gene-families/) | 3 | 2 | 2 | 7 | Medium | 08 | Family studies exist for single references; birth–death rates across many near-complete haplotypes were not found. Splits into two papers. |
| 08 | [A harmonised identity table for public grape resequencing panels](projects/08-harmonised-sample-panel/) | 3 | 2 | 2 | 7 | Medium | 09 | A shared base for most population projects here; clone identification and cultivar-origin studies exist, but no cross-panel identity resource was found. |
| 09 | [Graph genotyping of the berry colour locus](projects/09-berry-colour-locus-graph/) | 3 | 1 | 3 | 7 | Quick | 10 | Quick, uses public graphs and panels; novelty is limited because the locus and its sports are well studied. |
| 10 | [Ancestral recombination graphs for hundreds of grape genomes and domestication timing](projects/10-arg-domestication-timing/) | 2 | 3 | 1 | 6 | Large | 11 | The only direction confirmed as not done, but calibration under clonal propagation is a real risk, so it ranks below the quicker projects. |
| 11 | [Sequence-to-expression models and plant foundation models evaluated on grape](projects/11-sequence-to-function-models/) | 2 | 3 | 1 | 6 | Large | 12 | Only a conference abstract exists for grape; T2T and many RNA-seq runs are public. E = 1 because the estimated effort reaches 5 months and GPU access and leakage control are high-risk steps. |
| 12 | [Convergent domestication: grape compared with other crops in one pipeline](projects/12-convergent-domestication-cross-crop/) | 2 | 3 | 1 | 6 | Large | 13 | Public data are ample and the comparison was not found; the hard parts are the null model and orthology. |
| 13 | [Somatic mutation spectra across grape cultivars, with rates where clone dates are known](projects/13-somatic-mutation-spectra-across-cultivars/) | 2 | 2 | 2 | 6 | Medium | 05 | Clone data for several cultivars are public; single-cultivar studies exist, including a 23-clone Pinot noir study, so N = 2; a cross-cultivar spectrum with one pipeline and a time-calibrated somatic rate were not found. |
| 14 | [TE insertion polymorphisms in cultivated grape from graph genotyping](projects/14-te-insertion-polymorphisms-cultivated/) | 2 | 2 | 2 | 6 | Medium | 14 | Narrowed: wild *V. amurensis* already has a population TE study; cultivated *V. vinifera* on a graph does not. |
| 15 | [Introgression on a graph pangenome: wild-to-cultivated and hybrid cultivars](projects/15-graph-introgression/) | 2 | 2 | 2 | 6 | Medium | 15 | Introgression is well studied on linear references; the SV level and multi-species painting of hybrids on T2T or graph references were not found. |
| 16 | [Inherited and clonal structural variants on a graph: where hemizygous SVs sit and why](projects/16-graph-sv-load/) | 2 | 2 | 2 | 6 | Medium | 16 | Load on linear references has already been studied; the contribution is a method improvement (less reference bias, one genotyping pipeline) and a test that separates inherited from clonal SVs. |
| 17 | [Large inversions: discovery in assemblies, population genotyping and suppressed recombination](projects/17-large-inversions-in-populations/) | 2 | 2 | 2 | 6 | Medium | 17 | Inversions appear in SV studies and single T2T assemblies; a population-scale inversion atlas was not found. F = 2 because breakpoint validation requires long reads, which exist for only part of the panel [待确认: long-read coverage per accession]. |
| 18 | [Centromeres of Vitis and Muscadinia, and a check of the chr7 fusion point](projects/18-vitis-muscadinia-centromeres/) | 2 | 2 | 2 | 6 | Medium | 18 | A cross-genus comparison was not found; CENH3 data exist only for Chardonnay and no *Muscadinia* assembly is gap-free, so feasibility is partial. |
| 19 | [Cross-species allele-specific expression and cis/trans regulatory divergence](projects/19-public-rnaseq-on-t2t/) | 2 | 2 | 2 | 6 | Medium | 19 | The atlas is quick; sQTL was not found for grape; pan-eQTL is limited by genotype–expression pairing, so the work splits into three papers of different risk. |
| 20 | [Archaeological grape seeds: graph mapping and low-coverage imputation](projects/20-ancient-seeds-on-graph/) | 2 | 2 | 2 | 6 | Medium | 20 | Several ancient datasets are public; graph-based mapping and imputation for grape seeds were not found. |
| 21 | [Meta-analysis of public GWAS, cross-ancestry genomic prediction and SV markers](projects/21-gwas-meta-and-cross-ancestry-prediction/) | 1 | 2 | 2 | 5 | Medium | 21 | The gaps hold in the literature checks, but whether phenotypes and summary statistics are public is unknown, so an inventory comes first. |
| 22 | [Population-level evolution of the sex-determining region (demoted)](projects/22-sex-region-population-level/) | 1 | 1 | 2 | 4 | Medium | 22 | Demoted: the cross-genus comparison is done; what remains needs reliable sex records in wild panels, or new experiments. |

The order follows the total score rather than the tier. Two Quick projects lead; the third Quick project (09) ranks after the Medium projects with the same total because its novelty is low. The one direction confirmed as not done in grape at all (project 10, ARGs for hundreds of samples) has E = 1 because calibration under clonal propagation was scored as a high-risk step. The 2026-12-15 status note records that the simulation calibration has already failed; the methods-paper fallback remains.

## Independent re-scoring

A second scorer scored all 22 projects on the same three axes before seeing the scores on this page, reading only each project's gap, data, and analysis steps (excluding the effort estimates). Agreement with the frozen scores of 2026-11-14:

| Axis | Exact agreement | Quadratic-weighted κ |
|---|---|---|
| F | 16/22 | 0.595 |
| N | 17/22 | 0.455 |
| E | 18/22 | 0.750 |

No project differed by 2 points on any axis. Most scores are 2, so κ is sensitive to a few projects and is given for reference only.

One difference was adopted: project 13 (somatic mutation spectra) had N lowered from 3 to 2, because a published study of 23 Pinot noir clones ([Callipo et al. 2026](https://doi.org/10.1186/s13059-026-04184-x)) already covers part of the gap. The other differences keep the scores above: some arise from a different novelty definition (the second scorer also counted precedents in other species, which this page does not), and the effort differences arise from the second scorer not reading the effort estimates. Open points raised by the second scorer are marked [待确认] on the project pages.

## Adjustment register

| Date | Project | Axis | Old | New | Reason | Results seen? |
|---|---|---|---|---|---|---|
| 2026-11-14 | [03](projects/03-endogenous-florendoviruses/) | E | 3 | 2 | Effort estimate is 1–2 months (statistics review ①-1) | no results exist |
| 2026-11-14 | [04](projects/04-virus-discovery-in-public-data/) | E | 3 | 2 | Effort estimate is 1–2 months and the download is all public grape RNA-seq, not small (statistics review ①-1, methods review ②-15) | no results exist |
| 2026-11-14 | [13](projects/13-somatic-mutation-spectra-across-cultivars/) | N | 3 | 2 | Independent re-scoring: a published 23-clone Pinot noir study (Callipo et al. 2026, doi:10.1186/s13059-026-04184-x, checked in Crossref) already covers part of the gap; the narrower cross-cultivar gap remains | no results exist |
