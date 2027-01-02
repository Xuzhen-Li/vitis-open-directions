# Grapevine (*Vitis*) worked example

Written 2026-11-21 (UTC+8). [中文](README.zh.md)

This folder applies the [six-dimension gap framework](../../framework/GAP_FRAMEWORK.md) to grapevine from start to finish. It holds all grapevine material in the repository: public datasets, reusable analysis steps, 38 projects (30 audited + 8 new), and the pages that rank, index and check them. Working rules for every project are in [START_HERE.md](../../START_HERE.md).

## 2026-12-28 overhaul: 38 projects

The catalogue now holds 38 public-data projects: the 30 existing projects, each audited against 2025–2026 literature, and 8 new directions (31–38). Of the 30 audited projects, 9 are `OPEN`, 14 are `PARTIAL_OVERLAP_REFRAME` and 7 are `SCOOPED_OR_CROWDED`. The aim is a set of well-controlled studies that can be run one at a time and written up for Q1 journals. Journal suggestions on project pages should be checked against the current ranking before submission.

### Recommended execution order

1. Base layers: [28 assembly panels](projects/28-hq-genome-inclusion-panels/README.md) and [08 sample panels](projects/08-harmonised-sample-panel/README.md), followed by [23 parentage](projects/23-family-parentage/README.md), [24 recombination maps](projects/24-recombination-maps/README.md) and [25 TE library](projects/25-te-annotation-methods/README.md).
2. Top new directions: [31 STR variation](projects/31-vitis-str-variation/README.md), [32 de novo genes](projects/32-vitis-de-novo-genes/README.md), [33 cell-type constraint](projects/33-vitis-celltype-constraint/README.md), [34 paralog-resolved CNV](projects/34-vitis-paralog-resolved-cnv/README.md) and [35 gene conversion](projects/35-vitis-gene-conversion/README.md). Start with 31, which has a long-read truth set. Project 32 follows 05, and 35 follows 24.
3. Revamped flagships: [05](projects/05-gene-pav-across-pangenomes/README.md)+[29](projects/29-assembly-republish-concordance/README.md) PAV error audit, [13 somatic mutation](projects/13-somatic-mutation-spectra-across-cultivars/README.md), [17](projects/17-large-inversions-in-populations/README.md)+[10](projects/10-arg-domestication-timing/README.md) inversions, [18](projects/18-vitis-muscadinia-centromeres/README.md)+[01](projects/01-telomere-and-interstitial-telomeric-repeats/README.md)+[02](projects/02-rdna-arrays/README.md) repeat DNA, [16 SV load](projects/16-graph-sv-load/README.md) and [20 ancient DNA](projects/20-ancient-seeds-on-graph/README.md).
4. Later new directions: [36 mutation spectra](projects/36-vitis-mutation-spectra/README.md), [37 structural constraint](projects/37-vitis-structural-constraint/README.md) and [38 paleologs](projects/38-vitaceae-paleologs/README.md).

### Running a project in Cursor

1. Read the project `README.md` and the latest entry in `STATUS.md`.
2. Copy the [cursor-project-kit](../../templates/cursor-project-kit/README.md) into a new working directory. Projects 31–38 include pre-filled `manifest.yaml`, `gates.yaml` and `stop_rules.yaml`.
3. Lock the preregistration and gate thresholds, then run `00_preflight.sh` on a one-chromosome pilot.
4. Continue step by step only after the gate passes.

Population analyses use three panels: `panel_dedup_clone`, `panel_unrelated_2nd` (KING kinship < 0.0884) and `panel_single_callset`. The MAF-filtered PRJEB123002 call set is never merged with re-called WGS. Checked sources are in [SOURCES_CHECKED_20261228.tsv](../../docs/SOURCES_CHECKED_20261228.tsv), and companion repositories are described in [CROSS_REPO_INTEGRATION.md](../../docs/CROSS_REPO_INTEGRATION.md).

**Status on 2027-01-02.** The last column gives the current status. Of the 38 projects, 26 are open, 11 are closed and 1 is paused. Open (26): 01, 02 and 10 are reopened, because the 2026-12-28 audit classed them OPEN; 31 is open but partly scooped; the others are open, and those classed PARTIAL_OVERLAP_REFRAME stay on their reframed plan. Closed (11): 04, 07, 09, 15, 21 and 22 stay closed, and 09 is kept as a teaching example; 06 is closed as scooped; 11, 12, 20 and 26 stay closed and can restart only after they are reframed. Paused (1): 18, because TRASH could not be installed. The novelty audit of projects 31–38 is in [examples/vitis/NOVELTY_AUDIT_31_38_20270102.md](NOVELTY_AUDIT_31_38_20270102.md). Earlier dated notes below are kept as records.

### Catalogue

| # | Project | 2026-12-28 class | Status on 2027-01-02 |
|---|---|---|---|
| 01 | [Telomeres and interstitial telomeric repeats across near-complete grape haplotypes](projects/01-telomere-and-interstitial-telomeric-repeats/README.md) | OPEN | Reopened |
| 02 | [45S and 5S rDNA arrays in near-complete grape assemblies](projects/02-rdna-arrays/README.md) | OPEN | Reopened |
| 03 | [Endogenous florendovirus insertions across grape haplotypes](projects/03-endogenous-florendoviruses/README.md) | OPEN | Open |
| 04 | [Virus discovery across public grape RNA-seq and unmapped reads](projects/04-virus-discovery-in-public-data/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) | Closed |
| 05 | [Gene presence/absence across grape pangenomes under one pipeline](projects/05-gene-pav-across-pangenomes/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 06 | [A genus-wide NLR catalogue with integrated domains and collapse checks](projects/06-vitis-pan-nlrome/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) | Closed / scooped |
| 07 | [Copy number and birth–death of stilbene and aroma gene families (STS, TPS, CCD, LOX)](projects/07-metabolic-gene-families/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) | Closed |
| 08 | [A harmonised identity table for public grape resequencing panels](projects/08-harmonised-sample-panel/README.md) | OPEN | Open |
| 09 | [Graph genotyping of the berry colour locus](projects/09-berry-colour-locus-graph/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) | Closed; teaching example |
| 10 | [Ancestral recombination graphs for hundreds of grape genomes and domestication timing](projects/10-arg-domestication-timing/README.md) | OPEN | Reopened |
| 11 | [Sequence-to-expression models and plant foundation models evaluated on grape](projects/11-sequence-to-function-models/README.md) | PARTIAL_OVERLAP_REFRAME | Closed; restart only after reframing |
| 12 | [Convergent domestication: grape compared with other crops in one pipeline](projects/12-convergent-domestication-cross-crop/README.md) | PARTIAL_OVERLAP_REFRAME | Closed; restart only after reframing |
| 13 | [Somatic mutation spectra across grape cultivars, with rates where clone dates are known](projects/13-somatic-mutation-spectra-across-cultivars/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 14 | [TE insertion polymorphisms in cultivated grape from graph genotyping](projects/14-te-insertion-polymorphisms-cultivated/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 15 | [Introgression on a graph pangenome: wild-to-cultivated and hybrid cultivars](projects/15-graph-introgression/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) | Closed |
| 16 | [Inherited and clonal structural variants on a graph: where hemizygous SVs sit and why](projects/16-graph-sv-load/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 17 | [Large inversions: discovery in assemblies, population genotyping and suppressed recombination](projects/17-large-inversions-in-populations/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 18 | [Centromeres of Vitis and Muscadinia, and a check of the chr7 fusion point](projects/18-vitis-muscadinia-centromeres/README.md) | PARTIAL_OVERLAP_REFRAME | Paused |
| 19 | [Cross-species allele-specific expression and cis/trans regulatory divergence](projects/19-public-rnaseq-on-t2t/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 20 | [Archaeological grape seeds: graph mapping and low-coverage imputation](projects/20-ancient-seeds-on-graph/README.md) | PARTIAL_OVERLAP_REFRAME | Closed; restart only after reframing |
| 21 | [Meta-analysis of public GWAS, cross-ancestry genomic prediction and SV markers](projects/21-gwas-meta-and-cross-ancestry-prediction/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) | Closed |
| 22 | [Population-level evolution of the sex-determining region (demoted)](projects/22-sex-region-population-level/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) | Closed |
| 23 | [Family parentage and relationship QC on public grape records](projects/23-family-parentage/README.md) | OPEN | Open |
| 24 | [Pedigree and linkage-disequilibrium recombination maps in grape](projects/24-recombination-maps/README.md) | OPEN | Open |
| 25 | [Transposable-element annotation methods, library curation and automation](projects/25-te-annotation-methods/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 26 | [Grapevine mitochondrial genomes, nuclear mitochondrial insertions and heteroplasmy](projects/26-mitochondrial-genomes/README.md) | PARTIAL_OVERLAP_REFRAME | Closed; restart only after reframing |
| 27 | [Model-based analysis of transposable elements and tandem repeats across Vitaceae reference genomes](projects/27-model-based-te-and-tandem-repeats/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 28 | [Inclusion rules and versioned panels for public high-quality Vitaceae genomes](projects/28-hq-genome-inclusion-panels/README.md) | OPEN | Open |
| 29 | [Concordance of republished assemblies of the same grape genotype](projects/29-assembly-republish-concordance/README.md) | OPEN | Open |
| 30 | [Haplotype structure of known resistance loci in chromosome-level grape hybrid rootstocks](projects/30-rootstock-resistance-haplotypes/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 31 | [Genome-wide short tandem repeat variation in grapevine: mutation spectra, population structure and allele-specific effects](projects/31-vitis-str-variation/README.md) | NEW | Open; partly scooped |
| 32 | [De novo gene birth and turnover across the genus Vitis](projects/32-vitis-de-novo-genes/README.md) | NEW | Open |
| 33 | [Cell-type-resolved evolutionary constraint in grapevine](projects/33-vitis-celltype-constraint/README.md) | NEW | Open |
| 34 | [Sequence-resolved copy-number haplotypes of duplicated grape genes](projects/34-vitis-paralog-resolved-cnv/README.md) | NEW | Open |
| 35 | [Allelic and ectopic gene conversion in grapevine genomes](projects/35-vitis-gene-conversion/README.md) | NEW | Open |
| 36 | [Context-dependent mutation spectra and methylation-associated mutagenesis in grapevine](projects/36-vitis-mutation-spectra/README.md) | NEW | Open |
| 37 | [Protein-structure-aware constraint on coding variation in grapevine](projects/37-vitis-structural-constraint/README.md) | NEW | Open |
| 38 | [Retention and domestication of ancient triplication-derived genes across Vitaceae](projects/38-vitaceae-paleologs/README.md) | NEW | Open |

## What is here

| Path | What it holds | Earlier path |
|---|---|---|
| [data/](data/) | DS01 to DS23: one public dataset per folder; [data/DOWNLOADS.md](data/DOWNLOADS.md) lists checked download links | `data/` |
| [analyses/](analyses/) | AM01 to AM26: reusable steps with tools, commands, outputs and rough resources | `analyses/` |
| [projects/](projects/) | 38 projects (30 audited + 8 new); each folder has a README (the plan) and a STATUS page. Projects 23 to 30 are not scored | `projects/` |
| [INDEX.md](INDEX.md) | which modules each project uses, and how projects split into papers | `docs/INDEX.md` |
| [RANKING.md](RANKING.md) | frozen scores, independent re-scoring and the adjustment register | `docs/RANKING.md` |
| [RISKS.md](RISKS.md) | risks shared by many projects and the largest risk for each project, with checks (added 2026-11-26) | none (new) |
| [REFERENCE_STUDIES.md](REFERENCE_STUDIES.md) | reference studies in other species for each project, the Q1-level bar, and the projects whose scope changed (added 2026-11-26) | none (new) |
| [DEFAULTS.md](DEFAULTS.md) | defaults for open items | `docs/DEFAULTS.md` |
| [NOT_KEPT.md](NOT_KEPT.md) | directions checked and left out, with the papers that cover them | `docs/NOT_KEPT.md` |
| [METHOD_LINES.md](METHOD_LINES.md) | the four method lines (projects 23 to 26) | `docs/METHOD_LINES.md` |
| [SOURCES_CHECKED_20261121.md](SOURCES_CHECKED_20261121.md) | Crossref checks of 2026-11-21 | `docs/SOURCES_CHECKED_20261121.md` |
| [EARLIER_LINES.md](EARLIER_LINES.md) | how earlier attempts map to the project folders; mainly useful for tracing where a project came from | `docs/EARLIER_LINES.md` |
| [CHECK.md](CHECK.md) | link, DOI, accession and consistency checks of 2026-11-14, with a note added on 2026-11-21 | `CHECK.md` |

Paths written as plain text inside these pages (for example `docs/DEFAULTS.md` or `data/DOWNLOADS.md`) refer to the earlier layout, in which `data/`, `analyses/`, `projects/` and `docs/` sat at the top of the repository. Read `docs/X.md` as `examples/vitis/X.md`, except PREREGISTRATION, EVIDENCE_LOG_TEMPLATE, DATA_PREP and HPC_JOBS, which are now in [templates/](../../templates/). Links have been updated.

## Direction map

> **2026-12-16.** The table below is the proposal of 2026-11-21 and is kept, including its [to confirm] marks. The current list is 30 projects: 17 active/gated + 13 archived. Layers are in [RANKING.md](RANKING.md).

The table places the 27 projects in the six dimensions. The placement of projects 01 to 26 is a proposal written on 2026-11-21. Project 27 was added to dimension 3 on 2026-12-04 and is not scored. No folder was merged, renamed or removed, and the frozen scores in [RANKING.md](RANKING.md) are unchanged. The suggested merges, the downgrade of projects 21 and 26, and the proposal for project 09 wait for the maintainer [to confirm]. Project 22 was already demoted in RANKING.md.

| Dimension | Keep | Suggested merge or link | Downgraded (start only when a condition is met) | Proposed out of the main line |
|---|---|---|---|---|
| 1. Data and resources | [08](projects/08-harmonised-sample-panel/) harmonised sample identity table, the base for every population project; [23](projects/23-family-parentage/STATUS.md) parentage and relationship QC, right after 08 | 08 and 23 share the de-duplicated sample pool and SNP set and can run as upstream and downstream steps | none | none |
| 2. Genome structure and organelles | [01](projects/01-telomere-and-interstitial-telomeric-repeats/) telomeres and ITS; [02](projects/02-rdna-arrays/) rDNA arrays; [07](projects/07-metabolic-gene-families/) STS, TPS, CCD and LOX families; [18](projects/18-vitis-muscadinia-centromeres/) centromeres and the chr7 fusion, in parallel with 01 and 02 once it is no longer paused | [05](projects/05-gene-pav-across-pangenomes/) + [06](projects/06-vitis-pan-nlrome/) as one paper in two parts (shared de-duplication and distance matrix) [to confirm]; 01 + 02 as one repeat-array paper (A2 in [INDEX.md](INDEX.md)), optional [to confirm] | [26](projects/26-mitochondrial-genomes/README.md) mitochondrial assembly graphs, NUMT/NUPT masks and heteroplasmy; maternal phylogeny (former option c) is out of scope (README, 2026-11-26); still downgraded until the primary among (a), (b) and (d) is fixed [to confirm] | none |
| 3. Variation and mobile elements | [03](projects/03-endogenous-florendoviruses/) endogenous florendoviruses; [13](projects/13-somatic-mutation-spectra-across-cultivars/) somatic spectra across cultivars (the chr2 LOH idea stays parked); [14](projects/14-te-insertion-polymorphisms-cultivated/) TE insertion polymorphisms on a graph; [16](projects/16-graph-sv-load/) inherited and clonal hemizygous SVs; [17](projects/17-large-inversions-in-populations/) large inversions; [27](projects/27-model-based-te-and-tandem-repeats/STATUS.md) model-based TE and tandem repeats across Vitaceae assemblies | [25](projects/25-te-annotation-methods/README.md) stays beside 14: the 2026-11-26 scope releases a versioned recommended grape TE library from a TE_Bench case study and does not add an insertion-polymorphism catalogue | none | The linear-reference load direction is in [NOT_KEPT.md](NOT_KEPT.md); its methods stay in AM12 |
| 4. Population, domestication and reproductive system | [10](projects/10-arg-domestication-timing/) ARGs and domestication timing, calibration first, with methods paper K1 as fallback; [15](projects/15-graph-introgression/) SV introgression on a graph; [20](projects/20-ancient-seeds-on-graph/) ancient seeds on a graph | [24](projects/24-recombination-maps/STATUS.md) as a method line linked to 23 and 10; LD-based and pedigree recombination rates are kept apart | [22](projects/22-sex-region-population-level/) sex-determining region, stays demoted unless enough wild sex records are found | none |
| 5. Expression, regulation and epigenetics | [19](projects/19-public-rnaseq-on-t2t/) public RNA-seq, reframed on 2026-12-28 as cross-species allele-specific expression; [11](projects/11-sequence-to-function-models/) sequence-to-expression models, depends on 19 | none | none | Population WGBS, single-cell regulation, Hi-C/TAD and mobile mRNA stay in [NOT_KEPT.md](NOT_KEPT.md) |
| 6. Phenotype, function and cross-species comparison | [04](projects/04-virus-discovery-in-public-data/) virus discovery in public data; [12](projects/12-convergent-domestication-cross-crop/) convergent domestication across crops | none | [21](projects/21-gwas-meta-and-cross-ancestry-prediction/) GWAS meta-analysis and prediction, start only after the public phenotype inventory passes [to confirm] | [09](projects/09-berry-colour-locus-graph/) berry colour locus: proposed to become a teaching and test example for graph genotyping (AM07) instead of a main-line project [to confirm]; until the maintainer decides, it stays a Quick project |

Possible directions outside these 27 (plastid pangenome with cytonuclear interaction; protein structure evolution across haplotypes) are listed in the framework as [to confirm]. Protein-structure constraint now has [project 37](projects/37-vitis-structural-constraint/README.md).

## Notes

- **Projects 23 to 26** each have a README and a STATUS page, and rows in the [INDEX.md](INDEX.md) matrix (added 2026-12-15). They still have no F/N/E scores in RANKING.md. Read the README, the STATUS page and [METHOD_LINES.md](METHOD_LINES.md) together. Whether to add scores is [to confirm].
- **Project 27** has a README and a STATUS page, and a row in [INDEX.md](INDEX.md). It is not scored in [RANKING.md](RANKING.md).
- **ITS** in this example means interstitial telomeric repeats (projects 01 and 18). It does not mean the transcribed spacers ITS1 and ITS2 of the rDNA unit, which belongs to the rDNA topic of project 02. Write the meaning out in full where both could be read.
- **CHECK.md** was generated on 2026-11-14 and, in that original run, covers projects 01 to 22, DS01 to DS22 and 103 DOIs. That run does not cover projects 23 to 26, DS23, or the roughly 150 distinct DOI strings present on 2026-11-21. A full rerun on the new layout is [to confirm]. The 2026-12-15 addendum in [CHECK.md](CHECK.md) widens the public-text screen to every `.md` and `.tsv` and does not re-scan DOIs.

## How to start on a grapevine project

1. Read [INDEX.md](INDEX.md), [RANKING.md](RANKING.md) and [DEFAULTS.md](DEFAULTS.md) to see whether the project is suggested for a merge, is downgraded, or has a default for an open item (for example DS11 left out of the first pass, and the exact DS02 list).
2. Read the project README and STATUS page; where a STATUS page has dated addenda, the latest one applies. For projects 23 to 26 read METHOD_LINES.md and the STATUS page. Read [NOT_KEPT.md](NOT_KEPT.md) so as not to repeat published work.
3. Read [data/DOWNLOADS.md](data/DOWNLOADS.md) and the DS and AM modules the project uses, and confirm that each input is `available`.
4. Fill in [templates/PREREGISTRATION.md](../../templates/PREREGISTRATION.md): sample list, control pass lines, statistical tests and stop rules. Do not look at main results before the preregistration is committed and the controls have passed.
5. Use [templates/HPC_JOBS.md](../../templates/HPC_JOBS.md) and [templates/DATA_PREP.md](../../templates/DATA_PREP.md) for a small pilot and a checksum list, and append every step to the project evidence log ([templates/EVIDENCE_LOG_TEMPLATE.md](../../templates/EVIDENCE_LOG_TEMPLATE.md)).


Navigation update, 2026-12-16 (UTC+8): the working list is 30 projects: 17 active/gated + 13 archived. Current layers are in [RANKING.md](RANKING.md) and [INDEX.md](INDEX.md). The dimension table and the status snapshot above stay as history. Where they still say that a merge or a downgrade is waiting for confirmation, the 2026-12-16 ranking is the later decision.
