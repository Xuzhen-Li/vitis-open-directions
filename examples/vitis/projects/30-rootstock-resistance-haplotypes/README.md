# 30. Haplotype structure of known resistance loci in chromosome-level grape hybrid rootstocks

中文：葡萄杂交砧木已知抗性位点的单倍型结构目录

Not scored (see [RANKING.md](../../RANKING.md); opened 2026-12-16, after the frozen scores) · Layer: Tier 1 priority line · Origin: new · Status: plan, 2026-12-16 · Progress: [STATUS.md](STATUS.md)

## 2026-12-28 Overhaul & Overlap Audit

**Audit class:** `PARTIAL_OVERLAP_REFRAME`

**Overlap (2025–2026):** The conference poster [IVES 63934](https://ives-openscience.eu/63934/) (2026-06-22) assembled 54 haplotypes of 27 rootstock cultivars and analysed parental haplotypes; Massonnet 2026 (G3, [doi:10.1093/g3journal/jkag115](https://doi.org/10.1093/g3journal/jkag115)) built a PdR1 haplotype map; Chedid 2025 (bioRxiv, [doi:10.1101/2025.03.31.646340](https://doi.org/10.1101/2025.03.31.646340)) studied agronomic effects of resistance-locus introgression.

**Updated plan:** Move from a resource catalogue to the length distribution of wild introgressed segments and linkage drag in hybrid rootstocks, screening segments with [KCFtools](https://github.com/sivasubramanics/kcftools).

**Required changes and references:**

- Measure segment length in genetic distance (cM) from [project 24](../24-recombination-maps/README.md), not only Mb, and control for hybrid generation (F1, BC1, complex) and local recombination.
- Notes: [vitis-pangenome/docs/NA_VITIS_PARAMS.md](https://github.com/Xuzhen-Li/vitis-pangenome/blob/main/docs/NA_VITIS_PARAMS.md), [vitis-popgen/docs/ideas/03_local_ancestry_spatial.md](https://github.com/Xuzhen-Li/vitis-popgen/blob/main/docs/ideas/03_local_ancestry_spatial.md). [qbar/src/qbar/chromopainter.py](https://github.com/Xuzhen-Li/qbar/blob/main/src/qbar/chromopainter.py) reads ChromoPainter output, not raw VCFs. Plot template: [paper-viz/figures/genome/haplotype-landscape](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/genome/haplotype-landscape).

Before running, lock quantitative gates with the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md). Where the older text below conflicts with this section, this section applies.

## Figures

Illustrations from published open-access papers and public photograph collections, shown here for background. They are not results of this project. Sources and licences are given under each figure; all figures are also listed on the [figure gallery](../../../../figures/verified_20261224/README.md).

![Leaves and flowers of nine wild North American Vitis species used for a super-pangenome.](../../../../figures/verified_20261227/P30_cochetel2023_fig1_north_american_vitis_leaves_flowers.jpg)

*Leaves and flowers of nine wild North American Vitis species used for a super-pangenome.* Cochetel, Minio, Guarracino, Garcia, Figueroa-Balderas, Massonnet et al. (2023). *Genome Biology*, Fig. 1. [doi:10.1186/s13059-023-03133-2](https://doi.org/10.1186/s13059-023-03133-2) (PMC10729490). Licence: CC BY 4.0; reproduced unchanged.

![Graph sensitivity assessment using phased hybrids and their parental North American Vitis species.](../../../../figures/verified_20261227/P30_cochetel2023_fig3_graph_sensitivity_hybrids.jpg)

*Graph sensitivity assessment using phased hybrids and their parental North American Vitis species.* Cochetel, Minio, Guarracino, Garcia, Figueroa-Balderas, Massonnet et al. (2023). *Genome Biology*, Fig. 3. [doi:10.1186/s13059-023-03133-2](https://doi.org/10.1186/s13059-023-03133-2) (PMC10729490). Licence: CC BY 4.0; reproduced unchanged.

![Vitis riparia, the riverbank grape.](../../../../figures/verified_20261227/PH_vitis_riparia_usda.jpg)

*Vitis riparia, the riverbank grape.* Photo: Bill Summers, USDA SCS, 1991. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Vitis_riparia_(USDA).jpg). Licence: public domain; reproduced unchanged.

![Grape phylloxera (root form) on a grapevine root.](../../../../figures/verified_20261227/PH_phylloxera_on_grapevine_root.jpg)

*Grape phylloxera (root form) on a grapevine root.* Photo: Joachim Schmid, Forschungsanstalt Geisenheim, 2008. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Reblaeuse_an_Wurzel.JPG). Licence: CC BY 3.0 de; reproduced unchanged.


## Gap

Chromosome-level assemblies of grape hybrid rootstocks exist, and resistance loci have been published one gene or one cross at a time. A haplotype catalogue that keeps each hybrid combination as itself, and does not treat the combination as a species, was not the plan of [project 15](../15-graph-introgression/README.md). Project 15 (wild-to-cultivated graph introgression, and multi-species painting of hybrids) is archived. This folder continues only the part that the public assemblies can support: haplotype structure at loci already in the literature.

## Question

On chromosome-level assemblies of grape hybrid rootstocks, what is the haplotype structure of published phylloxera, disease and abiotic-stress loci? The unit is the haplotype, not the hybrid name treated as a species.

## Scope (opened 2026-12-16)

The input is the hybrid block of rule D in [project 28](../28-hq-genome-inclusion-panels/README.md): **73** chromosome-level hybrid assemblies (two Shine Muscat T1 assemblies and 71 T2 assemblies). **Forty-eight** of them have a gene annotation. Two other hybrid gene annotations in the wider inventory are not on these 73 assemblies and do not enter the catalogue. Sixteen combination names stay as written in the inventory. They are not collapsed into their parents.

The pure-species panels do not absorb these 73 assemblies. That includes the 49-assembly panel of [project 05](../05-gene-pav-across-pangenomes/README.md), panel P4, and the 249-assembly primary set. Rootstock frequencies are not written as species frequencies.

The first paper does not need short reads or other assays. It is haplotype structure on assemblies and annotations. Frequency, introgression painting and phenotype association stay closed. Those were the unstarted parts of project 15, and they are not restarted here.

Shine Muscat contributes the only two T1 hybrid assemblies, and the only two hybrid TE annotations. Those two are a positive control for annotation, not evidence that every rootstock has a T2T assembly.

## What this project delivers

- A haplotype list of the 73 assemblies: combination name, quality tier, gene annotation present or absent, TE annotation present or absent (the two Shine Muscat assemblies).
- A seed-locus table. A locus is included only if it is already published and its coordinates can be checked against that paper before work starts. This page does not pre-list locus names that have not been checked that way. A locus that cannot be checked does not enter the main table.
- For each seed locus, presence, copy number and flanking synteny on the 48 annotated haplotypes. The 25 assemblies without a gene annotation are aligned at sequence level only, and that column is separate.
- A background column for the same locus on the 49 pure-species assemblies of the balanced panel. That column is not mixed into a hybrid frequency.

## Stop rules

If fewer than three published loci can be placed on the assemblies after the coordinate check, the project stops at the haplotype list and is not written as a resistance catalogue. If contig N50 is missing across much of one combination, that combination moves to an appendix. The two Shine Muscat T1 assemblies are not generalised to the other rootstocks.

## Paper design and split

| Paper | Working title | Type |
| --- | --- | --- |
| Z1 | Haplotype structure of known resistance loci in chromosome-level grape hybrid rootstocks | Resource catalogue |

Resistance mechanism and phenotype are out of this paper. A future graph-introgression study would need its own preregistration. It does not grow out of this page. Suggested level, if submitted: a resource catalogue. No impact factor is stated here.

## Data

| Module | Dataset |
| --- | --- |
| [DS16](../../data/DS16-vitaceae-assembly-index/) | Public assembly index. The 73 hybrids are the rule D hybrid block, not a new download |

## Analysis steps

| Step | Work | Tools | Output |
| --- | --- | --- | --- |
| 1 | Lock the 73-assembly list and the “published and coordinate-checked” locus rule | Preregistration | Locked list |
| 2 | Build the seed-locus table from papers opened one by one | Literature | Seed table, or a stop at the list |
| 3 | On the 48 annotated haplotypes, record presence, copy number and flanking synteny | Synteny and gene-family search | Main table |
| 4 | On the 25 unannotated haplotypes, record sequence-level alignment only | Alignment | Separate column |

No step has been run.

## Risks and how to handle them

- Writing a hybrid combination into a species-frequency table shared with project 05. The 73 assemblies stay out of that table.
- Filling the seed table with locus names that were not checked against a paper. Unchecked names stay off the main table.
- Reading Shine Muscat’s T2T assemblies as the state of every rootstock. The quality tier is a column.

## Rough estimates

Not scored. Assemblies and annotations that pass rule D are already public. The first paper adds no short-read download.

## Preregistration

Fill in [`templates/PREREGISTRATION.md`](../../../../templates/PREREGISTRATION.md) before listing loci. The minimum of three coordinate-checked loci is the pass line for writing a catalogue rather than an inventory.

## Continue on HPC

No job is submitted with this plan.

## References

Locus papers are added to the seed table only after each paper has been opened. None are pre-listed here. The assembly rule is [project 28](../28-hq-genome-inclusion-panels/README.md). The archived introgression plan is [project 15](../15-graph-introgression/README.md).
