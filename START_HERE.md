# Start here

This guide is for a new maintainer or model taking over this repository. [中文](START_HERE.zh.md)

Each project page displays its figures near the top, and the [figure gallery](figures/verified_20261224/README.md) indexes all of them by project together with sources and licences.

![Tier map of the 30 public-data projects: 17 active or gated and 13 archived.](figures/diagrams_20261227/vod_30_projects_tier_map.png)

*The 30 public-data projects in four layers: Tier 0 data base (2), Tier 1 priority line (8), Tier 2 gated (7), and archived or closed (13). Layers follow [examples/vitis/RANKING.md](examples/vitis/RANKING.md).* Original schematic diagram for this repository.

This repository contains grapevine (*Vitis*) genomics projects based exclusively on public data. Each project is a roadmap and preregistration framework, pairing a research design with a public-data list and a command sketch. It holds no runnable analysis scripts, no single-step Snakemake/Nextflow workflow, and no results. Several projects follow up earlier attempts that stopped before reaching a confirmed result; this page records where each line stands, where to begin, and which rules govern new work.

Status snapshot as of 2026-11-21 (UTC+8). Items marked [to confirm] remain unverified, and the older [待确认] tag used in other files carries the same meaning.

## 2026-12-28 overhaul: 38 projects

The catalogue now holds 38 public-data projects: the 30 existing projects, each audited against 2025–2026 literature, and 8 new directions (31–38). Of the 30 audited projects, 9 are `OPEN`, 14 are `PARTIAL_OVERLAP_REFRAME` and 7 are `SCOOPED_OR_CROWDED`. The aim is a set of well-controlled studies that can be run one at a time and written up for Q1 journals. Journal suggestions on project pages should be checked against the current ranking before submission.

### Recommended execution order

1. Base layers: [28 assembly panels](examples/vitis/projects/28-hq-genome-inclusion-panels/README.md) and [08 sample panels](examples/vitis/projects/08-harmonised-sample-panel/README.md), followed by [23 parentage](examples/vitis/projects/23-family-parentage/README.md), [24 recombination maps](examples/vitis/projects/24-recombination-maps/README.md) and [25 TE library](examples/vitis/projects/25-te-annotation-methods/README.md).
2. Top new directions: [31 STR variation](examples/vitis/projects/31-vitis-str-variation/README.md), [32 de novo genes](examples/vitis/projects/32-vitis-de-novo-genes/README.md), [33 cell-type constraint](examples/vitis/projects/33-vitis-celltype-constraint/README.md), [34 paralog-resolved CNV](examples/vitis/projects/34-vitis-paralog-resolved-cnv/README.md) and [35 gene conversion](examples/vitis/projects/35-vitis-gene-conversion/README.md). Start with 31, which has a long-read truth set. Project 32 follows 05, and 35 follows 24.
3. Revamped flagships: [05](examples/vitis/projects/05-gene-pav-across-pangenomes/README.md)+[29](examples/vitis/projects/29-assembly-republish-concordance/README.md) PAV error audit, [13 somatic mutation](examples/vitis/projects/13-somatic-mutation-spectra-across-cultivars/README.md), [17](examples/vitis/projects/17-large-inversions-in-populations/README.md)+[10](examples/vitis/projects/10-arg-domestication-timing/README.md) inversions, [18](examples/vitis/projects/18-vitis-muscadinia-centromeres/README.md)+[01](examples/vitis/projects/01-telomere-and-interstitial-telomeric-repeats/README.md)+[02](examples/vitis/projects/02-rdna-arrays/README.md) repeat DNA, [16 SV load](examples/vitis/projects/16-graph-sv-load/README.md) and [20 ancient DNA](examples/vitis/projects/20-ancient-seeds-on-graph/README.md).
4. Later new directions: [36 mutation spectra](examples/vitis/projects/36-vitis-mutation-spectra/README.md), [37 structural constraint](examples/vitis/projects/37-vitis-structural-constraint/README.md) and [38 paleologs](examples/vitis/projects/38-vitaceae-paleologs/README.md).

### Running a project in Cursor

1. Read the project `README.md` and the latest entry in `STATUS.md`.
2. Copy the [cursor-project-kit](templates/cursor-project-kit/README.md) into a new working directory. Projects 31–38 include pre-filled `manifest.yaml`, `gates.yaml` and `stop_rules.yaml`.
3. Lock the preregistration and gate thresholds, then run `00_preflight.sh` on a one-chromosome pilot.
4. Continue step by step only after the gate passes.

Population analyses use three panels: `panel_dedup_clone`, `panel_unrelated_2nd` (KING kinship < 0.0884) and `panel_single_callset`. The MAF-filtered PRJEB123002 call set is never merged with re-called WGS. Checked sources are in [SOURCES_CHECKED_20261228.tsv](docs/SOURCES_CHECKED_20261228.tsv), and companion repositories are described in [CROSS_REPO_INTEGRATION.md](docs/CROSS_REPO_INTEGRATION.md).

### Catalogue

| # | Project | 2026-12-28 class |
|---|---|---|
| 01 | [Telomeres and interstitial telomeric repeats across near-complete grape haplotypes](examples/vitis/projects/01-telomere-and-interstitial-telomeric-repeats/README.md) | OPEN |
| 02 | [45S and 5S rDNA arrays in near-complete grape assemblies](examples/vitis/projects/02-rdna-arrays/README.md) | OPEN |
| 03 | [Endogenous florendovirus insertions across grape haplotypes](examples/vitis/projects/03-endogenous-florendoviruses/README.md) | OPEN |
| 04 | [Virus discovery across public grape RNA-seq and unmapped reads](examples/vitis/projects/04-virus-discovery-in-public-data/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) |
| 05 | [Gene presence/absence across grape pangenomes under one pipeline](examples/vitis/projects/05-gene-pav-across-pangenomes/README.md) | PARTIAL_OVERLAP_REFRAME |
| 06 | [A genus-wide NLR catalogue with integrated domains and collapse checks](examples/vitis/projects/06-vitis-pan-nlrome/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) |
| 07 | [Copy number and birth–death of stilbene and aroma gene families (STS, TPS, CCD, LOX)](examples/vitis/projects/07-metabolic-gene-families/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) |
| 08 | [A harmonised identity table for public grape resequencing panels](examples/vitis/projects/08-harmonised-sample-panel/README.md) | OPEN |
| 09 | [Graph genotyping of the berry colour locus](examples/vitis/projects/09-berry-colour-locus-graph/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) |
| 10 | [Ancestral recombination graphs for hundreds of grape genomes and domestication timing](examples/vitis/projects/10-arg-domestication-timing/README.md) | OPEN |
| 11 | [Sequence-to-expression models and plant foundation models evaluated on grape](examples/vitis/projects/11-sequence-to-function-models/README.md) | PARTIAL_OVERLAP_REFRAME |
| 12 | [Convergent domestication: grape compared with other crops in one pipeline](examples/vitis/projects/12-convergent-domestication-cross-crop/README.md) | PARTIAL_OVERLAP_REFRAME |
| 13 | [Somatic mutation spectra across grape cultivars, with rates where clone dates are known](examples/vitis/projects/13-somatic-mutation-spectra-across-cultivars/README.md) | PARTIAL_OVERLAP_REFRAME |
| 14 | [TE insertion polymorphisms in cultivated grape from graph genotyping](examples/vitis/projects/14-te-insertion-polymorphisms-cultivated/README.md) | PARTIAL_OVERLAP_REFRAME |
| 15 | [Introgression on a graph pangenome: wild-to-cultivated and hybrid cultivars](examples/vitis/projects/15-graph-introgression/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) |
| 16 | [Inherited and clonal structural variants on a graph: where hemizygous SVs sit and why](examples/vitis/projects/16-graph-sv-load/README.md) | PARTIAL_OVERLAP_REFRAME |
| 17 | [Large inversions: discovery in assemblies, population genotyping and suppressed recombination](examples/vitis/projects/17-large-inversions-in-populations/README.md) | PARTIAL_OVERLAP_REFRAME |
| 18 | [Centromeres of Vitis and Muscadinia, and a check of the chr7 fusion point](examples/vitis/projects/18-vitis-muscadinia-centromeres/README.md) | PARTIAL_OVERLAP_REFRAME |
| 19 | [Cross-species allele-specific expression and cis/trans regulatory divergence](examples/vitis/projects/19-public-rnaseq-on-t2t/README.md) | PARTIAL_OVERLAP_REFRAME |
| 20 | [Archaeological grape seeds: graph mapping and low-coverage imputation](examples/vitis/projects/20-ancient-seeds-on-graph/README.md) | PARTIAL_OVERLAP_REFRAME |
| 21 | [Meta-analysis of public GWAS, cross-ancestry genomic prediction and SV markers](examples/vitis/projects/21-gwas-meta-and-cross-ancestry-prediction/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) |
| 22 | [Population-level evolution of the sex-determining region (demoted)](examples/vitis/projects/22-sex-region-population-level/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) |
| 23 | [Family parentage and relationship QC on public grape records](examples/vitis/projects/23-family-parentage/README.md) | OPEN |
| 24 | [Pedigree and linkage-disequilibrium recombination maps in grape](examples/vitis/projects/24-recombination-maps/README.md) | OPEN |
| 25 | [Transposable-element annotation methods, library curation and automation](examples/vitis/projects/25-te-annotation-methods/README.md) | PARTIAL_OVERLAP_REFRAME |
| 26 | [Grapevine mitochondrial genomes, nuclear mitochondrial insertions and heteroplasmy](examples/vitis/projects/26-mitochondrial-genomes/README.md) | PARTIAL_OVERLAP_REFRAME |
| 27 | [Model-based analysis of transposable elements and tandem repeats across Vitaceae reference genomes](examples/vitis/projects/27-model-based-te-and-tandem-repeats/README.md) | PARTIAL_OVERLAP_REFRAME |
| 28 | [Inclusion rules and versioned panels for public high-quality Vitaceae genomes](examples/vitis/projects/28-hq-genome-inclusion-panels/README.md) | OPEN |
| 29 | [Concordance of republished assemblies of the same grape genotype](examples/vitis/projects/29-assembly-republish-concordance/README.md) | OPEN |
| 30 | [Haplotype structure of known resistance loci in chromosome-level grape hybrid rootstocks](examples/vitis/projects/30-rootstock-resistance-haplotypes/README.md) | PARTIAL_OVERLAP_REFRAME |
| 31 | [Genome-wide short tandem repeat variation in grapevine: mutation spectra, population structure and allele-specific effects](examples/vitis/projects/31-vitis-str-variation/README.md) | NEW |
| 32 | [De novo gene birth and turnover across the genus Vitis](examples/vitis/projects/32-vitis-de-novo-genes/README.md) | NEW |
| 33 | [Cell-type-resolved evolutionary constraint in grapevine](examples/vitis/projects/33-vitis-celltype-constraint/README.md) | NEW |
| 34 | [Sequence-resolved copy-number haplotypes of duplicated grape genes](examples/vitis/projects/34-vitis-paralog-resolved-cnv/README.md) | NEW |
| 35 | [Allelic and ectopic gene conversion in grapevine genomes](examples/vitis/projects/35-vitis-gene-conversion/README.md) | NEW |
| 36 | [Context-dependent mutation spectra and methylation-associated mutagenesis in grapevine](examples/vitis/projects/36-vitis-mutation-spectra/README.md) | NEW |
| 37 | [Protein-structure-aware constraint on coding variation in grapevine](examples/vitis/projects/37-vitis-structural-constraint/README.md) | NEW |
| 38 | [Retention and domestication of ancient triplication-derived genes across Vitaceae](examples/vitis/projects/38-vitaceae-paleologs/README.md) | NEW |

## Read in this order

1. Read [README.md](README.md) for the scope of the repository and how the projects are ranked.
2. Read this page for the status table, suggested restart order, working rules, and lessons from earlier attempts.
3. Read [examples/vitis/EARLIER_LINES.md](examples/vitis/EARLIER_LINES.md) to see how earlier work maps onto the project folders.
4. Open the folder for the project you intend to run, starting with `projects/NN-.../README.md` for the plan and then `projects/NN-.../STATUS.md` for its current state and immediate next steps.
5. Check the modules that project uses under [examples/vitis/data/](examples/vitis/data/) for public datasets and [examples/vitis/analyses/](examples/vitis/analyses/) for tools, commands, and resources.
6. Consult [templates/PREREGISTRATION.md](templates/PREREGISTRATION.md), [templates/EVIDENCE_LOG_TEMPLATE.md](templates/EVIDENCE_LOG_TEMPLATE.md), [templates/HPC_JOBS.md](templates/HPC_JOBS.md), and [templates/DATA_PREP.md](templates/DATA_PREP.md).
7. Review [examples/vitis/RANKING.md](examples/vitis/RANKING.md) and [examples/vitis/NOT_KEPT.md](examples/vitis/NOT_KEPT.md) for the rationale behind the ordering and a record of what was left out.

## Layout

| Folder | What it holds |
|---|---|
| [examples/vitis/data/](examples/vitis/data/) | DS01 to DS23, with one public dataset per folder covering accessions, size, licence, download instructions, and QC |
| [examples/vitis/analyses/](examples/vitis/analyses/) | AM01 to AM26, covering reusable analysis steps with tools, commands, outputs, and rough resource estimates |
| [examples/vitis/projects/](examples/vitis/projects/) | 38 projects (30 audited + 8 new), one folder each containing a README for the plan and a STATUS file for its current state |
| [examples/vitis/](examples/vitis/) | Project ranking, index, preregistration template, job template, evidence log template, and not-kept list |

## Status of the projects

Status labels cover four states: **Not started** indicates a plan only; **Plan fixed** indicates a detailed design written earlier with no confirmed result; **Partly run** indicates an earlier version that ran in part and cannot be continued, requiring a restart as a new study; and **Paused** indicates work halted by a technical block.

| # | Project | Status | One-line state |
|---|---|---|---|
| 01 | [Telomeres and ITS](examples/vitis/projects/01-telomere-and-interstitial-telomeric-repeats/STATUS.md) | Partly run | Earlier scan closed as descriptive after its decoy control failed; restart as a new study |
| 02 | [rDNA arrays](examples/vitis/projects/02-rdna-arrays/STATUS.md) | Partly run | Only metadata and part of a merge step ran; begin with the descriptive closed/open catalogue |
| 03 | [Florendovirus insertions](examples/vitis/projects/03-endogenous-florendoviruses/STATUS.md) | Not started | Plan complete; run a pilot on two assemblies first |
| 04 | [Virus discovery in RNA-seq](examples/vitis/projects/04-virus-discovery-in-public-data/STATUS.md) | Not started | Plan complete; set the index-hopping controls first |
| 05 | [Gene PAV audit](examples/vitis/projects/05-gene-pav-across-pangenomes/STATUS.md) | Plan fixed | Full design written, tools only partly installed, and no result obtained; keep one preregistration |
| 06 | [NLR catalogue](examples/vitis/projects/06-vitis-pan-nlrome/STATUS.md) | Plan fixed | Design written; count technical-replicate pairs first |
| 07 | [STS, TPS, CCD, LOX families](examples/vitis/projects/07-metabolic-gene-families/STATUS.md) | Partly run | Earlier STS test had insufficient power and the aroma draft is paused; restart on public haplotypes |
| 08 | [Harmonised sample table](examples/vitis/projects/08-harmonised-sample-panel/STATUS.md) | Partly run | Identity pipeline designed, but the formal run did not finish; rebuild on public panels |
| 09 | [Berry colour locus graph](examples/vitis/projects/09-berry-colour-locus-graph/STATUS.md) | Not started | Quick project; locate the locus and build a local graph |
| 10 | [ARG and domestication timing](examples/vitis/projects/10-arg-domestication-timing/STATUS.md) | Partly run | Calibration did not support direct dating; write the calibration plan first, with a methods paper as fallback |
| 11 | [Sequence-to-expression models](examples/vitis/projects/11-sequence-to-function-models/STATUS.md) | Not started | Requires the project 19 tables and a GPU |
| 12 | [Cross-crop convergence](examples/vitis/projects/12-convergent-domestication-cross-crop/STATUS.md) | Not started | Choose the crops and null model first |
| 13 | [Somatic mutation spectra](examples/vitis/projects/13-somatic-mutation-spectra-across-cultivars/STATUS.md) | Not started | Prepare the clone list and masks first; one chromosome 2 LOH idea is parked |
| 14 | [TE insertion polymorphisms](examples/vitis/projects/14-te-insertion-polymorphisms-cultivated/STATUS.md) | Plan fixed | Design and controls written with no output because annotation tooling failed; decide the split with TE-Lib |
| 15 | [Graph introgression](examples/vitis/projects/15-graph-introgression/STATUS.md) | Not started | Select donor panels first |
| 16 | [Graph SVs, inherited and clonal](examples/vitis/projects/16-graph-sv-load/STATUS.md) | Not started | Combines graph genotyping with the trio; the ROH and load line is folded into AM12 |
| 17 | [Large inversions](examples/vitis/projects/17-large-inversions-in-populations/STATUS.md) | Partly run | Spanning-read test designed, but the code failed its check; requires the project 08 sample pool |
| 18 | [Centromeres](examples/vitis/projects/18-vitis-muscadinia-centromeres/STATUS.md) | Paused | TRASH was never installed and the ChIP download remains incomplete |
| 19 | [Public RNA-seq on T2T](examples/vitis/projects/19-public-rnaseq-on-t2t/STATUS.md) | Not started | Reframed on 2026-12-28 as cross-species allele-specific expression; the earlier QTL plan is retired |
| 20 | [Ancient seeds on a graph](examples/vitis/projects/20-ancient-seeds-on-graph/STATUS.md) | Not started | Verify raw reads accession by accession first |
| 21 | [GWAS meta-analysis](examples/vitis/projects/21-gwas-meta-and-cross-ancestry-prediction/STATUS.md) | Not started | Inventory only; stop if the data are not public |
| 22 | [Sex region](examples/vitis/projects/22-sex-region-population-level/STATUS.md) | Not started | Demoted; check the sex records first |
| 23 | [Family parentage and relationship QC](examples/vitis/projects/23-family-parentage/STATUS.md) | Plan fixed | Design written but not run; restricted to public records, leaving out private families, with the DS18 trio as positive control |
| 24 | [Pedigree and LD recombination maps](examples/vitis/projects/24-recombination-maps/STATUS.md) | Plan fixed | Design written but not run; keeps pedigree and LD-based quantities separate, using a public route through published maps and public panels |
| 25 | [TE annotation methods, curation and automation](examples/vitis/projects/25-te-annotation-methods/STATUS.md) | Plan fixed | Outline of a methods survey written, with no manuscript in this repository; default split with project 14 and TE-Lib recorded in docs/DEFAULTS.md |
| 26 | [Mitochondrial genomes, NUMTs and heteroplasmy](examples/vitis/projects/26-mitochondrial-genomes/STATUS.md) | Not started | Proposed starting design and public inputs listed, while the defining question remains open |
| 27 | [Model-based TE and tandem repeats](examples/vitis/projects/27-model-based-te-and-tandem-repeats/STATUS.md) | Not started | Plan written but not run; the 157-assembly table and literature files are in the project folder, while the preregistration remains unfilled |

## Suggested restart order

> The 2026-12-28 execution order above takes precedence over this earlier sequence.

This sequence is a suggestion derived from the project ranking and dependencies rather than a fixed decision, and the repository maintainer may change it as needed.

1. Start with groundwork by running AM01 (downloads with checksums) and AM05 (assembly QC) for DS01, DS02, DS03, and DS16, which supply projects 01, 02, 03, 05, 06, 07, 14, 17, and 18.
2. Run the low-compute, assembly-only projects next: 01, 02, and 18 together (as they share AM10 and the chromosome 7 fusion check), followed by 03.
3. Move to annotation and pangenome analyses by running 05 with 06 (one paper, two sections), followed by 07 and 14.
4. Build the sample table in project 08, because many population projects depend on its clone-free sample pool; start with metadata and small panels before pulling the largest downloads.
5. Proceed to the projects that require the sample table: 09 (quick), followed by 17, 15, 16, and 13.
6. Leave the large or high-risk lines for later: 10 (calibrate first), 19 followed by 11, 12, 20, 21 (inventory first), and 22 (demoted).
7. For the method-level lines added on 2026-11-21, run 23 before 24 (starting with public records), draft 25 in parallel from published sources, and settle the defining question for 26 before beginning.

## Working rules

- Write the analysis criteria before inspecting any results. Fill in [templates/PREREGISTRATION.md](templates/PREREGISTRATION.md) and commit it with a date before starting a run. Every restart requires a new preregistration; criteria from earlier attempts serve as reference only.
- Treat any change made after results become visible as post-hoc. Record it as post-hoc in the log and treat the result as exploratory.
- Keep an append-only evidence log for each project using [templates/EVIDENCE_LOG_TEMPLATE.md](templates/EVIDENCE_LOG_TEMPLATE.md). Never edit past entries; correct a mistake by adding a new entry that points to the old one.
- Every citation must be a DOI or URL that you have opened yourself, with DOIs checked against Crossref or DataCite. Mark anything else as [to confirm], and do not invent references, accessions, or numbers.
- Run positive and negative controls with pass levels fixed in advance before reading any primary result.
- Separate coding from verification: the person or process that writes code must not be the one that checks it.
- Never overwrite or delete outputs. Create one new run folder per run, ending in .DONE or .FAILED ([templates/HPC_JOBS.md](templates/HPC_JOBS.md)), and maintain a sha256 manifest for every downloaded file.
- Use public data only. Do not commit private data, sample details, results, host names, local paths, or keys.
- Write in plain English. Do not name or criticise other groups; cite their papers neutrally.
- To update a STATUS.md, append a dated section at the end and keep all earlier text; Git history retains the rest.

## Lessons from earlier attempts

- Set thresholds and sample lists before running analyses, as changes made after seeing results turned several earlier lines into exploratory work.
- Plan ahead for failed negative controls, because a failed negative control sends the work to a descriptive report.
- Check statistical power during study design: with very few genomes, an exact permutation test cannot reach a small p value (nine genomes yield 36 assignments).
- Clones and duplicate samples are common in grapevine datasets; run AM04 before any population analysis.
- Verify that a read run actually belongs to its expected genotype (checking both BioSample and sample name) before using it as evidence.
- Tool installations failed more often than analyses, including TRASH (dependencies), EDTA (a missing database partition and RepeatMasker engine setup), and one data host unreachable from the compute site. Test installations and connectivity on a tiny input first, and name a fallback tool.
- Do not hard-code paths in scripts; keep paths in a local configuration file and use manifests.
- Chains of small addenda made one earlier design hard to follow; maintain a single preregistration per restart and place the final rules inside it.

## Open items for the repository maintainer [to confirm]

- Which projects to run and in what order.
- Whether project 14 and the TE-Lib catalogue should be merged or split.
- Which of the LOX, MLO, PPO, and CBF families belong in project 07.
- Sources for mutation rate and generation time. (The OMArk lineage data now have a recorded source; see data/DOWNLOADS.md and docs/DEFAULTS.md.)
- Whether public reads exist for the chromosome 2 LOH idea (project 13).
- Whether DS11 reads can be exported manually from NGDC (projects 08, 10, 23, and 24).
- The defining question for project 26, and whether project 25 stays a methods survey alongside project 14 and the TE-Lib catalogue.
- Whether PN_T2T is the public coordinate system for projects 23 and 24 [to confirm].

Every [to confirm] item is also listed in the STATUS.md of its project.

A checked list of public download links is in [examples/vitis/data/DOWNLOADS.md](examples/vitis/data/DOWNLOADS.md).

Status addendum, 2026-11-21 (UTC+8): projects 23 to 26 were added at the method level. Defaults for open items are recorded in [examples/vitis/DEFAULTS.md](examples/vitis/DEFAULTS.md), and the four method lines are described in [examples/vitis/METHOD_LINES.md](examples/vitis/METHOD_LINES.md). Sources checked for the projects whose STATUS pages point only to the README are listed in [examples/vitis/SOURCES_CHECKED_20261121.md](examples/vitis/SOURCES_CHECKED_20261121.md). Where this addendum conflicts with an older statement above (for example, the number of projects), this addendum takes precedence.

Status addendum, 2026-12-04 (UTC+8): project 27 was added with a plan and a STATUS page. It is not a method line and is not scored.

## Layout and reading order from 2026-11-21

On 2026-11-21, the grapevine material moved into [examples/vitis/](examples/vitis/), the general templates moved into [templates/](templates/), and a method applicable to any species was added in [framework/](framework/). Links on this page were updated, and plain-text paths such as `projects/NN-.../README.md` now refer to `examples/vitis/projects/NN-.../README.md`. In the Layout table above, the row for `examples/vitis/` reflects the former `docs/` folder: the ranking, index, and not-kept list are in `examples/vitis/`, whereas the preregistration, job, and evidence log templates are in `templates/`.

After reading [README.md](README.md) and this page, take one of two branches:

- For another species (branch A), read [framework/GAP_FRAMEWORK.md](framework/GAP_FRAMEWORK.md) and [framework/EVALUATION_RUBRIC.md](framework/EVALUATION_RUBRIC.md), then follow [framework/SPECIES_TRANSFER_GUIDE.md](framework/SPECIES_TRANSFER_GUIDE.md) using the templates in [templates/](templates/). Without internet access, mark every untested accession and DOI as [to confirm] and write out the queries to be run on a login node, as the guide describes.
- For a grapevine project (branch B), follow "How to start on a grapevine project" in [examples/vitis/README.md](examples/vitis/README.md). Projects 23 to 27 each have a README and a STATUS page and are not scored in RANKING.md; read the 2026-12-15 status note there before starting a high-scoring project, and read [examples/vitis/METHOD_LINES.md](examples/vitis/METHOD_LINES.md) alongside the README and STATUS pages of projects 23 to 26.

Use [examples/vitis/EARLIER_LINES.md](examples/vitis/EARLIER_LINES.md) mainly to trace where a project came from. The map placing projects 01 to 27 across the six dimensions, with suggested merges and downgrades marked [to confirm], is in [examples/vitis/README.md](examples/vitis/README.md).

Navigation update, 2026-12-16 (UTC+8): the working list stands at 30 projects (17 active/gated + 13 archived). Current layers are in [examples/vitis/RANKING.md](examples/vitis/RANKING.md) and [examples/vitis/INDEX.md](examples/vitis/INDEX.md). The dimension table and the status snapshot above remain as historical records. Where they still indicate that a merge or downgrade awaits confirmation, the 2026-12-16 ranking is the later decision.
