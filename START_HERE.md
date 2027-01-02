# Start here

This guide orients any researcher, maintainer, or model picking up this repository. [中文](START_HERE.zh.md)

Project figures sit near the top of each project page, and the [figure gallery](figures/verified_20261224/README.md) indexes the full set by project with sources and licences.

![Tier map of the 30 public-data projects: 17 active or gated and 13 archived.](figures/diagrams_20261227/vod_30_projects_tier_map.png)

*The 30 public-data projects in four layers: Tier 0 data base (2), Tier 1 priority line (8), Tier 2 gated (7), and archived or closed (13). Layers follow [examples/vitis/RANKING.md](examples/vitis/RANKING.md).* Original schematic diagram for this repository.

This repository holds grapevine (*Vitis*) genomics projects built exclusively on public data. Each project serves as a study roadmap and preregistration plan, pairing a research design with verified public datasets and a command outline. It does not ship runnable analysis scripts, a single-step Snakemake/Nextflow workflow, or completed results. Several projects restart earlier attempts that halted before producing a confirmed result; this page tracks where each line stands, where to start, and which rules govern new runs.

Status snapshot as of 2026-11-21 (UTC+8). Items marked [to confirm] remain unverified, matching the older [待确认] tag still present in some files.

## 2026-12-28 overhaul: 38 projects

The catalogue now contains 38 public-data projects: the 30 original projects, each re-audited against 2025–2026 literature, plus 8 new directions (31–38). Among the 30 audited projects, 9 remain `OPEN`, 14 are `PARTIAL_OVERLAP_REFRAME`, and 7 are `SCOOPED_OR_CROWDED`. Each project is scoped as a self-contained, well-controlled study that can be run one at a time and written up for Q1 journals. Verify journal targets on individual project pages against current rankings before submission.

### Recommended execution order

1. Base layers: start with [28 assembly panels](examples/vitis/projects/28-hq-genome-inclusion-panels/README.md) and [08 sample panels](examples/vitis/projects/08-harmonised-sample-panel/README.md), then run [23 parentage](examples/vitis/projects/23-family-parentage/README.md), [24 recombination maps](examples/vitis/projects/24-recombination-maps/README.md), and [25 TE library](examples/vitis/projects/25-te-annotation-methods/README.md).
2. Priority new directions: [31 STR variation](examples/vitis/projects/31-vitis-str-variation/README.md), [32 de novo genes](examples/vitis/projects/32-vitis-de-novo-genes/README.md), [33 cell-type constraint](examples/vitis/projects/33-vitis-celltype-constraint/README.md), [34 paralog-resolved CNV](examples/vitis/projects/34-vitis-paralog-resolved-cnv/README.md), and [35 gene conversion](examples/vitis/projects/35-vitis-gene-conversion/README.md). Start with 31, which has a long-read truth set; run 32 after 05, and 35 after 24.
3. Reframed core studies: [05](examples/vitis/projects/05-gene-pav-across-pangenomes/README.md)+[29](examples/vitis/projects/29-assembly-republish-concordance/README.md) PAV error audit, [13 somatic mutation](examples/vitis/projects/13-somatic-mutation-spectra-across-cultivars/README.md), [17](examples/vitis/projects/17-large-inversions-in-populations/README.md)+[10](examples/vitis/projects/10-arg-domestication-timing/README.md) inversions, [18](examples/vitis/projects/18-vitis-muscadinia-centromeres/README.md)+[01](examples/vitis/projects/01-telomere-and-interstitial-telomeric-repeats/README.md)+[02](examples/vitis/projects/02-rdna-arrays/README.md) repeat DNA, [16 SV load](examples/vitis/projects/16-graph-sv-load/README.md), and [20 ancient DNA](examples/vitis/projects/20-ancient-seeds-on-graph/README.md).
4. Secondary new directions: [36 mutation spectra](examples/vitis/projects/36-vitis-mutation-spectra/README.md), [37 structural constraint](examples/vitis/projects/37-vitis-structural-constraint/README.md), and [38 paleologs](examples/vitis/projects/38-vitaceae-paleologs/README.md).

### Running a project in Cursor

1. Open the project `README.md` and check the latest entry in `STATUS.md` to confirm current scope and status.
2. Copy the [cursor-project-kit](templates/cursor-project-kit/README.md) into a clean working directory. Projects 31–38 ship with pre-filled `manifest.yaml`, `gates.yaml`, and `stop_rules.yaml`.
3. Lock the preregistration and gate thresholds, then run `00_preflight.sh` on a one-chromosome pilot before scaling up.
4. Advance step by step only after the preflight gate passes.

Population analyses stratify samples into three panels: `panel_dedup_clone`, `panel_unrelated_2nd` (KING kinship < 0.0884), and `panel_single_callset`. Never merge the MAF-filtered PRJEB123002 call set with re-called WGS data. Checked sources are logged in [SOURCES_CHECKED_20261228.tsv](docs/SOURCES_CHECKED_20261228.tsv), and companion repositories are documented in [CROSS_REPO_INTEGRATION.md](docs/CROSS_REPO_INTEGRATION.md).

**Status on 2027-01-02.** The last column gives the current status. Of the 38 projects, 26 are open, 11 are closed and 1 is paused. Open (26): 01, 02 and 10 are reopened, because the 2026-12-28 audit classed them OPEN; 31 is open but partly scooped; the others are open, and those classed PARTIAL_OVERLAP_REFRAME stay on their reframed plan. Closed (11): 04, 07, 09, 15, 21 and 22 stay closed, and 09 is kept as a teaching example; 06 is closed as scooped; 11, 12, 20 and 26 stay closed and can restart only after they are reframed. Paused (1): 18, because TRASH could not be installed. The novelty audit of projects 31–38 is in [examples/vitis/NOVELTY_AUDIT_31_38_20270102.md](examples/vitis/NOVELTY_AUDIT_31_38_20270102.md). Earlier dated notes below are kept as records.

### Catalogue

| # | Project | 2026-12-28 class | Status on 2027-01-02 |
|---|---|---|---|
| 01 | [Telomeres and interstitial telomeric repeats across near-complete grape haplotypes](examples/vitis/projects/01-telomere-and-interstitial-telomeric-repeats/README.md) | OPEN | Reopened |
| 02 | [45S and 5S rDNA arrays in near-complete grape assemblies](examples/vitis/projects/02-rdna-arrays/README.md) | OPEN | Reopened |
| 03 | [Endogenous florendovirus insertions across grape haplotypes](examples/vitis/projects/03-endogenous-florendoviruses/README.md) | OPEN | Open |
| 04 | [Virus discovery across public grape RNA-seq and unmapped reads](examples/vitis/projects/04-virus-discovery-in-public-data/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) | Closed |
| 05 | [Gene presence/absence across grape pangenomes under one pipeline](examples/vitis/projects/05-gene-pav-across-pangenomes/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 06 | [A genus-wide NLR catalogue with integrated domains and collapse checks](examples/vitis/projects/06-vitis-pan-nlrome/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) | Closed / scooped |
| 07 | [Copy number and birth–death of stilbene and aroma gene families (STS, TPS, CCD, LOX)](examples/vitis/projects/07-metabolic-gene-families/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) | Closed |
| 08 | [A harmonised identity table for public grape resequencing panels](examples/vitis/projects/08-harmonised-sample-panel/README.md) | OPEN | Open |
| 09 | [Graph genotyping of the berry colour locus](examples/vitis/projects/09-berry-colour-locus-graph/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) | Closed; teaching example |
| 10 | [Ancestral recombination graphs for hundreds of grape genomes and domestication timing](examples/vitis/projects/10-arg-domestication-timing/README.md) | OPEN | Reopened |
| 11 | [Sequence-to-expression models and plant foundation models evaluated on grape](examples/vitis/projects/11-sequence-to-function-models/README.md) | PARTIAL_OVERLAP_REFRAME | Closed; restart only after reframing |
| 12 | [Convergent domestication: grape compared with other crops in one pipeline](examples/vitis/projects/12-convergent-domestication-cross-crop/README.md) | PARTIAL_OVERLAP_REFRAME | Closed; restart only after reframing |
| 13 | [Somatic mutation spectra across grape cultivars, with rates where clone dates are known](examples/vitis/projects/13-somatic-mutation-spectra-across-cultivars/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 14 | [TE insertion polymorphisms in cultivated grape from graph genotyping](examples/vitis/projects/14-te-insertion-polymorphisms-cultivated/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 15 | [Introgression on a graph pangenome: wild-to-cultivated and hybrid cultivars](examples/vitis/projects/15-graph-introgression/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) | Closed |
| 16 | [Inherited and clonal structural variants on a graph: where hemizygous SVs sit and why](examples/vitis/projects/16-graph-sv-load/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 17 | [Large inversions: discovery in assemblies, population genotyping and suppressed recombination](examples/vitis/projects/17-large-inversions-in-populations/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 18 | [Centromeres of Vitis and Muscadinia, and a check of the chr7 fusion point](examples/vitis/projects/18-vitis-muscadinia-centromeres/README.md) | PARTIAL_OVERLAP_REFRAME | Paused |
| 19 | [Cross-species allele-specific expression and cis/trans regulatory divergence](examples/vitis/projects/19-public-rnaseq-on-t2t/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 20 | [Archaeological grape seeds: graph mapping and low-coverage imputation](examples/vitis/projects/20-ancient-seeds-on-graph/README.md) | PARTIAL_OVERLAP_REFRAME | Closed; restart only after reframing |
| 21 | [Meta-analysis of public GWAS, cross-ancestry genomic prediction and SV markers](examples/vitis/projects/21-gwas-meta-and-cross-ancestry-prediction/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) | Closed |
| 22 | [Population-level evolution of the sex-determining region (demoted)](examples/vitis/projects/22-sex-region-population-level/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) | Closed |
| 23 | [Family parentage and relationship QC on public grape records](examples/vitis/projects/23-family-parentage/README.md) | OPEN | Open |
| 24 | [Pedigree and linkage-disequilibrium recombination maps in grape](examples/vitis/projects/24-recombination-maps/README.md) | OPEN | Open |
| 25 | [Transposable-element annotation methods, library curation and automation](examples/vitis/projects/25-te-annotation-methods/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 26 | [Grapevine mitochondrial genomes, nuclear mitochondrial insertions and heteroplasmy](examples/vitis/projects/26-mitochondrial-genomes/README.md) | PARTIAL_OVERLAP_REFRAME | Closed; restart only after reframing |
| 27 | [Model-based analysis of transposable elements and tandem repeats across Vitaceae reference genomes](examples/vitis/projects/27-model-based-te-and-tandem-repeats/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 28 | [Inclusion rules and versioned panels for public high-quality Vitaceae genomes](examples/vitis/projects/28-hq-genome-inclusion-panels/README.md) | OPEN | Open |
| 29 | [Concordance of republished assemblies of the same grape genotype](examples/vitis/projects/29-assembly-republish-concordance/README.md) | OPEN | Open |
| 30 | [Haplotype structure of known resistance loci in chromosome-level grape hybrid rootstocks](examples/vitis/projects/30-rootstock-resistance-haplotypes/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 31 | [Genome-wide short tandem repeat variation in grapevine: mutation spectra, population structure and allele-specific effects](examples/vitis/projects/31-vitis-str-variation/README.md) | NEW | Open; partly scooped |
| 32 | [De novo gene birth and turnover across the genus Vitis](examples/vitis/projects/32-vitis-de-novo-genes/README.md) | NEW | Open |
| 33 | [Cell-type-resolved evolutionary constraint in grapevine](examples/vitis/projects/33-vitis-celltype-constraint/README.md) | NEW | Open |
| 34 | [Sequence-resolved copy-number haplotypes of duplicated grape genes](examples/vitis/projects/34-vitis-paralog-resolved-cnv/README.md) | NEW | Open |
| 35 | [Allelic and ectopic gene conversion in grapevine genomes](examples/vitis/projects/35-vitis-gene-conversion/README.md) | NEW | Open |
| 36 | [Context-dependent mutation spectra and methylation-associated mutagenesis in grapevine](examples/vitis/projects/36-vitis-mutation-spectra/README.md) | NEW | Open |
| 37 | [Protein-structure-aware constraint on coding variation in grapevine](examples/vitis/projects/37-vitis-structural-constraint/README.md) | NEW | Open |
| 38 | [Retention and domestication of ancient triplication-derived genes across Vitaceae](examples/vitis/projects/38-vitaceae-paleologs/README.md) | NEW | Open |

## Read in this order

1. Read [README.md](README.md) for repository scope and how projects are ranked.
2. Read this page for the status snapshot, restart order, working rules, and lessons from earlier runs.
3. Read [examples/vitis/EARLIER_LINES.md](examples/vitis/EARLIER_LINES.md) to see how earlier work maps onto the current project folders.
4. Open your target project folder: read `projects/NN-.../README.md` for the study plan, then `projects/NN-.../STATUS.md` for its current state and next actions.
5. Inspect the modules that project calls under [examples/vitis/data/](examples/vitis/data/) for public datasets and [examples/vitis/analyses/](examples/vitis/analyses/) for tools, commands, and compute estimates.
6. Review [templates/PREREGISTRATION.md](templates/PREREGISTRATION.md), [templates/EVIDENCE_LOG_TEMPLATE.md](templates/EVIDENCE_LOG_TEMPLATE.md), [templates/HPC_JOBS.md](templates/HPC_JOBS.md), and [templates/DATA_PREP.md](templates/DATA_PREP.md).
7. Check [examples/vitis/RANKING.md](examples/vitis/RANKING.md) and [examples/vitis/NOT_KEPT.md](examples/vitis/NOT_KEPT.md) for the scoring rationale and excluded directions.

## Layout

| Folder | What it holds |
|---|---|
| [examples/vitis/data/](examples/vitis/data/) | DS01 to DS23, one public dataset per folder with accessions, file size, licence, download steps, and QC |
| [examples/vitis/analyses/](examples/vitis/analyses/) | AM01 to AM26, reusable analysis modules with tools, command templates, outputs, and rough compute estimates |
| [examples/vitis/projects/](examples/vitis/projects/) | 38 projects (30 audited + 8 new), each with a README for the study plan and a STATUS file for its current state |
| [examples/vitis/](examples/vitis/) | Project ranking, index, preregistration template, job template, evidence log template, and not-kept list |

## Status of the projects

Status labels fall into four states: **Not started** marks a plan only; **Plan fixed** marks an earlier detailed design with no confirmed result; **Partly run** marks an earlier attempt that ran in part and cannot be resumed directly, so it must restart as a new study; and **Paused** marks work blocked by a technical issue.

| # | Project | Status | One-line state |
|---|---|---|---|
| 01 | [Telomeres and ITS](examples/vitis/projects/01-telomere-and-interstitial-telomeric-repeats/STATUS.md) | Partly run | Earlier scan closed as descriptive after its decoy control failed; restart as a new study |
| 02 | [rDNA arrays](examples/vitis/projects/02-rdna-arrays/STATUS.md) | Partly run | Only metadata and part of a merge step ran; start with the descriptive closed/open catalogue |
| 03 | [Florendovirus insertions](examples/vitis/projects/03-endogenous-florendoviruses/STATUS.md) | Not started | Plan ready; run a pilot on two assemblies first |
| 04 | [Virus discovery in RNA-seq](examples/vitis/projects/04-virus-discovery-in-public-data/STATUS.md) | Not started | Plan ready; define index-hopping controls first |
| 05 | [Gene PAV audit](examples/vitis/projects/05-gene-pav-across-pangenomes/STATUS.md) | Plan fixed | Full design written, tools only partly installed, no output yet; keep one preregistration |
| 06 | [NLR catalogue](examples/vitis/projects/06-vitis-pan-nlrome/STATUS.md) | Plan fixed | Design written; count technical-replicate pairs first |
| 07 | [STS, TPS, CCD, LOX families](examples/vitis/projects/07-metabolic-gene-families/STATUS.md) | Partly run | Earlier STS test lacked statistical power and the aroma draft is paused; restart on public haplotypes |
| 08 | [Harmonised sample table](examples/vitis/projects/08-harmonised-sample-panel/STATUS.md) | Partly run | Identity pipeline designed, but the formal run did not finish; rebuild on public panels |
| 09 | [Berry colour locus graph](examples/vitis/projects/09-berry-colour-locus-graph/STATUS.md) | Not started | Quick project; locate the locus and build a local graph |
| 10 | [ARG and domestication timing](examples/vitis/projects/10-arg-domestication-timing/STATUS.md) | Partly run | Calibration could not support direct dating; write the calibration plan first, with a methods paper as fallback |
| 11 | [Sequence-to-expression models](examples/vitis/projects/11-sequence-to-function-models/STATUS.md) | Not started | Requires the project 19 tables and a GPU |
| 12 | [Cross-crop convergence](examples/vitis/projects/12-convergent-domestication-cross-crop/STATUS.md) | Not started | Choose the comparison crops and null model first |
| 13 | [Somatic mutation spectra](examples/vitis/projects/13-somatic-mutation-spectra-across-cultivars/STATUS.md) | Not started | Prepare the clone list and masks first; one chromosome 2 LOH idea is parked |
| 14 | [TE insertion polymorphisms](examples/vitis/projects/14-te-insertion-polymorphisms-cultivated/STATUS.md) | Plan fixed | Design and controls written, no output after annotation tooling failed; settle the split with TE-Lib |
| 15 | [Graph introgression](examples/vitis/projects/15-graph-introgression/STATUS.md) | Not started | Select donor panels first |
| 16 | [Graph SVs, inherited and clonal](examples/vitis/projects/16-graph-sv-load/STATUS.md) | Not started | Combines graph genotyping with the trio; the ROH and load line is folded into AM12 |
| 17 | [Large inversions](examples/vitis/projects/17-large-inversions-in-populations/STATUS.md) | Partly run | Spanning-read test designed, but the code failed verification; requires the project 08 sample pool |
| 18 | [Centromeres](examples/vitis/projects/18-vitis-muscadinia-centromeres/STATUS.md) | Paused | TRASH was never installed and the ChIP download remains incomplete |
| 19 | [Public RNA-seq on T2T](examples/vitis/projects/19-public-rnaseq-on-t2t/STATUS.md) | Not started | Reframed on 2026-12-28 as cross-species allele-specific expression; the earlier QTL plan is retired |
| 20 | [Ancient seeds on a graph](examples/vitis/projects/20-ancient-seeds-on-graph/STATUS.md) | Not started | Verify raw reads accession by accession first |
| 21 | [GWAS meta-analysis](examples/vitis/projects/21-gwas-meta-and-cross-ancestry-prediction/STATUS.md) | Not started | Inventory only; stop if the data are not public |
| 22 | [Sex region](examples/vitis/projects/22-sex-region-population-level/STATUS.md) | Not started | Demoted; check the sex records first |
| 23 | [Family parentage and relationship QC](examples/vitis/projects/23-family-parentage/STATUS.md) | Plan fixed | Design written but not run; restricted to public records, excluding private families, with the DS18 trio as positive control |
| 24 | [Pedigree and LD recombination maps](examples/vitis/projects/24-recombination-maps/STATUS.md) | Plan fixed | Design written but not run; keeps pedigree and LD-based rates separate, using published maps and public panels |
| 25 | [TE annotation methods, curation and automation](examples/vitis/projects/25-te-annotation-methods/STATUS.md) | Plan fixed | Methods survey outline written, with no manuscript in this repository; default split with project 14 and TE-Lib logged in docs/DEFAULTS.md |
| 26 | [Mitochondrial genomes, NUMTs and heteroplasmy](examples/vitis/projects/26-mitochondrial-genomes/STATUS.md) | Not started | Starting design and public inputs listed, while the core question remains open |
| 27 | [Model-based TE and tandem repeats](examples/vitis/projects/27-model-based-te-and-tandem-repeats/STATUS.md) | Not started | Plan written but not run; the 157-assembly table and literature files sit in the project folder, while preregistration remains unfilled |

## Suggested restart order

> The 2026-12-28 execution order above supersedes this earlier sequence.

This earlier sequence reflects project rankings and module dependencies rather than a fixed schedule, and maintainers may adjust it as needed.

1. Lay the groundwork with AM01 (checksummed downloads) and AM05 (assembly QC) on DS01, DS02, DS03, and DS16, which feed projects 01, 02, 03, 05, 06, 07, 14, 17, and 18.
2. Run the light, assembly-only projects next: execute 01, 02, and 18 together (sharing AM10 and the chromosome 7 fusion check), followed by 03.
3. Move to annotation and pangenome work: pair 05 with 06 (one paper, two sections), then run 07 and 14.
4. Build the harmonised sample table in project 08, since downstream population projects depend on its clone-free panel; process metadata and small panels before pulling the largest archives.
5. Run the projects that depend on the sample table: start with 09 (quick), then 17, 15, 16, and 13.
6. Defer the larger or higher-risk lines: 10 (calibrate first), 19 followed by 11, 12, 20, 21 (inventory first), and 22 (demoted).
7. For the method-level lines added on 2026-11-21, run 23 before 24 (using public records first), draft 25 in parallel from published sources, and lock down the core question for 26 before starting.

## Working rules

- Define analysis criteria before looking at any outputs. Complete [templates/PREREGISTRATION.md](templates/PREREGISTRATION.md) and commit it with a date before launching a run. Every restart requires a fresh preregistration; criteria from earlier attempts are reference only.
- Treat any adjustment made after viewing results as post-hoc. Log it explicitly as post-hoc and classify the resulting output as exploratory.
- Maintain an append-only evidence log for each project using [templates/EVIDENCE_LOG_TEMPLATE.md](templates/EVIDENCE_LOG_TEMPLATE.md). Never overwrite past entries; fix errors by appending a new entry that cites the old one.
- Every citation must be a DOI or URL you have opened directly, with DOIs verified against Crossref or DataCite. Tag anything unverified as [to confirm], and never invent references, accessions, or numbers.
- Run positive and negative controls with preset pass thresholds before inspecting any primary result.
- Separate implementation from verification: the person or process writing code must not be the one auditing it.
- Never overwrite or delete outputs. Write each run into a fresh directory ending in .DONE or .FAILED ([templates/HPC_JOBS.md](templates/HPC_JOBS.md)), and keep a sha256 manifest for every downloaded file.
- Use public data only. Never commit private datasets, sample details, unpublished results, host names, local paths, or keys.
- Write in plain English. Cite other groups' work neutrally without naming or criticising labs.
- When updating a STATUS.md file, append a dated entry at the bottom and leave prior text untouched; Git history tracks the rest.

## Lessons from earlier attempts

- Lock thresholds and sample lists before running analyses; post-hoc tweaks forced several earlier lines into exploratory status.
- Decide in advance how to handle failed negative controls, since a failed control downgrades a study to a descriptive report.
- Check statistical power during study design: with very few genomes, an exact permutation test cannot achieve small p values (nine genomes give only 36 assignments).
- Clones and duplicate accessions are widespread in grapevine cohorts; run AM04 before any population analysis.
- Confirm that each sequencing run matches its expected genotype (checking both BioSample and sample name) before treating it as evidence.
- Tooling failed more often than biological analyses, including TRASH (dependency issues), EDTA (a missing database partition and RepeatMasker engine setup), and a data host unreachable from the compute cluster. Test installations and network access on a small pilot input first, and specify a fallback tool.
- Avoid hard-coded paths in scripts; store paths in a local config file and drive inputs from manifests.
- Chains of small addenda made an earlier design difficult to track; keep one preregistration per restart and record all final rules inside it.

## Open items for the repository maintainer [to confirm]

- Which projects to run and in what order.
- Whether to merge or split project 14 and the TE-Lib catalogue.
- Which of the LOX, MLO, PPO, and CBF gene families belong in project 07.
- Sources for mutation rate and generation time. (The OMArk lineage data now have a verified source; see data/DOWNLOADS.md and docs/DEFAULTS.md.)
- Whether public reads exist for the chromosome 2 LOH idea (project 13).
- Whether DS11 reads can be exported manually from NGDC (projects 08, 10, 23, and 24).
- The core research question for project 26, and whether project 25 remains a methods survey alongside project 14 and the TE-Lib catalogue.
- Whether PN_T2T serves as the public coordinate system for projects 23 and 24 [to confirm].

Every [to confirm] item is also tracked in its project's STATUS.md.

A verified list of public download links lives in [examples/vitis/data/DOWNLOADS.md](examples/vitis/data/DOWNLOADS.md).

Status addendum, 2026-11-21 (UTC+8): projects 23 to 26 were added at the method level. Defaults for open items are logged in [examples/vitis/DEFAULTS.md](examples/vitis/DEFAULTS.md), and the four method lines are documented in [examples/vitis/METHOD_LINES.md](examples/vitis/METHOD_LINES.md). Sources checked for projects whose STATUS pages point only to the README are listed in [examples/vitis/SOURCES_CHECKED_20261121.md](examples/vitis/SOURCES_CHECKED_20261121.md). Where this addendum conflicts with an earlier statement above (such as project counts), this addendum takes precedence.

Status addendum, 2026-12-04 (UTC+8): project 27 was added with a project plan and a STATUS page. It is not a method line and is not scored.

## Layout and reading order from 2026-11-21

On 2026-11-21, grapevine files moved into [examples/vitis/](examples/vitis/), shared templates moved into [templates/](templates/), and a species-agnostic framework was added under [framework/](framework/). Links on this page have been updated, and plain-text paths such as `projects/NN-.../README.md` now map to `examples/vitis/projects/NN-.../README.md`. In the Layout table above, the `examples/vitis/` row reflects the former `docs/` directory: the ranking, index, and not-kept list sit in `examples/vitis/`, while the preregistration, job, and evidence log templates live in `templates/`.

After reading [README.md](README.md) and this page, choose one of two tracks:

- For another species (branch A), read [framework/GAP_FRAMEWORK.md](framework/GAP_FRAMEWORK.md) and [framework/EVALUATION_RUBRIC.md](framework/EVALUATION_RUBRIC.md), then follow [framework/SPECIES_TRANSFER_GUIDE.md](framework/SPECIES_TRANSFER_GUIDE.md) using the templates in [templates/](templates/). If working offline, mark every untested accession and DOI as [to confirm] and write out the queries to execute on a login node, as outlined in the guide.
- For a grapevine project (branch B), follow "How to start on a grapevine project" in [examples/vitis/README.md](examples/vitis/README.md). Projects 23 to 27 each include a README and a STATUS page and are not scored in RANKING.md; read the 2026-12-15 status note there before launching a high-scoring project, and consult [examples/vitis/METHOD_LINES.md](examples/vitis/METHOD_LINES.md) alongside the README and STATUS pages of projects 23 to 26.

Consult [examples/vitis/EARLIER_LINES.md](examples/vitis/EARLIER_LINES.md) primarily to trace project lineage. The map placing projects 01 to 27 across the six dimensions, with proposed merges and downgrades marked [to confirm], is in [examples/vitis/README.md](examples/vitis/README.md).

Navigation update, 2026-12-16 (UTC+8): the working list stands at 30 projects (17 active/gated + 13 archived). Current layers are maintained in [examples/vitis/RANKING.md](examples/vitis/RANKING.md) and [examples/vitis/INDEX.md](examples/vitis/INDEX.md). The dimension table and the status snapshot above remain as historical records. Where they still indicate that a merge or downgrade awaits confirmation, the 2026-12-16 ranking takes precedence.
