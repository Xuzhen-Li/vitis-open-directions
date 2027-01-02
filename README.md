# vitis-open-directions

English | [中文](README.zh.md)


Hands-on, week-1 steps for each project are in the [handbooks](handbooks/README.md). Start with [getting started](handbooks/GETTING_STARTED.md) for the environment and for choosing a project. Day-1 inputs and stuck points are also collected in the [first-day companion](handbooks/FIRST_DAY_COMPANION.md).
This repository lists 38 grapevine (*Vitis*) genomics research projects that use public data only. Each project page gives the question, the public datasets with verified accessions, the analysis steps, the planned figures and the rules for stopping. The same method can be applied to other species; the steps are in [framework/SPECIES_TRANSFER_GUIDE.md](framework/SPECIES_TRANSFER_GUIDE.md).

The repository holds plans, not results. It does not ship analysis scripts or a Snakemake/Nextflow pipeline. The [cursor-project-kit](templates/cursor-project-kit/README.md) only checks that a project is locked and passes its preflight gate.

## Start here

1. Pick a project from the [catalogue](#catalogue) below, or follow the [recommended order](#recommended-order).
2. Open the project `README.md` and read the latest entry in its `STATUS.md`.
3. Copy [templates/cursor-project-kit/](templates/cursor-project-kit/README.md) into a clean working directory. Projects 31 to 38 already have `manifest.yaml`, `gates.yaml` and `stop_rules.yaml` filled in.
4. Lock the preregistration and the gate thresholds, then run `00_preflight.sh` on a one-chromosome pilot.
5. Go on one step at a time, only after the preflight gate passes.

Publication specs for the eight priority projects (28, 08, 31, 25+27, 05+29, 17, 14, 34) are in [docs/publication-specs/](docs/publication-specs/README.md). They set out the expected results, the manuscript outline, the main figures and a task list.

Population analyses split samples into three panels: `panel_dedup_clone`, `panel_unrelated_2nd` (KING kinship < 0.0884) and `panel_single_callset`. Do not merge the MAF-filtered PRJEB123002 call set with re-called WGS data.

## Status of the 38 projects (2026-12-28)

The 30 original projects were re-checked against 2025 and 2026 literature, and 8 new directions (31 to 38) were added. Of the 30, 9 are `OPEN`, 14 are `PARTIAL_OVERLAP_REFRAME` and 7 are `SCOOPED_OR_CROWDED`. Each project is scoped as one self-contained study that can be run on its own.

### Recommended order

1. Base layers: start with [28 assembly panels](examples/vitis/projects/28-hq-genome-inclusion-panels/README.md) and [08 sample panels](examples/vitis/projects/08-harmonised-sample-panel/README.md), then run [23 parentage](examples/vitis/projects/23-family-parentage/README.md), [24 recombination maps](examples/vitis/projects/24-recombination-maps/README.md), and [25 TE library](examples/vitis/projects/25-te-annotation-methods/README.md).
2. Priority new directions: [31 STR variation](examples/vitis/projects/31-vitis-str-variation/README.md), [32 de novo genes](examples/vitis/projects/32-vitis-de-novo-genes/README.md), [33 cell-type constraint](examples/vitis/projects/33-vitis-celltype-constraint/README.md), [34 paralog-resolved CNV](examples/vitis/projects/34-vitis-paralog-resolved-cnv/README.md), and [35 gene conversion](examples/vitis/projects/35-vitis-gene-conversion/README.md). Start with 31, which has a long-read truth set; run 32 after 05, and 35 after 24.
3. Reframed core studies: [05](examples/vitis/projects/05-gene-pav-across-pangenomes/README.md)+[29](examples/vitis/projects/29-assembly-republish-concordance/README.md) PAV error audit, [13 somatic mutation](examples/vitis/projects/13-somatic-mutation-spectra-across-cultivars/README.md), [17](examples/vitis/projects/17-large-inversions-in-populations/README.md)+[10](examples/vitis/projects/10-arg-domestication-timing/README.md) inversions, [18](examples/vitis/projects/18-vitis-muscadinia-centromeres/README.md)+[01](examples/vitis/projects/01-telomere-and-interstitial-telomeric-repeats/README.md)+[02](examples/vitis/projects/02-rdna-arrays/README.md) repeat DNA, [16 SV load](examples/vitis/projects/16-graph-sv-load/README.md), and [20 ancient DNA](examples/vitis/projects/20-ancient-seeds-on-graph/README.md).
4. Secondary new directions: [36 mutation spectra](examples/vitis/projects/36-vitis-mutation-spectra/README.md), [37 structural constraint](examples/vitis/projects/37-vitis-structural-constraint/README.md), and [38 paleologs](examples/vitis/projects/38-vitaceae-paleologs/README.md).

**Status on 2027-01-02.** The last column gives the current status. Of the 38 projects, 26 are open, 11 are closed and 1 is paused. Open (26): 01, 02 and 10 are reopened, because the 2026-12-28 audit classed them OPEN; 31 is open but partly scooped; the others are open, and those classed PARTIAL_OVERLAP_REFRAME stay on their reframed plan. Closed (11): 04, 07, 09, 15, 21 and 22 stay closed, and 09 is kept as a teaching example; 06 is closed as scooped; 11, 12, 20 and 26 stay closed and can restart only after they are reframed. Paused (1): 18, because TRASH could not be installed. The novelty audit of projects 31–38 is in [examples/vitis/NOVELTY_AUDIT_31_38_20270102.md](examples/vitis/NOVELTY_AUDIT_31_38_20270102.md). Earlier dated notes below are kept as records.

## Catalogue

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

## Figures

Figures are embedded on individual project pages and collected by project in the [figure gallery](figures/verified_20261224/README.md) ([中文](figures/verified_20261224/README.zh.md)).

![An old vine of the rare wild grape (Vitis vinifera subsp. sylvestris) in the Ketscher Rheininsel nature reserve, Germany.](figures/verified_20261224/P_vitis_sylvestris_wild_grape_cc0.jpg)

*An old vine of the rare wild grape (Vitis vinifera subsp. sylvestris) in the Ketscher Rheininsel nature reserve, Germany.* Photo: AnRo0002, 2014. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File%3A20140606Vitis_vinifera_subsp._sylvestris05.jpg). Licence: CC0; reproduced unchanged.

![Vitis amurensis, the Amur grape.](figures/verified_20261227/PH_vitis_amurensis.jpg)

*Vitis amurensis, the Amur grape.* Photo: Doronenko, 2007. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Vitis_amurensis.jpg). Licence: CC BY 2.5; reproduced unchanged.

## How the method works

Candidate directions are found with a six-dimension audit: data and resources; genome structure and organelles; variation and mobile elements; population, domestication and reproductive systems; expression, regulation and epigenetics; and phenotype, function and cross-species comparison. Before any analysis, each candidate goes through four checks: the existing literature is read against opened DOIs, public data availability is confirmed through archive APIs, hypotheses and controls are preregistered, and stop rules are written down. The method is described in [framework/GAP_FRAMEWORK.md](framework/GAP_FRAMEWORK.md) and the scoring rules in [framework/EVALUATION_RUBRIC.md](framework/EVALUATION_RUBRIC.md).

## Where things are

| Path | What it holds |
|---|---|
| [framework/](framework/) | The six-dimension method, scoring rules and transfer steps for other species, in English and Chinese |
| [templates/](templates/) | Blank templates for preregistration, evidence logs, data preparation and cluster jobs, plus the cursor-project-kit |
| [examples/vitis/](examples/vitis/) | The grapevine example: datasets, analysis steps, the 38 projects, index, ranking and excluded directions |
| [docs/](docs/) | Sources checked on 2026-12-28 and notes on companion repositories |
| [figures/](figures/verified_20261224/README.md) | Figures collected by project, with sources and licences |

Older pages may still mention paths such as `docs/RANKING.md` or `data/DOWNLOADS.md`. Those folders now sit under `examples/vitis/`, and the templates moved from `docs/` to `templates/`.

## Other ways in

- Browse by project in [`examples/vitis/projects/`](examples/vitis/projects/): each folder lays out the knowledge gap, prior work, research question, hypotheses and criteria, public datasets, analysis steps, manuscript split, failure risks, and SLURM cluster plan.
- Browse by dataset in [`examples/vitis/data/`](examples/vitis/data/): one folder per public dataset covering archive location, file size, licence, download procedure, preprocessing, and QC.
- Browse by analysis step in [`examples/vitis/analyses/`](examples/vitis/analyses/): reusable modules listing tools at their latest release, command templates, outputs, and approximate HPC resource estimates.
- Browse by manuscript in [`examples/vitis/INDEX.md`](examples/vitis/INDEX.md): tracks the analysis modules used by each project and how projects divide into papers.
- Read [`examples/vitis/RANKING.md`](examples/vitis/RANKING.md) for the scores and rationale behind the project order.
- Check [`examples/vitis/NOT_KEPT.md`](examples/vitis/NOT_KEPT.md) for candidate directions that were audited and excluded, along with the published studies that already cover them.
- Fill out [`templates/PREREGISTRATION.md`](templates/PREREGISTRATION.md) before starting any analysis.
- Consult [`templates/DATA_PREP.md`](templates/DATA_PREP.md) and [`templates/HPC_JOBS.md`](templates/HPC_JOBS.md) for shared data conventions and the SLURM job template.
- Review [`examples/vitis/CHECK.md`](examples/vitis/CHECK.md) for link, DOI, accession, and consistency checks.

Companion catalogues: [vitis-pangenome](https://github.com/Xuzhen-Li/vitis-pangenome), [gene-structure-annotation](https://github.com/Xuzhen-Li/gene-structure-annotation) and [gene-function-annotation](https://github.com/Xuzhen-Li/gene-function-annotation) describe the software and general workflows. This repository gives the datasets, the order of analysis and the question for each project.

## Scope

All projects use public archives only, including INSDC (NCBI, ENA, DDBJ), NGDC, GEO, Zenodo and figshare. No unpublished data or results are included, and planned figures state hypotheses and evaluation criteria only. Organelle genomes, TE library construction and population recombination maps are scoped at the method level in projects 23 to 26 (see [examples/vitis/METHOD_LINES.md](examples/vitis/METHOD_LINES.md)). Project 10 uses published linkage maps or treats LD-based rates as an external input.

Items marked [待确认] have not yet been verified.

## Licence

Text and tables are released under [CC BY 4.0](LICENSE). Datasets keep the licences stated in each data module.
