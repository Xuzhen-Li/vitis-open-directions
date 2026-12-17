# Status: Model-based analysis of transposable elements and tandem repeats across Vitaceae reference genomes

> **Scope update (2026-12-16).** The 157-assembly list is retired. The input is the 249 primaries from project 28. TE-content statistics use T1/T2 only. Six *Tetrastigma* T3 assemblies are a genome-size control only. No *Cayratia* and no *Leea*. Not started under this scope. Full rules: [README.md](README.md).

**Status: Not started** (as of 2026-12-04, UTC+8). Plan: [README.md](README.md). Entry file: [START_HERE.md](../../../../START_HERE.md).

## Where it stands

No analysis has been run for this project in this repository. The plan is the README. The core assembly table and the literature files that the plan cites are in [data/genomes/](data/genomes/) and [data/literature/](data/literature/). The preregistration has not been filled in.

## Next steps

1. Fill in [docs/PREREGISTRATION.md](../../../../templates/PREREGISTRATION.md) and commit it with a date before viewing any test-set metric or biological comparison named in the README.
2. Run the audit in Step 0 of the README on the 157 core assemblies: files, checksums, and the splits named in the plan.
3. Do not start model comparisons before that preregistration is committed.

## Open items

- Public availability of the Pinot noir Oxford Nanopore methylomes, and of the RNA-seq sets named in the README [to confirm].
- Items marked [NEEDS SOURCE] in the README: non-Pinot Vitaceae methylomes, CENH3 data outside *V. vinifera*, a Vitaceae LTR clock, and foundational horizontal-transfer studies.
- Repeat the literature search before analysis [to confirm].
- Figure numbers for Ou et al. 2024 and Bao et al. 2026 were not inspected in the full text [to confirm].
- VitExpress bulk terms [to confirm].
- Journal choice at submission [to confirm].

## Sources read

Verification notes for the references in the plan are in [literature_verified.md](data/literature/literature_verified.md), [literature_entries.tsv](data/literature/literature_entries.tsv), and [literature_gaps.md](data/literature/literature_gaps.md). This page does not add sources beyond those files.

## Public inputs

| Module | What it provides |
|---|---|
| [DS01](../../data/DS01-pn40024-references/) | PN40024 references: PN_T2T (v5), PN40024.v4 and 12X |
| [DS02](../../data/DS02-grapepan-v1/) | Grapepan v1.0: T2T haplotypes, graphs and a resequencing panel |
| [DS03](../../data/DS03-vitis-super-pangenome-72/) | Vitis super-pangenome |
| [DS05](../../data/DS05-vitaceae-family-genomes/) | Vitaceae family chromosome-level genomes |
| [DS08](../../data/DS08-muscadinia-genomes/) | Muscadinia rotundifolia assemblies and reads |
| [DS15](../../data/DS15-rnaseq-public-vitis/) | Public Vitis RNA-seq and the expression atlas |
| [DS16](../../data/DS16-vitaceae-assembly-index/) | Index of Vitaceae assemblies in NCBI |
| [data/genomes/](data/genomes/) | The 157-assembly core set used by this plan, and the scope note for rows left out of that set |

Headline accessions for each dataset module are on that module's page.

## Shared steps, in order

The order below is the shared-module list in the README. Tool names and resources for each job are in the README section Continue on HPC.

| Order | Step | Main tools |
|---|---|---|
| 1 | [AM01](../../analyses/AM01-download-and-verify/) Download and verify | see README |
| 2 | [AM05](../../analyses/AM05-assembly-qc/) Assembly QC | see README |
| 3 | [AM06](../../analyses/AM06-wga-and-sv/) Whole-genome alignment, synteny and SVs from assemblies | see README |
| 4 | [AM10](../../analyses/AM10-repeat-arrays/) Telomeres, centromeric satellites and rDNA arrays | see README |
| 5 | [AM15](../../analyses/AM15-rnaseq-quant-and-ase/) RNA-seq quantification and allele-specific expression | see README |
| 6 | [AM19](../../analyses/AM19-te-insertion-polymorphism/) TE insertion polymorphisms among haplotypes | see README |
| 7 | [AM22](../../analyses/AM22-sequence-to-function-models/) Sequence-to-expression models and plant foundation models | see README |

## Before any run

- Fill in [docs/PREREGISTRATION.md](../../../../templates/PREREGISTRATION.md) and commit it with a date before looking at results. Every restart gets a new one; criteria from earlier attempts are reference only.
- Keep an evidence log (template: [docs/EVIDENCE_LOG_TEMPLATE.md](../../../../templates/EVIDENCE_LOG_TEMPLATE.md)). Add entries only; never edit an old entry.
- Cite only DOIs and URLs you opened yourself. Mark anything else [to confirm].
- Never overwrite outputs: one new run folder per run, ending in .DONE or .FAILED ([docs/HPC_JOBS.md](../../../../templates/HPC_JOBS.md)).
- Do not commit private data, sample details, results, host names or local paths.

## Note, 2026-12-04 (UTC+8): place in the six-dimension map

Dimension 3 (variation and mobile elements). Proposed on 2026-12-04: keep, beside projects 14 and 25. This project is not scored. This is a proposal, not a decision: nothing in RANKING.md changes. The full direction map is in [examples/vitis/README.md](../../README.md).
