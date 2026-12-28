# vitis-open-directions

**vitis-open-directions** is a framework for finding, verifying, and ranking open research questions in a single species using public data alone, with grapevine (*Vitis*) as a complete worked example.

Gap discovery runs through a six-dimension audit: data and resources; genome structure and organelles; variation and mobile elements; population, domestication, and reproductive systems; expression, regulation, and epigenetics; and phenotype, function, and cross-species comparison. Before any analysis starts, each candidate direction passes four checks: auditing existing literature against opened DOIs, confirming public data availability through archive APIs, preregistering hypotheses and controls, and setting explicit stop rules. The grapevine example (`examples/vitis/`) applies this workflow to public assemblies, pangenome graphs, resequencing panels, RNA-seq datasets, and ancient DNA. Every retained direction includes verified accessions and reusable analysis modules, and excluded directions are logged alongside them.

## 2026-12-28 overhaul: 38 projects

The catalogue now contains 38 public-data projects: the 30 original projects, each re-audited against 2025–2026 literature, plus 8 new directions (31–38). Among the 30 audited projects, 9 remain `OPEN`, 14 are `PARTIAL_OVERLAP_REFRAME`, and 7 are `SCOOPED_OR_CROWDED`. Each project is scoped as a self-contained, well-controlled study that can be executed one at a time and written up for Q1 journals. Verify journal targets on individual project pages against current rankings before submission.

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

## Figures

Figures are embedded on individual project pages and collected by project in the [figure gallery](figures/verified_20261224/README.md) ([中文](figures/verified_20261224/README.zh.md)).

![An old vine of the rare wild grape (Vitis vinifera subsp. sylvestris) in the Ketscher Rheininsel nature reserve, Germany.](figures/verified_20261224/P_vitis_sylvestris_wild_grape_cc0.jpg)

*An old vine of the rare wild grape (Vitis vinifera subsp. sylvestris) in the Ketscher Rheininsel nature reserve, Germany.* Photo: AnRo0002, 2014. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File%3A20140606Vitis_vinifera_subsp._sylvestris05.jpg). Licence: CC0; reproduced unchanged.

![Vitis amurensis, the Amur grape.](figures/verified_20261227/PH_vitis_amurensis.jpg)

*Vitis amurensis, the Amur grape.* Photo: Doronenko, 2007. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Vitis_amurensis.jpg). Licence: CC BY 2.5; reproduced unchanged.

## Where things are (layout of 2026-11-21)

| Path | What it holds | Earlier path |
|---|---|---|
| [framework/](framework/) | Six-dimension method ([GAP_FRAMEWORK.md](framework/GAP_FRAMEWORK.md)), scoring rules ([EVALUATION_RUBRIC.md](framework/EVALUATION_RUBRIC.md)), and transfer steps for other species ([SPECIES_TRANSFER_GUIDE.md](framework/SPECIES_TRANSFER_GUIDE.md)), in English and Chinese | new |
| [templates/](templates/) | Blank templates for preregistration, evidence logs, data preparation, cluster jobs, gap audits, and the species intake checklist | `docs/` (the first four) |
| [examples/vitis/](examples/vitis/) | Grapevine worked example containing datasets, analysis steps, 38 projects (30 audited + 8 new), index, ranking, defaults, not-kept list, consistency checks, and a map of the projects onto the six dimensions; start with [examples/vitis/README.md](examples/vitis/README.md) | `data/`, `analyses/`, `projects/`, `docs/`, `CHECK.md` |

Plain-text path references in older pages (such as `docs/RANKING.md` or `data/DOWNLOADS.md`) reflect the previous directory layout. In the current layout, `data/`, `analyses/`, and `projects/` sit under `examples/vitis/`, along with `CHECK.md` and the grapevine-specific pages moved from `docs/`. The four reusable templates (`docs/PREREGISTRATION.md`, `docs/EVIDENCE_LOG_TEMPLATE.md`, `docs/DATA_PREP.md`, and `docs/HPC_JOBS.md`) now live in `templates/`. All Markdown links have been updated to match.

## The grapevine example

The grapevine (*Vitis*) example collects research directions that rely exclusively on public data. Each project page functions as a study roadmap and preregistration plan, pairing a research design with verified public datasets and a command outline. This repository does not ship runnable analysis scripts or a single-step Snakemake/Nextflow pipeline; the cursor-project-kit provides only a preflight gate. [中文](README.zh.md)

This repository serves as the study and data guide for three companion tool catalogues. Software packages and general workflows are documented in those catalogues and linked from here, while this repository specifies the public datasets, analysis sequence, and biological questions for each project.

| Repository | What it holds |
|---|---|
| [vitis-pangenome](https://github.com/Xuzhen-Li/vitis-pangenome) | Grape pangenome methods: assembly, graphs, SVs, and population genomics |
| [gene-structure-annotation](https://github.com/Xuzhen-Li/gene-structure-annotation) | Gene structure annotation tools and workflows |
| [gene-function-annotation](https://github.com/Xuzhen-Li/gene-function-annotation) | Gene function annotation tools and workflows |
| vitis-open-directions (this repository) | Public datasets, shared analysis steps, and ranked projects |

The repository stands at draft v0.3.2 (2026-11-14). Project scores were frozen on 2026-11-14, with later edits recorded on the ranking page; novelty audits and effort estimates remain drafts, and general pages and status tables were last updated on 2026-11-21.

## Ways in

- Browse by project in [`examples/vitis/projects/`](examples/vitis/projects/): each folder lays out the knowledge gap, prior work, research question, hypotheses and criteria, public datasets, analysis steps, manuscript split, failure risks, and SLURM cluster plan.
- Browse by dataset in [`examples/vitis/data/`](examples/vitis/data/): one folder per public dataset covering archive location, file size, licence, download procedure, preprocessing, and QC.
- Browse by analysis step in [`examples/vitis/analyses/`](examples/vitis/analyses/): reusable modules listing tools at their latest release, command templates, outputs, and approximate HPC resource estimates.
- Browse by manuscript in [`examples/vitis/INDEX.md`](examples/vitis/INDEX.md): tracks the analysis modules used by each project and how projects divide into papers.
- Read [`examples/vitis/RANKING.md`](examples/vitis/RANKING.md) for the scores and rationale behind the project order.
- Check [`examples/vitis/NOT_KEPT.md`](examples/vitis/NOT_KEPT.md) for candidate directions that were audited and excluded, along with the published studies that already cover them.
- Fill out [`templates/PREREGISTRATION.md`](templates/PREREGISTRATION.md) before starting any analysis.
- Consult [`templates/DATA_PREP.md`](templates/DATA_PREP.md) and [`templates/HPC_JOBS.md`](templates/HPC_JOBS.md) for shared data conventions and the SLURM job template.
- Review [`examples/vitis/CHECK.md`](examples/vitis/CHECK.md) for link, DOI, accession, and consistency checks.

## Projects

Projects are ordered by the sum of their public-data feasibility, novelty, and effort scores (see docs/RANKING.md). Effort tiers follow the upper bound of each estimate: Quick is 6 weeks or less, Medium is over 6 weeks up to 4 months, and Large exceeds 4 months or includes a high-risk step. In the Origin column, "continued" indicates work initiated earlier and restarted here exclusively from public data under a new preregistration.

| # | Project | Tier | Papers | Origin |
|---|---|---|---|---|
| 01 | [Telomeres and interstitial telomeric repeats across near-complete grape haplotypes](examples/vitis/projects/01-telomere-and-interstitial-telomeric-repeats/) | Quick | 2 | continued |
| 02 | [45S and 5S rDNA arrays in near-complete grape assemblies](examples/vitis/projects/02-rdna-arrays/) | Quick | 1 | continued |
| 03 | [Endogenous florendovirus insertions across grape haplotypes](examples/vitis/projects/03-endogenous-florendoviruses/) | Medium | 1 | new |
| 04 | [Virus discovery across public grape RNA-seq and unmapped reads](examples/vitis/projects/04-virus-discovery-in-public-data/) | Medium | 1 | new |
| 05 | [Gene presence/absence across grape pangenomes under one pipeline](examples/vitis/projects/05-gene-pav-across-pangenomes/) | Medium | 2 | continued |
| 06 | [A genus-wide NLR catalogue with integrated domains and collapse checks](examples/vitis/projects/06-vitis-pan-nlrome/) | Medium | 1 | continued |
| 07 | [Copy number and birth–death of stilbene and aroma gene families (STS, TPS, CCD, LOX)](examples/vitis/projects/07-metabolic-gene-families/) | Medium | 2 | continued |
| 08 | [A harmonised identity table for public grape resequencing panels](examples/vitis/projects/08-harmonised-sample-panel/) | Medium | 1 | continued |
| 09 | [Graph genotyping of the berry colour locus](examples/vitis/projects/09-berry-colour-locus-graph/) | Quick | 1 | new |
| 10 | [Ancestral recombination graphs for hundreds of grape genomes and domestication timing](examples/vitis/projects/10-arg-domestication-timing/) | Large | 2 | continued |
| 11 | [Sequence-to-expression models and plant foundation models evaluated on grape](examples/vitis/projects/11-sequence-to-function-models/) | Large | 1 | new |
| 12 | [Convergent domestication: grape compared with other crops in one pipeline](examples/vitis/projects/12-convergent-domestication-cross-crop/) | Large | 1 | new |
| 13 | [Somatic mutation spectra across grape cultivars, with rates where clone dates are known](examples/vitis/projects/13-somatic-mutation-spectra-across-cultivars/) | Medium | 2 | continued |
| 14 | [TE insertion polymorphisms in cultivated grape from graph genotyping](examples/vitis/projects/14-te-insertion-polymorphisms-cultivated/) | Medium | 2 | continued |
| 15 | [Introgression on a graph pangenome: wild-to-cultivated and hybrid cultivars](examples/vitis/projects/15-graph-introgression/) | Medium | 2 | new |
| 16 | [Inherited and clonal structural variants on a graph: where hemizygous SVs sit and why](examples/vitis/projects/16-graph-sv-load/) | Medium | 1 | continued |
| 17 | [Large inversions: discovery in assemblies, population genotyping and suppressed recombination](examples/vitis/projects/17-large-inversions-in-populations/) | Medium | 1 | continued |
| 18 | [Centromeres of Vitis and Muscadinia, and a check of the chr7 fusion point](examples/vitis/projects/18-vitis-muscadinia-centromeres/) | Medium | 2 | continued |
| 19 | [Cross-species allele-specific expression and cis/trans regulatory divergence](examples/vitis/projects/19-public-rnaseq-on-t2t/) | Medium | 3 | new |
| 20 | [Archaeological grape seeds: graph mapping and low-coverage imputation](examples/vitis/projects/20-ancient-seeds-on-graph/) | Medium | 1 | new |
| 21 | [Meta-analysis of public GWAS, cross-ancestry genomic prediction and SV markers](examples/vitis/projects/21-gwas-meta-and-cross-ancestry-prediction/) | Medium | 3 | new |
| 22 | [Population-level evolution of the sex-determining region (demoted)](examples/vitis/projects/22-sex-region-population-level/) | Medium | 1 | new |
| 23 | [Family parentage and relationship QC on public grape records](examples/vitis/projects/23-family-parentage/STATUS.md) | [to confirm] | [to confirm] | continued |
| 24 | [Pedigree and linkage-disequilibrium recombination maps in grape](examples/vitis/projects/24-recombination-maps/STATUS.md) | [to confirm] | [to confirm] | continued |
| 25 | [Transposable-element annotation methods, library curation and automation](examples/vitis/projects/25-te-annotation-methods/STATUS.md) | [to confirm] | [to confirm] | continued |
| 26 | [Grapevine mitochondrial genomes, nuclear mitochondrial insertions and heteroplasmy](examples/vitis/projects/26-mitochondrial-genomes/STATUS.md) | [to confirm] | [to confirm] | new |
| 27 | [Model-based analysis of transposable elements and tandem repeats across Vitaceae reference genomes](examples/vitis/projects/27-model-based-te-and-tandem-repeats/STATUS.md) | [to confirm] | [to confirm] | new |
| 28 | [Inclusion rules and versioned panels for public high-quality Vitaceae genomes](examples/vitis/projects/28-hq-genome-inclusion-panels/) | Tier 0, not scored | 1 | new |
| 29 | [Concordance of republished assemblies of the same grape genotype](examples/vitis/projects/29-assembly-republish-concordance/) | Tier 1, not scored | 1 | new |
| 30 | [Haplotype structure of known resistance loci in chromosome-level grape hybrid rootstocks](examples/vitis/projects/30-rootstock-resistance-haplotypes/) | Tier 1, not scored | 1 | new |
| 31 | [Genome-wide short tandem repeat variation in grapevine: mutation spectra, population structure and allele-specific effects](examples/vitis/projects/31-vitis-str-variation/) | New direction, not scored | 1 | new |
| 32 | [De novo gene birth and turnover across the genus Vitis](examples/vitis/projects/32-vitis-de-novo-genes/) | New direction, not scored | 1 | new |
| 33 | [Cell-type-resolved evolutionary constraint in grapevine](examples/vitis/projects/33-vitis-celltype-constraint/) | New direction, not scored | 1 | new |
| 34 | [Sequence-resolved copy-number haplotypes of duplicated grape genes](examples/vitis/projects/34-vitis-paralog-resolved-cnv/) | New direction, not scored | 1 | new |
| 35 | [Allelic and ectopic gene conversion in grapevine genomes](examples/vitis/projects/35-vitis-gene-conversion/) | New direction, not scored | 1 | new |
| 36 | [Context-dependent mutation spectra and methylation-associated mutagenesis in grapevine](examples/vitis/projects/36-vitis-mutation-spectra/) | New direction, not scored | 1 | new |
| 37 | [Protein-structure-aware constraint on coding variation in grapevine](examples/vitis/projects/37-vitis-structural-constraint/) | New direction, not scored | 1 | new |
| 38 | [Retention and domestication of ancient triplication-derived genes across Vitaceae](examples/vitis/projects/38-vitaceae-paleologs/) | New direction, not scored | 1 | new |

## Scope

All projects draw exclusively from public archives, including INSDC (NCBI, ENA, DDBJ), NGDC, GEO, Zenodo, figshare, and similar repositories. No unpublished data or results are included, and planned figures state hypotheses and evaluation criteria only. Organelle genomes, TE library construction, and population recombination maps are scoped at the method level in projects 23 to 26 (see docs/METHOD_LINES.md); project 10 uses published linkage maps or treats LD-based rates strictly as an external input.

Items marked [待确认] have not yet been verified.

## Licence

Text and tables are released under [CC BY 4.0](LICENSE). Datasets retain the licences stated in each data module.

First-time readers should start with [START_HERE.md](START_HERE.md) for project statuses, a suggested restart order, and the working rules. [中文](START_HERE.zh.md)

Status addendum, 2026-11-21 (UTC+8): Projects 23 to 26 were added at the method level and appear in the table above. They cover parentage QC, recombination maps, TE annotation methods, and mitochondrial genomes, matching the scope lines noted above; see [examples/vitis/METHOD_LINES.md](examples/vitis/METHOD_LINES.md). Defaults for open items are listed in [examples/vitis/DEFAULTS.md](examples/vitis/DEFAULTS.md), and the 2026-11-21 status of every project is recorded in [START_HERE.md](START_HERE.md). Ranking-page scores remain unchanged, and projects 23 to 26 have not been scored.

Status addendum, 2026-12-04 (UTC+8): Project 27 (model-based TE and tandem repeats across Vitaceae) was added with a project plan and a STATUS page and appears in the table above; it is not scored on the ranking page.

Navigation update, 2026-12-16 (UTC+8): The working list holds 30 projects (17 active/gated + 13 archived), with current layers maintained in [examples/vitis/RANKING.md](examples/vitis/RANKING.md) and [examples/vitis/INDEX.md](examples/vitis/INDEX.md). The dimension table and the status snapshot above remain as a historical record; where they still state that a merge or downgrade awaits confirmation, the 2026-12-16 ranking takes precedence.
