# 15. Introgression on a graph pangenome: wild-to-cultivated and hybrid cultivars

中文：图泛基因组上的野生到栽培渗入与杂交品种单倍型着色

> **Status decision (2027-01-02).** Closed. The project stays closed.
> **状态决定（2027-01-02）。** 已关闭。本课题保持关闭。

> **Archived / Closed (2026-12-16)**
> This folder has left the main recommended list. The folder, the preregistration and the failure record stay here for audit.
> Closed because: The original plan, graph introgression from wild into cultivated grape and multi-species painting of hybrid cultivars, was not started and is closed. The donor panels that plan needed are not in this round.
> Continued by: [Project 30](../30-rootstock-resistance-haplotypes/README.md) for the chromosome-level hybrid rootstock haplotype catalogue only. The original graph-introgression plan has no successor.
> Results already written on this page stay as lessons or description. They are not confirmatory evidence, and they do not enter the main tables of later projects.


Rank 15 of 22 (score F 2 + N 2 + E 2 = 6; see docs/RANKING.md) · Tier: Medium (E = 2, effort range ending after 6 weeks and by 4 months) · Origin: new · Status: draft v0.3.2, 2026-11-14

## 2026-12-28 Overhaul & Overlap Audit

**Audit class:** `SCOOPED_OR_CROWDED` · **Crowded / Pivot recommended**

**Overlap (2025–2026):** Wang 2026 (PNAS, [doi:10.1073/pnas.2607754123](https://doi.org/10.1073/pnas.2607754123)) estimates that about 14% of the genome on average comes from introgression across 639 accessions of 48 Vitis species; Guo 2025 (Nat Genet, [doi:10.1038/s41588-025-02111-7](https://doi.org/10.1038/s41588-025-02111-7)) already did a haplotype-aware hybridisation history.

**Updated plan:** Crowded / Pivot recommended. Leave archived. The hybrid-rootstock haplotype part moves to [project 30](../30-rootstock-resistance-haplotypes/README.md).

The older plan below is kept as a record.

## Figures

Illustrations from published open-access papers and public photograph collections, shown here for background. They are not results of this project. Sources and licences are given under each figure; all figures are also listed on the [figure gallery](../../../../figures/verified_20261224/README.md).

![Population genealogy behind the ABBA–BABA (D) statistic and an introgression event.](../../../../figures/verified_20261224/S12_dstat2015_fig1a_abba_baba_genealogy.png)

*Population genealogy behind the ABBA–BABA (D) statistic and an introgression event.* Martin SH, Davey JW, Jiggins CD (2015). *Molecular Biology and Evolution* 32, Fig. 1A. [doi:10.1093/molbev/msu269](https://doi.org/10.1093/molbev/msu269) (PMC4271521). Licence: CC BY 4.0; cropped from the published figure, content otherwise unchanged.

![Relationship among grapevine groups and their heterozygosity: (A) phylogenetic tree with admixture analysis (K = 6); (B) PCA; (C) heterozygosity within five groups; (D) forward simulations under different propagation types.](../../../../figures/verified_20261224/introgression2023_fig1_phylogeny_admixture.png)

*Relationship among grapevine groups and their heterozygosity: (A) phylogenetic tree with admixture analysis (K = 6); (B) PCA; (C) heterozygosity within five groups; (D) forward simulations under different propagation types.* Xiao H, Liu Z, Wang N et al. (2023). Adaptive and maladaptive introgression in grapevine domestication. *PNAS* 120, Fig. 1. [doi:10.1073/pnas.2222041120](https://doi.org/10.1073/pnas.2222041120). Licence: CC BY 4.0; the figure cropped from the rendered article page, content unchanged.

![Phylogenetic history, introgression signals and geographic correlates of gene flow among North American Vitis: SVDquartets phylogeny with BEAST2 node ages and pairwise D-statistics.](../../../../figures/verified_20261224/navitis2026_fig2_phylogeny_introgression.png)

*Phylogenetic history, introgression signals and geographic correlates of gene flow among North American Vitis: SVDquartets phylogeny with BEAST2 node ages and pairwise D-statistics.* Wang Y, Fiscus CJ, Landis JB et al. (2026). The dynamics of introgression and parallel adaptation across North American Vitis species. *PNAS* 123, Fig. 2. [doi:10.1073/pnas.2607754123](https://doi.org/10.1073/pnas.2607754123). Licence: CC BY 4.0; reproduced unchanged.


## Gap

Introgression into cultivated grape was mapped with SNPs on linear references. Introgression at the SV level on a graph pangenome, and multi-species haplotype painting of commercial hybrids and rootstocks on T2T or graph references, were not found.

**Existing work**

- [Xiao et al. 2023](https://doi.org/10.1073/pnas.2222041120): adaptive and maladaptive introgression on a linear reference.
- [Freitas et al. 2021](https://doi.org/10.1126/sciadv.abi8584): hybridisation with local wild relatives.
- [Sawler et al. 2013](https://doi.org/10.1371/journal.pone.0080791): ancestry deconvolution in hybrid grapes.
- [Delame et al. 2018](https://doi.org/10.1007/s00122-018-3260-x): introgression reshapes recombination in interspecific hybrids.
- [Morales-Cruz et al. 2021](https://doi.org/10.1186/s13059-021-02467-z): introgression among North American wild grapes.
- [Wang et al. 2026](https://doi.org/10.1073/pnas.2607754123): introgression and parallel adaptation across North American Vitis.

**How this project differs**

Uses graph genotypes so introgressed SVs are seen, and paints hybrid genomes with several donor species.

**Background survey (literature read for this plan)**

Introgression into cultivated grape is well documented with SNPs on linear references. Over 1,000 USDA samples showed a Near East origin and introgression from wild grapes into cultivars ([Myles et al. 2011](https://doi.org/10.1073/pnas.1009363108)); Western European varieties show pervasive hybridisation with local wild relatives, strongest in a subset of Iberian varieties ([Freitas et al. 2021](https://doi.org/10.1126/sciadv.abi8584)); 345 samples supported a single domestication followed by continuous gene flow from European wild grapes, with adaptive and maladaptive introgression ([Xiao et al. 2023](https://doi.org/10.1073/pnas.2222041120)). Commercial hybrids and rootstocks carry ancestry from several species: ancestry deconvolution was shown with GBS ([Sawler et al. 2013](https://doi.org/10.1371/journal.pone.0080791)), and 64 hybrid cultivars were assigned ancestry from 7 wild *Vitis* and 7 *V. vinifera* references ([Migicovsky et al. 2016](https://doi.org/10.1186/s12864-016-2834-8)). Introgression also reshapes recombination in interspecific hybrids ([Delame et al. 2019](https://doi.org/10.1007/s00122-018-3260-x)).

Among wild North American grapes, introgression fuels biotic and abiotic adaptation ([Morales-Cruz et al. 2021](https://doi.org/10.1186/s13059-021-02467-z)) and shows parallel adaptation across species ([Wang et al. 2026](https://doi.org/10.1073/pnas.2607754123)). Methods are standard: ABBA-BABA statistics and f_dM for windows ([Martin et al. 2015](https://doi.org/10.1093/molbev/msu269)), Dsuite for many trios from VCF ([Malinsky et al. 2021](https://doi.org/10.1111/1755-0998.13265)), and RFMix for local ancestry ([Maples et al. 2013](https://doi.org/10.1016/j.ajhg.2013.06.020)). Graph genotyping makes SVs visible in short-read panels ([Sirén et al. 2021](https://doi.org/10.1126/science.abg8871); [Ebler et al. 2022](https://doi.org/10.1038/s41588-022-01043-w)).

**Specific gap.** No grape study was found that maps introgressed SVs from graph genotypes, compares SV and SNP introgression tracts, and paints hybrid cultivars and rootstocks with several donor species on a T2T or graph reference [待确认].

## Question

Which introgressed segments carry SVs that SNP-based maps miss, and how are donor species arranged along the genomes of hybrid cultivars and rootstocks?

## Hypotheses, planned figures and criteria

No results are given here. Each row says what would count as support; the exact thresholds go into the preregistration.

| Figure or table | Hypothesis or purpose | Criterion |
|---|---|---|
| Fig 1. SV vs SNP introgression tracts | Most SV tracts fall inside SNP tracts; some SV-only tracts exist. | Null by circular shifts of tracts within chromosomes, restricted to callable and genotypable regions while preserving tract lengths; coalescent simulations with incomplete lineage sorting and no introgression give the null for tract length and SV overlap; genome-wide D and f4 with block-jackknife Z, using blocks of a size fixed in advance and larger than the LD-decay distance (default 5 Mb [待确认: check against LD decay]); the callable and genotypable mask version is fixed before the run; windowed f_dM for local signals. SV-only tracts are reported only when confirmed in a long-read or assembly validation subset, stratified by genotyping accuracy. |
| Fig 2. Introgressed SVs near genes | Introgressed SVs are enriched near genes of adaptive traits. | Matched SVs by length, type, frequency, distance to gene, recombination rate, and mappability; adaptive-trait gene sets fixed in advance from named sources; BH FDR within the family of gene sets. |
| Fig 3. Painting of hybrid cultivars | Donor ancestry blocks match recorded pedigrees. | Agreement = difference between inferred donor proportions and pedigree expectations, with interval coverage; discordant cultivars counted; sensitivity to pedigree errors; minimum donor-panel size fixed in advance and segments without an adequate donor labelled unassigned. |

**Expected results and how they will be read**

- Fig 1: SV-only tracts (not seen with SNPs) are the new contribution; if there are none, SNP maps are shown to be sufficient for introgression in grape.
- Fig 2: enrichment of introgressed SVs near adaptive-trait genes is tested against matched windows; a positive result is a list of candidates, not proof of adaptation.
- Fig 3: donor blocks that match recorded pedigrees validate the painting; mismatches are flagged as pedigree or label questions for project 23.

## Preregistration

Before any data are analysed, fill in [`docs/PREREGISTRATION.md`](../../../../templates/PREREGISTRATION.md) for this project: hypotheses, primary outcome, sample inclusion rules, thresholds, stop rules and what will be reported if a hypothesis fails. Commit it with a date. Criteria from any earlier attempt are reference only and are not carried over.

## Data

| Module | Dataset |
|---|---|
| [DS02](../../data/DS02-grapepan-v1/) | Grapepan v1.0: T2T haplotypes, graphs and a 466-accession resequencing panel |
| [DS03](../../data/DS03-vitis-super-pangenome-72/) | Vitis super-pangenome: 72 haplotype-resolved accessions |
| [DS04](../../data/DS04-na-vitis-super-pangenome/) | North American Vitis super-pangenome and wild resequencing |
| [DS19](../../data/DS19-wild-vitis-extra-panels/) | Extra wild Vitis panels (V. riparia, V. californica, 40 Vitis species) |
| [DS10](../../data/DS10-reseq-472-vitis/) | Resequencing of 472 Vitis accessions (and the 2017 domestication panel) |
| [DS12](../../data/DS12-reseq-204-magris2021/) | Resequencing of 204 V. vinifera accessions (Magris et al. 2021) |
| [DS01](../../data/DS01-pn40024-references/) | PN40024 references: PN_T2T (v5), PN40024.v4 and 12X |

**How each dataset is used**

| Module | Role in this project |
|---|---|
| DS02, DS03 | Graph and haplotypes; donors from wild *V. vinifera* and other species |
| DS04, DS19 | North American and extra wild *Vitis* panels as donor references |
| DS10, DS12 | Cultivated and wild *V. vinifera* panels; hybrid cultivars and rootstocks where present |
| DS01 | PN_T2T coordinates |

New public data: none needed. Which hybrid cultivars and rootstocks are in public panels is [待确认].

## Analysis steps

Shared modules, in order:

1. [AM01 · Download and verify](../../analyses/AM01-download-and-verify/)
2. [AM03 · Short-read mapping and small-variant calling](../../analyses/AM03-short-read-variants/)
3. [AM07 · Pangenome graph build and genotyping](../../analyses/AM07-graph-build-and-genotype/)
4. [AM13 · Ancestry and introgression](../../analyses/AM13-ancestry-and-introgression/)
5. [AM18 · Long-read SV calling](../../analyses/AM18-long-read-sv/)

Project-specific steps:

- Genotype SVs in panels through the graph (AM07); validate a subset with long reads or assemblies (AM18).
- Infer introgression with D/f4, f_dM, and local ancestry (AM13); simulate the ILS-only null.
- Paint hybrid cultivars with donor panels chosen in advance.

**Stepwise work plan with tools**

| Step | Work | Tools (paper) | Output |
|---|---|---|---|
| 1 | Sample sets: recipients, donors, outgroup; one per identity group (project 08) | AM04 | Sample table |
| 2 | SNP calls and graph SV genotypes | AM03, PanGenie or vg (AM07) | SNP and SV VCFs |
| 3 | Validate a subset of SVs with long reads or assemblies | AM18 | Validation table |
| 4 | D, f4 and f_dM in windows; ILS-only null by simulation | Dsuite, msprime (AM13) | Tract calls |
| 5 | Local ancestry painting of hybrids with preregistered donor panels | RFMix | Painted genomes |
| 6 | Compare SV and SNP tracts; enrichment near trait genes | bedtools, R | Fig 1 to Fig 3 |

## Paper design and split

| Paper | Working title | Type | Figures |
|---|---|---|---|
| O1 | Structural-variant introgression in cultivated grape | main paper | Fig 1–2 |
| O2 | Multi-species ancestry of grape hybrids and rootstocks | paper | Fig 3 |

Each paper: introduction from the gap above; one results section per figure; methods with tool versions from the modules; data availability listing every accession used and the derived tables.

## Risks and novelty check

- Risk: Donor panels may be incomplete for some species.
- Risk: Graph SV genotypes in diverged haplotypes are less accurate.
- Novelty: checked against the existing work above (Crossref-verified DOIs). Repeat the search before writing; anything marked [待确认] is not yet verified.

## Risks and how to handle them

Added 2026-11-26. Each row names a risk, the evidence behind it, and a concrete check or fallback. Sources cited here were read for this section and their DOIs were checked on Crossref; preprints are marked.

| Area | Risk | Check or mitigation |
|---|---|---|
| Data access and licence | Wild panels in DS19 are partly an open query ([data/DOWNLOADS.md](../../data/DOWNLOADS.md)). | Freeze the donor panel and list missing species before analysis. |
| Similar donor species | Local ancestry inference is hard when reference populations are similar, numerous, or admixed long ago ([Wei et al. 2025](https://doi.org/10.1093/bioinformatics/btaf227)); North American *Vitis* donors are close relatives. | Simulate hybrids from the donor panel and measure per-species accuracy; merge donors that cannot be told apart into one class. |
| Reference bias and genome choice | For *V. rotundifolia* introgression, reads were aligned to PN40024.v4 and to two *rotundifolia* assemblies, and the introgressed region showed poor recombination ([Shi et al. 2024](https://doi.org/10.3390/plants13152095)). A single *vinifera* reference may under-represent donor segments. | Map to the graph and to one donor assembly per main donor; compare segment calls. |
| Graph construction | Graph builders differ in completeness and SV fidelity ([Kopalli et al. 2025](https://doi.org/10.1093/gigascience/giaf121)). | Repeat SV-in-segment counts on a second graph. |
| Clones, synonyms and pedigree | Hybrid cultivars and rootstocks share parents, so their segments are not independent. | Use known pedigrees (project 23) to group relatives; count shared segments once per family. |
| Sample size and power | Few samples per hybrid family limit tract-length statistics. | Report tract statistics only for families above a fixed size. |
| Computing cost | Graph mapping of all hybrids and donors is the main cost. | Time ten samples first. |
| Alternative methods and sensitivity | SNP-based and graph-based painting can disagree. | Run both and report disagreement by chromosome. |

**Recent and competing work (search of 2024 to 2026 literature on 2026-11-26)**

- In silico chromosome painting by species of origin has been applied to a complex interspecific hybrid population, with low linkage drag around resistance genes from the primary gene pool ([Chedid et al. 2025](https://doi.org/10.1101/2025.03.31.646340), preprint). SNP-based painting of hybrids is therefore done; the SV view is what remains.

**What would end the idea, and the fallback.** If graph SV genotypes in donor segments are too inaccurate, SV-level claims fail. The fallback is SNP-based painting across many hybrids and rootstocks with SV checks on assembled hybrids only.

**Journal-level realism.** Mid-field genetics or molecular ecology; with SNP painting already shown, a broad venue would need adaptive SV-only tracts.

## Reference study in another species

Added 2026-11-26. Published studies that already did this kind of work in another species, to plan the grape version against. Every DOI was checked on Crossref. Figures are described, not copied; a figure redrawn for a grape paper would be marked "Redrawn after" its source. The last bullet for each study lists what a grape results section would need; it is a planning suggestion, not a finding of that study.

### Meng et al. 2025

- **Paper:** [Meng et al. 2025](https://doi.org/10.1038/s41467-025-60254-x), *Nature Communications*.
- **Species:** *Gossypium barbadense*, with *G. hirsutum*.
- **What was done:** 12 new assemblies and 17 published tetraploid cotton assemblies were used to build a graph pangenome; SVs, selection, introgression between the two species (haplotypes on chromosome A01) and an SV-based GWAS were analysed.
- **Figures:** Fig. 1 assembly and genome composition; Fig. 2 pangenome; Fig. 3 SVs; Fig. 4 selection signals in improvement; Fig. 5 chromosome A01 haplotypes in 710 accessions; Fig. 6 SV-based GWAS for fibre quality and yield.
- **What a grape results section would need:** introgressed regions at SV level; classes and frequencies of introgressed haplotypes; association of introgressed SVs with traits.

### Liang et al. 2025

- **Paper:** [Liang et al. 2025](https://doi.org/10.1093/molbev/msaf088), *Molecular Biology and Evolution* (PMC12042805). Licence CC BY-NC 4.0: figures are not copied here; any redraw is marked "Redrawn after Liang et al. 2025".
- **Species:** two oaks, *Quercus variabilis* (22 assemblies) and *Q. acutissima*.
- **What was done:** 543,372 SVs were found; SNP and SV outliers for local adaptation did not overlap; 29% to 37% of candidate SNPs lay in a 250 kb region on chromosome 9 with eight duplicated ERF genes; candidate SNPs there were shared between the species, and advantageous variants were introgressed from western *Q. acutissima* into *Q. variabilis*.
- **Figures:** Fig. 1 assemblies and pangenome; Fig. 2 SVs per accession; Fig. 3 genetic groups and demography; Fig. 4 local adaptation scans; Fig. 5 parallelism within and outside the chromosome 9 region; Fig. 6 haplotype tree and evidence of adaptive introgression.
- **What its results section needed:** SVs and SNPs scanned separately, an introgressed region shown with a haplotype tree, and the direction of transfer.
- **Grape version:** introgression tracts from wild species into cultivated grape called at SV level on the graph and compared with SNP-based painting (the risk above); Fig. 6 equivalents for the strongest tracts.

### Q1-level bar

Target: a first-quartile (Q1) journal in plant science, genetics or evolution. Quartile lists change each year, so the journal is chosen from the current list at submission [to confirm]. To compete at that level, the grape paper needs: introgression called at SV level and compared with SNP-based calls, haplotype frequencies across panels, and an association of introgressed SVs with traits, as in the cotton study.

## Rough estimates

- Compute: medium to large [draft]
- Effort: 3–4 months for one person [draft]
- Target: genetics journal [draft]

## Suggested journal level (suggestion only)

**Mid-field journal (genetics or molecular ecology).** Grape introgression papers read here appeared in *PNAS*, *Science Advances*, *Genome Biology*, *BMC Genomics*, *PLOS ONE* and *Theoretical and Applied Genetics*. An SV-level re-analysis with hybrid painting fits a mid-field venue; broad interest would need SV-only adaptive tracts with strong support. This is a suggestion, not a decision; impact factors are not used.

## Continue on HPC

Run each step as its own job, in this order. Every job writes `.DONE` or `.FAILED` and a log; the next step starts only after `.DONE`. Template and rules: [`docs/HPC_JOBS.md`](../../../../templates/HPC_JOBS.md).

| Order | Step | Main tools | Resources (rough) |
|---|---|---|---|
| 1 | [AM01](../../analyses/AM01-download-and-verify/) Download and verify | ncbi-datasets-cli, sra-tools, ENA FTP / Aspera | 1–4 CPU, 4 GB, network; array over files |
| 2 | [AM03](../../analyses/AM03-short-read-variants/) Short-read mapping and small-variant calling | bwa-mem2, samtools, DeepVariant | 16 CPU, 64 GB, 6–24 h per sample (DeepVariant); joint step 32 CPU, 128 GB |
| 3 | [AM07](../../analyses/AM07-graph-build-and-genotype/) Pangenome graph build and genotyping | Minigraph-Cactus, PGGB, vg | 32–64 CPU, 256–512 GB for graph builds; 16 CPU, 64 GB per sample for giraffe |
| 4 | [AM13](../../analyses/AM13-ancestry-and-introgression/) Ancestry and introgression | ADMIXTURE, Dsuite, ADMIXTOOLS 2 | 8 CPU, 32 GB |
| 5 | [AM18](../../analyses/AM18-long-read-sv/) Long-read SV calling | Sniffles2, cuteSV, pbsv | 16 CPU, 64 GB per sample |

Public inputs: [DS02](../../data/DS02-grapepan-v1/), [DS03](../../data/DS03-vitis-super-pangenome-72/), [DS04](../../data/DS04-na-vitis-super-pangenome/), [DS19](../../data/DS19-wild-vitis-extra-panels/), [DS10](../../data/DS10-reseq-472-vitis/), [DS12](../../data/DS12-reseq-204-magris2021/), [DS01](../../data/DS01-pn40024-references/).

## References

- Xiao et al. 2023. Adaptive and maladaptive introgression in grapevine domestication. *Proceedings of the National Academy of Sciences*. [doi:10.1073/pnas.2222041120](https://doi.org/10.1073/pnas.2222041120)
- Freitas et al. 2021. Pervasive hybridization with local wild relatives in Western European grapevine varieties. *Science Advances*. [doi:10.1126/sciadv.abi8584](https://doi.org/10.1126/sciadv.abi8584)
- Sawler et al. 2013. Genomics Assisted Ancestry Deconvolution in Grape. *PLoS ONE*. [doi:10.1371/journal.pone.0080791](https://doi.org/10.1371/journal.pone.0080791)
- Delame et al. 2018. Introgression reshapes recombination distribution in grapevine interspecific hybrids. *Theoretical and Applied Genetics*. [doi:10.1007/s00122-018-3260-x](https://doi.org/10.1007/s00122-018-3260-x)
- Morales-Cruz et al. 2021. Introgression among North American wild grapes (Vitis) fuels biotic and abiotic adaptation. *Genome Biology*. [doi:10.1186/s13059-021-02467-z](https://doi.org/10.1186/s13059-021-02467-z)
- Wang et al. 2026. The dynamics of introgression and parallel adaptation across North American Vitis species. *Proceedings of the National Academy of Sciences*. [doi:10.1073/pnas.2607754123](https://doi.org/10.1073/pnas.2607754123)
- Ebler et al. 2022. Pangenome-based genome inference allows efficient and accurate genotyping across a wide spectrum of variant classes. *Nature Genetics*. [doi:10.1038/s41588-022-01043-w](https://doi.org/10.1038/s41588-022-01043-w)
- Malinsky et al. 2021. Dsuite ‐ Fast D ‐statistics and related admixture evidence from VCF files. *Molecular Ecology Resources*. [doi:10.1111/1755-0998.13265](https://doi.org/10.1111/1755-0998.13265)
- Maples et al. 2013. RFMix: A Discriminative Modeling Approach for Rapid and Robust Local-Ancestry Inference. *The American Journal of Human Genetics*. [doi:10.1016/j.ajhg.2013.06.020](https://doi.org/10.1016/j.ajhg.2013.06.020)
- Martin et al. 2015. Evaluating the Use of ABBA–BABA Statistics to Locate Introgressed Loci. *Molecular Biology and Evolution*. [doi:10.1093/molbev/msu269](https://doi.org/10.1093/molbev/msu269)
- Migicovsky et al. 2016. Genomic ancestry estimation quantifies use of wild species in grape breeding. *BMC Genomics*. [doi:10.1186/s12864-016-2834-8](https://doi.org/10.1186/s12864-016-2834-8)
- Myles et al. 2011. Genetic structure and domestication history of the grape. *Proceedings of the National Academy of Sciences*. [doi:10.1073/pnas.1009363108](https://doi.org/10.1073/pnas.1009363108)
- Sirén et al. 2021. Pangenomics enables genotyping of known structural variants in 5202 diverse genomes. *Science*. [doi:10.1126/science.abg8871](https://doi.org/10.1126/science.abg8871)
- Wei et al. 2025. Recomb-Mix: fast and accurate local ancestry inference. *Bioinformatics*. [doi:10.1093/bioinformatics/btaf227](https://doi.org/10.1093/bioinformatics/btaf227)
- Shi et al. 2024. Vitis rotundifolia Genes Introgressed with RUN1 and RPV1: Poor Recombination and Impact on V. vinifera Berry Transcriptome. *Plants*. [doi:10.3390/plants13152095](https://doi.org/10.3390/plants13152095)
- Kopalli et al. 2025. Toward a standardized framework for pangenome graph evaluation: assessing crop plant pangenome variation graph construction from multiple assemblies. *GigaScience*. [doi:10.1093/gigascience/giaf121](https://doi.org/10.1093/gigascience/giaf121)
- Chedid et al. 2025. Impact of the introgression of resistance loci on agro-œnological traits in grapevine interspecific hybrids. *bioRxiv* (preprint). [doi:10.1101/2025.03.31.646340](https://doi.org/10.1101/2025.03.31.646340)
- Meng et al. 2025. Pangenome analysis reveals yield- and fiber-related diversity and interspecific gene flow in Gossypium barbadense L. *Nature Communications*. [doi:10.1038/s41467-025-60254-x](https://doi.org/10.1038/s41467-025-60254-x)
- Liang et al. 2025. Pan-Genome Analysis Reveals Local Adaptation to Climate Driven by Introgression in Oak Species. *Molecular Biology and Evolution*. [doi:10.1093/molbev/msaf088](https://doi.org/10.1093/molbev/msaf088)
