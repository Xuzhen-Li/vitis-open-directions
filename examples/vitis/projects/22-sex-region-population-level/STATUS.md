# Status: Population-level evolution of the sex-determining region (demoted)

> **Status decision (2027-01-02).** Closed. The project stays closed.
> **状态决定（2027-01-02）。** 已关闭。本课题保持关闭。

> **Archived / Closed (2026-12-16)**
> This folder has left the main recommended list. The folder, the preregistration and the failure record stay here for audit.
> Closed because: Closed. The cross-genus comparison is already published, and the remainder needs reliable sex records for wild plants, which this repository does not have. It is not reopened without a new public sex-record list.
> Continued by: No successor project.
> Results already written on this page stay as lessons or description. They are not confirmatory evidence, and they do not enter the main tables of later projects.


**Status: Not started** (as of 2026-11-20, UTC+8). Plan: [README.md](README.md). Entry file: [START_HERE.md](../../../../START_HERE.md).

## Where it stopped

No analysis has been run. The project is demoted in the ranking: the cross-genus comparison is already done, and what remains needs reliable sex records in wild panels.

## Next steps

1. Check first whether public wild samples with recorded sex exist [to confirm].
2. Check whether flower small-RNA libraries by sex type exist (DS20) before the optional phasiRNA part [to confirm].
3. Genotype the region (AM03) and build haplotype networks only if the sex records are enough.

## Open items

- Sex records are sparse; decide the minimum sample size first.

## Sources read

- DOIs checked as Crossref records on 2026-11-21 (docs/SOURCES_CHECKED_20261121.md); full texts not read.

## Public inputs

| Module | Dataset | Headline accessions (from the module) |
|---|---|---|
| [DS09](../../data/DS09-sex-locus-haplotypes/) | Sex-determination region haplotypes and reads | Zenodo 3827985, PRJNA593045, PRJNA1151724 |
| [DS10](../../data/DS10-reseq-472-vitis/) | Resequencing of 472 Vitis accessions (and the 2017 domestication panel) | PRJNA393611, PRJNA388292 |
| [DS20](../../data/DS20-small-rna-public/) | Public grape small-RNA data | GSE59802 |
| [DS01](../../data/DS01-pn40024-references/) | PN40024 references: PN_T2T (v5), PN40024.v4 and 12X | GCF_030704535.1, GCA_030704535.1, PRJNA882193, PRJCA012093, PRJEB45423, GCF_000003745.3, PRJEA18785 |

## Shared steps, in order

| Order | Step | Main tools |
|---|---|---|
| 1 | [AM01](../../analyses/AM01-download-and-verify/) Download and verify | ncbi-datasets-cli, sra-tools, ENA FTP / Aspera |
| 2 | [AM03](../../analyses/AM03-short-read-variants/) Short-read mapping and small-variant calling | bwa-mem2, samtools, DeepVariant |
| 3 | [AM25](../../analyses/AM25-small-rna-phasirna/) Small-RNA and phasiRNA loci | fastp, ShortStack, samtools |

## Before any run

- Fill in [docs/PREREGISTRATION.md](../../../../templates/PREREGISTRATION.md) and commit it with a date before looking at results. Every restart gets a new one; criteria from earlier attempts are reference only.
- Keep an evidence log (template: [docs/EVIDENCE_LOG_TEMPLATE.md](../../../../templates/EVIDENCE_LOG_TEMPLATE.md)). Add entries only; never edit an old entry.
- Cite only DOIs and URLs you opened yourself. Mark anything else [to confirm].
- Never overwrite outputs: one new run folder per run, ending in .DONE or .FAILED ([docs/HPC_JOBS.md](../../../../templates/HPC_JOBS.md)).
- Do not commit private data, sample details, results, host names or local paths.

## Update 2026-11-21 (UTC+8)

Added as appended lines; the text above is unchanged.

- Sources read: the DOIs in the project README were each opened as a Crossref record on 2026-11-21; the list is in [docs/SOURCES_CHECKED_20261121.md](../../SOURCES_CHECKED_20261121.md). The Sources read section above is unchanged.

## Note, 2026-11-21 (UTC+8): place in the six-dimension map

Dimension 4 (population, domestication and reproductive system). Proposed on 2026-11-21: downgraded, as already recorded in RANKING.md, unless enough wild sex records are found. This is a proposal, not a decision: the score in RANKING.md is unchanged and the folder stays as it is. The full direction map is in [examples/vitis/README.md](../../README.md).

## 2026-12-28 Overhaul & Overlap Audit

**Audit class:** `SCOOPED_OR_CROWDED` · **Crowded / Pivot recommended**

**Overlap (2025–2026):** Massonnet 2025 (Nat Commun, [doi:10.1038/s41467-025-61387-9](https://doi.org/10.1038/s41467-025-61387-9)) already compared the sex-determining region across Vitaceae genera.

**Updated plan:** Crowded / Pivot recommended. Leave archived. No new run is planned.

The older plan below is kept as a record.
