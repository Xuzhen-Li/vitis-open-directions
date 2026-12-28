# 28. Inclusion rules and versioned panels for public high-quality Vitaceae genomes

中文：葡萄科公开高质量基因组的纳入标准与版本化面板

Not scored (see [RANKING.md](../../RANKING.md); opened 2026-12-16, after the frozen scores) · Layer: Tier 0 data base · Origin: new · Status: plan, 2026-12-16 · Progress: [STATUS.md](STATUS.md)

## 2026-12-28 Overhaul & Overlap Audit

**Audit class:** `OPEN`

**Overlap (2025–2026):** Infrastructure; no competing study of the same kind.

**Updated plan:** Remains the assembly entry point for all projects. Add an [HMM-Flagger](https://github.com/mobinasri/flagger) error mask and a [PG-SCUnK](https://github.com/cumtr/PG-SCUnK) (Tristan 2025 (bioRxiv, [doi:10.1101/2025.04.03.646777](https://doi.org/10.1101/2025.04.03.646777))) representativeness assessment.

**Required changes and references:**

- Exclude GCA_965260645 (V046) in [PRJEB88780](https://www.ebi.ac.uk/ena/browser/view/PRJEB88780) until checked; ENA labels it Thermoanaerobacter sp. NA1.
- Stratify by karyotype and ploidy: Euvitis 2n=38, Muscadinia 2n=40 (diploid), polyploid Vitaceae lineages, and the 73 hybrid assemblies are kept apart from pure-species haplotypes.
- HMM-Flagger applies only to assemblies with matching long reads; record the rest as unmasked.
- For a shared Progressive Cactus alignment used by [project 32](../32-vitis-de-novo-genes/README.md), [project 35](../35-vitis-gene-conversion/README.md) and [project 36](../36-vitis-mutation-spectra/README.md), take one high-quality haplotype per species and pilot on one chromosome first.
- Notes: [gene-structure-annotation/pipeline/Asm1_assembly_qc.md](https://github.com/Xuzhen-Li/gene-structure-annotation/blob/main/pipeline/Asm1_assembly_qc.md), [vitis-pangenome/docs/PANGENOME_CATALOG.md](https://github.com/Xuzhen-Li/vitis-pangenome/blob/main/docs/PANGENOME_CATALOG.md); starter: [vitis-pangenome/pipeline/03_mash_divergence.sh](https://github.com/Xuzhen-Li/vitis-pangenome/blob/main/pipeline/03_mash_divergence.sh); plot template: [paper-viz/figures/genome/busco-bar](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/genome/busco-bar).

Before running, lock quantitative gates with the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md). Where the older text below conflicts with this section, this section applies.

## Figures

Illustrations from published open-access papers and public photograph collections, shown here for background. They are not results of this project. Sources and licences are given under each figure; all figures are also listed on the [figure gallery](../../../../figures/verified_20261224/README.md).

![Merqury assembly spectrum plots for evaluating k-mer completeness of genome assemblies.](../../../../figures/verified_20261227/P28_rhie2020_fig2_merqury_assembly_spectrum.jpg)

*Merqury assembly spectrum plots for evaluating k-mer completeness of genome assemblies.* Rhie, Walenz, Koren, Phillippy (2020). *Genome Biology*, Fig. 2. [doi:10.1186/s13059-020-02134-9](https://doi.org/10.1186/s13059-020-02134-9) (PMC7488777). Licence: CC BY 4.0; reproduced unchanged.

![Leaves and flowers of nine wild North American Vitis species used for a super-pangenome.](../../../../figures/verified_20261227/P30_cochetel2023_fig1_north_american_vitis_leaves_flowers.jpg)

*Leaves and flowers of nine wild North American Vitis species used for a super-pangenome.* Cochetel, Minio, Guarracino, Garcia, Figueroa-Balderas, Massonnet et al. (2023). *Genome Biology*, Fig. 1. [doi:10.1186/s13059-023-03133-2](https://doi.org/10.1186/s13059-023-03133-2) (PMC10729490). Licence: CC BY 4.0; reproduced unchanged.

![Vitis riparia, the riverbank grape.](../../../../figures/verified_20261227/PH_vitis_riparia_usda.jpg)

*Vitis riparia, the riverbank grape.* Photo: Bill Summers, USDA SCS, 1991. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Vitis_riparia_(USDA).jpg). Licence: public domain; reproduced unchanged.


## Gap

Public Vitaceae assemblies are cited package by package. A project that compares haplotypes needs one written rule for which assemblies may enter, which FASTA shares coordinates with which gene annotation, and which versioned panel is drawn from that set. No such rule page existed in this repository. Counts below were fixed on 2026-12-16 from the public inventory that this project names rule D. This page does not report a biological result.

## Question

When may a public Vitaceae genome enter a cross-assembly comparison, which FASTA is paired with its annotation, and how are panels P1–P4 versioned from that set?

## Hard limits

These four limits apply to every assembly project that cites this page.

1. **No chromosome-level *V. vinifera* subsp. *sylvestris*.** The public inventory holds five *sylvestris* assemblies, and none pass rule D: one scaffold assembly (`GCA_903992495.4`, contig N50 174 kb) and four unphased libraries larger than 900 MB. Gene annotation on those four does not make them wild references. Frequencies for wild Eurasian grape come only from public short reads, through [project 08](../08-harmonised-sample-panel/README.md).
2. **No North American wild T1.** Inside rule D the North American wild group is four species, 21 chromosome-level (T2) assemblies and 16 gene annotations: *V. riparia*, *V. rupestris*, *V. labrusca* and *V. lanceolatifoliosa*. *V. aestivalis*, *V. cinerea*, *V. berlandieri*, *V. mustangensis*, *V. monticola*, *V. girdiana*, *V. acerifolia*, and the Arizona grape in the merged-library layer, are outside those 21. North American coverage in gene presence/absence, NLR catalogues and inversions is descriptive.
3. **No complete family outgroup.** The six genera in the inventory are *Vitis*, *Muscadinia*, *Ampelopsis*, *Parthenocissus*, *Cissus* and *Tetrastigma*. *Cayratia* is absent. *Leea* is absent. Chromosome-level non-*Vitis* references are one *Ampelopsis*, one *Parthenocissus*, and two *Cissus* species (including *C. quadrangularis* and *C. rotundifolia*). The six *Tetrastigma* assemblies are all contig-level (T3), about 1.54–3.11 Gb, and are a genome-size control only. No project may call this set a complete Vitaceae outgroup, and *Tetrastigma* has no chromosome-level assembly here.
4. **No ready-made CDS set.** The inventory has no CDS field. CDS, when extracted, come from the 205 paired gene annotations with `gffread -x`. That extraction has not been run, and the CDS directory is empty. The 17 protein files do not replace it. Until extraction, gene-region filters, NLR translation and presence/absence projection are marked “CDS pending”.

## Rule D (290 assemblies)

Rule D keeps a public nuclear primary assembly when its recommended use is a high-quality core, a chromosome-level assembly without an N50, or a T3 outgroup; or when it is a hybrid and its quality tier is T1 (T2T or complete) or T2 (chromosome-level). The screen yields **290** assemblies, **6 genera and 48 names**.

| Block | Assemblies | What it is |
| --- | ---: | --- |
| Pure-species T1/T2 | 210 | High-quality core plus chromosome-level assemblies without an N50. Five genera, 27 species |
| Hybrid T1/T2 | 73 | Two Shine Muscat T1 assemblies, plus 71 other hybrid T2 assemblies. Sixteen combination names |
| T3 outgroup | 7 | Six *Tetrastigma* assemblies, plus one T3 *Cissus quadrangularis* |
| Total | 290 | T1 30, T2 253, T3 7, T4 0 |

The 48 names are the 27 pure species, the 16 hybrid combination names, and five *Tetrastigma* species that appear only as T3. The T3 *Cissus quadrangularis* is the same species as a chromosome-level *Cissus* already inside the 210, so it is not an extra name.

Assemblies by genus: *Vitis* 267, *Muscadinia* 12, *Tetrastigma* 6, *Cissus* 3, *Ampelopsis* 1, *Parthenocissus* 1.

| Group inside rule D | Assemblies | Of which T1 | Gene annotation |
| --- | ---: | ---: | ---: |
| East Asian wild | 101 | 8 | 70 |
| Hybrid rootstocks and cultivars | 73 | 2 | 48 |
| Eurasian cultivated | 72 | 20 | 55 |
| North American wild | 21 | 0 | 16 |
| Muscadine (*Muscadinia*) | 12 | 0 | 10 |
| Non-*Vitis* outgroup | 11 | 0 | The four chromosome-level assemblies sit inside the 210; two of the seven T3 assemblies have a gene annotation |
| Eurasian wild *sylvestris* | 0 | 0 | None of the five public *sylvestris* assemblies pass rule D |
| Undetermined fragments | 0 | 0 | None of the 69 fragment assemblies pass rule D |

The public inventory before this screen holds 452 nuclear primary assemblies (T1 30, T2 265, T3 112, T4 45 across that full inventory). Rule D is the subset above. Backup FASTA files do not add a row.

Left out, and not used as haplotypes:

- 69 undetermined fragment assemblies.
- 36 assemblies larger than 900 MB whose genus is not *Tetrastigma* (treated as suspected merged libraries).
- 12 further T1/T2 assemblies (six with continuity too low to keep, six large unphased files). One of the six low-continuity assemblies is muscadine Noble (`GCA_022557335.1`, contig N50 105,826 bp). The full muscadine T2 count is 13; rule D keeps 12.

## Annotations and the paired FASTA

- **Gene annotation: 205** assemblies (the part of the 260 public gene annotations that pass rule D). Of the 73 chromosome-level hybrids, **48** have a gene annotation. Two further hybrid gene annotations sit on assemblies outside those 73 and are not used by [project 30](../30-rootstock-resistance-haplotypes/README.md).
- **Borrowed coordinate-matched FASTA: 185.** For 185 of the 205 gene-annotation assemblies, the annotation belongs with a FASTA that is not the primary public gzip. That borrowed FASTA is the coordinate system. The other 20 gene-annotation assemblies are paired with the primary FASTA. The remaining 85 assemblies have no gene annotation and use the primary FASTA only. Gene presence/absence, inversions and any other coordinate work use this pair. If chromosome names disagree, the borrowed FASTA wins. This 185 is not the same set as the 185 primary assemblies inside the published-package panel below.
- **TE annotation: 18**, all T1. Fourteen are Eurasian cultivated, two are East Asian wild (*V. retordii*), and two are Shine Muscat. A pure-species file may drop the two Shine Muscat annotations and ship 16, with its own version.
- **Protein: 17.** These 17 do not cover the 205 gene annotations and do not replace CDS.

## Same-slot republication

Twenty-six materials have more than one public assembly of the same haplotype slot: **40 slots and 81 comparison rows** (a primary row and an alternate row for each slot; one slot has three versions, so the alternate count is **41**, not 40). After keeping one primary per slot, **249** assemblies are primaries (`is_republish_primary`) and the **41** alternates stay inside the 290 for concordance only. [Project 29](../29-assembly-republish-concordance/README.md) measures that concordance. [Project 27](../27-model-based-te-and-tandem-repeats/README.md) uses the 249.

Primary choice, in order: a copy that has a gene annotation, then T1 ahead of T2, then higher contig N50, then earlier order in the source inventory. An alternate’s N50 may be read for the slot. The original contig N50 of each row is not edited.

Four further materials (eight assemblies) are unphased multi-copy versions rather than hap1/hap2 pairs: one cultivated pair and three *V. amurensis* pairs. All eight stay primaries. They are not part of the 41-alternate floor.

## Versioned panels

Panel tags below are the tags already on the public inventory. Counts are how many of each tag pass rule D. A change of membership bumps the version on this page. Membership is not replaced silently.

| Panel | Full-inventory size | Inside rule D | Role |
| --- | ---: | ---: | --- |
| P1, one assembly per pure species | 32 | 32 | Species representatives, including five *Tetrastigma* T3 assemblies |
| P2, T1 pilot | 12 | 12 | Pipeline pilot |
| P3, balanced gene panel | 51 | 49 | Gene presence/absence and NLR. The two assemblies outside rule D are T4: *V. hancockii* and *V. berlandieri* |
| P3, published-package check | 195 | 186 | Check published gene counts only. Of the 186, 185 are primaries and one is an alternate. Not the same 185 as the borrowed-FASTA pairs |
| P4, non-redundant chromosome-level set | 131 | 131 | Candidate set for inversions, centromeres and endogenous viruses |
| Retired 157-assembly list | 157 | 119 | Retired by project 27. Thirty-eight assemblies are outside rule D |

P3 balanced rules that still hold inside the 49: at most eight cultivated assemblies, at most three muscadine assemblies, and no hybrids.

## What this project delivers

- This inclusion page: quality tier, hybrid flag, the greater-than-900 MB merged-library exclusion, chromosome-labelled assemblies with contig N50 below 1 Mb excluded from the haplotype set, and T3 outgroups used only for size and family context.
- The pairing rule for the 205 gene annotations, the 18 TE annotations and the 17 protein files, including the 185 borrowed FASTA pairs.
- A CDS note: input is those 205 annotations, the command is `gffread -x`, the job has not been run, and the CDS directory is empty.
- Panel versions P1, P2, P3 (49 against the old 51), P4, and the 249 primaries.

## Stop rules

This project states rules and counts. It does not state a biological conclusion. If a later recount disagrees with a count on this page, the later recount is added as a dated correction and the paragraph above is left as written.

## How other projects use it

[Project 08](../08-harmonised-sample-panel/README.md) does not keep a second assembly list. Its assembly layer cites this page. Its short-read layer still collapses clones. Every other assembly comparison cites the panel named in its own scope update. Records kept outside this repository do not automatically become public results.

## Data

| Module | Dataset |
| --- | --- |
| [DS16](../../data/DS16-vitaceae-assembly-index/) | Public index of Vitaceae assemblies. Rule D is a screen of that public inventory, not a new download |

No short reads and no new assemblies are required.

## Analysis steps

| Step | Work | Output |
| --- | --- | --- |
| 1 | Lock this page in a preregistration before any project treats a count as an input | Dated preregistration |
| 2 | Draw P1, P2, P3-49, P4 and the 249 primaries by the rules above | Versioned identifier lists, public accessions only |
| 3 | Pair each of the 205 gene annotations with the FASTA named by the pairing rule | Pairing table |
| 4 | Leave CDS empty until a separate, preregistered `gffread -x` run | Empty CDS directory until that run |

## Paper design and split

| Paper | Working title | Type |
| --- | --- | --- |
| X1 | Inclusion rules and versioned panels for public high-quality Vitaceae genomes (rule D) | Repository data note. If submitted: a data note |

X1 can stay a repository page. [Project 08](../08-harmonised-sample-panel/README.md) is the citable identity table for short reads. The two are not forced into one paper.

## Risks and how to handle them

- Mixing the 195-assembly published package into the 49-assembly frequency table makes a method difference look like a species difference. They stay in separate tables.
- Treating the 41 alternate assemblies as extra biological samples inflates sample size. They are the concordance set for project 29.
- Calling six genera a complete family outgroup overstates the tree. The missing-genus sentence in the hard limits is part of any such claim.

## Rough estimates

Not scored. The rules on this page need no new download. CDS extraction is specified and is not started.

## Suggested journal level (suggestion only)

A data note, if the page is submitted on its own. This is not a main-line biology paper. No impact factor is stated here.

## Preregistration

Before any other project treats these panels as frozen inputs, fill in [`templates/PREREGISTRATION.md`](../../../../templates/PREREGISTRATION.md) with the panel version and the pairing rule. Commit it with a date.

## Continue on HPC

No job is submitted with this plan. A later CDS extraction would run `gffread -x` on the 205 paired gene annotations. That job is not part of this page and has not been submitted.

## References

Counts on this page are inventory counts, not results from a new analysis. Accessions named above are public. Papers cited by projects that use these panels are listed on those projects’ pages.
