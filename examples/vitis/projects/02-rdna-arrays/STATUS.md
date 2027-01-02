# Status: 45S and 5S rDNA arrays in near-complete grape assemblies

> **Reopened (2027-01-02).** The 2026-12-28 audit class is OPEN, and paired long reads now cover the earlier gap. The 2026-12-16 closed marker below is kept as a record and no longer applies.
> **已重新开放（2027-01-02）。** 2026-12-28 审查分类为 OPEN，配对长读长已补上之前的缺口。下面 2026-12-16 的关闭标记仅作为记录保留，不再适用。
> Earlier marker, kept as a record / 早先的标记，作为记录保留: **Archived / Closed (2026-12-16)**
> This folder has left the main recommended list. The folder, the preregistration and the failure record stay here for audit.
> Closed because: The standalone rDNA paper is paused and closed. Matched long reads are missing for most assemblies, the pilot never ran, and FISH site-count controls cover too few species (see the STATUS page). The local directory `atlas_rdna` keeps that record as a lesson and is not a public result.
> Continued by: No successor project.
> Results already written on this page stay as lessons or description. They are not confirmatory evidence, and they do not enter the main tables of later projects.


**Status: Partly run** (as of 2026-11-20, UTC+8). Plan: [README.md](README.md). Entry file: [START_HERE.md](../../../../START_HERE.md).

## Where it stands

An earlier line listed metadata for a very large set of near-complete angiosperm assemblies and started the merge step. It dropped the planned technology-by-recall comparison to a descriptive one, because technology metadata were missing for most assemblies and the missing data were not random. The main test was narrowed to assemblies that have long reads from the same BioSample. The planned pilot never ran, and no confirmatory result exists. This project restarts from the public assemblies of project 01 as a new study.

## Design settled earlier (reference only; write a new preregistration before running)

- Three measures: (1) site recall, compared with FISH site counts from the Plant rDNA database for species that have them; (2) collapse ratio, the assembled 45S copy number divided by a read-depth estimate (needs raw reads); (3) site position: on a chromosome, unplaced, or next to a gap.
- Classify each array as closed (unique flank on both sides) or open, as in the project README.
- The main test is limited to the subset with matched long reads. Fix that subset rule before the pilot.
- Positive control: telomere-to-telomere assemblies where the arrays are known to be closed. Ribotin can assemble rDNA morphs as an optional step.
- Pilot first: about 16 assemblies plus a few with a read-depth copy-number check, then the full set.

## Where it stopped and why

- Metadata gaps: technology and read availability are missing for most assemblies.
- The pilot was queued behind other projects and never ran.

## Next steps

1. Rebuild the assembly list from DS16 and DS17 (NCBI), with a manifest and checksums.
2. Run AM10 for 45S and 5S search; produce the descriptive closed/open catalogue first.
3. Add the long-read subset only for species where matched reads are confirmed public, accession by accession.
4. Write the preregistration before the pilot.

## Open items

- Whether partial downloads of reads are enough for the depth estimate [to confirm].
- Which minimap2 long-read preset suits rDNA depth [to confirm].
- Repeat the novelty search before writing [to confirm].

## Sources read

- Plant rDNA database: [doi:10.1111/tpj.13442](https://doi.org/10.1111/tpj.13442)
- Arabidopsis nucleolus organiser regions: [doi:10.1126/sciadv.adj4509](https://doi.org/10.1126/sciadv.adj4509)
- Maize T2T genome: [doi:10.1038/s41588-023-01419-6](https://doi.org/10.1038/s41588-023-01419-6)
- Merqury: [doi:10.1186/s13059-020-02134-9](https://doi.org/10.1186/s13059-020-02134-9)
- Ribotin: [doi:10.1093/bioinformatics/btae124](https://doi.org/10.1093/bioinformatics/btae124)
- T2T-Hub: [doi:10.1093/nar/gkag423](https://doi.org/10.1093/nar/gkag423)

## Public inputs

| Module | Dataset | Headline accessions (from the module) |
|---|---|---|
| [DS01](../../data/DS01-pn40024-references/) | PN40024 references: PN_T2T (v5), PN40024.v4 and 12X | GCF_030704535.1, GCA_030704535.1, PRJNA882193, PRJCA012093, PRJEB45423, GCF_000003745.3, PRJEA18785 |
| [DS02](../../data/DS02-grapepan-v1/) | Grapepan v1.0: T2T haplotypes, graphs and a 466-accession resequencing panel | Zenodo 10851547, Zenodo 10846425, PRJNA1018808, PRJNA1018809, PRJNA1029477, PRJNA1029480, PRJNA1130629, PRJNA1130651 (see the exact list in data/DOWNLOADS.md) |
| [DS03](../../data/DS03-vitis-super-pangenome-72/) | Vitis super-pangenome: 72 haplotype-resolved accessions | Zenodo 13982444, PRJNA1021789 |
| [DS05](../../data/DS05-vitaceae-family-genomes/) | Vitaceae family chromosome-level genomes | PRJEB88780, PRJNA1219332, PRJNA1021789, figshare 33329247, Zenodo 18590277 |
| [DS08](../../data/DS08-muscadinia-genomes/) | Muscadinia rotundifolia assemblies and reads | Zenodo 3866087, PRJNA593045, Zenodo 7944874, PRJNA935741, PRJNA780568 |
| [DS16](../../data/DS16-vitaceae-assembly-index/) | Index of all Vitaceae assemblies in NCBI | see the module |
| [DS17](../../data/DS17-angiosperm-near-complete-assemblies/) | Near-complete angiosperm assemblies (comparison set) | see the module |

## Shared steps, in order

| Order | Step | Main tools |
|---|---|---|
| 1 | [AM01](../../analyses/AM01-download-and-verify/) Download and verify | ncbi-datasets-cli, sra-tools, ENA FTP / Aspera |
| 2 | [AM05](../../analyses/AM05-assembly-qc/) Assembly QC | compleasm, BUSCO, Merqury |
| 3 | [AM10](../../analyses/AM10-repeat-arrays/) Telomeres, centromeric satellites and rDNA arrays | tidk, TRF, TRASH |

## Before any run

- Fill in [docs/PREREGISTRATION.md](../../../../templates/PREREGISTRATION.md) and commit it with a date before looking at results. Every restart gets a new one; criteria from earlier attempts are reference only.
- Keep an evidence log (template: [docs/EVIDENCE_LOG_TEMPLATE.md](../../../../templates/EVIDENCE_LOG_TEMPLATE.md)). Add entries only; never edit an old entry.
- Cite only DOIs and URLs you opened yourself. Mark anything else [to confirm].
- Never overwrite outputs: one new run folder per run, ending in .DONE or .FAILED ([docs/HPC_JOBS.md](../../../../templates/HPC_JOBS.md)).
- Do not commit private data, sample details, results, host names or local paths.

## Update 2026-11-21 (UTC+8)

Added as appended lines; the text above is unchanged.

- The DS02 row in Public inputs abbreviates the accession list. Use the exact list in [data/DOWNLOADS.md](../../data/DOWNLOADS.md) and do not expand it as a range; PRJNA1130635 was not found there.

## Note, 2026-11-21 (UTC+8): place in the six-dimension map

Dimension 2 (genome structure and organelles). Proposed on 2026-11-21: keep. Optional merge with project 01 into one repeat-array paper (A2 in INDEX.md) [to confirm]. This is a proposal, not a decision: the score in RANKING.md is unchanged and the folder stays as it is. The full direction map is in [examples/vitis/README.md](../../README.md).

If the transcribed spacers of the rDNA unit (ITS1, ITS2) are discussed here, name them as ITS1 and ITS2: ITS in projects 01 and 18 means interstitial telomeric repeats.

## 2026-12-28 Overhaul & Overlap Audit

**Audit class:** `OPEN`

**Overlap (2025–2026):** No 2025–2026 genome-scale study of grapevine 45S or 5S rDNA arrays was found.

**Updated plan:** The earlier block was missing paired long reads. [PRJNA1021789](https://www.ebi.ac.uk/ena/browser/view/PRJNA1021789) (72 PacBio samples) and [PRJNA1219332](https://www.ebi.ac.uk/ena/browser/view/PRJNA1219332) (26 PacBio samples) now cover that gap. Follow the rDNA unit reconstruction of Vitales 2026 (Plant J, [doi:10.1111/tpj.71174](https://doi.org/10.1111/tpj.71174)), with [TideCluster](https://github.com/kavonrtep/TideCluster) (Novák 2026 (bioRxiv, [doi:10.64898/2026.11.06.764801](https://doi.org/10.64898/2026.11.06.764801))) and [ModDotPlot](https://github.com/marbl/ModDotPlot). Narrow the question to whether clonal propagation slows concerted evolution of rDNA, and fold it into the repeat-DNA study with [project 18](../18-vitis-muscadinia-centromeres/README.md) and [project 01](../01-telomere-and-interstitial-telomeric-repeats/README.md).

**Required changes and references:**

- Handle rDNA satellites separately in any HMM-Flagger mask so that real arrays are not labelled collapsed.
- Normalise array copy estimates by coverage and platform.
- Background: [genomics-theory-book/theories/concerted-evolution](https://github.com/Xuzhen-Li/genomics-theory-book/tree/main/theories/concerted-evolution); plot template: [paper-viz/figures/genome/genome-dotplot](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/genome/genome-dotplot).

Before running, lock quantitative gates with the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md). Where the older text below conflicts with this section, this section applies.
