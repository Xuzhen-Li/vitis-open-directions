# 14. TE insertion polymorphisms in cultivated grape from graph genotyping

中文：栽培葡萄的图泛基因组 TE 插入多态（含 solo-LTR）

Rank 14 of 22 (score F 2 + N 2 + E 2 = 6; see docs/RANKING.md) · Tier: Medium (E = 2, effort range ending after 6 weeks and by 4 months) · Origin: continued: started earlier and restarted here from public data under a new preregistration · Status: draft v0.3.2, 2026-11-14

## 2026-12-28 Overhaul & Overlap Audit

**Audit class:** `PARTIAL_OVERLAP_REFRAME`

**Overlap (2025–2026):** Ma 2026 (Nat Commun, [doi:10.1038/s41467-026-70026-w](https://doi.org/10.1038/s41467-026-70026-w)) studied graph-based TE variation in V. amurensis; Pierre 2026 (G3, [doi:10.1093/g3journal/jkag168](https://doi.org/10.1093/g3journal/jkag168)) compared TE content among cultivars; Ren 2025 (New Phytol, [doi:10.1111/nph.70264](https://doi.org/10.1111/nph.70264)) studied TE polymorphism in Tetrastigma. Cochetel 2025 (Genome Biol, [doi:10.1186/s13059-025-03858-2](https://doi.org/10.1186/s13059-025-03858-2)) quantified allele-specific methylation on a parent–offspring sequence graph of Cabernet Sauvignon, but not at TE insertions.

**Updated plan:** Reframe as allele-specific epigenetic consequences of TE insertions and graph complexity. Genotype and map methylation together with [GraffiTE](https://github.com/cgroza/GraffiTE) v1.1 (Goubert 2026 (bioRxiv, [doi:10.64898/2026.11.06.764993](https://doi.org/10.64898/2026.11.06.764993))), following Zhuo 2026 (Genome Res, [doi:10.1101/gr.281571.125](https://doi.org/10.1101/gr.281571.125)), Guo 2026 (Nat Commun, [doi:10.1038/s41467-026-79325-8](https://doi.org/10.1038/s41467-026-79325-8)) and Zhu 2026 (bioRxiv, [doi:10.64898/2026.07.24.740502](https://doi.org/10.64898/2026.07.24.740502)); graph complexity follows Haleem 2026 (bioRxiv, [doi:10.64898/2026.11.26.769393](https://doi.org/10.64898/2026.11.26.769393)). The unit is the TE insertion site, comparing inserted and empty alleles.

**Required changes and references:**

- Check the submitted BAMs of [PRJEB106155](https://www.ebi.ac.uk/ena/browser/view/PRJEB106155) (25 runs) and [PRJEB100755](https://www.ebi.ac.uk/ena/browser/view/PRJEB100755) (15 runs) for `MM`/`ML` tags before starting [to confirm]. ENA-generated FASTQ cannot be used; GraffiTE drops FASTQ samples from the methylation result. If tags are absent, stop the allele-specific methylation arm or switch to bisulfite data.
- Confirm whether plant CHG/CHH methylation is covered beyond the default CpG setting.
- Use the empty-site homologous flank within each heterozygote as the paired control, in a mixed model over distance bins (0–2 kb versus 5–10 kb).
- Reference: [TE-Lib/book/chapters/08-insertion-polymorphisms-tips.md](https://github.com/Xuzhen-Li/TE-Lib/blob/main/book/chapters/08-insertion-polymorphisms-tips.md), [TE-Lib/book/chapters/09-phenotype-and-domestication.md](https://github.com/Xuzhen-Li/TE-Lib/blob/main/book/chapters/09-phenotype-and-domestication.md), [vitis-pangenome/docs/DUAL_GRAPH.md](https://github.com/Xuzhen-Li/vitis-pangenome/blob/main/docs/DUAL_GRAPH.md); starter: [vitis-pangenome/pipeline/12_minigraph_cactus.sh](https://github.com/Xuzhen-Li/vitis-pangenome/blob/main/pipeline/12_minigraph_cactus.sh); plot template: [paper-viz/figures/genome/pangenome-bubbles](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/genome/pangenome-bubbles).

**Target journals for the updated plan:** Genome Biology; New Phytologist; Horticulture Research (confirm the current ranking before submission).

Before running, lock quantitative gates with the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md). Where the older text below conflicts with this section, this section applies.

## Figures

Illustrations from published open-access papers and public photograph collections, shown here for background. They are not results of this project. Sources and licences are given under each figure; all figures are also listed on the [figure gallery](../../../../figures/verified_20261224/README.md).

![Signals of deletions, insertions, inversions and tandem duplications in four classes of detection methods: read depth, read pairs, split reads and de novo assembly.](../../../../figures/verified_20261224/S18_commons_sv_detection_signatures.png)

*Signals of deletions, insertions, inversions and tandem duplications in four classes of detection methods: read depth, read pairs, split reads and de novo assembly.* Lorenzo Tattini, Romina D'Aurizio and Alberto Magi, from *Frontiers in Bioengineering and Biotechnology* 2015, [doi:10.3389/fbioe.2015.00092](https://doi.org/10.3389/fbioe.2015.00092). [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Signatures_of_SVs_in_various_detection_methods.jpg). Licence: CC BY 4.0; converted from JPG to PNG, content unchanged.

![The four-step pipeline used to build a rice TE insertion polymorphism (TIP) map, with transcriptional and epigenetic features of pangenome TEs.](../../../../figures/verified_20261227/P27_qian2025_fig2_rice_te_insertion_pipeline.jpg)

*The four-step pipeline used to build a rice TE insertion polymorphism (TIP) map, with transcriptional and epigenetic features of pangenome TEs.* Qian, Zhou, Ouyang, Li, Li, Gan et al. (2025). *Nature Communications*, Fig. 2. [doi:10.1038/s41467-025-62887-4](https://doi.org/10.1038/s41467-025-62887-4) (PMC12357961). Licence: CC BY 4.0; reproduced unchanged.

![Vitis amurensis, the Amur grape.](../../../../figures/verified_20261227/PH_vitis_amurensis.jpg)

*Vitis amurensis, the Amur grape.* Photo: Doronenko, 2007. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Vitis_amurensis.jpg). Licence: CC BY 2.5; reproduced unchanged.


## Scope update (2026-12-16)

Added 2026-12-16. Where this section differs from the plan below, this section applies. Earlier text is kept unchanged.

A new full EDTA run is not started. The STATUS page already records two failures: a missing FamDB partition, and RepeatMasker without an RMBlast configuration. Insertion annotation reuses the versioned library from [project 25](../25-te-annotation-methods/README.md) and the 18 existing T1 TE annotations named there. Population genotyping uses the same public short reads as [project 17](../17-large-inversions-in-populations/README.md): DS10, then deduplicated DS12 and DS02, on the clone-collapsed pool from [project 08](../08-harmonised-sample-panel/README.md). The 330 *V. amurensis* resequencing runs of Ma et al. 2026 (`PRJNA1089859`) are not downloaded. That paper has already reported climate-associated TE variants ([doi:10.1038/s41467-026-70026-w](https://doi.org/10.1038/s41467-026-70026-w)).

Discovery of insertions starts from the 20 cultivated T1 assemblies inside rule D ([project 28](../28-hq-genome-inclusion-panels/README.md)). Wild frequency is background for those cultivated insertions and is estimated from short reads. A solo-LTR count that exists only on assemblies, with no frequency, stays an appendix of this project and is not a separate main paper.

No genotyping starts before the project 25 library version is frozen. No individual frequency is reported before project 08 has collapsed clones. Without a phenotype matrix, the main text stops at the frequency spectrum, the cultivated-versus-wild contrast, and expression against a later selected RNA-seq set.

This paper is placed after project 17, or as the section of that paper which asks whether inversion breakpoints are enriched for transposable elements. The two main questions are not bound into one paper. With short-read genotypes and expression, the working targets are *Molecular Biology and Evolution*, *Genome Biology* and *Horticulture Research*. No impact factor is stated here.

## Gap

Population-scale TE insertion genotyping on a graph pangenome has been done for wild *V. amurensis* but not for cultivated *V. vinifera*. Solo-LTR formation across pangenome compartments was not found.

**Existing work**

- [Ma et al. 2026](https://doi.org/10.1038/s41467-026-70026-w): 330 wild V. amurensis; TE variants and climate.
- [Carrier et al. 2012](https://doi.org/10.1371/journal.pone.0032973): TEs as a main cause of somatic polymorphism in Pinot.
- [Vondras et al. 2019](https://doi.org/10.1186/s12864-019-6211-2): TE insertions in Zinfandel clones.
- [He et al. 2022](https://doi.org/10.1111/jse.12850): LTR retrotransposons in six Vitis genomes.
- [Wang et al. 2025](https://doi.org/10.21203/rs.3.rs-5867196/v1): a pangenome TE-discovery tool with grape as the example (preprint).

**How this project differs**

Cultivated panels, graph genotyping of insertions, and solo-LTR ratios in core and dispensable compartments.

**Background survey (literature read for this plan)**

Transposable elements (TEs) are a major and still under-genotyped source of plant variation ([Bourque et al. 2018](https://doi.org/10.1186/s13059-018-1577-z)). Population studies in other plants set the reference points: 602 tomato accessions carried 6,906 TE insertion polymorphisms (TIPs) from 337 families, mostly at low frequency and often near environmental-response genes ([Domínguez et al. 2020](https://doi.org/10.1038/s41467-020-17874-2)); in more than 1,000 wild *Arabidopsis thaliana* accessions, TE insertions arose at almost the same rate as base substitutions ([Baduel et al. 2021](https://doi.org/10.1186/s13059-021-02348-5)). Short-read TIP callers differ widely in accuracy, so detection must be benchmarked on real data ([Vendrell-Mir et al. 2019](https://doi.org/10.1186/s13100-019-0197-9)). LTR retrotransposons are also lost from genomes: solo-LTRs form by unequal homologous recombination and counterbalance amplification in rice ([Vitte and Panaud 2003](https://doi.org/10.1093/molbev/msg055)), and illegitimate recombination drives DNA loss in *Arabidopsis* ([Devos et al. 2002](https://doi.org/10.1101/gr.132102)).

In grape, a retrotransposon insertion explains white berries ([Kobayashi et al. 2004](https://doi.org/10.1126/science.1095011)), TEs are a main cause of somatic polymorphism in Pinot ([Carrier et al. 2012](https://doi.org/10.1371/journal.pone.0032973)), and TE insertions separate Zinfandel clones ([Vondras et al. 2019](https://doi.org/10.1186/s12864-019-6211-2)). LTR retrotransposons were compared across six *Vitis* genomes ([He et al. 2023](https://doi.org/10.1111/jse.12850)), TE families were identified from pangenome polymorphisms ([Sierra et al. 2024](https://doi.org/10.1186/s13100-024-00323-y)), and in wild *V. amurensis* a graph pangenome of 330 samples gave 127,094 TE-associated structural variants linked to climate ([Ma et al. 2026](https://doi.org/10.1038/s41467-026-70026-w)).

**Specific gap.** Graph-based TIP genotyping at population scale has been done for wild *V. amurensis* but not for cultivated *V. vinifera*, and solo-LTR ratios have not been compared between core and dispensable pangenome compartments [待确认].

## Question

How common are polymorphic TE insertions in cultivated grape, which families are young, and do solo-LTR ratios differ between pangenome compartments?

## Hypotheses, planned figures and criteria

No results are given here. Each row says what would count as support; the exact thresholds go into the preregistration.

| Figure or table | Hypothesis or purpose | Criterion |
|---|---|---|
| Fig 1. Site frequency spectrum of TE insertions vs SNPs | TE insertions are shifted to rare frequencies. | Keep one sample per clone group (project 08) before building spectra; correct for genotypability of TE vs SNP sites; spectra with bootstrap intervals by accession. |
| Fig 2. Insertion age by polymorphism class | Polymorphic insertions are younger. | LTR divergence; one-sided test. |
| Fig 3. Solo-LTR ratio by compartment | The solo-to-intact ratio differs between core and dispensable regions. | Ratio with bootstrap intervals by compartment, with a local recombination-rate proxy as a covariate, because solo-LTRs form by recombination between the two LTRs. |

**Expected results and how they will be read**

- Fig 1: a TIP frequency spectrum shifted to rare classes relative to SNPs, as in tomato, would fit purifying selection or recent activity; clonal propagation and sampling of identity groups are accounted for before reading it.
- Fig 2: younger LTR insertion ages (LTR divergence) in polymorphic than in fixed insertions would support recent activity of those families; the families are named in a table.
- Fig 3: a different solo-to-intact ratio between core and dispensable regions would fit compartment-specific removal; equal ratios are reported as no difference.

## Preregistration

Before any data are analysed, fill in [`docs/PREREGISTRATION.md`](../../../../templates/PREREGISTRATION.md) for this project: hypotheses, primary outcome, sample inclusion rules, thresholds, stop rules and what will be reported if a hypothesis fails. Commit it with a date. Criteria from any earlier attempt are reference only and are not carried over.

## Data

| Module | Dataset |
|---|---|
| [DS02](../../data/DS02-grapepan-v1/) | Grapepan v1.0: T2T haplotypes, graphs and a 466-accession resequencing panel |
| [DS03](../../data/DS03-vitis-super-pangenome-72/) | Vitis super-pangenome: 72 haplotype-resolved accessions |
| [DS07](../../data/DS07-cultivated-16-pangenome/) | Cultivated grapevine pangenome (16 cultivars, Plastivigne) |
| [DS10](../../data/DS10-reseq-472-vitis/) | Resequencing of 472 Vitis accessions (and the 2017 domestication panel) |
| [DS12](../../data/DS12-reseq-204-magris2021/) | Resequencing of 204 V. vinifera accessions (Magris et al. 2021) |
| [DS01](../../data/DS01-pn40024-references/) | PN40024 references: PN_T2T (v5), PN40024.v4 and 12X |

**How each dataset is used**

| Module | Role in this project |
|---|---|
| DS02, DS03, DS07 | Haplotypes for discovery of insertions among assemblies and for the graph |
| DS10, DS12 | Cultivated and wild short-read panels for graph genotyping |
| DS01 | PN_T2T coordinates and its TE annotation |

New public data: none needed. The TE library comes from the public TE-Lib catalogue; it is not rebuilt here.

## Analysis steps

Shared modules, in order:

1. [AM01 · Download and verify](../../analyses/AM01-download-and-verify/)
2. [AM05 · Assembly QC](../../analyses/AM05-assembly-qc/)
3. [AM06 · Whole-genome alignment, synteny and SVs from assemblies](../../analyses/AM06-wga-and-sv/)
4. [AM19 · TE insertion polymorphisms among haplotypes](../../analyses/AM19-te-insertion-polymorphism/)
5. [AM07 · Pangenome graph build and genotyping](../../analyses/AM07-graph-build-and-genotype/)

Project-specific steps:

- Use a curated TE library from TE-Lib (not built here).
- Call insertions among haplotypes (AM19).
- Genotype in short-read panels through the graph (AM07).
- Classify solo and intact LTRs.

**Stepwise work plan with tools**

| Step | Work | Tools (paper) | Output |
|---|---|---|---|
| 1 | Take a curated grape TE library (TE-Lib) and annotate every haplotype | RepeatMasker, EDTA ([Ou et al. 2019](https://doi.org/10.1186/s13059-019-1905-y)) | TE annotations |
| 2 | Call TE insertions among haplotypes from whole-genome alignments | SyRI, AM19 tools | TIP catalogue |
| 3 | Add TIPs to the graph and genotype short-read panels | PanGenie ([Ebler et al. 2022](https://doi.org/10.1038/s41588-022-01043-w)) or vg (AM07) | TIP genotypes |
| 4 | Check genotyping by downsampling samples with assemblies | vg, custom | Accuracy table |
| 5 | LTR ages from LTR divergence; solo versus intact classification | LTR_retriever ([Ou and Jiang 2018](https://doi.org/10.1104/pp.17.01310)) | Age and solo tables |
| 6 | Site frequency spectra (one sample per identity group) and compartment tests | R | Fig 1 to Fig 3 |

## Paper design and split

| Paper | Working title | Type | Figures |
|---|---|---|---|
| N1 | TE insertion polymorphisms in cultivated grape | main paper | Fig 1–2 |
| N2 | Solo-LTR formation across the grape pangenome | short paper | Fig 3 |

Each paper: introduction from the gap above; one results section per figure; methods with tool versions from the modules; data availability listing every accession used and the derived tables.

## Risks and novelty check

- Risk: Depends on the TE library; classification errors propagate.
- Risk: Graph genotyping of insertions inside repeats is less accurate.
- Novelty: checked against the existing work above (Crossref-verified DOIs). Repeat the search before writing; anything marked [待确认] is not yet verified.

## Risks and how to handle them

Added 2026-11-26. Each row names a risk, the evidence behind it, and a concrete check or fallback. Sources cited here were read for this section and their DOIs were checked on Crossref; preprints are marked.

| Area | Risk | Check or mitigation |
|---|---|---|
| Data access and licence | Graphs, assemblies and INSDC resequencing panels are listed as available ([data/DOWNLOADS.md](../../data/DOWNLOADS.md)); INSDC data are free and open ([INSDC 2024](https://doi.org/10.1093/nar/gkae1058)). | Freeze the run list. |
| Method failure | Graph-based TIP pipelines report high precision and recall on simulated and real data ([Groza et al. 2024](https://doi.org/10.1038/s41467-024-53294-2)), but performance inside repeats is lower (see above), and short-read tools differ ([Chu et al. 2021](https://doi.org/10.1038/s41467-021-24041-8)). | Use GraffiTE for graph genotyping and one read-based caller (xTea) as a cross-check; measure concordance against assemblies of the same accessions. |
| Graph construction | Graph builders differ in completeness and SV fidelity ([Kopalli et al. 2025](https://doi.org/10.1093/gigascience/giaf121)). | Report which builder produced the graph and repeat key counts on a second graph. |
| Library dependence | Family calls depend on the TE library (see above). | Fix the library version (project 25 output or a published library) and report counts by library. |
| Clones, synonyms and pedigree | SVs among Pinot noir clones lie mostly in repetitive DNA ([Callipo et al. 2026](https://doi.org/10.1186/s13059-026-04184-x)); some TIPs may be clonal rather than inherited. | Collapse clones to one genotype for population frequencies; analyse clone-specific TIPs separately. |
| Reference bias and genome choice | Insertions absent from the graph cannot be genotyped from short reads. | Report how many TIPs are discoverable only from assemblies. |
| Sample size and power | Age and frequency of young families need many carriers. | Fix a minimum allele count for family-level statistics. |
| Computing cost | Graph genotyping of hundreds of samples is the main cost. | Time ten samples first. |

**Recent and competing work (search of 2024 to 2026 literature on 2026-11-26)**

- In rice, a pangenome graph and 165 resequenced accessions gave 30,316 TIP sites and TIP-GWAS hits for cold tolerance ([Qian et al. 2025](https://doi.org/10.1038/s41467-025-62887-4)). Graph TIP studies in crops are established; for cultivated grape no such study was found.

**What would end the idea, and the fallback.** If concordance in repeats is too low, short-read TIPs are not reliable. The fallback is a TIP catalogue from assemblies only, with frequencies from the assembled haplotypes.

**Journal-level realism.** Mid-field genome biology; the rice study shows that a broad venue expects a trait link, which this plan does not promise.

## Reference study in another species

Added 2026-11-26. Published studies that already did this kind of work in another species, to plan the grape version against. Every DOI was checked on Crossref. Figures are described, not copied; a figure redrawn for a grape paper would be marked "Redrawn after" its source. The last bullet for each study lists what a grape results section would need; it is a planning suggestion, not a finding of that study.

### Domínguez et al. 2020

- **Paper:** [Domínguez et al. 2020](https://doi.org/10.1038/s41467-020-17874-2), *Nature Communications*.
- **Species:** Tomato, 602 accessions.
- **What was done:** Transposon insertion polymorphisms (TIPs) were detected in 602 accessions; their distribution and effect on transcription were analysed, and a TIP-based GWAS found key insertions that affect flavour.
- **Figures:** Fig. 1 the tomato mobilome and phylogeny of the 602 accessions; Fig. 2 TIP landscape and transcriptional effects; Fig. 3 TIPs as a hidden source of phenotypic variation (linkage disequilibrium and GWAS); Fig. 4 TIPs and secondary metabolism; Fig. 5 a key TIP affecting flavour.
- **What a grape results section would need:** TIP detection and validation; frequency and differentiation; TIPs in relation to expression; a TIP-based GWAS.

### Qian et al. 2025

- **Paper:** [Qian et al. 2025](https://doi.org/10.1038/s41467-025-62887-4), *Nature Communications* (PMC12357961). Licence CC BY 4.0: figures may be reused with credit; none are copied here.
- **Species:** rice, 165 accessions on a pangenome graph.
- **What was done:** 30,316 transposable element insertion polymorphism (TIP) sites were found; polymorphic TEs showed more H3K27me3; 26,914 TEs responded to cold in transcriptome data; a TIP-based GWAS found two cold-tolerance genes, confirmed with knockout and overexpression lines.
- **Figures:** Fig. 1 genomic features and population structure; Fig. 2 the TIP pipeline and transcriptional and epigenetic features of polymorphic TEs; Fig. 3 cold-responsive TEs and genes; Fig. 4 GWAS on the TIP map; Fig. 5 functional tests of the two genes.
- **What its results section needed:** a TIP map with a stated pipeline, features of polymorphic TEs, expression links, an association scan, and a functional test.
- **Grape version:** Fig. 1 to 4 equivalents from public grape data; laboratory tests are outside this project, so Fig. 5 is replaced by expression association of TIPs near genes (project 19) and genotyping accuracy checked on long-read assemblies.

### Baduel et al. 2021

Added 2026-11-27. Figure numbers, figure contents and the results below were read in the paper text and figure legends.

- **Paper:** [Baduel et al. 2021](https://doi.org/10.1186/s13059-021-02348-5), *Genome Biology*, volume 22, article 138 (PMC8101250). Licence CC BY 4.0: figures may be reused with credit; none are copied here.
- **Species:** *Arabidopsis thaliana*, 1,047 accessions of the 1001 Genomes collection, using public short-read data.
- **What was done:** TE insertion polymorphisms (TIPs) were called with SPLITREADER (insertions absent from the reference) and TEPID (reference insertions that are missing); after filtering, 23,331 TIPs remained, 21,707 of them non-reference presence variants. TIP frequencies were compared with SNPs, and their fitness effects were estimated; the genetic and climatic factors behind variable transposition were mapped by GWAS and models; expression effects of insertions in or near genes were measured, with FLC and flowering time as an example.
- **Figures:** Fig. 1 TIPs by superfamily, their density along the genome, the folded frequency spectrum of TIPs against SNPs, fitness effects, TIP frequency by local haplotype age, and pairwise differences of TIPs and SNPs between close and all accessions; Fig. 2 the genetic basis of variable transposition (PCA of recent TIPs, GWAS, the NRPE1 locus); Fig. 3 environmental modulation of transposition; Fig. 4 TE insertions in or near genes, mostly deleterious (genic categories, frequencies by family, expression extremes); Fig. 5 contribution to local adaptation (expression effects, 16 insertions in FLC, climate shifts); Fig. 6 forecast of transposition under future climates.
- **What its results section needed:** a TIP call set from public reads with stated filters, the TIP spectrum against SNPs, an estimate of how harmful insertions are by position, a link to expression, and an association scan; the paper used mobilisation rate and climate as the association target rather than a crop trait.
- **Grape version:** the equivalents of Fig. 1 (spectrum against SNPs, with insertion age) and Fig. 4 (insertions by genic category and expression effect) on cultivated grape; because cultivars are clonally propagated, the pairwise comparison of close accessions in Fig. 1g and 1h maps onto comparing clone groups (project 08). The climate and forecast panels (Fig. 3, 5, 6) are outside this project. The Q1 bar stated below does not change: a measured genotyping accuracy, a link to expression and one association with a trait.
- **Further results a grape version would need:** the frequency spectrum of TIPs against SNPs after clone collapse; insertion age by polymorphism class; TIPs by genic category with expression effect.

### Q1-level bar

Target: a first-quartile (Q1) journal in plant science, genetics or evolution. Quartile lists change each year, so the journal is chosen from the current list at submission [to confirm]. To compete at that level, the grape paper needs: a TIP map with measured genotyping accuracy, a link to expression, and at least one association with a trait, as in the tomato study.

## Rough estimates

- Compute: medium [draft]
- Effort: 2–3 months for one person [draft]
- Target: genome journal [draft]

## Suggested journal level (suggestion only)

**Mid-field journal (genome biology or plant genomics).** Population TIP studies read here appeared in *Nature Communications* (tomato, *V. amurensis*) and *Genome Biology* (*Arabidopsis*); grape TE studies in *PLOS ONE*, *BMC Genomics*, *Journal of Systematics and Evolution* and *Mobile DNA*. A cultivated-grape graph TIP study with a compartment analysis fits a mid-field venue. This is a suggestion, not a decision; impact factors are not used.

## Continue on HPC

Run each step as its own job, in this order. Every job writes `.DONE` or `.FAILED` and a log; the next step starts only after `.DONE`. Template and rules: [`docs/HPC_JOBS.md`](../../../../templates/HPC_JOBS.md).

| Order | Step | Main tools | Resources (rough) |
|---|---|---|---|
| 1 | [AM01](../../analyses/AM01-download-and-verify/) Download and verify | ncbi-datasets-cli, sra-tools, ENA FTP / Aspera | 1–4 CPU, 4 GB, network; array over files |
| 2 | [AM05](../../analyses/AM05-assembly-qc/) Assembly QC | compleasm, BUSCO, Merqury | 16 CPU, 64 GB, 1–3 h per assembly; array |
| 3 | [AM06](../../analyses/AM06-wga-and-sv/) Whole-genome alignment, synteny and SVs from assemblies | minimap2, SyRI, AnchorWave | 16 CPU, 64 GB, 1–4 h per haplotype; array |
| 4 | [AM19](../../analyses/AM19-te-insertion-polymorphism/) TE insertion polymorphisms among haplotypes | GraffiTE, McClintock 2, RepeatMasker | 16–32 CPU, 128 GB |
| 5 | [AM07](../../analyses/AM07-graph-build-and-genotype/) Pangenome graph build and genotyping | Minigraph-Cactus, PGGB, vg | 32–64 CPU, 256–512 GB for graph builds; 16 CPU, 64 GB per sample for giraffe |

Public inputs: [DS02](../../data/DS02-grapepan-v1/), [DS03](../../data/DS03-vitis-super-pangenome-72/), [DS07](../../data/DS07-cultivated-16-pangenome/), [DS10](../../data/DS10-reseq-472-vitis/), [DS12](../../data/DS12-reseq-204-magris2021/), [DS01](../../data/DS01-pn40024-references/).

## References

- Ma et al. 2026. Population genomics reveals association of transposable elements variants with climatic adaptation in wild Amur grape. *Nature Communications*. [doi:10.1038/s41467-026-70026-w](https://doi.org/10.1038/s41467-026-70026-w)
- Carrier et al. 2012. Transposable Elements Are a Major Cause of Somatic Polymorphism in Vitis vinifera L.. *PLoS ONE*. [doi:10.1371/journal.pone.0032973](https://doi.org/10.1371/journal.pone.0032973)
- Vondras et al. 2019. The genomic diversification of grapevine clones. *BMC Genomics*. [doi:10.1186/s12864-019-6211-2](https://doi.org/10.1186/s12864-019-6211-2)
- He et al. 2022. Characterization of genome‐wide long terminal repeat retrotransposons provide insights into trait evolution of four grapevine species. *Journal of Systematics and Evolution*. [doi:10.1111/jse.12850](https://doi.org/10.1111/jse.12850)
- Wang et al. 2025. PanTE: A Comprehensive Framework for Transposable Element Discovery in Graph-based Pangenomes. *Research Square*. [doi:10.21203/rs.3.rs-5867196/v1](https://doi.org/10.21203/rs.3.rs-5867196/v1)
- Baduel et al. 2021. Genetic and environmental modulation of transposition shapes the evolutionary potential of Arabidopsis thaliana. *Genome Biology*. [doi:10.1186/s13059-021-02348-5](https://doi.org/10.1186/s13059-021-02348-5)
- Bourque et al. 2018. Ten things you should know about transposable elements. *Genome Biology*. [doi:10.1186/s13059-018-1577-z](https://doi.org/10.1186/s13059-018-1577-z)
- Devos et al. 2002. Genome Size Reduction through Illegitimate Recombination Counteracts Genome Expansion in Arabidopsis. *Genome Research*. [doi:10.1101/gr.132102](https://doi.org/10.1101/gr.132102)
- Domínguez et al. 2020. The impact of transposable elements on tomato diversity. *Nature Communications*. [doi:10.1038/s41467-020-17874-2](https://doi.org/10.1038/s41467-020-17874-2)
- Ebler et al. 2022. Pangenome-based genome inference allows efficient and accurate genotyping across a wide spectrum of variant classes. *Nature Genetics*. [doi:10.1038/s41588-022-01043-w](https://doi.org/10.1038/s41588-022-01043-w)
- Kobayashi et al. 2004. Retrotransposon-Induced Mutations in Grape Skin Color. *Science*. [doi:10.1126/science.1095011](https://doi.org/10.1126/science.1095011)
- Ou et al. 2018. LTR_retriever: A Highly Accurate and Sensitive Program for Identification of Long Terminal Repeat Retrotransposons. *Plant Physiology*. [doi:10.1104/pp.17.01310](https://doi.org/10.1104/pp.17.01310)
- Ou et al. 2019. Benchmarking transposable element annotation methods for creation of a streamlined, comprehensive pipeline. *Genome Biology*. [doi:10.1186/s13059-019-1905-y](https://doi.org/10.1186/s13059-019-1905-y)
- Sierra et al. 2024. Identification of transposable element families from pangenome polymorphisms. *Mobile DNA*. [doi:10.1186/s13100-024-00323-y](https://doi.org/10.1186/s13100-024-00323-y)
- Vendrell-Mir et al. 2019. A benchmark of transposon insertion detection tools using real data. *Mobile DNA*. [doi:10.1186/s13100-019-0197-9](https://doi.org/10.1186/s13100-019-0197-9)
- Vitte et al. 2003. Formation of Solo-LTRs Through Unequal Homologous Recombination Counterbalances Amplifications of LTR Retrotransposons in Rice Oryza sativa L. *Molecular Biology and Evolution*. [doi:10.1093/molbev/msg055](https://doi.org/10.1093/molbev/msg055)
- INSDC 2024. The international nucleotide sequence database collaboration (INSDC): enhancing global participation. *Nucleic Acids Research*. [doi:10.1093/nar/gkae1058](https://doi.org/10.1093/nar/gkae1058)
- Groza et al. 2024. A unified framework to analyze transposable element insertion polymorphisms using graph genomes. *Nature Communications*. [doi:10.1038/s41467-024-53294-2](https://doi.org/10.1038/s41467-024-53294-2)
- Chu et al. 2021. Comprehensive identification of transposable element insertions using multiple sequencing technologies. *Nature Communications*. [doi:10.1038/s41467-021-24041-8](https://doi.org/10.1038/s41467-021-24041-8)
- Kopalli et al. 2025. Toward a standardized framework for pangenome graph evaluation: assessing crop plant pangenome variation graph construction from multiple assemblies. *GigaScience*. [doi:10.1093/gigascience/giaf121](https://doi.org/10.1093/gigascience/giaf121)
- Callipo et al. 2026. A dual genome-methylome map of clonal evolution in grapevine. *Genome Biology*. [doi:10.1186/s13059-026-04184-x](https://doi.org/10.1186/s13059-026-04184-x)
- Qian et al. 2025. Pangenome analysis of transposable element insertion polymorphisms reveals features underlying cold tolerance in rice. *Nature Communications*. [doi:10.1038/s41467-025-62887-4](https://doi.org/10.1038/s41467-025-62887-4)
