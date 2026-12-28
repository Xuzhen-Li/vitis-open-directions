# 29. Concordance of republished assemblies of the same grape genotype

中文：同一葡萄基因型再发布组装的一致性与流程噪声

Not scored (see [RANKING.md](../../RANKING.md); opened 2026-12-16, after the frozen scores) · Layer: Tier 1 priority line · Origin: new · Status: plan, 2026-12-16 · Progress: [STATUS.md](STATUS.md)

## 2026-12-28 Overhaul & Overlap Audit

**Audit class:** `OPEN`

**Overlap (2025–2026):** No concordance audit of repeatedly published assemblies of the same grapevine genotype was found.

**Updated plan:** Join [project 05](../05-gene-pav-across-pangenomes/README.md) as its noise-floor section and use HMM-Flagger to separate assembly errors from real differences.

**Required changes and references:**

- Enter the joint hierarchical variance decomposition of [project 05](../05-gene-pav-across-pangenomes/README.md).
- Starter: [gene-structure-annotation/pipeline/structure_qa/qa08_te_overlap.py](https://github.com/Xuzhen-Li/gene-structure-annotation/blob/main/pipeline/structure_qa/qa08_te_overlap.py); plot template: [paper-viz/figures/schematic/assembly-compare](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/schematic/assembly-compare).

Before running, lock quantitative gates with the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md). Where the older text below conflicts with this section, this section applies.

## Figures

Illustrations from published open-access papers and public photograph collections, shown here for background. They are not results of this project. Sources and licences are given under each figure; all figures are also listed on the [figure gallery](../../../../figures/verified_20261224/README.md).

![SyRI workflow for identifying genomic rearrangements and local sequence differences from whole-genome alignments.](../../../../figures/verified_20261227/P29_syri2019_fig2_genome_difference_workflow.jpg)

*SyRI workflow for identifying genomic rearrangements and local sequence differences from whole-genome alignments.* Goel, Sun, Jiao, Schneeberger (2019). *Genome Biology*, Fig. 2. [doi:10.1186/s13059-019-1911-0](https://doi.org/10.1186/s13059-019-1911-0) (PMC6913012). Licence: CC BY 4.0; reproduced unchanged.

![Examples of misassembly leading to misannotation: the expected assembly compared with common misassembly errors.](../../../../figures/verified_20261227/P29_denton2014_fig1_misassembly_misannotation.jpg)

*Examples of misassembly leading to misannotation: the expected assembly compared with common misassembly errors.* Denton, Lugo-Martinez, Tucker, Schrider, Warren, Hahn et al. (2014). *PLoS Computational Biology*, Figure 1. [doi:10.1371/journal.pcbi.1003998](https://doi.org/10.1371/journal.pcbi.1003998) (PMC4256071). Licence: CC BY; reproduced unchanged.


## Gap

The same grape genotype is often published more than once, under different assembly or annotation versions. Gene presence/absence and structural-variant breakpoints that differ between those versions are pipeline noise. [Project 05](../05-gene-pav-across-pangenomes/README.md), [project 06](../06-vitis-pan-nlrome/README.md) and [project 17](../17-large-inversions-in-populations/README.md) need that noise as a number before they call a difference biological. Those projects had named the control and had not counted it.

## Question

On one grape genotype and one haplotype slot, how large a false gene presence/absence rate and how large a structural-variant breakpoint disagreement do two public assembly or annotation versions produce?

## Scope (opened 2026-12-16)

The input is already inside rule D, as defined by [project 28](../28-hq-genome-inclusion-panels/README.md): **26 materials, 40 haplotype slots and 81 comparison rows**. Each slot has one primary assembly and one or more alternates (41 alternates in total, because one slot has three versions). Comparison is primary against alternate. A public NCBI record often carries contig N50, and a republication often carries the gene annotation. That complementarity is the pipeline difference this project measures. It is not a biological absence.

Four materials (eight assemblies) are unphased multi-copy versions rather than hap1/hap2 slots. They are listed separately and are not folded into the same-slot floor.

No short reads are required. If a breakpoint later needs long reads, that download follows the stop rule of project 17. This project does not order a separate long-read set.

## What this project delivers

- One same-slot table: material, slot, primary, alternate, which copy has a gene annotation, and which copy has an N50. An alternate’s N50 may be read for the slot. The original contig N50 cell is not edited.
- A gene presence/absence floor: on slots where both copies have a gene annotation, the absence rate after projecting each annotation onto the other, with an interval. A slot with an annotation on only one copy is reported as “annotation missing”, not as biological absence.
- A breakpoint floor: among SyRI breakpoints of the two assemblies against PN40024 (`GCF_030704535.1`; [Shi et al. 2023](https://doi.org/10.1093/hr/uhad061); SyRI, [Goel et al. 2019](https://doi.org/10.1186/s13059-019-1911-0)), the share that the two assemblies do not support in common.
- One sentence for projects 05, 06 and 17: a difference below this floor is not written into a biological main text.

## Stop rules

If fewer than five slots have a gene annotation on both copies, the presence/absence floor is a case report and is not extrapolated to the whole library. That count is known the first time the comparison table is opened. This page does not guess it in advance.

## Paper design and split

| Paper | Working title | Type |
| --- | --- | --- |
| Y1 | False gene presence/absence and structural-variant breakpoints from republishing the same grape haplotype | Methods short paper |

Y1 is written so that project 05 can cite a fixed floor. It may also be read as the first section of the project 05 paper. The folder stays its own number either way. Placing projects 05 and 06 in one paper does not absorb this folder.

Suggested level, if submitted: a methods short paper. No impact factor is stated here. A pure assembly audit does not by itself carry a biological claim.

## Data

| Module | Dataset |
| --- | --- |
| [DS01](../../data/DS01-pn40024-references/) | PN40024 reference used as the SyRI query target |
| [DS16](../../data/DS16-vitaceae-assembly-index/) | Public assembly index. The 26 materials are the rule D same-slot set, not a new download |

## Analysis steps

| Step | Work | Tools | Output |
| --- | --- | --- | --- |
| 1 | Lock the slot table and the “below the floor is not biological” rule before any projection | Preregistration | Locked table |
| 2 | Mark slots with annotation on both sides, on one side, or on neither | Inventory columns already defined by project 28 | Eligibility counts |
| 3 | Project gene models both ways on the both-sides slots | The projection rules already written for project 05 | Absence floor |
| 4 | Run SyRI for each copy against PN40024 and compare breakpoints | SyRI | Breakpoint floor |

Steps 3 and 4 have not been run.

## Risks and how to handle them

- Calling a one-sided annotation a biological absence. Those slots stay in the “annotation missing” column.
- Putting the eight unphased multi-copy assemblies into the haplotype floor. They stay in their own list.
- Letting project 05 or 17 publish a biological sentence before this floor exists. Those pages say the sentence waits.

## Rough estimates

Not scored. The assemblies are already public. The work is a comparison of existing versions, not a new assembly.

## Preregistration

Fill in [`templates/PREREGISTRATION.md`](../../../../templates/PREREGISTRATION.md) before the first projection. The pass line is the floor itself: later biological claims in projects 05, 06 and 17 must sit above it.

## Continue on HPC

No job is submitted with this plan.

## References

- Shi et al. 2023. Haplotype-resolved T2T genome of PN40024. *Horticulture Research*. [doi:10.1093/hr/uhad061](https://doi.org/10.1093/hr/uhad061)
- Goel et al. 2019. SyRI: finding genomic rearrangements and local sequence differences from whole-genome assemblies. *Genome Biology*. [doi:10.1186/s13059-019-1911-0](https://doi.org/10.1186/s13059-019-1911-0)
