# Status: Virus discovery across public grape RNA-seq and unmapped reads

> **Status decision (2027-01-02).** Closed. The project stays closed.
> **状态决定（2027-01-02）。** 已关闭。本课题保持关闭。

> **Archived / Closed (2026-12-16)**
> This folder has left the main recommended list. The folder, the preregistration and the failure record stay here for audit.
> Closed because: Virus discovery across the whole public grape RNA-seq corpus has left the main line. The 17,172 ENA RNA-seq runs named on the STATUS page are not downloaded for this project.
> Continued by: No successor project.
> Results already written on this page stay as lessons or description. They are not confirmatory evidence, and they do not enter the main tables of later projects.


**Status: Not started** (as of 2026-11-20, UTC+8). Plan: [README.md](README.md). Entry file: [START_HERE.md](../../../../START_HERE.md).

## Where it stands

No analysis has been run and there is no earlier line behind this project. The plan in the README is complete.

## Next steps

1. Build the run list from DS15 and note which studies lack library metadata.
2. Start with one study: map to PN_T2T, keep unmapped reads, screen with Kraken2 and DIAMOND, assemble positives, assess with CheckV.
3. Decide the blank-library and cross-study controls for index hopping before running the full set, and write them into the preregistration.
4. Pick a positive control (a library from a paper that reports a virus in grape) and record its accession [to confirm].

## Open items

- Metadata are incomplete for many runs; decide the exclusion rule first.
- Download volume of all public grape RNA-seq is large; estimate it from the ENA file report before starting [to confirm].

## Sources read

- DOIs checked as Crossref records on 2026-11-21 (docs/SOURCES_CHECKED_20261121.md); full texts not read.

## Public inputs

| Module | Dataset | Headline accessions (from the module) |
|---|---|---|
| [DS15](../../data/DS15-rnaseq-public-vitis/) | Public Vitis RNA-seq and the expression atlas | PRJNA565689, PRJNA434655, PRJEB107006, PRJNA260535, PRJNA674915, PRJNA915033, GSE36128 |
| [DS10](../../data/DS10-reseq-472-vitis/) | Resequencing of 472 Vitis accessions (and the 2017 domestication panel) | PRJNA393611, PRJNA388292 |
| [DS12](../../data/DS12-reseq-204-magris2021/) | Resequencing of 204 V. vinifera accessions (Magris et al. 2021) | PRJNA373967, PRJNA390884, PRJNA385116, PRJNA321480 |
| [DS01](../../data/DS01-pn40024-references/) | PN40024 references: PN_T2T (v5), PN40024.v4 and 12X | GCF_030704535.1, GCA_030704535.1, PRJNA882193, PRJCA012093, PRJEB45423, GCF_000003745.3, PRJEA18785 |

## Shared steps, in order

| Order | Step | Main tools |
|---|---|---|
| 1 | [AM01](../../analyses/AM01-download-and-verify/) Download and verify | ncbi-datasets-cli, sra-tools, ENA FTP / Aspera |
| 2 | [AM02](../../analyses/AM02-read-qc/) Read QC and trimming | fastp, MultiQC, seqkit |
| 3 | [AM16](../../analyses/AM16-virus-and-eve-search/) Virus discovery in RNA-seq and endogenous viral elements in assemblies | DIAMOND, MEGAHIT, SPAdes (rnaviralSPAdes) |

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

Dimension 6 (phenotype, function and cross-species comparison). Proposed on 2026-11-21: keep. This is a proposal, not a decision: the score in RANKING.md is unchanged and the folder stays as it is. The full direction map is in [examples/vitis/README.md](../../README.md).

## 2026-12-28 Overhaul & Overlap Audit

**Audit class:** `SCOOPED_OR_CROWDED` · **Crowded / Pivot recommended**

**Overlap (2025–2026):** Grapevine virome mining is crowded. Daghino 2026 (Virus research, [doi:10.1016/j.virusres.2026.199780](https://doi.org/10.1016/j.virusres.2026.199780)) reanalysed downy-mildew lesion metatranscriptomes and found new viruses; Debat 2025 (Virology, [doi:10.1016/j.virol.2025.110604](https://doi.org/10.1016/j.virol.2025.110604)) studied the xylem fungal virome.

**Updated plan:** Crowded / Pivot recommended. Leave archived. No new run is planned.

The older plan below is kept as a record.
