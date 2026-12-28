# Cross-repository integration

中文：关联仓库对接说明

Checked 2026-12-28 (UTC+8). This page says what each of the 14 companion repositories can provide to the projects here.

## Production pipelines

None of the companion repositories is a validated production pipeline for these projects. Production steps call the upstream tools named on each project page, with versions locked in that project's own working directory. Do not call scripts in other repositories by bare path.

## Companion repositories

| Repository | Checked commit | Category | Notes |
|---|---|---|---|
| [vitis-pangenome](https://github.com/Xuzhen-Li/vitis-pangenome) | `1e9728442f` | Starter / reference implementation | Single-step reference implementations of graph building and genotyping, not a maintained package. `06_panacus_pav.sh` draws sequence-level growth curves, not gene PAV. `12_minigraph_cactus.sh` runs cactus-pangenome, not Progressive Cactus. |
| [gene-structure-annotation](https://github.com/Xuzhen-Li/gene-structure-annotation) | `d2222a7c1f` | Starter / reference implementation | Annotation workflow notes and QA scripts. Soft-masking uses a trusted curated TE library. Example BUSCO/OMArk values in structure_qa are simulated. |
| [gene-function-annotation](https://github.com/Xuzhen-Li/gene-function-annotation) | `e68eaeec45` | Starter / reference implementation | Annotation wrappers. `F8_run.sh` lists NLR candidates from InterProScan output. |
| [vitis-popgen](https://github.com/Xuzhen-Li/vitis-popgen) | `50df8f2403` | Workflow notes and toy scripts | Follow the decisions in `docs/WORKFLOW.md`. The Python scripts are toy implementations; `01b_clone_dedup.py` is not KING and `10_demography_prep.py` is not a valid MSMC input. |
| [TE-Lib](https://github.com/Xuzhen-Li/TE-Lib) | `19bf9e4e15` | Reference notes and demonstration scripts | TE knowledge base. Scripts are demonstrations or command wrappers; `02_softmask.py` only lowercases BED intervals. |
| [grapevine-adna](https://github.com/Xuzhen-Li/grapevine-adna) | `5dcdea8fc6` | Workflow notes and starter scripts | Some shell scripts are documentation only. Relevant to project 20. |
| [grapevine-plastid](https://github.com/Xuzhen-Li/grapevine-plastid) | `301b5abcd3` | Reference notes and unrun wrappers | `04_run_oatk.sh` is an unrun wrapper with an Arabidopsis example. Relevant to project 26. |
| [grapevine-chip](https://github.com/Xuzhen-Li/grapevine-chip) | `4fef138ed5` | Design documentation | Site design for genotyping by target sequencing. Not used as a filter for genome-wide analyses. |
| [paper-viz](https://github.com/Xuzhen-Li/paper-viz) | `a06bb6bcf6` | Plotting templates | Read-only figure templates. |
| [qbar](https://github.com/Xuzhen-Li/qbar) | `c383eef5ed` | Plotting tool | Population-structure bar plots. `chromopainter.py` reads ChromoPainter output. |
| [genomics-theory-book](https://github.com/Xuzhen-Li/genomics-theory-book) | `0495a68676` | Background reading | Evolutionary theory notes; no analysis code. |
| [natures-experiments](https://github.com/Xuzhen-Li/natures-experiments) | `a719dae113` | Background reading | Case studies of other species; not a dependency. |
| [literature-review-skills](https://github.com/Xuzhen-Li/literature-review-skills) | `d9ed595032` | One-off literature workflow | Search strategy and journal selection, run once when a project is opened. |
| [paper-reading](https://github.com/Xuzhen-Li/paper-reading) | `bef891d09c` | One-off reading workflow | Claim and evidence checks for reference papers. |

## Shared compute products

Build these once and record a version and sha256 for each:

- Assembly panels and error masks from [project 28](../examples/vitis/projects/28-hq-genome-inclusion-panels/README.md).
- The three population panels from [project 08](../examples/vitis/projects/08-harmonised-sample-panel/README.md).
- The TE library from [project 25](../examples/vitis/projects/25-te-annotation-methods/README.md).
- The harmonised annotation from [project 05](../examples/vitis/projects/05-gene-pav-across-pangenomes/README.md).
- Recombination maps from [project 24](../examples/vitis/projects/24-recombination-maps/README.md).
- A Progressive Cactus alignment shared by projects 32, 35 and 36.

Sources checked for this overhaul are in [SOURCES_CHECKED_20261228.tsv](SOURCES_CHECKED_20261228.tsv).
