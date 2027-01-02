# Status: Archaeological grape seeds: graph mapping and low-coverage imputation

> **Status decision (2027-01-02).** Closed. The project can restart only after it is reframed.
> **状态决定（2027-01-02）。** 已关闭。只有在重新定位之后，本课题才能重新启动。

> **Archived / Closed (2026-12-16)**
> This folder has left the main recommended list. The folder, the preregistration and the failure record stay here for audit.
> Closed because: Graph mapping and imputation of ancient seeds has left the main line. The project was not started, and coverage may sit below an analysable threshold.
> Continued by: No successor project.
> Results already written on this page stay as lessons or description. They are not confirmatory evidence, and they do not enter the main tables of later projects.


**Status: Not started** (as of 2026-11-20, UTC+8). Plan: [README.md](README.md). Entry file: [START_HERE.md](../../../../START_HERE.md).

## Where it stopped

No analysis has been run and there is no earlier line behind this project.

## Next steps

1. Check each ancient-seed accession in DS14 for raw reads, one by one [to confirm which have reads].
2. Process with nf-core/eager (AM17); map to the linear and the graph reference; measure bias.
3. Downsample modern samples to seed depths; test GLIMPSE2; then impute seeds.

## Open items

- Coverage may be too low for any analysis; set a minimum depth in the preregistration.
- Repeat the novelty search before writing [to confirm].

## Sources read

- DOIs checked as Crossref records on 2026-11-21 (docs/SOURCES_CHECKED_20261121.md); full texts not read.

## Public inputs

| Module | Dataset | Headline accessions (from the module) |
|---|---|---|
| [DS14](../../data/DS14-ancient-grape-seeds/) | Archaeological grape seed sequencing | PRJNA489970, figshare 7610987, PRJEB89110, PRJEB94459, PRJNA999173 |
| [DS02](../../data/DS02-grapepan-v1/) | Grapepan v1.0: T2T haplotypes, graphs and a 466-accession resequencing panel | Zenodo 10851547, Zenodo 10846425, PRJNA1018808, PRJNA1018809, PRJNA1029477, PRJNA1029480, PRJNA1130629, PRJNA1130651 (see the exact list in data/DOWNLOADS.md) |
| [DS10](../../data/DS10-reseq-472-vitis/) | Resequencing of 472 Vitis accessions (and the 2017 domestication panel) | PRJNA393611, PRJNA388292 |
| [DS12](../../data/DS12-reseq-204-magris2021/) | Resequencing of 204 V. vinifera accessions (Magris et al. 2021) | PRJNA373967, PRJNA390884, PRJNA385116, PRJNA321480 |

## Shared steps, in order

| Order | Step | Main tools |
|---|---|---|
| 1 | [AM01](../../analyses/AM01-download-and-verify/) Download and verify | ncbi-datasets-cli, sra-tools, ENA FTP / Aspera |
| 2 | [AM17](../../analyses/AM17-ancient-dna/) Ancient DNA processing | nf-core/eager, mapDamage2, vg |
| 3 | [AM07](../../analyses/AM07-graph-build-and-genotype/) Pangenome graph build and genotyping | Minigraph-Cactus, PGGB, vg |
| 4 | [AM13](../../analyses/AM13-ancestry-and-introgression/) Ancestry and introgression | ADMIXTURE, Dsuite, ADMIXTOOLS 2 |

## Before any run

- Fill in [docs/PREREGISTRATION.md](../../../../templates/PREREGISTRATION.md) and commit it with a date before looking at results. Every restart gets a new one; criteria from earlier attempts are reference only.
- Keep an evidence log (template: [docs/EVIDENCE_LOG_TEMPLATE.md](../../../../templates/EVIDENCE_LOG_TEMPLATE.md)). Add entries only; never edit an old entry.
- Cite only DOIs and URLs you opened yourself. Mark anything else [to confirm].
- Never overwrite outputs: one new run folder per run, ending in .DONE or .FAILED ([docs/HPC_JOBS.md](../../../../templates/HPC_JOBS.md)).
- Do not commit private data, sample details, results, host names or local paths.

## Update 2026-11-21 (UTC+8)

Added as appended lines; the text above is unchanged.

- The DS02 row in Public inputs abbreviates the accession list. Use the exact list in [data/DOWNLOADS.md](../../data/DOWNLOADS.md) and do not expand it as a range; PRJNA1130635 was not found there.
- Sources read: the DOIs in the project README were each opened as a Crossref record on 2026-11-21; the list is in [docs/SOURCES_CHECKED_20261121.md](../../SOURCES_CHECKED_20261121.md). The Sources read section above is unchanged.

## Note, 2026-11-21 (UTC+8): place in the six-dimension map

Dimension 4 (population, domestication and reproductive system). Proposed on 2026-11-21: keep. This is a proposal, not a decision: the score in RANKING.md is unchanged and the folder stays as it is. The full direction map is in [examples/vitis/README.md](../../README.md).

## 2026-12-28 Overhaul & Overlap Audit

**Audit class:** `PARTIAL_OVERLAP_REFRAME`

**Overlap (2025–2026):** Noraz 2026 (Nat Commun, [doi:10.1038/s41467-026-70166-z](https://doi.org/10.1038/s41467-026-70166-z)) (49 ancient seeds from France) and Pérez-Jordà 2026 (Curr Biol, [doi:10.1016/j.cub.2026.08.039](https://doi.org/10.1016/j.cub.2026.08.039)) (28 seeds from Iberia and Sardinia) are published; see also the commentary Ramos-Madrigal 2026 (Curr Biol, [doi:10.1016/j.cub.2026.09.054](https://doi.org/10.1016/j.cub.2026.09.054)).

**Updated plan:** If restarted, genotype complex loci in low-coverage ancient samples with [COSIGT](https://github.com/davidebolo1993/cosigt) (Bolognini 2026 (Genome Biol, [doi:10.1186/s13059-026-04242-4](https://doi.org/10.1186/s13059-026-04242-4))), estimate ancient–modern kinship with [mixKIN](https://github.com/mskilic/mixKIN) (Kılıç 2026 (bioRxiv, [doi:10.64898/2026.10.13.758828](https://doi.org/10.64898/2026.10.13.758828))) and evaluate by simulation following Lefeuvre 2026 (Genome Biol, [doi:10.1186/s13059-026-04016-y](https://doi.org/10.1186/s13059-026-04016-y)). Data: [PRJEB94459](https://www.ebi.ac.uk/ena/browser/view/PRJEB94459), [PRJNA489970](https://www.ebi.ac.uk/ena/browser/view/PRJNA489970). A stronger biological option is a time series of diversity and clonal accumulation across the combined ancient seed sets.

**Required changes and references:**

- Trim damaged ends or confirm with transversions only, so that deamination is not read as somatic mutation or load.
- Calibrate graph mapping and imputation false positives on modern samples downsampled to 0.1×–2×.
- [grapevine-adna/docs/WORKFLOW.md](https://github.com/Xuzhen-Li/grapevine-adna/blob/main/docs/WORKFLOW.md) and [grapevine-adna/docs/04_capture_shotgun_lowcov.md](https://github.com/Xuzhen-Li/grapevine-adna/blob/main/docs/04_capture_shotgun_lowcov.md) are workflow notes; [grapevine-adna/scripts/02_map_adna.v2.sh](https://github.com/Xuzhen-Li/grapevine-adna/blob/main/scripts/02_map_adna.v2.sh) and [grapevine-adna/scripts/06_pseudohaploid.py](https://github.com/Xuzhen-Li/grapevine-adna/blob/main/scripts/06_pseudohaploid.py) are starter scripts, not a validated pipeline. Plot template: [paper-viz/figures/genome/damage-curve](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/genome/damage-curve).

Before running, lock quantitative gates with the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md). Where the older text below conflicts with this section, this section applies.
