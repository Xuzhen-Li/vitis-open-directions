# 17. Large inversions: discovery in assemblies, population genotyping and suppressed recombination

中文：大倒位：组装发现、群体分型与重组抑制

Rank 17 of 22 (score F 2 + N 2 + E 2 = 6; see docs/RANKING.md) · Tier: Medium (E = 2, effort range ending after 6 weeks and by 4 months) · Origin: continued: started earlier and restarted here from public data under a new preregistration · Status: draft v0.3.2, 2026-11-14

## 2026-12-28 Overhaul & Overlap Audit

**Audit class:** `PARTIAL_OVERLAP_REFRAME`

**Overlap (2025–2026):** The preprint of Wang 2026 (Nat Plants, [doi:10.1038/s41477-026-02442-1](https://doi.org/10.1038/s41477-026-02442-1)) counts SVs including inversions with SyRI across 24 Vitis species; Khan 2026 (Sci Data, [doi:10.1038/s41597-026-06910-3](https://doi.org/10.1038/s41597-026-06910-3)) reports Mb-scale inversions in Cabernet Sauvignon; the title of [PRJNA1524368](https://www.ebi.ac.uk/ena/browser/view/PRJNA1524368) concerns a 2.29 Mb inversion supergene.

**Updated plan:** Shift from an inversion catalogue to population frequency, age and maintenance. Graph-based inversion detection follows Romain 2026 (NAR Genom Bioinform, [doi:10.1093/nargab/lqag125](https://doi.org/10.1093/nargab/lqag125)); recombination suppression is tested with long haplotype blocks on the ARG from [project 10](../10-arg-domestication-timing/README.md) (Ignatieva 2025 (MBE, [doi:10.1093/molbev/msaf190](https://doi.org/10.1093/molbev/msaf190))).

**Required changes and references:**

- Use the three population panels from [project 08](../08-harmonised-sample-panel/README.md): `panel_dedup_clone` (KING kinship < 0.354), `panel_unrelated_2nd` (KING kinship < 0.0884, the primary panel for SFS, selection and recombination work) and `panel_single_callset` (variants re-called from raw reads with one pipeline). Never merge the pre-called [PRJEB123002](https://www.ebi.ac.uk/ena/browser/view/PRJEB123002) set (filtered at MAF >= 0.05; 429 of its 547 accessions reuse Dong 2023 reads) with re-called WGS for SFS, rare-variant, load, STR or CNV analyses.
- Each inversion counts as one independent locus and is compared with matched non-inverted regions on the same chromosome arm with the same background recombination rate.
- ARG-derived suppression candidates need long-read breakpoint validation.
- Starter: [vitis-pangenome/pipeline/10_syri_pan_sv_merge.py](https://github.com/Xuzhen-Li/vitis-pangenome/blob/main/pipeline/10_syri_pan_sv_merge.py); [vitis-popgen/scripts/07_diversity_windows.py](https://github.com/Xuzhen-Li/vitis-popgen/blob/main/scripts/07_diversity_windows.py) is a toy script. Plot templates: [paper-viz/figures/genome/ld-triangle](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/genome/ld-triangle), [paper-viz/figures/genome/genome-dotplot](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/genome/genome-dotplot).

**Target journals for the updated plan:** Molecular Biology and Evolution; Genome Biology; New Phytologist (confirm the current ranking before submission).

Before running, lock quantitative gates with the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md). Where the older text below conflicts with this section, this section applies.

## Figures

Illustrations from published open-access papers and public photograph collections, shown here for background. They are not results of this project. Sources and licences are given under each figure; all figures are also listed on the [figure gallery](../../../../figures/verified_20261224/README.md).

![Signals of deletions, insertions, inversions and tandem duplications in four classes of detection methods: read depth, read pairs, split reads and de novo assembly.](../../../../figures/verified_20261224/S18_commons_sv_detection_signatures.png)

*Signals of deletions, insertions, inversions and tandem duplications in four classes of detection methods: read depth, read pairs, split reads and de novo assembly.* Lorenzo Tattini, Romina D'Aurizio and Alberto Magi, from *Frontiers in Bioengineering and Biotechnology* 2015, [doi:10.3389/fbioe.2015.00092](https://doi.org/10.3389/fbioe.2015.00092). [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Signatures_of_SVs_in_various_detection_methods.jpg). Licence: CC BY 4.0; converted from JPG to PNG, content unchanged.


## Scope update (2026-12-16)

Added 2026-12-16. Where this section differs from the plan below, this section applies. Earlier text is kept unchanged. This is a new study. The earlier chromosome 11 spanning-read test that failed its own check is not revived as a confirmatory result. The new preregistration rewrites the breakpoints and the decision table.

Discovery and frequency are two layers. Discovery uses assemblies. Frequency uses public short reads.

The discovery set inside rule D ([project 28](../28-hq-genome-inclusion-panels/README.md)) is **20** Eurasian cultivated T1 assemblies plus **101** East Asian wild T1/T2 assemblies, queried against PN40024 (`GCF_030704535.1`; [Shi et al. 2023](https://doi.org/10.1093/hr/uhad061)). PN40024 is not aligned to itself. The tool remains SyRI ([Goel et al. 2019](https://doi.org/10.1186/s13059-019-1911-0)). The design is not all-versus-all. Work starts with the P2 pilot of 12 assemblies. If gaps are called as inversions at a high rate, the discovery set does not grow to the 121. Full counts use only the republish-primary copy inside that discovery set. Alternate copies are used only to test whether a breakpoint flips when the same slot is republished, in the same table as [project 29](../29-assembly-republish-concordance/README.md).

Left out of discovery: the five *sylvestris* assemblies, merged libraries larger than 900 MB, undetermined fragments, Noble, and the 21 North American wild T2 assemblies. North American frequencies also come from short reads. Those assemblies are mentioned only to say that coverage is limited.

Frequencies hang on the short-read layer of [project 08](../08-harmonised-sample-panel/README.md): collapse clones, then genotype. The download order is:

1. DS10, Liang et al. 2019 ([doi:10.1038/s41467-019-09135-8](https://doi.org/10.1038/s41467-019-09135-8)), `PRJNA393611`, 472 accessions in the paper, 476 runs and 2,101.7 GB in the ENA record. With it, Zhou et al. 2017 ([doi:10.1073/pnas.1709257114](https://doi.org/10.1073/pnas.1709257114)), `PRJNA388292`, 23 runs and 173.8 GB.
2. An ENA filereport, deduplicated by sample name and BioSample. DS12 (Magris et al. 2021) keeps only whole-genome runs that are not already in DS10. DS02 (Liu et al. 2024, `PRJNA994294`; 324 runs and 1,154.2 GB in this project's record) is decided after that deduplication. The size of the overlap is still [待确认].
3. DS11 (Dong et al. 2023) stays blocked and is not downloaded this round.

*Sylvestris* frequencies inside those short reads may be reported. An individual with no short-read support is not assigned an inversion genotype. There is no chromosome-level *sylvestris* assembly in rule D.

If the P2 pilot shows that low continuity or runs of N inflate the inversion count, discovery stops at the pilot. No frequency is called before the project 08 clone table exists. A breakpoint without a second T2T assembly or long-read support is a separate column, not a row under "confirmed inversions". A biological sentence waits until project 29 has stated the breakpoint floor.

The assembly catalogue alone is a data note. With short-read frequencies and a test of suppressed recombination, the working targets are *Molecular Biology and Evolution*, *Genome Biology* and *Horticulture Research*. *Nature Communications* or *Molecular Plant* is written into a submission plan only when a few inversions also have a long-read or second-T2T breakpoint, a clear wild-versus-cultivated frequency split, and either overlap a published colour or sex locus or the suppression itself is the result. No GWAS is planned. Zhou et al. 2019 ([doi:10.1038/s41477-019-0507-8](https://doi.org/10.1038/s41477-019-0507-8)) already reported SV population genetics on a linear reference. This project adds assembly breakpoints plus short-read frequencies. No impact factor is stated here.

## Gap

Large inversions were reported in single assemblies or within SV catalogues. A population-scale inversion atlas, with breakpoint validation and tests of suppressed recombination, was not found.

**Existing work**

- [Zhou et al. 2019](https://doi.org/10.1038/s41477-019-0507-8): purifying selection on inversions; large inversions at the sex and colour loci.
- [Khan et al. 2026](https://doi.org/10.1038/s41597-026-06910-3): Cabernet Sauvignon T2T assemblies with a heterozygous inversion annotated.
- [Liu et al. 2024](https://doi.org/10.1038/s41588-024-01967-5): SVs among Grapepan haplotypes.

**How this project differs**

Discovers inversions across all near-complete haplotypes, validates breakpoints, and genotypes them in short-read panels.

**Background survey (literature read for this plan)**

Chromosomal inversions suppress recombination in heterozygotes and can keep adaptive allele combinations together ([Kirkpatrick 2010](https://doi.org/10.1371/journal.pbio.1000501); [Wellenreuther and Bernatchez 2018](https://doi.org/10.1016/j.tree.2018.04.002)). Genomic methods show that inversions are common across plants ([Huang and Rieseberg 2020](https://doi.org/10.3389/fpls.2020.00296)). Resequencing of 1,506 wild sunflowers found 37 large non-recombining haplotype blocks (1 to 100 Mbp) tied to ecological traits ([Todesco et al. 2020](https://doi.org/10.1038/s41586-020-2467-6)), and long-read human work showed recurrent inversion polymorphisms linked to genomic instability ([Porubsky et al. 2022](https://doi.org/10.1016/j.cell.2022.04.017)). SyRI finds inversions and other rearrangements from whole-genome alignments ([Goel et al. 2019](https://doi.org/10.1186/s13059-019-1911-0)).

In grape, SV population genetics found purifying selection on inversions and large inversions at the sex and colour loci ([Zhou et al. 2019](https://doi.org/10.1038/s41477-019-0507-8)). Grapepan reported SVs among T2T haplotypes ([Liu et al. 2024](https://doi.org/10.1038/s41588-024-01967-5)), the *Vitis* super-pangenome extended this to wild species ([Guo et al. 2025](https://doi.org/10.1038/s41588-025-02111-7)), and T2T Cabernet Sauvignon haplotypes annotated a heterozygous inversion ([Khan et al. 2026](https://doi.org/10.1038/s41597-026-06910-3)). PN_T2T gives gap-free coordinates for breakpoints ([Shi et al. 2023](https://doi.org/10.1093/hr/uhad061)).

**Specific gap.** No population-scale inversion atlas for grape was found with breakpoint validation, short-read genotyping and a test of suppressed recombination between arrangements [待确认].

## Question

How many large inversions segregate in grape, and do they show the haplotype structure expected from suppressed recombination?

## Hypotheses, planned figures and criteria

No results are given here. Each row says what would count as support; the exact thresholds go into the preregistration.

| Figure or table | Hypothesis or purpose | Criterion |
|---|---|---|
| Fig 1. Inversion catalogue | Not a hypothesis: catalogue with validated breakpoints. | Breakpoints confirmed by long reads where available. |
| Fig 2. Graph genotypes vs assembly genotypes | Graph genotyping recovers assembly genotypes. | Concordance on samples with both. |
| Fig 3. Differentiation between arrangements | Inversions suppress recombination in heterozygotes, so the two arrangements differ most near the breakpoints and the inversion genotype is in LD with SNPs inside. | After keeping one sample per clone group (project 08): F_ST between arrangements along the inversion and LD between inversion genotype and SNPs; permutation by within-chromosome window blocks. |

**Expected results and how they will be read**

- Fig 1 is the validated catalogue; inversions without long-read support at both breakpoints are listed separately as candidates.
- Fig 2: high concordance between graph and assembly genotypes allows population frequencies; low concordance limits the study to assemblies.
- Fig 3: differentiation peaking at breakpoints and LD between inversion genotype and inner SNPs would confirm suppressed recombination; absence of the pattern suggests gene flux or recent origin.
- Any link to traits is left to a separate preregistered test.

## Preregistration

Before any data are analysed, fill in [`docs/PREREGISTRATION.md`](../../../../templates/PREREGISTRATION.md) for this project: hypotheses, primary outcome, sample inclusion rules, thresholds, stop rules and what will be reported if a hypothesis fails. Commit it with a date. Criteria from any earlier attempt are reference only and are not carried over.

## Data

| Module | Dataset |
|---|---|
| [DS02](../../data/DS02-grapepan-v1/) | Grapepan v1.0: T2T haplotypes, graphs and a 466-accession resequencing panel |
| [DS03](../../data/DS03-vitis-super-pangenome-72/) | Vitis super-pangenome: 72 haplotype-resolved accessions |
| [DS07](../../data/DS07-cultivated-16-pangenome/) | Cultivated grapevine pangenome (16 cultivars, Plastivigne) |
| [DS10](../../data/DS10-reseq-472-vitis/) | Resequencing of 472 Vitis accessions (and the 2017 domestication panel) |
| [DS01](../../data/DS01-pn40024-references/) | PN40024 references: PN_T2T (v5), PN40024.v4 and 12X |

**How each dataset is used**

| Module | Role in this project |
|---|---|
| DS02, DS03, DS07 | Haplotypes for discovery and long reads for breakpoint checks |
| DS10 | Short-read panel for genotyping |
| DS01 | PN_T2T coordinates |

New public data: none needed. The T2T Cabernet Sauvignon haplotypes (Khan et al. 2026) can be added to DS02/DS03 lists only after their accession is confirmed in a data module [待确认].

## Analysis steps

Shared modules, in order:

1. [AM01 · Download and verify](../../analyses/AM01-download-and-verify/)
2. [AM05 · Assembly QC](../../analyses/AM05-assembly-qc/)
3. [AM06 · Whole-genome alignment, synteny and SVs from assemblies](../../analyses/AM06-wga-and-sv/)
4. [AM07 · Pangenome graph build and genotyping](../../analyses/AM07-graph-build-and-genotype/)
5. [AM18 · Long-read SV calling](../../analyses/AM18-long-read-sv/)

Project-specific steps:

- Call inversions with SyRI on haplotype alignments (AM06).
- Validate breakpoints with long reads (AM18).
- Genotype through the graph (AM07); compute differentiation between arrangements and inversion–SNP LD.

**Stepwise work plan with tools**

| Step | Work | Tools (paper) | Output |
|---|---|---|---|
| 1 | Assembly QC; pairwise alignment of haplotypes to PN_T2T | AM05, minimap2 | Alignments |
| 2 | Call inversions and merge across haplotypes | SyRI (AM06) | Inversion catalogue |
| 3 | Validate both breakpoints with long reads | AM18 | Validated set |
| 4 | Add to the graph; genotype the short-read panel | PanGenie or vg (AM07) | Genotypes |
| 5 | Concordance with assembly genotypes | custom | Fig 2 |
| 6 | FST and dXY between arrangements along the inversion; LD with inner SNPs | PLINK 2, pixy | Fig 3 |

## Paper design and split

| Paper | Working title | Type | Figures |
|---|---|---|---|
| Q1 | A population atlas of large inversions in grape | main paper | Fig 1–3 |

Each paper: introduction from the gap above; one results section per figure; methods with tool versions from the modules; data availability listing every accession used and the derived tables.

## Risks and novelty check

- Risk: Inversions flanked by repeats are hard to genotype from short reads.
- Risk: Uses the sample set from project 08.
- Novelty: checked against the existing work above (Crossref-verified DOIs). Repeat the search before writing; anything marked [待确认] is not yet verified.

## Risks and how to handle them

Added 2026-11-26. Each row names a risk, the evidence behind it, and a concrete check or fallback. Sources cited here were read for this section and their DOIs were checked on Crossref; preprints are marked.

| Area | Risk | Check or mitigation |
|---|---|---|
| Data access and licence | Assemblies, graph and INSDC panels are listed as available ([data/DOWNLOADS.md](../../data/DOWNLOADS.md)). | Freeze versions; the sample set comes from project 08. |
| Inversions are common but often neutral | Across 35 songbird species large inversion polymorphisms were widespread, and in genome-wide studies they are generally hard to link to phenotypes ([Pegan et al. 2025](https://doi.org/10.1093/gbe/evaf205)). | Do not assume selection; test suppressed recombination and haplotype structure first, and treat adaptive claims as a separate, optional step. |
| Genotyping from short reads | Large complex SVs can be genotyped from a pangenome graph ([Rice et al. 2023](https://doi.org/10.1186/s12915-023-01758-0)), but inversions with repeat-rich breakpoints are hard (see above). | Use two independent signals: graph genotypes at breakpoints and SNP-based haplotype blocks; keep only inversions where both agree. |
| Recombination tests | Structural context decided how inversions changed the recombination landscape in 374 F1 seedlings of a pineapple cross ([Fang et al. 2026](https://doi.org/10.1093/hr/uhag189)). | Where family data exist (project 24), compare crossovers inside and outside each inversion directly. |
| Reference bias and genome choice | Inversions are defined relative to the assemblies compared; between-haplotype inversions exist within single cultivars ([Djari et al. 2024](https://doi.org/10.1073/pnas.2403750121)). | Polarise each inversion with an outgroup assembly and report orientation per haplotype. |
| Clones, synonyms and pedigree | Related samples inflate haplotype frequencies. | One sample per genotype; account for known pedigrees. |
| Sample size and power | Rare inversions have few carriers for LD tests. | Fix a minimum carrier count. |
| Computing cost | Assembly comparisons are moderate; graph genotyping of panels is larger. | Genotype only candidate breakpoints, not whole genomes. |

**Recent and competing work (search of 2024 to 2026 literature on 2026-11-26)**

- A synthesis of recombination suppression in plants covers inversions, sex chromosomes and speciation ([Zhang et al. 2026](https://doi.org/10.1111/nph.71026)). Grape SV surveys of single cultivars ([Maestri et al. 2022](https://doi.org/10.1186/s12864-022-08389-9)), between-haplotype comparisons ([Djari et al. 2024](https://doi.org/10.1073/pnas.2403750121)) and haplotype-resolved 3D genomes ([Peng et al. 2026](https://doi.org/10.1002/advs.202521838)) cover only a few cultivars; a population-level inversion atlas for grape was not found.

**What would end the idea, and the fallback.** If few large inversions segregate within *V. vinifera* (most being fixed between species), there is little to test at population level. The fallback is a between-species inversion catalogue with breakpoint annotation.

**Journal-level realism.** Mid-field genome biology or evolution; a broad venue would need a clear trait or adaptation link (see the suggested journal level below).

## Reference study in another species

Added 2026-11-26. Published studies that already did this kind of work in another species, to plan the grape version against. Every DOI was checked on Crossref. Figures are described, not copied; a figure redrawn for a grape paper would be marked "Redrawn after" its source. The last bullet for each study lists what a grape results section would need; it is a planning suggestion, not a finding of that study.

### Todesco et al. 2020

- **Paper:** [Todesco et al. 2020](https://doi.org/10.1038/s41586-020-2467-6), *Nature*.
- **Note:** Only the figure titles were read, not the captions.
- **Species:** Wild sunflowers, 1,506 individuals.
- **What was done:** Resequencing found 37 large non-recombining haplotype blocks, which were associated with ecological traits and environmental variables and were often linked to SVs.
- **Figures:** Fig. 1 population structure and association; Fig. 2 a large introgression carrying a functional FT1 copy causes early flowering; Fig. 3 large non-recombining haplotypes control dune adaptation; Fig. 4 haplotype blocks are common and linked to SVs; Fig. 5 blocks are highly differentiated and associated with traits and environment.
- **What a grape results section would need:** discovery of inversions and haplotype blocks; population genotyping; tests of suppressed recombination; association with traits and environment.

### Zhou et al. 2023

- **Paper:** [Zhou et al. 2023](https://doi.org/10.1038/s41467-023-37004-y), *Nature Communications* (PMC10030860). Licence CC BY 4.0: figures may be reused with credit; none are copied here.
- **Species:** Asian rice, 73 assemblies plus two wild relatives.
- **What was done:** a pan-genome index of 1,769 non-redundant inversions was built, spanning about 29% of the Nipponbare reference; the inversion rate was estimated at about 700 per million years; inversions were linked to gene expression, recombination rate and linkage disequilibrium.
- **Figures:** Fig. 1 inversion discovery against number of genomes; Fig. 2 genome-wide distribution and hotspots; Fig. 3 a tree built from inversions; Fig. 4 species-specific, population-specific and shared inversions; Fig. 5 transposable elements at inversions; Fig. 6 expression of genes at breakpoints; Fig. 7 LD around large inversions.
- **What its results section needed:** a non-redundant index from assemblies, a discovery curve, frequency classes, breakpoint features, and effects on expression and LD.
- **Grape version:** the same index from grape assemblies; population frequencies from short reads are read through LD signatures (Fig. 7 equivalent) and checked against assemblies, which addresses the short-read genotyping risk above.

### Q1-level bar

Target: a first-quartile (Q1) journal in plant science, genetics or evolution. Quartile lists change each year, so the journal is chosen from the current list at submission [to confirm]. To compete at that level, the grape paper needs: an inversion catalogue confirmed in assemblies, population frequencies, a test of suppressed recombination, and an association with a trait or with environment, as in the sunflower study.

## Rough estimates

- Compute: medium [draft]
- Effort: 2–4 months for one person [draft]
- Target: genome journal [draft]

## Suggested journal level (suggestion only)

**Mid-field journal (genome biology or evolution).** Inversion studies read here appeared in *Nature* and *Cell* when they linked inversions to ecotypes or disease, and in *Trends in Ecology & Evolution*, *PLoS Biology* and *Frontiers in Plant Science* for syntheses; grape SV resources in *Nature Plants*, *Nature Genetics* and *Scientific Data*. A grape atlas with recombination tests fits a mid-field venue. This is a suggestion, not a decision; impact factors are not used.

## Continue on HPC

Run each step as its own job, in this order. Every job writes `.DONE` or `.FAILED` and a log; the next step starts only after `.DONE`. Template and rules: [`docs/HPC_JOBS.md`](../../../../templates/HPC_JOBS.md).

| Order | Step | Main tools | Resources (rough) |
|---|---|---|---|
| 1 | [AM01](../../analyses/AM01-download-and-verify/) Download and verify | ncbi-datasets-cli, sra-tools, ENA FTP / Aspera | 1–4 CPU, 4 GB, network; array over files |
| 2 | [AM05](../../analyses/AM05-assembly-qc/) Assembly QC | compleasm, BUSCO, Merqury | 16 CPU, 64 GB, 1–3 h per assembly; array |
| 3 | [AM06](../../analyses/AM06-wga-and-sv/) Whole-genome alignment, synteny and SVs from assemblies | minimap2, SyRI, AnchorWave | 16 CPU, 64 GB, 1–4 h per haplotype; array |
| 4 | [AM07](../../analyses/AM07-graph-build-and-genotype/) Pangenome graph build and genotyping | Minigraph-Cactus, PGGB, vg | 32–64 CPU, 256–512 GB for graph builds; 16 CPU, 64 GB per sample for giraffe |
| 5 | [AM18](../../analyses/AM18-long-read-sv/) Long-read SV calling | Sniffles2, cuteSV, pbsv | 16 CPU, 64 GB per sample |

Public inputs: [DS02](../../data/DS02-grapepan-v1/), [DS03](../../data/DS03-vitis-super-pangenome-72/), [DS07](../../data/DS07-cultivated-16-pangenome/), [DS10](../../data/DS10-reseq-472-vitis/), [DS01](../../data/DS01-pn40024-references/).

## References

- Zhou et al. 2019. The population genetics of structural variants in grapevine domestication. *Nature Plants*. [doi:10.1038/s41477-019-0507-8](https://doi.org/10.1038/s41477-019-0507-8)
- Khan et al. 2026. Haplotype-resolved T2T gap-free genomes of the winegrape cultivar Cabernet Sauvignon. *Scientific Data*. [doi:10.1038/s41597-026-06910-3](https://doi.org/10.1038/s41597-026-06910-3)
- Liu et al. 2024. Grapevine pangenome facilitates trait genetics and genomic breeding. *Nature Genetics*. [doi:10.1038/s41588-024-01967-5](https://doi.org/10.1038/s41588-024-01967-5)
- Goel et al. 2019. SyRI: finding genomic rearrangements and local sequence differences from whole-genome assemblies. *Genome Biology*. [doi:10.1186/s13059-019-1911-0](https://doi.org/10.1186/s13059-019-1911-0)
- Guo et al. 2025. Super pangenome of Vitis empowers identification of downy mildew resistance genes for grapevine improvement. *Nature Genetics*. [doi:10.1038/s41588-025-02111-7](https://doi.org/10.1038/s41588-025-02111-7)
- Huang et al. 2020. Frequency, Origins, and Evolutionary Role of Chromosomal Inversions in Plants. *Frontiers in Plant Science*. [doi:10.3389/fpls.2020.00296](https://doi.org/10.3389/fpls.2020.00296)
- Kirkpatrick 2010. How and Why Chromosome Inversions Evolve. *PLoS Biology*. [doi:10.1371/journal.pbio.1000501](https://doi.org/10.1371/journal.pbio.1000501)
- Porubsky et al. 2022. Recurrent inversion polymorphisms in humans associate with genetic instability and genomic disorders. *Cell*. [doi:10.1016/j.cell.2022.04.017](https://doi.org/10.1016/j.cell.2022.04.017)
- Shi et al. 2023. The complete reference genome for grapevine (Vitis vinifera L.) genetics and breeding. *Horticulture Research*. [doi:10.1093/hr/uhad061](https://doi.org/10.1093/hr/uhad061)
- Todesco et al. 2020. Massive haplotypes underlie ecotypic differentiation in sunflowers. *Nature*. [doi:10.1038/s41586-020-2467-6](https://doi.org/10.1038/s41586-020-2467-6)
- Wellenreuther et al. 2018. Eco-Evolutionary Genomics of Chromosomal Inversions. *Trends in Ecology & Evolution*. [doi:10.1016/j.tree.2018.04.002](https://doi.org/10.1016/j.tree.2018.04.002)
- Pegan et al. 2025. Large Inversion Polymorphisms are Widespread in North American Songbirds. *Genome Biology and Evolution*. [doi:10.1093/gbe/evaf205](https://doi.org/10.1093/gbe/evaf205)
- Rice et al. 2023. A pangenome graph reference of 30 chicken genomes allows genotyping of large and complex structural variants. *BMC Biology*. [doi:10.1186/s12915-023-01758-0](https://doi.org/10.1186/s12915-023-01758-0)
- Fang et al. 2026. The heterozygous pineapple genome demonstrates the importance of haplotype-resolved plant genomes. *Horticulture Research*. [doi:10.1093/hr/uhag189](https://doi.org/10.1093/hr/uhag189)
- Djari et al. 2024. Haplotype-resolved genome assembly and implementation of VitExpress, an open interactive transcriptomic platform for grapevine. *Proceedings of the National Academy of Sciences*. [doi:10.1073/pnas.2403750121](https://doi.org/10.1073/pnas.2403750121)
- Zhang et al. 2026. Recombination suppression in plant adaptation and speciation. *New Phytologist*. [doi:10.1111/nph.71026](https://doi.org/10.1111/nph.71026)
- Maestri et al. 2022. ‘Nebbiolo’ genome assembly allows surveying the occurrence and functional implications of genomic structural variations in grapevines (Vitis vinifera L.). *BMC Genomics*. [doi:10.1186/s12864-022-08389-9](https://doi.org/10.1186/s12864-022-08389-9)
- Peng et al. 2026. Haplotype‐Resolved 3D Genomic Landscapes and Their Impacts on Agronomic Traits in Grapevine. *Advanced Science*. [doi:10.1002/advs.202521838](https://doi.org/10.1002/advs.202521838)
- Zhou et al. 2023. Pan-genome inversion index reveals evolutionary insights into the subpopulation structure of Asian rice. *Nature Communications*. [doi:10.1038/s41467-023-37004-y](https://doi.org/10.1038/s41467-023-37004-y)
