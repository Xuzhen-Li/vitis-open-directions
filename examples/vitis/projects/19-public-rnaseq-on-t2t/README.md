# 19. Cross-species allele-specific expression and cis/trans regulatory divergence

中文：跨物种等位特异表达与顺式/反式调控分化

Rank 19 of 22 (score F 2 + N 2 + E 2 = 6; see docs/RANKING.md) · Tier: Medium (E = 2, effort range ending after 6 weeks and by 4 months) · Origin: new · Status: draft v0.3.2, 2026-11-14

## 2026-12-28 Overhaul & Overlap Audit

**Audit class:** `PARTIAL_OVERLAP_REFRAME`

**Overlap (2025–2026):** Guo 2025 (Nat Genet, [doi:10.1038/s41588-025-02111-7](https://doi.org/10.1038/s41588-025-02111-7)) mapped SV-eQTLs; Zhang 2026 (Plant Physiol, [doi:10.1093/plphys/kiag330](https://doi.org/10.1093/plphys/kiag330)) reports allele-specific alternative splicing; Pagliarini 2026 (BMC bioinformatics, [doi:10.1186/s12859-026-06398-z](https://doi.org/10.1186/s12859-026-06398-z)) clusters 98 cultivars by allele-specific expression; Mandelli 2026 (bioRxiv, [doi:10.64898/2026.01.29.702617](https://doi.org/10.64898/2026.01.29.702617)) studies haplotype-specific responses; [IVES 72029](https://ives-openscience.eu/72029/) (2026-11-04) is building a grapevine isoform catalogue. Haplotype and 3D regulatory background: Peng 2026 (Adv Sci, [doi:10.1002/advs.202521838](https://doi.org/10.1002/advs.202521838)) (haplotype-resolved 3D genome), the pan-3D genome analysis of Wang 2026 (Nat Plants, [doi:10.1038/s41477-026-02442-1](https://doi.org/10.1038/s41477-026-02442-1)), and Song 2026 (Research Square, [doi:10.21203/rs.3.rs-10505264/v1](https://doi.org/10.21203/rs.3.rs-10505264/v1)).

**Updated plan:** Reframe as cross-species allele-specific expression and cis/trans regulatory divergence, following Zhao 2026 (Genome Biol, [doi:10.1186/s13059-026-04279-5](https://doi.org/10.1186/s13059-026-04279-5)) and Deb 2026 (bioRxiv, [doi:10.64898/2026.07.31.742149](https://doi.org/10.64898/2026.07.31.742149)), using interspecific hybrids in [PRJNA565689](https://www.ebi.ac.uk/ena/browser/view/PRJNA565689). Long-read isoforms use [IsoQuant](https://github.com/ablab/IsoQuant), [SQANTI3](https://github.com/ConesaLab/SQANTI3) and [longrnaseq](https://github.com/NIB-SI/longrnaseq). The earlier eQTL/sQTL plan below is retired.

**Required changes and references:**

- Build a dual-parent personalised diploid reference for each hybrid and apply WASP filtering. Remove sites whose 1:1 simulated parental reads or matched DNA reads fall outside [0.45, 0.55].
- Audit [PRJNA565689](https://www.ebi.ac.uk/ena/browser/view/PRJNA565689) metadata first [to confirm]: admit only genotype-confirmed F1 hybrids with both parents from the same study and developmental stage and at least 3 biological replicates per group. If fewer than 2 such combinations exist, drop cis/trans decomposition and keep only within-hybrid beta-binomial ASE.
- Estimate cis and trans from independent replicate splits so that measurement error cannot create a false compensatory correlation; apply BH-FDR across genes.
- A future eQTL/sQTL study would need one tissue and one stage, at least 80 unrelated genotypes, hidden factors, genetic PCs, kinship correction and per-gene permutation.
- Notes: [gene-structure-annotation/docs/notes/isoquant.md](https://github.com/Xuzhen-Li/gene-structure-annotation/blob/main/docs/notes/isoquant.md), [gene-structure-annotation/docs/notes/sqanti3.md](https://github.com/Xuzhen-Li/gene-structure-annotation/blob/main/docs/notes/sqanti3.md); plot templates: [paper-viz/figures/genome/sashimi-plot](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/genome/sashimi-plot), [paper-viz/figures/schematic/rnaseq-stages](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/schematic/rnaseq-stages).

Before running, lock quantitative gates with the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md). Where the older text below conflicts with this section, this section applies.

## Figures

Illustrations from published open-access papers and public photograph collections, shown here for background. They are not results of this project. Sources and licences are given under each figure; all figures are also listed on the [figure gallery](../../../../figures/verified_20261224/README.md).

![MybA1-correlated genes in grapevine berries, shown with the VitExpress transcriptomic platform.](../../../../figures/verified_20261227/P19_djari2024_fig3_myba1_expression_vitexpress.jpg)

*MybA1-correlated genes in grapevine berries, shown with the VitExpress transcriptomic platform.* Djari, Madignier, Di Valentin, Gillet, Frasse, Djouhri et al. (2024). *Proceedings of the National Academy of Sciences of the United States of America*, Fig. 3. [doi:10.1073/pnas.2403750121](https://doi.org/10.1073/pnas.2403750121) (PMC11161759). Licence: CC BY 4.0; reproduced unchanged.

![Workflow for discovering cis-eQTL signals during fruit ripening in grape.](../../../../figures/verified_20261227/P19_martinezgarcia2022_fig3_cis_eqtl_workflow.jpg)

*Workflow for discovering cis-eQTL signals during fruit ripening in grape.* Martínez-García, Mas-Gómez, Wegrzyn, Botía (2022). *Scientific Reports*, Figure 3. [doi:10.1038/s41598-022-11689-5](https://doi.org/10.1038/s41598-022-11689-5) (PMC9076688). Licence: CC BY 4.0; reproduced unchanged.


## Gap

Grape expression atlases were built on older references, and eQTL studies are small or tied to one condition. Splicing QTL were not found for grape. A multi-tissue pan-eQTL on graph genotypes is limited by the lack of matched genotypes and expression.

**Existing work**

- [Fasoli et al. 2012](https://doi.org/10.1105/tpc.112.100230): grape expression atlas (microarray).
- [Djari et al. 2024](https://doi.org/10.1073/pnas.2403750121): VitExpress transcriptomic platform.
- [Guo et al. 2025](https://doi.org/10.1038/s41588-025-02111-7): SV-eQTL in 113 accessions under downy mildew infection.
- [Martínez-García et al. 2022](https://doi.org/10.1038/s41598-022-11689-5): cis-eQTL from RNA-seq during ripening.
- [Huang et al. 2013](https://doi.org/10.1016/j.plantsci.2013.02.011): eQTL in a mapping population.
- [Cochetel et al. 2025](https://doi.org/10.1186/s13059-025-03858-2): phased epigenomics in a Cabernet Sauvignon trio.

**How this project differs**

Uniform re-quantification on PN_T2T with one fixed annotation, sQTL within single-study, single-tissue subsets, and ASE on WASP-filtered alignments with DNA-phased heterozygous sites, using genotype × tissue as the unit.

**Background survey (literature read for this plan)**

The grape expression atlas (microarray) showed a deep transcriptome shift during maturation across organs ([Fasoli et al. 2012](https://doi.org/10.1105/tpc.112.100230)). VitExpress is an open transcriptomic platform built on haplotype-resolved Chasselas and Ugni Blanc assemblies ([Djari et al. 2024](https://doi.org/10.1073/pnas.2403750121)). Grape eQTL studies are small: eQTL in a mapping population revisited berry colour ([Huang et al. 2013](https://doi.org/10.1016/j.plantsci.2013.02.011)); 2,170 cis-eQTL were found in 10 genotypes at two stages around ripening onset ([Martínez-García et al. 2022](https://doi.org/10.1038/s41598-022-11689-5)); SV-eQTL were mapped in 113 accessions under downy mildew infection ([Guo et al. 2025](https://doi.org/10.1038/s41588-025-02111-7)). A phased Cabernet Sauvignon trio links haplotypes and methylation inheritance ([Cochetel et al. 2025](https://doi.org/10.1186/s13059-025-03858-2)).

Methods from human genetics set the standard: the GTEx atlas mapped eQTL and sQTL across tissues ([GTEx Consortium 2020](https://doi.org/10.1126/science.aaz1776)); LeafCutter quantifies splicing without annotation ([Li et al. 2018](https://doi.org/10.1038/s41588-017-0004-9)); WASP removes mapping bias for allele-specific analyses ([van de Geijn et al. 2015](https://doi.org/10.1038/nmeth.3582)); salmon quantifies transcripts with bias correction ([Patro et al. 2017](https://doi.org/10.1038/nmeth.4197)); tensorQTL scales QTL mapping on GPUs ([Taylor-Weiner et al. 2019](https://doi.org/10.1186/s13059-019-1836-7)).

**Specific gap.** Grape atlases use older references and annotations; no sQTL study was found for grape; and no study measured allele-specific expression across public cultivars on WASP-filtered alignments with DNA-phased sites on PN_T2T [待确认].

## Question

What does a uniform T2T expression atlas show, are sQTL detectable in grape, and how common is allele-specific expression in heterozygous cultivars?

## Scope update (2026-11-26)

Added 2026-11-26. This section narrows or reframes the plan above; where the two differ, this section applies. Earlier text is kept unchanged.

**What grape adds beyond existing work.** A drought atlas already re-analysed public datasets on the T2T assembly ([Vidal Valenzuela et al. 2025](https://doi.org/10.1101/2025.03.31.646369), preprint). This project adds what an atlas does not give: haplotype-aware allele-specific expression in heterozygous cultivars and the first sQTL in grape, both on PN_T2T, across all conditions rather than drought alone.

Target: a first-quartile (Q1) journal in plant science, genetics or evolution. Quartile lists change each year, so the journal is chosen from the current list at submission [to confirm]. The points below are what the paper needs to compete at that level.

- The atlas is a supporting resource; the main results are allele-specific expression and sQTL.
- Mapping-bias control for allele-specific expression (both haplotypes as references, or WASP-type filtering).
- Replication of sQTL across independent studies, with rootstock and site as covariates where recorded.
- Released re-quantified tables with sample metadata.

**Fallback.** If too few genotyped samples support sQTL, the paper reports allele-specific expression with the atlas.

## Hypotheses, planned figures and criteria

No results are given here. Each row says what would count as support; the exact thresholds go into the preregistration.

| Figure or table | Hypothesis or purpose | Criterion |
|---|---|---|
| Fig 1. Atlas on PN_T2T | Not a hypothesis: resource. | Every run traceable to its accession and to the fixed annotation (DS01); a study × tissue collinearity matrix is reported, and comparisons are made within strata rather than by regressing out study. |
| Fig 2. cis-eQTL and sQTL | sQTL are detectable at a preregistered FDR. | Unit: genotype × tissue; primary eQTL and sQTL analyses use only samples with DNA genotypes, while RNA-seq genotypes enter a sensitivity run only; clones merged using AM04 thresholds; mapping performed only within one study and one tissue, combined across studies by meta-analysis; genetic PCs plus a kinship-aware deduplicated sensitivity run; number of hidden factors set by a sample-size rule in advance; gene-level permutation (beta approximation) followed by Storey q-values, with sQTL at the intron-cluster level; minimum genotypes per tissue fixed in advance, below which the tissue is descriptive only. |
| Fig 3. ASE across cultivars | ASE genes overlap known SVs more than expected. | ASE computed only from WASP-filtered STAR alignments to PN_T2T with heterozygous sites called and phased from DNA of the same genotype; residual reference bias estimated on the trio; beta-binomial test with overdispersion and gene-level BH; genes matched by expression, number of heterozygous sites, gene length, and mappability. |

**Expected results and how they will be read**

- Fig 1 is a resource; it is judged by mapping rates, sample identity checks and agreement with the published atlas for shared tissues.
- Fig 2: sQTL at the preregistered FDR in single-study, single-tissue subsets would show that public grape data support splicing genetics; none detected is reported with the power at the available sample sizes.
- Fig 3: ASE genes overlapping known SVs more than matched genes would point to SVs as a cause of allelic imbalance; residual bias is measured on the trio before this is read.

## Preregistration

Before any data are analysed, fill in [`docs/PREREGISTRATION.md`](../../../../templates/PREREGISTRATION.md) for this project: hypotheses, primary outcome, sample inclusion rules, thresholds, stop rules and what will be reported if a hypothesis fails. Commit it with a date. Criteria from any earlier attempt are reference only and are not carried over.

## Data

| Module | Dataset |
|---|---|
| [DS15](../../data/DS15-rnaseq-public-vitis/) | Public Vitis RNA-seq and the expression atlas |
| [DS01](../../data/DS01-pn40024-references/) | PN40024 references: PN_T2T (v5), PN40024.v4 and 12X |
| [DS02](../../data/DS02-grapepan-v1/) | Grapepan v1.0: T2T haplotypes, graphs and a 466-accession resequencing panel |
| [DS10](../../data/DS10-reseq-472-vitis/) | Resequencing of 472 Vitis accessions (and the 2017 domestication panel) |
| [DS18](../../data/DS18-methylome-and-trio/) | Public grape methylomes and a phased Cabernet Sauvignon trio |

**How each dataset is used**

| Module | Role in this project |
|---|---|
| DS15 | Public RNA-seq runs and atlas metadata |
| DS01 | PN_T2T and the fixed RefSeq annotation |
| DS02, DS10 | DNA genotypes for samples present in panels |
| DS18 | Phased trio to estimate residual ASE bias |

New public data: none needed.

## Analysis steps

Shared modules, in order:

1. [AM01 · Download and verify](../../analyses/AM01-download-and-verify/)
2. [AM02 · Read QC and trimming](../../analyses/AM02-read-qc/)
3. [AM04 · Sample identity, clones and relatedness](../../analyses/AM04-sample-identity/)
4. [AM03 · Short-read mapping and small-variant calling](../../analyses/AM03-short-read-variants/)
5. [AM26 · Phasing, ancestral states and recombination rates](../../analyses/AM26-phasing-polarisation-recombination/)
6. [AM15 · RNA-seq quantification and allele-specific expression](../../analyses/AM15-rnaseq-quant-and-ase/)
7. [AM21 · eQTL and splicing QTL](../../analyses/AM21-eqtl-and-sqtl/)

Project-specific steps:

- Curate metadata (DS15); assign each run to a genotype with AM04 (using DNA genotypes from DS02/DS10 where the genotype is in a panel).
- Fix the annotation (DS01: RefSeq GCF_030704535.1-RS_2023_09 by default); build transcripts.fa, tx2gene, and a gene ID map to v4/12X.
- Atlas: salmon + tximport (AM15). Splicing and ASE: STAR with WASP and XS tags (AM15).
- Genotypes from DNA; RNA-seq genotypes used only for samples without DNA, checked for concordance and included only in the sensitivity run; map eQTL and sQTL within study × tissue subsets (AM21).
- Count allele-specific reads on WASP-passed reads at DNA-phased sites (the phasing part of AM26 only; per-sample heterozygous VCFs extracted for WASP); use the trio (DS18) to estimate residual bias.

**Stepwise work plan with tools**

| Step | Work | Tools (paper) | Output |
|---|---|---|---|
| 1 | Curate run metadata; assign each run to a genotype | AM04 | Run table |
| 2 | Fix the annotation and build transcript and ID maps | DS01 | Annotation set |
| 3 | Atlas quantification | salmon, tximport (AM15) | Expression matrix |
| 4 | Spliced alignment with WASP; splicing clusters | STAR, LeafCutter | Splicing table |
| 5 | cis-eQTL and sQTL within study by tissue subsets | tensorQTL (AM21) | Fig 2 |
| 6 | ASE at DNA-phased heterozygous sites; residual bias from the trio | WASP, phASER-type counting (AM15, AM26) | Fig 3 |

## Paper design and split

| Paper | Working title | Type | Figures |
|---|---|---|---|
| S1 | A uniform T2T expression atlas from public RNA-seq | resource paper | Fig 1 |
| S2 | Expression and splicing QTL from public grape RNA-seq | paper | Fig 2 |
| S3 | Allele-specific expression in heterozygous grape cultivars | paper | Fig 3 |

Each paper: introduction from the gap above; one results section per figure; methods with tool versions from the modules; data availability listing every accession used and the derived tables.

## Risks and novelty check

- Risk: Few studies sample many genotypes in one tissue; eQTL power may be low.
- Risk: Study, tissue, and genotype are highly collinear in public data.
- Risk: Metadata are inconsistent.
- Risk: The default annotation may differ from the Grapedia release; gene IDs are mapped rather than assumed equal.
- Novelty: checked against the existing work above (Crossref-verified DOIs). Repeat the search before writing; anything marked [待确认] is not yet verified.

## Risks and how to handle them

Added 2026-11-26. Each row names a risk, the evidence behind it, and a concrete check or fallback. Sources cited here were read for this section and their DOIs were checked on Crossref; preprints are marked.

| Area | Risk | Check or mitigation |
|---|---|---|
| Data access and licence | The broad RNA-seq set (DS15) is an open query ([data/DOWNLOADS.md](../../data/DOWNLOADS.md)); INSDC data are free and open ([INSDC 2024](https://doi.org/10.1093/nar/gkae1058)). | Freeze the run list with the query date. |
| Reference mapping bias in ASE | At heterozygous SNPs, reads carrying the reference allele map more often; masking SNPs removed the overall bias but left 5 to 10% of SNPs biased ([Degner et al. 2009](https://doi.org/10.1093/bioinformatics/btp579)). STAR+WASP reduces this bias ([Asiimwe et al. 2024](https://doi.org/10.1101/2024.01.21.576391), preprint). | Use WASP filtering, or map to a phased diploid reference of the same cultivar; drop SNPs that fail a simulation check. |
| Phased references | In a phased tetraploid grape, only 23.4% of 17,750 allele pairs with directional bias kept a consistent dominance direction across fruit development ([Zhang et al. 2026](https://doi.org/10.1093/plphys/kiag330)). ASE in grape is stage-dependent. | Report ASE per tissue and stage, never pooled across stages. |
| Grafting and environment | Scion gene expression was driven by the interaction of rootstock and environment in field vines ([Harris et al. 2023](https://doi.org/10.1186/s12870-023-04223-w)). Grafting is used in nearly 80% of commercial vines (same source), and public metadata may not record the rootstock. | Record rootstock and site where known and include them as covariates; restrict eQTL to studies with one site or a recorded design. |
| Pooling across studies | A drought atlas combined 1,107 public datasets from Illumina (631) and SOLiD (476) runs ([Vidal Valenzuela et al. 2025](https://doi.org/10.1101/2025.03.31.646369), preprint). Platforms and studies differ strongly. | Keep platform as a factor; use study-wise normalisation; test whether clustering follows study rather than tissue. |
| Sample size and power | A grape cis-eQTL analysis used 10 genotypes ([Martínez-García et al. 2022](https://doi.org/10.1038/s41598-022-11689-5)); public studies rarely sample many genotypes in one tissue. | Compute power for the largest single-tissue genotype set before promising eQTL or sQTL; below it, report ASE only. |
| Clones, synonyms and pedigree | Clones of one cultivar appear as separate genotypes. | Collapse genotypes using variants called from the RNA-seq itself, matched to project 08. |
| Computing cost | Re-quantifying thousands of runs is the main cost. | Use pseudo-alignment for the atlas and full alignment only for ASE and sQTL subsets. |

**Recent and competing work (search of 2024 to 2026 literature on 2026-11-26)**

- A drought-focused atlas has already re-analysed 1,107 public datasets on the T2T assembly ([Vidal Valenzuela et al. 2025](https://doi.org/10.1101/2025.03.31.646369), preprint), and an open expression platform exists for grapevine ([Djari et al. 2024](https://doi.org/10.1073/pnas.2403750121)). A uniform T2T atlas is therefore partly done; sQTL and ASE across heterozygous cultivars remain the new part.

**What would end the idea, and the fallback.** If no single-tissue set has enough genotypes, eQTL and sQTL are underpowered. The fallback is an ASE paper on cultivars with phased references, plus the atlas as a resource.

**Journal-level realism.** Specialty plant genomics; mid-field only with a solid sQTL set.

## Reference study in another species

Added 2026-11-26. Published studies that already did this kind of work in another species, to plan the grape version against. Every DOI was checked on Crossref. Figures are described, not copied; a figure redrawn for a grape paper would be marked "Redrawn after" its source. The last bullet for each study lists what a grape results section would need; it is a planning suggestion, not a finding of that study.

### Noble et al. 2020

- **Paper:** [Noble et al. 2020](https://doi.org/10.3389/fpls.2020.00590), *Frontiers in Plant Science*.
- **Note:** Method reference only: the journal is not first-quartile.
- **Species:** *Populus deltoides*, 268 individuals.
- **What was done:** Alternative splicing events and new isoforms were identified in 268 genotyped individuals; heritability was estimated, and isoform eQTL and splicing QTL were mapped.
- **Figures:** Fig. 1 abundance of splicing event types; Fig. 2 heritability of isoform expression; Fig. 3 presence and absence of isoforms in the population; Fig. 4 frequency and heritability of the main isoform; Fig. 5 heritability of isoforms with and without an isoform eQTL; Fig. 6 Venn diagram of SNPs shared by cis and trans isoform eQTL and splicing QTL.
- **What a grape results section would need:** splicing events and new isoforms; heritability; isoform eQTL and splicing QTL (cis and trans); effects on protein domains and miRNA sites.

### Yumiya et al. 2025

- **Paper:** [Yumiya et al. 2025](https://doi.org/10.3390/life15071088), *Life* (PMC12300767). Licence CC BY 4.0: figures may be reused with credit; none are copied here.
- **Species:** rice, tomato and soybean, each with wild relatives.
- **What was done:** a meta-analysis of public expression data compared domesticated species with presumed ancestors (21 pairs for rice, 36 for tomato, 56 for soybean); genes for osmotic, drought and wound stress tolerance were up in wild relatives.
- **Figures:** Fig. 1 collection and manual curation of public data; Fig. 2 samples and tissues per crop; Fig. 3 to 5 enrichment and per-gene scores per crop; Fig. 6 overlap of top genes across crops.
- **What its results section needed:** a documented curation workflow, sample and tissue counts, a per-gene score that pairs samples within studies, and an overlap test across groups.
- **Grape version and what grape adds:** Fig. 1 and 2 equivalents for all public grape RNA-seq, re-quantified on PN_T2T; grape adds haplotype-aware allele-specific expression and sQTL, which expression meta-analyses and the drought atlas do not give (see Scope update above).

### Q1-level bar

Target: a first-quartile (Q1) journal in plant science, genetics or evolution. Quartile lists change each year, so the journal is chosen from the current list at submission [to confirm]. To compete at that level, the grape paper needs the points listed in the Scope update section above, which applies to this project.

## Rough estimates

- Compute: medium to large [draft]
- Effort: 2–4 months for one person [draft]
- Target: plant genomics journal [draft]

## Suggested journal level (suggestion only)

**Specialty to mid-field journal (plant genomics).** Grape atlas and eQTL papers read here appeared in *The Plant Cell*, *PNAS*, *Plant Science*, *Scientific Reports* and *Genome Biology*. A re-quantified atlas with first grape sQTL fits a specialty or mid-field venue depending on how many sQTL are found. This is a suggestion, not a decision; impact factors are not used.

## Continue on HPC

Run each step as its own job, in this order. Every job writes `.DONE` or `.FAILED` and a log; the next step starts only after `.DONE`. Template and rules: [`docs/HPC_JOBS.md`](../../../../templates/HPC_JOBS.md).

| Order | Step | Main tools | Resources (rough) |
|---|---|---|---|
| 1 | [AM01](../../analyses/AM01-download-and-verify/) Download and verify | ncbi-datasets-cli, sra-tools, ENA FTP / Aspera | 1–4 CPU, 4 GB, network node; array over files |
| 2 | [AM02](../../analyses/AM02-read-qc/) Read QC and trimming | fastp, MultiQC, seqkit | 8 CPU, 16 GB, 1–2 h per run; array over runs |
| 3 | [AM04](../../analyses/AM04-sample-identity/) Sample identity, clones and relatedness | plink2, KING, VIVC | 8 CPU, 32 GB, < 2 h |
| 4 | [AM03](../../analyses/AM03-short-read-variants/) Short-read mapping and small-variant calling (DNA) | bwa-mem2, samtools, DeepVariant | 16 CPU, 64 GB, 6–24 h per sample (DeepVariant); joint step 32 CPU, 128 GB |
| 5 | [AM26](../../analyses/AM26-phasing-polarisation-recombination/) Phasing only, then per-sample heterozygous VCFs | SHAPEIT5, bcftools | 8–16 CPU, 32–64 GB per chromosome |
| 6 | [AM15](../../analyses/AM15-rnaseq-quant-and-ase/) RNA-seq quantification and allele-specific expression | salmon, STAR, gffread | 16 CPU, 48 GB per run (STAR); salmon 8 CPU, 16 GB |
| 7 | [AM21](../../analyses/AM21-eqtl-and-sqtl/) eQTL and splicing QTL | tensorQTL, LeafCutter, regtools | 8 CPU, 32 GB; GPU optional for tensorQTL |

Public inputs: [DS15](../../data/DS15-rnaseq-public-vitis/), [DS01](../../data/DS01-pn40024-references/), [DS02](../../data/DS02-grapepan-v1/), [DS10](../../data/DS10-reseq-472-vitis/), [DS18](../../data/DS18-methylome-and-trio/).

## References

- Fasoli et al. 2012. The Grapevine Expression Atlas Reveals a Deep Transcriptome Shift Driving the Entire Plant into a Maturation Program. *The Plant Cell*. [doi:10.1105/tpc.112.100230](https://doi.org/10.1105/tpc.112.100230)
- Djari et al. 2024. Haplotype-resolved genome assembly and implementation of VitExpress, an open interactive transcriptomic platform for grapevine. *Proceedings of the National Academy of Sciences*. [doi:10.1073/pnas.2403750121](https://doi.org/10.1073/pnas.2403750121)
- Guo et al. 2025. Super pangenome of Vitis empowers identification of downy mildew resistance genes for grapevine improvement. *Nature Genetics*. [doi:10.1038/s41588-025-02111-7](https://doi.org/10.1038/s41588-025-02111-7)
- Martínez-García et al. 2022. Bioinformatic approach for the discovery of cis-eQTL signals during fruit ripening of a woody species as grape (Vitis vinifera L.). *Scientific Reports*. [doi:10.1038/s41598-022-11689-5](https://doi.org/10.1038/s41598-022-11689-5)
- Huang et al. 2013. Expression QTL mapping in grapevine—Revisiting the genetic determinism of grape skin colour. *Plant Science*. [doi:10.1016/j.plantsci.2013.02.011](https://doi.org/10.1016/j.plantsci.2013.02.011)
- Cochetel et al. 2025. Phased epigenomics and methylation inheritance in a historical Vitis vinifera hybrid. *Genome Biology*. [doi:10.1186/s13059-025-03858-2](https://doi.org/10.1186/s13059-025-03858-2)
- GTEx Consortium 2020. The GTEx Consortium atlas of genetic regulatory effects across human tissues. *Science*. [doi:10.1126/science.aaz1776](https://doi.org/10.1126/science.aaz1776)
- Li et al. 2018. Annotation-free quantification of RNA splicing using LeafCutter. *Nature Genetics*. [doi:10.1038/s41588-017-0004-9](https://doi.org/10.1038/s41588-017-0004-9)
- Patro et al. 2017. Salmon provides fast and bias-aware quantification of transcript expression. *Nature Methods*. [doi:10.1038/nmeth.4197](https://doi.org/10.1038/nmeth.4197)
- Taylor-Weiner et al. 2019. Scaling computational genomics to millions of individuals with GPUs. *Genome Biology*. [doi:10.1186/s13059-019-1836-7](https://doi.org/10.1186/s13059-019-1836-7)
- van de Geijn et al. 2015. WASP: allele-specific software for robust molecular quantitative trait locus discovery. *Nature Methods*. [doi:10.1038/nmeth.3582](https://doi.org/10.1038/nmeth.3582)
- INSDC 2024. The international nucleotide sequence database collaboration (INSDC): enhancing global participation. *Nucleic Acids Research*. [doi:10.1093/nar/gkae1058](https://doi.org/10.1093/nar/gkae1058)
- Degner et al. 2009. Effect of read-mapping biases on detecting allele-specific expression from RNA-sequencing data. *Bioinformatics*. [doi:10.1093/bioinformatics/btp579](https://doi.org/10.1093/bioinformatics/btp579)
- Asiimwe et al. 2024. STAR+WASP reduces reference bias in the allele-specific mapping of RNA-seq reads. *bioRxiv* (preprint). [doi:10.1101/2024.01.21.576391](https://doi.org/10.1101/2024.01.21.576391)
- Zhang et al. 2026. Phased T2T genome of a tetraploid grapevine reveals segmental allopolyploid origin and allele-specific alternative splicing during fruit development. *Plant Physiology*. [doi:10.1093/plphys/kiag330](https://doi.org/10.1093/plphys/kiag330)
- Harris et al. 2023. Grapevine scion gene expression is driven by rootstock and environment interaction. *BMC Plant Biology*. [doi:10.1186/s12870-023-04223-w](https://doi.org/10.1186/s12870-023-04223-w)
- Vidal Valenzuela et al. 2025. Developing the Grapevine Hydric Stress Atlas: A Meta-Analysis Resource for Exploring transcriptome Responses to Drought. *bioRxiv* (preprint). [doi:10.1101/2025.03.31.646369](https://doi.org/10.1101/2025.03.31.646369)
- Noble et al. 2020. The Genetic Regulation of Alternative Splicing in Populus deltoides. *Frontiers in Plant Science*. [doi:10.3389/fpls.2020.00590](https://doi.org/10.3389/fpls.2020.00590)
- Yumiya et al. 2025. Meta-Analysis of Wild Relatives and Domesticated Species of Rice, Tomato, and Soybean Using Publicly Available Transcriptome Data. *Life*. [doi:10.3390/life15071088](https://doi.org/10.3390/life15071088)
