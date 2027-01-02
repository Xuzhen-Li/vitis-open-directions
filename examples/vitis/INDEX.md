# Project-by-module index

How to read this page from 2026-12-16. The working list is **30 projects: 17 active/gated + 13 archived**. Layers match [RANKING.md](RANKING.md). The appendix keeps the module matrices as they stood, with one new row each for projects 28, 29 and 30, and keeps the paper-split table that was current before this date. Cells in that historical matrix were not cleared.

Assembly input for a new comparison is rule D in [project 28](projects/28-hq-genome-inclusion-panels/README.md), not a fresh copy of an old package. Short reads stay on the old module names, in this order: DS10, then whole-genome runs in DS12 that are not already in DS10, then DS02 after the same deduplication. DS11 stays blocked.

## 2026-12-28 update

The catalogue now has 38 projects. The audit classes and the recommended execution order are in [projects/README.md](projects/README.md) and take precedence over the 2026-12-16 layers below.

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

| # | Project | Panel |
| --- | --- | --- |
| 28 | [Inclusion rules and versioned panels](projects/28-hq-genome-inclusion-panels/) | Rule D 290 (6 genera, 48 names: pure-species T1/T2 210, hybrid T1/T2 73, T3 outgroup 7). Gene annotation 205, borrowed coordinate-matched FASTA 185, T1 TE annotation 18, protein 17. Primaries 249, alternates 41. Excluded: 69 fragments and 36 assemblies larger than 900 MB that are not *Tetrastigma*. Panels P1=32, P2=12, P3=49 of 51, P4=131. |
| 08 | [Harmonised short-read identity](projects/08-harmonised-sample-panel/) | Cites 28 for assemblies (452 public nuclear primaries, rule D 290, 249 primaries). Short reads: DS10, then deduplicated DS12 and DS02. |

## Tier 1. Priority line

| # | Project | Depends on |
| --- | --- | --- |
| 25 | [TE annotation methods and a versioned library](projects/25-te-annotation-methods/) | 18 T1 TE annotations and CDS from the 205 gene annotations. Before 27 and 14. |
| 27 | [TE and tandem repeats on the 249 primaries](projects/27-model-based-te-and-tandem-repeats/) | After the 25 library freeze. T1/T2 content only. Six *Tetrastigma* T3 assemblies are a size control. |
| 17 | [Large inversions](projects/17-large-inversions-in-populations/) | Discovery 20 cultivated T1 + 101 East Asian wild T1/T2. Frequencies after the 08 clone table. Biological sentences after 29. |
| 14 | [Cultivated TE insertion polymorphisms](projects/14-te-insertion-polymorphisms-cultivated/) | After 17. Same short reads. Library from 25. No new full EDTA run. |
| 05 | [Gene presence/absence](projects/05-gene-pav-across-pangenomes/) | One paper with 06. Panel of 49. Floor from 29. |
| 06 | [NLR catalogue](projects/06-vitis-pan-nlrome/) | Section 2 of that paper. Same 49. North American wild coverage is descriptive. |
| 29 | [Republish concordance](projects/29-assembly-republish-concordance/) | 26 materials, 40 slots, 81 comparison rows. Floor for 05, 06 and 17. |
| 30 | [Hybrid rootstock haplotypes](projects/30-rootstock-resistance-haplotypes/) | 73 chromosome-level hybrids, 48 with gene annotation. Samples are not mixed into 05, P4 or the 249. |

## Tier 2. Gated

| # | Project | Opens when |
| --- | --- | --- |
| 18 | [Centromeres and the chr7 fusion](projects/18-vitis-muscadinia-centromeres/) | N proportion on 13 muscadine T2 assemblies and two Chardonnay CENH3 runs. |
| 16 | [Inherited and clonal hemizygous SVs](projects/16-graph-sv-load/) | DS18 trio separates inherited from clonal events. Then P4=131. |
| 23 | [Family parentage](projects/23-family-parentage/) | After the public clone table from 08. |
| 24 | [Recombination maps](projects/24-recombination-maps/) | Family route waits for 23. Linkage-disequilibrium route waits for the recombination test in 17. |
| 03 | [Endogenous florendoviruses](projects/03-endogenous-florendoviruses/) | Seed accessions locked, and the 17 pilot has no coordinate failure. |
| 13 | [Somatic mutation spectra](projects/13-somatic-mutation-spectra-across-cultivars/) | Enough dated independent clone branches. |
| 19 | [Public RNA-seq on PN_T2T](projects/19-public-rnaseq-on-t2t/) | Only if 17 or 14 needs expression support. Two selected RNA-seq projects, not the whole archive. |

## Archived / Closed

| # | Project | Continued by |
| --- | --- | --- |
| 01 | [Telomeres](projects/01-telomere-and-interstitial-telomeric-repeats/) | Interstitial check on 18 after the gate. Otherwise none. |
| 02 | [rDNA arrays](projects/02-rdna-arrays/) | None. |
| 04 | [Virus discovery](projects/04-virus-discovery-in-public-data/) | None. |
| 07 | [Stilbene and aroma families](projects/07-metabolic-gene-families/) | None in this repository. |
| 09 | [Berry colour](projects/09-berry-colour-locus-graph/) | Teaching example only. |
| 10 | [ARG dating](projects/10-arg-domestication-timing/) | None. |
| 11 | [Sequence-to-expression](projects/11-sequence-to-function-models/) | None. |
| 12 | [Cross-crop domestication](projects/12-convergent-domestication-cross-crop/) | None. |
| 15 | [Graph introgression](projects/15-graph-introgression/) | 30 for rootstock haplotypes only. |
| 20 | [Ancient seeds](projects/20-ancient-seeds-on-graph/) | None. |
| 21 | [GWAS meta-analysis](projects/21-gwas-meta-and-cross-ancestry-prediction/) | None. |
| 22 | [Sex-determining region](projects/22-sex-region-population-level/) | None. |
| 26 | [Mitochondria and NUMTs](projects/26-mitochondrial-genomes/) | None in this repository. |

## Working titles (Tier 0–2)

Paper identifiers already in use are kept. Projects 28, 29 and 30 use new identifiers. Archived paper identifiers are listed after this table, with "Closed:" on the title, and again unchanged in the historical appendix.

| Paper | Project | Working title | Type |
| --- | --- | --- | --- |
| X1 | [28](projects/28-hq-genome-inclusion-panels/) | Inclusion rules and versioned panels for public high-quality Vitaceae genomes (rule D: 290 / 249 / P1–P4) | Repository data note |
| I1 | [08](projects/08-harmonised-sample-panel/) | A harmonised identity table for public grape resequencing, assembly layer cited from project 28 | Resource paper |
| M1 (25) | [25](projects/25-te-annotation-methods/) | A versioned grape TE library benchmarked on 18 existing T1 annotations, before projects 27 and 14 | Methods case study |
| W1 | [27](projects/27-model-based-te-and-tandem-repeats/) | TE content on the 249 primaries (T1/T2), with six *Tetrastigma* genomes as a size control | Main paper, after 25 |
| W2 | [27](projects/27-model-based-te-and-tandem-repeats/) | Centromeric satellites across Vitaceae | Optional, and closed until project 18 passes its gate |
| Q1 | [17](projects/17-large-inversions-in-populations/) | Large inversions: discovery in 20 cultivated T1 and 101 East Asian wild assemblies, frequencies from public short reads | Main paper |
| N1 | [14](projects/14-te-insertion-polymorphisms-cultivated/) | TE insertion polymorphisms in cultivated grape, reusing the project 25 library and the project 17 short reads | Main paper, after 17 |
| N2 | [14](projects/14-te-insertion-polymorphisms-cultivated/) | Solo-LTR formation | Appendix until frequencies exist |
| F1 | [05](projects/05-gene-pav-across-pangenomes/) | How much gene presence/absence on the 49-assembly panel is produced by the pipeline | Section 1 of the joint paper |
| F2 | [05](projects/05-gene-pav-across-pangenomes/) | Joint paper with project 06, two sections, noise floor from project 29 | Decided structure, not an optional merger |
| G1 | [06](projects/06-vitis-pan-nlrome/) | NLR catalogue as section 2 of the project 05 paper; North American wild coverage is descriptive | Section 2 |
| Y1 | [29](projects/29-assembly-republish-concordance/) | False gene presence/absence and breakpoints from republishing the same grape haplotype | Methods short paper |
| Z1 | [30](projects/30-rootstock-resistance-haplotypes/) | Haplotype structure of known resistance loci in 73 chromosome-level hybrid rootstocks | Resource catalogue |
| C1 | [03](projects/03-endogenous-florendoviruses/) | Endogenous florendoviruses across the grape pangenome | Gated |
| E1 | [13](projects/13-somatic-mutation-spectra-across-cultivars/) | Somatic mutation spectra across grape cultivars | Gated |
| E2 | [13](projects/13-somatic-mutation-spectra-across-cultivars/) | An upper bound on the somatic mutation rate from dated clones | Gated on dated branches |
| P1 | [16](projects/16-graph-sv-load/) | Inherited and clonal hemizygous structural variants in grape | Gated on the DS18 trio |
| R1 | [18](projects/18-vitis-muscadinia-centromeres/) | Centromeres of Vitis and Muscadinia | Gated on the N proportion and two CENH3 runs |
| R2 | [18](projects/18-vitis-muscadinia-centromeres/) | The Vitis side of the chr7 fusion | Gated with R1 |
| S1 | [19](projects/19-public-rnaseq-on-t2t/) | A uniform T2T expression atlas from public RNA-seq | Gated; opened only if 17 or 14 needs it |
| S2 | [19](projects/19-public-rnaseq-on-t2t/) | Expression and splicing QTL from public grape RNA-seq | Retired 2026-12-28 |
| S3 | [19](projects/19-public-rnaseq-on-t2t/) | Allele-specific expression in heterozygous grape cultivars | Gated with S1 |
| P1 (23) | [23](projects/23-family-parentage/) | Testing reported grape pedigrees with public whole-genome data | Gated on the project 08 clone table |
| R1 (24) | [24](projects/24-recombination-maps/) | Linkage-disequilibrium recombination landscapes | Gated on project 17 |
| R2 (24) | [24](projects/24-recombination-maps/) | Pedigree recombination from public families | Gated on project 23 |

## Inputs

| Input | What it is on 2026-12-16 | Used by |
| --- | --- | --- |
| Rule D, 290 assemblies | Public high-quality screen: 6 genera, 48 names | 28, and every assembly comparison |
| 249 primaries | One assembly per same-slot republication | 27, and full counts inside 17 |
| 41 alternates; 26 materials; 40 slots; 81 comparison rows | Same-genotype pipeline noise | 29, then 05, 06 and 17 |
| 185 borrowed FASTA pairs | 185 of the 205 gene annotations, paired to a FASTA in the same coordinate system | 28, then any coordinate work on those annotations |
| P1=32, P2=12, P3=49 of 51, P4=131 | Versioned draws from the 290 | Named on each project page |
| DS10, then DS12 whole-genome runs not already in DS10, then DS02 after deduplication | Public short reads | 08, then 17, 14 and 23 |
| DS11 | Blocked this round | Not downloaded |
| Old DS01–DS23 names | Kept so existing pages still resolve | Historical matrix in the appendix |

## Dependencies

1. Project 28 is before every assembly comparison. Projects cite a panel version, not a private path.
2. The population layer of project 08 is before frequencies in projects 17 and 14, and before project 23.
3. Project 25 freezes a P2 library before project 14 genotypes insertions and before project 27 measures content on the 249.
4. The floor from project 29 is before any biological presence/absence sentence in project 05 and before any biological breakpoint sentence in project 17. The project 29 preregistration may be written at the same time as project 05. The comparison itself uses assemblies already in rule D.
5. The N-proportion gate of project 18 is before any functional-centromere sentence in project 27.
6. Project 23 is before the family route of project 24. Project 17's recombination test is before the linkage-disequilibrium route of project 24.
7. Project 30 does not share samples with the pure-species panels of projects 05, P4 or the 249-primary content analysis.

## Archived paper identifiers

Titles below are the pre-2026-12-16 working titles, prefixed with "Closed:". The folders are unchanged.

| Paper | Project | Working title | Type |
| --- | --- | --- | --- |
| A1 | [01](projects/01-telomere-and-interstitial-telomeric-repeats/) | Closed: Telomere and ITS variation across near-complete grape haplotypes | short paper or data note |
| A2 | [01](projects/01-telomere-and-interstitial-telomeric-repeats/) | Closed: Joint repeat-array paper with project 02 (rDNA) | optional merger |
| B1 | [02](projects/02-rdna-arrays/) | Closed: rDNA arrays in near-complete grape assemblies | short paper or data note |
| D1 | [04](projects/04-virus-discovery-in-public-data/) | Closed: Viruses in public grape sequencing data | resource paper |
| H1 | [07](projects/07-metabolic-gene-families/) | Closed: Stilbene synthase arrays across grape haplotypes | short paper |
| H2 | [07](projects/07-metabolic-gene-families/) | Closed: Aroma gene families (TPS, CCD, LOX) across grape haplotypes | paper |
| J1 | [09](projects/09-berry-colour-locus-graph/) | Closed: Graph genotyping of the grape colour locus | short methods note |
| K1 | [10](projects/10-arg-domestication-timing/) | Closed: Calibrating ARG methods for a clonally propagated crop | methods paper (fallback if dating fails) |
| K2 | [10](projects/10-arg-domestication-timing/) | Closed: Domestication timing and allele ages in grape from ARGs | main paper |
| L1 | [11](projects/11-sequence-to-function-models/) | Closed: How well do plant sequence models transfer to grape | methods paper |
| M1 | [12](projects/12-convergent-domestication-cross-crop/) | Closed: Convergent domestication signals in grape and other crops | main paper |
| O1 | [15](projects/15-graph-introgression/) | Closed: Structural-variant introgression in cultivated grape | main paper |
| O2 | [15](projects/15-graph-introgression/) | Closed: Multi-species ancestry of grape hybrids and rootstocks | paper |
| T1 | [20](projects/20-ancient-seeds-on-graph/) | Closed: Graph mapping and imputation for ancient grape seeds | methods/application paper |
| U1 | [21](projects/21-gwas-meta-and-cross-ancestry-prediction/) | Closed: Public grape GWAS data: inventory and meta-analysis | short paper, only if the inventory passes |
| U2 | [21](projects/21-gwas-meta-and-cross-ancestry-prediction/) | Closed: Cross-ancestry genomic prediction in grape | paper |
| U3 | [21](projects/21-gwas-meta-and-cross-ancestry-prediction/) | Closed: An SV marker panel from graph genotypes | data note |
| V1 | [22](projects/22-sex-region-population-level/) | Closed: Population diversity and genealogy of grape sex-region haplotypes | short paper |
| O1 (26) | [26](projects/26-mitochondrial-genomes/) | Closed: Grape mitochondrial assembly graphs and organelle-derived nuclear masks on PN_T2T | data note or short paper |
| O2 (26) | [26](projects/26-mitochondrial-genomes/) | Closed: Heteroplasmy in grape, only if O1 passes. Maternal phylogeny (former option c) is out of scope | follow-up |

## Appendix: module matrices and paper split before 2026-12-16

The matrices below are the previous index. Rows for projects 28, 29 and 30 were added on 2026-12-16. No older cell was cleared. Paper titles in this appendix are the titles as of 2026-12-04 and are not rewritten.


How the projects are split from shared data and analysis modules. A filled cell means the project uses that module. The same links appear in each project README and in each module's 'Used by projects' list; [`CHECK.md`](CHECK.md) confirms that the three agree.

## Data modules

| Project | DS01 | DS02 | DS03 | DS04 | DS05 | DS06 | DS07 | DS08 | DS09 | DS10 | DS11 | DS12 | DS13 | DS14 | DS15 | DS16 | DS17 | DS18 | DS19 | DS20 | DS21 | DS22 | DS23 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [01](projects/01-telomere-and-interstitial-telomeric-repeats/) | ● | ● | ● |  | ● |  | ● | ● |  |  |  |  |  |  |  | ● | ● |  |  |  |  |  |  |
| [02](projects/02-rdna-arrays/) | ● | ● | ● |  | ● |  |  | ● |  |  |  |  |  |  |  | ● | ● |  |  |  |  |  |  |
| [03](projects/03-endogenous-florendoviruses/) | ● | ● | ● | ● | ● | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [04](projects/04-virus-discovery-in-public-data/) | ● |  |  |  |  |  |  |  |  | ● |  | ● |  |  | ● |  |  |  |  |  |  |  |  |
| [05](projects/05-gene-pav-across-pangenomes/) | ● | ● | ● | ● |  | ● | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [06](projects/06-vitis-pan-nlrome/) | ● | ● | ● | ● |  | ● |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [07](projects/07-metabolic-gene-families/) | ● | ● | ● |  |  |  | ● | ● |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [08](projects/08-harmonised-sample-panel/) | ● | ● | ● |  |  |  |  |  |  | ● | ● | ● |  |  |  |  |  |  |  |  |  |  |  |
| [09](projects/09-berry-colour-locus-graph/) | ● | ● | ● |  |  |  |  |  |  | ● |  | ● |  |  |  |  |  |  |  |  |  |  |  |
| [10](projects/10-arg-domestication-timing/) | ● |  |  | ● |  | ● |  | ● |  | ● | ● | ● |  |  |  |  |  |  |  |  |  |  |  |
| [11](projects/11-sequence-to-function-models/) | ● | ● |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |
| [12](projects/12-convergent-domestication-cross-crop/) | ● |  |  |  |  |  |  |  |  | ● |  | ● |  |  |  |  |  |  |  |  | ● |  |  |
| [13](projects/13-somatic-mutation-spectra-across-cultivars/) | ● | ● |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |
| [14](projects/14-te-insertion-polymorphisms-cultivated/) | ● | ● | ● |  |  |  | ● |  |  | ● |  | ● |  |  |  |  |  |  |  |  |  |  |  |
| [15](projects/15-graph-introgression/) | ● | ● | ● | ● |  |  |  |  |  | ● |  | ● |  |  |  |  |  |  | ● |  |  |  |  |
| [16](projects/16-graph-sv-load/) | ● | ● | ● |  |  |  |  |  |  | ● |  | ● | ● |  |  |  |  | ● |  |  |  |  | ● |
| [17](projects/17-large-inversions-in-populations/) | ● | ● | ● |  |  |  | ● |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  | ● |
| [18](projects/18-vitis-muscadinia-centromeres/) | ● | ● | ● |  | ● |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |
| [19](projects/19-public-rnaseq-on-t2t/) | ● | ● |  |  |  |  |  |  |  | ● |  |  |  |  | ● |  |  | ● |  |  |  |  | ● |
| [20](projects/20-ancient-seeds-on-graph/) |  | ● |  |  |  |  |  |  |  | ● |  | ● |  | ● |  |  |  |  |  |  |  |  |  |
| [21](projects/21-gwas-meta-and-cross-ancestry-prediction/) | ● | ● |  |  |  |  |  |  |  | ● |  | ● |  |  |  |  |  |  |  |  |  | ● |  |
| [22](projects/22-sex-region-population-level/) | ● |  |  |  |  |  |  |  | ● | ● |  |  |  |  |  |  |  |  |  | ● |  |  |  |
| [23](projects/23-family-parentage/) | ● | ● |  |  |  |  |  |  |  | ● | ● | ● |  |  |  |  |  | ● |  |  |  |  |  |
| [24](projects/24-recombination-maps/) | ● | ● |  |  |  |  |  | ● |  | ● | ● | ● |  |  |  |  |  |  |  |  |  |  |  |
| [25](projects/25-te-annotation-methods/) | ● | ● | ● |  | ● |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |
| [26](projects/26-mitochondrial-genomes/) | ● | ● | ● | ● |  | ● |  | ● |  | ● |  |  |  |  |  | ● |  |  |  |  |  |  |  |
| [27](projects/27-model-based-te-and-tandem-repeats/) | ● | ● | ● |  | ● |  |  | ● |  |  |  |  |  |  | ● | ● |  |  |  |  |  |  |  |
| [28](projects/28-hq-genome-inclusion-panels/) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |
| [29](projects/29-assembly-republish-concordance/) | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |
| [30](projects/30-rootstock-resistance-haplotypes/) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |

## Analysis modules

| Project | AM01 | AM02 | AM03 | AM04 | AM05 | AM06 | AM07 | AM08 | AM09 | AM10 | AM11 | AM12 | AM13 | AM14 | AM15 | AM16 | AM17 | AM18 | AM19 | AM20 | AM21 | AM22 | AM23 | AM24 | AM25 | AM26 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [01](projects/01-telomere-and-interstitial-telomeric-repeats/) | ● |  |  |  | ● |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [02](projects/02-rdna-arrays/) | ● |  |  |  | ● |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [03](projects/03-endogenous-florendoviruses/) | ● |  |  |  | ● | ● |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |
| [04](projects/04-virus-discovery-in-public-data/) | ● | ● |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |
| [05](projects/05-gene-pav-across-pangenomes/) | ● |  |  |  | ● |  |  | ● | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [06](projects/06-vitis-pan-nlrome/) | ● |  |  |  | ● |  |  | ● | ● |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |
| [07](projects/07-metabolic-gene-families/) | ● |  |  |  | ● |  |  | ● | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [08](projects/08-harmonised-sample-panel/) | ● | ● | ● | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [09](projects/09-berry-colour-locus-graph/) | ● |  | ● |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [10](projects/10-arg-domestication-timing/) | ● |  | ● | ● |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  | ● |
| [11](projects/11-sequence-to-function-models/) | ● | ● |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  | ● |  |  |  |  |
| [12](projects/12-convergent-domestication-cross-crop/) | ● |  | ● |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |
| [13](projects/13-somatic-mutation-spectra-across-cultivars/) | ● | ● | ● | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |
| [14](projects/14-te-insertion-polymorphisms-cultivated/) | ● |  |  |  | ● | ● | ● |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |
| [15](projects/15-graph-introgression/) | ● |  | ● |  |  |  | ● |  |  |  |  |  | ● |  |  |  |  | ● |  |  |  |  |  |  |  |  |
| [16](projects/16-graph-sv-load/) | ● |  | ● | ● |  |  | ● |  |  |  |  | ● |  |  |  |  |  | ● |  |  |  |  |  |  |  | ● |
| [17](projects/17-large-inversions-in-populations/) | ● |  |  |  | ● | ● | ● |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |
| [18](projects/18-vitis-muscadinia-centromeres/) | ● |  |  |  | ● | ● |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [19](projects/19-public-rnaseq-on-t2t/) | ● | ● | ● | ● |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  | ● |  |  |  |  | ● |
| [20](projects/20-ancient-seeds-on-graph/) | ● |  |  |  |  |  | ● |  |  |  |  |  | ● |  |  |  | ● |  |  |  |  |  |  |  |  |  |
| [21](projects/21-gwas-meta-and-cross-ancestry-prediction/) |  |  | ● | ● |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |
| [22](projects/22-sex-region-population-level/) | ● |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |
| [23](projects/23-family-parentage/) | ● |  | ● | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |
| [24](projects/24-recombination-maps/) |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |
| [25](projects/25-te-annotation-methods/) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [26](projects/26-mitochondrial-genomes/) | ● |  | ● |  | ● | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [27](projects/27-model-based-te-and-tandem-repeats/) | ● |  |  |  | ● | ● |  |  |  | ● |  |  |  |  | ● |  |  |  | ● |  |  | ● |  |  |  |  |
| [28](projects/28-hq-genome-inclusion-panels/) |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [29](projects/29-assembly-republish-concordance/) |  |  |  |  |  | ● |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [30](projects/30-rootstock-resistance-haplotypes/) |  |  |  |  |  | ● |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

## Papers

Each project splits into one or more papers. Papers share the project's modules.

| Paper | Project | Working title | Type |
|---|---|---|---|
| A1 | [01](projects/01-telomere-and-interstitial-telomeric-repeats/) | Telomere and ITS variation across near-complete grape haplotypes | short paper or data note |
| A2 | [01](projects/01-telomere-and-interstitial-telomeric-repeats/) | Joint repeat-array paper with project 02 (rDNA) | optional merger |
| B1 | [02](projects/02-rdna-arrays/) | rDNA arrays in near-complete grape assemblies | short paper or data note |
| C1 | [03](projects/03-endogenous-florendoviruses/) | Endogenous florendoviruses across the grape pangenome | short paper |
| D1 | [04](projects/04-virus-discovery-in-public-data/) | Viruses in public grape sequencing data | resource paper |
| F1 | [05](projects/05-gene-pav-across-pangenomes/) | How much gene PAV in grape is real | methods/resource paper |
| F2 | [05](projects/05-gene-pav-across-pangenomes/) | Joint paper with project 06 (NLR), as two sections | optional merger |
| G1 | [06](projects/06-vitis-pan-nlrome/) | A genus-wide grape NLR catalogue | main paper |
| H1 | [07](projects/07-metabolic-gene-families/) | Stilbene synthase arrays across grape haplotypes | short paper |
| H2 | [07](projects/07-metabolic-gene-families/) | Aroma gene families (TPS, CCD, LOX) across grape haplotypes | paper |
| I1 | [08](projects/08-harmonised-sample-panel/) | A harmonised identity table for public grape resequencing | resource paper |
| J1 | [09](projects/09-berry-colour-locus-graph/) | Graph genotyping of the grape colour locus | short methods note |
| K1 | [10](projects/10-arg-domestication-timing/) | Calibrating ARG methods for a clonally propagated crop | methods paper (fallback if dating fails) |
| K2 | [10](projects/10-arg-domestication-timing/) | Domestication timing and allele ages in grape from ARGs | main paper |
| L1 | [11](projects/11-sequence-to-function-models/) | How well do plant sequence models transfer to grape | methods paper |
| M1 | [12](projects/12-convergent-domestication-cross-crop/) | Convergent domestication signals in grape and other crops | main paper |
| E1 | [13](projects/13-somatic-mutation-spectra-across-cultivars/) | Somatic mutation spectra across grape cultivars | main paper |
| E2 | [13](projects/13-somatic-mutation-spectra-across-cultivars/) | An upper bound on the somatic mutation rate in grape from dated clones | short paper, only if enough dated independent branches |
| N1 | [14](projects/14-te-insertion-polymorphisms-cultivated/) | TE insertion polymorphisms in cultivated grape | main paper |
| N2 | [14](projects/14-te-insertion-polymorphisms-cultivated/) | Solo-LTR formation across the grape pangenome | short paper |
| O1 | [15](projects/15-graph-introgression/) | Structural-variant introgression in cultivated grape | main paper |
| O2 | [15](projects/15-graph-introgression/) | Multi-species ancestry of grape hybrids and rootstocks | paper |
| P1 | [16](projects/16-graph-sv-load/) | Inherited and clonal hemizygous structural variants in grape | main paper |
| Q1 | [17](projects/17-large-inversions-in-populations/) | A population atlas of large inversions in grape | main paper |
| R1 | [18](projects/18-vitis-muscadinia-centromeres/) | Centromeres of Vitis and Muscadinia | paper |
| R2 | [18](projects/18-vitis-muscadinia-centromeres/) | The Vitis side of the chr7 fusion | short note |
| S1 | [19](projects/19-public-rnaseq-on-t2t/) | A uniform T2T expression atlas from public RNA-seq | resource paper |
| S2 | [19](projects/19-public-rnaseq-on-t2t/) | Expression and splicing QTL from public grape RNA-seq | paper |
| S3 | [19](projects/19-public-rnaseq-on-t2t/) | Allele-specific expression in heterozygous grape cultivars | paper |
| T1 | [20](projects/20-ancient-seeds-on-graph/) | Graph mapping and imputation for ancient grape seeds | methods/application paper |
| U1 | [21](projects/21-gwas-meta-and-cross-ancestry-prediction/) | Public grape GWAS data: inventory and meta-analysis | short paper, only if the inventory passes |
| U2 | [21](projects/21-gwas-meta-and-cross-ancestry-prediction/) | Cross-ancestry genomic prediction in grape | paper |
| U3 | [21](projects/21-gwas-meta-and-cross-ancestry-prediction/) | An SV marker panel from graph genotypes | data note |
| V1 | [22](projects/22-sex-region-population-level/) | Population diversity and genealogy of grape sex-region haplotypes | short paper |
| P1 (23) | [23](projects/23-family-parentage/) | Testing reported grape pedigrees with public whole-genome data | data note or short paper |
| R1 (24) | [24](projects/24-recombination-maps/) | Fine-scale LD-based recombination landscapes in wild and cultivated grape | research article |
| R2 (24) | [24](projects/24-recombination-maps/) | Pedigree recombination from public families (only if project 23 allows) | follow-up |
| M1 (25) | [25](projects/25-te-annotation-methods/) | Transposable-element annotation in plant genomes: detection, curation and automation, with a versioned recommended grape TE library (scope update 2026-11-26) | methods case study |
| O1 (26) | [26](projects/26-mitochondrial-genomes/) | Grape mitochondrial assembly graphs and organelle-derived nuclear masks on PN_T2T | data note or short paper |
| O2 (26) | [26](projects/26-mitochondrial-genomes/) | Heteroplasmy in grape, only if O1 passes. Maternal phylogeny (former option c) is out of scope | follow-up |
| W1 | [27](projects/27-model-based-te-and-tandem-repeats/) | Model-based evolutionary analysis of transposable elements and tandem repeats across 157 Vitaceae genomes | main paper |
| W2 | [27](projects/27-model-based-te-and-tandem-repeats/) | Centromeric satellite, higher-order repeat, and paleocentromere turnover across Vitaceae | optional companion paper |

Module names: [DS01](data/DS01-pn40024-references/) PN40024 references: PN_T2T (v5), PN40024.v4 and 12X; [DS02](data/DS02-grapepan-v1/) Grapepan v1.0: T2T haplotypes, graphs and a 466-accession resequencing panel; [DS03](data/DS03-vitis-super-pangenome-72/) Vitis super-pangenome: 72 haplotype-resolved accessions; [DS04](data/DS04-na-vitis-super-pangenome/) North American Vitis super-pangenome and wild resequencing; [DS05](data/DS05-vitaceae-family-genomes/) Vitaceae family chromosome-level genomes; [DS06](data/DS06-vitis-amurensis-pangenome/) Vitis amurensis haplotype assemblies and 330-sample resequencing; [DS07](data/DS07-cultivated-16-pangenome/) Cultivated grapevine pangenome (16 cultivars, Plastivigne); [DS08](data/DS08-muscadinia-genomes/) Muscadinia rotundifolia assemblies and reads; [DS09](data/DS09-sex-locus-haplotypes/) Sex-determination region haplotypes and reads; [DS10](data/DS10-reseq-472-vitis/) Resequencing of 472 Vitis accessions (and the 2017 domestication panel); [DS11](data/DS11-reseq-3525-dong2023/) Resequencing of 3,525 grapevine accessions (Dong et al. 2023); [DS12](data/DS12-reseq-204-magris2021/) Resequencing of 204 V. vinifera accessions (Magris et al. 2021); [DS13](data/DS13-clone-somatic-variation/) Clone resequencing across cultivars (Zinfandel, Chardonnay, Pinot noir, Malbec, Merlot and others); [DS14](data/DS14-ancient-grape-seeds/) Archaeological grape seed sequencing; [DS15](data/DS15-rnaseq-public-vitis/) Public Vitis RNA-seq and the expression atlas; [DS16](data/DS16-vitaceae-assembly-index/) Index of all Vitaceae assemblies in NCBI; [DS17](data/DS17-angiosperm-near-complete-assemblies/) Near-complete angiosperm assemblies (comparison set); [DS18](data/DS18-methylome-and-trio/) Public grape methylomes and a phased Cabernet Sauvignon trio; [DS19](data/DS19-wild-vitis-extra-panels/) Extra wild Vitis panels (V. riparia, V. californica, 40 Vitis species); [DS20](data/DS20-small-rna-public/) Public grape small-RNA data; [DS21](data/DS21-other-crop-population-genomes/) Population genomes of other domesticated plants (comparison set); [DS22](data/DS22-phenotypes-and-gwas-summaries/) Public grape phenotypes, GWAS summary statistics and variant call sets; [DS23](data/DS23-hemizygous-multiomics-vitis/) Long-read and multi-omic Vitis study (hemizygous genes), PRJNA1178252.

Analysis names: [AM01](analyses/AM01-download-and-verify/) Download and verify; [AM02](analyses/AM02-read-qc/) Read QC and trimming; [AM03](analyses/AM03-short-read-variants/) Short-read mapping and small-variant calling; [AM04](analyses/AM04-sample-identity/) Sample identity, clones and relatedness; [AM05](analyses/AM05-assembly-qc/) Assembly QC; [AM06](analyses/AM06-wga-and-sv/) Whole-genome alignment, synteny and SVs from assemblies; [AM07](analyses/AM07-graph-build-and-genotype/) Pangenome graph build and genotyping; [AM08](analyses/AM08-gene-family-annotation/) Gene-family search across haplotypes; [AM09](analyses/AM09-gene-pav-and-cnv/) Gene presence/absence and copy number; [AM10](analyses/AM10-repeat-arrays/) Telomeres, centromeric satellites and rDNA arrays; [AM11](analyses/AM11-diversity-and-selection/) Diversity and selection scans; [AM12](analyses/AM12-roh-and-load/) Runs of homozygosity and deleterious load; [AM13](analyses/AM13-ancestry-and-introgression/) Ancestry and introgression; [AM14](analyses/AM14-ancestral-recombination-graph/) Ancestral recombination graphs and allele age; [AM15](analyses/AM15-rnaseq-quant-and-ase/) RNA-seq quantification and allele-specific expression; [AM16](analyses/AM16-virus-and-eve-search/) Virus discovery in RNA-seq and endogenous viral elements in assemblies; [AM17](analyses/AM17-ancient-dna/) Ancient DNA processing; [AM18](analyses/AM18-long-read-sv/) Long-read SV calling; [AM19](analyses/AM19-te-insertion-polymorphism/) TE insertion polymorphisms among haplotypes; [AM20](analyses/AM20-somatic-variants/) Somatic variants among clones and mutation spectra; [AM21](analyses/AM21-eqtl-and-sqtl/) eQTL and splicing QTL; [AM22](analyses/AM22-sequence-to-function-models/) Sequence-to-expression models and plant foundation models; [AM23](analyses/AM23-cross-crop-convergence/) Cross-crop orthology and convergence tests; [AM24](analyses/AM24-gwas-meta-and-prediction/) GWAS meta-analysis and genomic prediction; [AM25](analyses/AM25-small-rna-phasirna/) Small-RNA and phasiRNA loci; [AM26](analyses/AM26-phasing-polarisation-recombination/) Phasing, ancestral states and recombination rates.
