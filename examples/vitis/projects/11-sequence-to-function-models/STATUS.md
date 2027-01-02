# Status: Sequence-to-expression models and plant foundation models evaluated on grape

> **Status decision (2027-01-02).** Closed. The project can restart only after it is reframed.
> **状态决定（2027-01-02）。** 已关闭。只有在重新定位之后，本课题才能重新启动。

> **Archived / Closed (2026-12-16)**
> This folder has left the main recommended list. The folder, the preregistration and the failure record stay here for audit.
> Closed because: Sequence-to-expression models have left the main line. The plan depended on project 19, and GPU access plus leakage control were the high-risk steps. No analysis was started.
> Continued by: No successor project.
> Results already written on this page stay as lessons or description. They are not confirmatory evidence, and they do not enter the main tables of later projects.


**Status: Not started** (as of 2026-11-20, UTC+8). Plan: [README.md](README.md). Entry file: [START_HERE.md](../../../../START_HERE.md).

## Where it stands

No analysis has been run and there is no earlier line behind this project. It is a large project and depends on project 19 for expression tables.

## Next steps

1. Wait for the project 19 expression tables, or rebuild them with AM01, AM02 and AM15; do not mix the two.
2. Fix splits by chromosome and by gene family before training anything, to stop leakage between paralogues.
3. Start with the k-mer baseline and the grape-only model; add other-plant models only after the baseline is stable.
4. Confirm GPU access and the cost estimate first.

## Open items

- Tissue mixing in public RNA-seq adds noise; decide which tissues to keep [to confirm].
- Repeat the novelty search before writing [to confirm].

## Sources read

- DOIs checked as Crossref records on 2026-11-21 (docs/SOURCES_CHECKED_20261121.md); full texts not read.

## Public inputs

| Module | Dataset | Headline accessions (from the module) |
|---|---|---|
| [DS01](../../data/DS01-pn40024-references/) | PN40024 references: PN_T2T (v5), PN40024.v4 and 12X | GCF_030704535.1, GCA_030704535.1, PRJNA882193, PRJCA012093, PRJEB45423, GCF_000003745.3, PRJEA18785 |
| [DS15](../../data/DS15-rnaseq-public-vitis/) | Public Vitis RNA-seq and the expression atlas | PRJNA565689, PRJNA434655, PRJEB107006, PRJNA260535, PRJNA674915, PRJNA915033, GSE36128 |
| [DS02](../../data/DS02-grapepan-v1/) | Grapepan v1.0: T2T haplotypes, graphs and a 466-accession resequencing panel | Zenodo 10851547, Zenodo 10846425, PRJNA1018808, PRJNA1018809, PRJNA1029477, PRJNA1029480, PRJNA1130629, PRJNA1130651 (see the exact list in data/DOWNLOADS.md) |

## Shared steps, in order

| Order | Step | Main tools |
|---|---|---|
| 1 | [AM01](../../analyses/AM01-download-and-verify/) Download and verify | ncbi-datasets-cli, sra-tools, ENA FTP / Aspera |
| 2 | [AM02](../../analyses/AM02-read-qc/) Read QC and trimming | fastp, MultiQC, seqkit |
| 3 | [AM15](../../analyses/AM15-rnaseq-quant-and-ase/) RNA-seq quantification and allele-specific expression | salmon, STAR, gffread |
| 4 | [AM22](../../analyses/AM22-sequence-to-function-models/) Sequence-to-expression models and plant foundation models | PyTorch, PlantCaduceus, AgroNT |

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

Dimension 5 (expression, regulation and epigenetics). Proposed on 2026-11-21: keep. Depends on the expression tables of project 19. This is a proposal, not a decision: the score in RANKING.md is unchanged and the folder stays as it is. The full direction map is in [examples/vitis/README.md](../../README.md).

## 2026-12-28 Overhaul & Overlap Audit

**Audit class:** `PARTIAL_OVERLAP_REFRAME`

**Overlap (2025–2026):** The conference poster [IVES 64160](https://ives-openscience.eu/64160/) (2026-06-22) retrained DeepCRE on 163 public grapevine RNA-seq samples for sequence-to-expression prediction.

**Updated plan:** Drop the standalone transfer benchmark. Use plant DNA foundation models only as a shared scoring module: [PlantCAD2](https://github.com/plantcad/plantcad) (Zhai 2026 (Cell Genom, [doi:10.1016/j.xgen.2026.101329](https://doi.org/10.1016/j.xgen.2026.101329))), [AgroNT](https://github.com/instadeepai/nucleotide-transformer), [GPN](https://github.com/songlab-cal/gpn) and [Evo 2](https://github.com/ArcInstitute/evo2) (Brixi 2026 (Nature, [doi:10.1038/s41586-026-10176-5](https://doi.org/10.1038/s41586-026-10176-5)); plant evaluation Kato 2026 (bioRxiv, [doi:10.64898/2026.03.24.714098](https://doi.org/10.64898/2026.03.24.714098))). [AlphaGenome](https://github.com/google-deepmind/alphagenome) (Avsec 2026 (Nature, [doi:10.1038/s41586-025-10014-0](https://doi.org/10.1038/s41586-025-10014-0))) is a method reference only.

**Required changes and references:**

- Before any use, check whether PN40024 or other Vitaceae genomes are in the pretraining set [to confirm]. If they are, demote the scores to supplementary.
- Do not use a conservation-trained model to validate conservation, and do not treat embedding distance as regulatory evidence.
- PlantCAD2-Large needs roughly 15–51 GB of GPU memory at length 8192 and batch 16–64. Evo 2 40B needs several H100 GPUs and is not run locally.
- Plot templates: [paper-viz/figures/schematic/genomic-fm-eval](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/schematic/genomic-fm-eval), [paper-viz/figures/schematic/genomic-language-model](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/schematic/genomic-language-model).

Before running, lock quantitative gates with the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md). Where the older text below conflicts with this section, this section applies.
