# Projects

## 2026-12-28 overhaul: 38 projects

The catalogue now holds 38 public-data projects: the 30 existing projects, each audited against 2025–2026 literature, and 8 new directions (31–38). Of the 30 audited projects, 9 are `OPEN`, 14 are `PARTIAL_OVERLAP_REFRAME` and 7 are `SCOOPED_OR_CROWDED`. The aim is a set of well-controlled studies that can be run one at a time and written up for Q1 journals. Journal suggestions on project pages should be checked against the current ranking before submission.

### Recommended execution order

1. Base layers: [28 assembly panels](28-hq-genome-inclusion-panels/README.md) and [08 sample panels](08-harmonised-sample-panel/README.md), followed by [23 parentage](23-family-parentage/README.md), [24 recombination maps](24-recombination-maps/README.md) and [25 TE library](25-te-annotation-methods/README.md).
2. Top new directions: [31 STR variation](31-vitis-str-variation/README.md), [32 de novo genes](32-vitis-de-novo-genes/README.md), [33 cell-type constraint](33-vitis-celltype-constraint/README.md), [34 paralog-resolved CNV](34-vitis-paralog-resolved-cnv/README.md) and [35 gene conversion](35-vitis-gene-conversion/README.md). Start with 31, which has a long-read truth set. Project 32 follows 05, and 35 follows 24.
3. Revamped flagships: [05](05-gene-pav-across-pangenomes/README.md)+[29](29-assembly-republish-concordance/README.md) PAV error audit, [13 somatic mutation](13-somatic-mutation-spectra-across-cultivars/README.md), [17](17-large-inversions-in-populations/README.md)+[10](10-arg-domestication-timing/README.md) inversions, [18](18-vitis-muscadinia-centromeres/README.md)+[01](01-telomere-and-interstitial-telomeric-repeats/README.md)+[02](02-rdna-arrays/README.md) repeat DNA, [16 SV load](16-graph-sv-load/README.md) and [20 ancient DNA](20-ancient-seeds-on-graph/README.md).
4. Later new directions: [36 mutation spectra](36-vitis-mutation-spectra/README.md), [37 structural constraint](37-vitis-structural-constraint/README.md) and [38 paleologs](38-vitaceae-paleologs/README.md).

### Running a project in Cursor

1. Read the project `README.md` and the latest entry in `STATUS.md`.
2. Copy the [cursor-project-kit](../../../templates/cursor-project-kit/README.md) into a new working directory. Projects 31–38 include pre-filled `manifest.yaml`, `gates.yaml` and `stop_rules.yaml`.
3. Lock the preregistration and gate thresholds, then run `00_preflight.sh` on a one-chromosome pilot.
4. Continue step by step only after the gate passes.

Population analyses use three panels: `panel_dedup_clone`, `panel_unrelated_2nd` (KING kinship < 0.0884) and `panel_single_callset`. The MAF-filtered PRJEB123002 call set is never merged with re-called WGS. Checked sources are in [SOURCES_CHECKED_20261228.tsv](../../../docs/SOURCES_CHECKED_20261228.tsv), and companion repositories are described in [CROSS_REPO_INTEGRATION.md](../../../docs/CROSS_REPO_INTEGRATION.md).

**Status on 2027-01-02.** The last column gives the current status. Of the 38 projects, 26 are open, 11 are closed and 1 is paused. Open (26): 01, 02 and 10 are reopened, because the 2026-12-28 audit classed them OPEN; 31 is open but partly scooped; the others are open, and those classed PARTIAL_OVERLAP_REFRAME stay on their reframed plan. Closed (11): 04, 07, 09, 15, 21 and 22 stay closed, and 09 is kept as a teaching example; 06 is closed as scooped; 11, 12, 20 and 26 stay closed and can restart only after they are reframed. Paused (1): 18, because TRASH could not be installed. The novelty audit of projects 31–38 is in [../NOVELTY_AUDIT_31_38_20270102.md](../NOVELTY_AUDIT_31_38_20270102.md). Earlier dated notes below are kept as records.

### Catalogue

| # | Project | 2026-12-28 class | Status on 2027-01-02 |
|---|---|---|---|
| 01 | [Telomeres and interstitial telomeric repeats across near-complete grape haplotypes](01-telomere-and-interstitial-telomeric-repeats/README.md) | OPEN | Reopened |
| 02 | [45S and 5S rDNA arrays in near-complete grape assemblies](02-rdna-arrays/README.md) | OPEN | Reopened |
| 03 | [Endogenous florendovirus insertions across grape haplotypes](03-endogenous-florendoviruses/README.md) | OPEN | Open |
| 04 | [Virus discovery across public grape RNA-seq and unmapped reads](04-virus-discovery-in-public-data/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) | Closed |
| 05 | [Gene presence/absence across grape pangenomes under one pipeline](05-gene-pav-across-pangenomes/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 06 | [A genus-wide NLR catalogue with integrated domains and collapse checks](06-vitis-pan-nlrome/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) | Closed / scooped |
| 07 | [Copy number and birth–death of stilbene and aroma gene families (STS, TPS, CCD, LOX)](07-metabolic-gene-families/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) | Closed |
| 08 | [A harmonised identity table for public grape resequencing panels](08-harmonised-sample-panel/README.md) | OPEN | Open |
| 09 | [Graph genotyping of the berry colour locus](09-berry-colour-locus-graph/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) | Closed; teaching example |
| 10 | [Ancestral recombination graphs for hundreds of grape genomes and domestication timing](10-arg-domestication-timing/README.md) | OPEN | Reopened |
| 11 | [Sequence-to-expression models and plant foundation models evaluated on grape](11-sequence-to-function-models/README.md) | PARTIAL_OVERLAP_REFRAME | Closed; restart only after reframing |
| 12 | [Convergent domestication: grape compared with other crops in one pipeline](12-convergent-domestication-cross-crop/README.md) | PARTIAL_OVERLAP_REFRAME | Closed; restart only after reframing |
| 13 | [Somatic mutation spectra across grape cultivars, with rates where clone dates are known](13-somatic-mutation-spectra-across-cultivars/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 14 | [TE insertion polymorphisms in cultivated grape from graph genotyping](14-te-insertion-polymorphisms-cultivated/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 15 | [Introgression on a graph pangenome: wild-to-cultivated and hybrid cultivars](15-graph-introgression/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) | Closed |
| 16 | [Inherited and clonal structural variants on a graph: where hemizygous SVs sit and why](16-graph-sv-load/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 17 | [Large inversions: discovery in assemblies, population genotyping and suppressed recombination](17-large-inversions-in-populations/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 18 | [Centromeres of Vitis and Muscadinia, and a check of the chr7 fusion point](18-vitis-muscadinia-centromeres/README.md) | PARTIAL_OVERLAP_REFRAME | Paused |
| 19 | [Cross-species allele-specific expression and cis/trans regulatory divergence](19-public-rnaseq-on-t2t/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 20 | [Archaeological grape seeds: graph mapping and low-coverage imputation](20-ancient-seeds-on-graph/README.md) | PARTIAL_OVERLAP_REFRAME | Closed; restart only after reframing |
| 21 | [Meta-analysis of public GWAS, cross-ancestry genomic prediction and SV markers](21-gwas-meta-and-cross-ancestry-prediction/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) | Closed |
| 22 | [Population-level evolution of the sex-determining region (demoted)](22-sex-region-population-level/README.md) | SCOOPED_OR_CROWDED (Crowded / Pivot recommended) | Closed |
| 23 | [Family parentage and relationship QC on public grape records](23-family-parentage/README.md) | OPEN | Open |
| 24 | [Pedigree and linkage-disequilibrium recombination maps in grape](24-recombination-maps/README.md) | OPEN | Open |
| 25 | [Transposable-element annotation methods, library curation and automation](25-te-annotation-methods/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 26 | [Grapevine mitochondrial genomes, nuclear mitochondrial insertions and heteroplasmy](26-mitochondrial-genomes/README.md) | PARTIAL_OVERLAP_REFRAME | Closed; restart only after reframing |
| 27 | [Model-based analysis of transposable elements and tandem repeats across Vitaceae reference genomes](27-model-based-te-and-tandem-repeats/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 28 | [Inclusion rules and versioned panels for public high-quality Vitaceae genomes](28-hq-genome-inclusion-panels/README.md) | OPEN | Open |
| 29 | [Concordance of republished assemblies of the same grape genotype](29-assembly-republish-concordance/README.md) | OPEN | Open |
| 30 | [Haplotype structure of known resistance loci in chromosome-level grape hybrid rootstocks](30-rootstock-resistance-haplotypes/README.md) | PARTIAL_OVERLAP_REFRAME | Open; reframed |
| 31 | [Genome-wide short tandem repeat variation in grapevine: mutation spectra, population structure and allele-specific effects](31-vitis-str-variation/README.md) | NEW | Open; partly scooped |
| 32 | [De novo gene birth and turnover across the genus Vitis](32-vitis-de-novo-genes/README.md) | NEW | Open |
| 33 | [Cell-type-resolved evolutionary constraint in grapevine](33-vitis-celltype-constraint/README.md) | NEW | Open |
| 34 | [Sequence-resolved copy-number haplotypes of duplicated grape genes](34-vitis-paralog-resolved-cnv/README.md) | NEW | Open |
| 35 | [Allelic and ectopic gene conversion in grapevine genomes](35-vitis-gene-conversion/README.md) | NEW | Open |
| 36 | [Context-dependent mutation spectra and methylation-associated mutagenesis in grapevine](36-vitis-mutation-spectra/README.md) | NEW | Open |
| 37 | [Protein-structure-aware constraint on coding variation in grapevine](37-vitis-structural-constraint/README.md) | NEW | Open |
| 38 | [Retention and domestication of ancient triplication-derived genes across Vitaceae](38-vitaceae-paleologs/README.md) | NEW | Open |

## Earlier project table

One folder per project, ranked by public-data feasibility, novelty and effort (see [`docs/RANKING.md`](../RANKING.md)).

| # | Project | Tier | Papers | Origin |
|---|---|---|---|---|
| 01 | [Telomeres and interstitial telomeric repeats across near-complete grape haplotypes](01-telomere-and-interstitial-telomeric-repeats/) | Quick | 2 | continued |
| 02 | [45S and 5S rDNA arrays in near-complete grape assemblies](02-rdna-arrays/) | Quick | 1 | continued |
| 03 | [Endogenous florendovirus insertions across grape haplotypes](03-endogenous-florendoviruses/) | Medium | 1 | new |
| 04 | [Virus discovery across public grape RNA-seq and unmapped reads](04-virus-discovery-in-public-data/) | Medium | 1 | new |
| 05 | [Gene presence/absence across grape pangenomes under one pipeline](05-gene-pav-across-pangenomes/) | Medium | 2 | continued |
| 06 | [A genus-wide NLR catalogue with integrated domains and collapse checks](06-vitis-pan-nlrome/) | Medium | 1 | continued |
| 07 | [Copy number and birth–death of stilbene and aroma gene families (STS, TPS, CCD, LOX)](07-metabolic-gene-families/) | Medium | 2 | continued |
| 08 | [A harmonised identity table for public grape resequencing panels](08-harmonised-sample-panel/) | Medium | 1 | continued |
| 09 | [Graph genotyping of the berry colour locus](09-berry-colour-locus-graph/) | Quick | 1 | new |
| 10 | [Ancestral recombination graphs for hundreds of grape genomes and domestication timing](10-arg-domestication-timing/) | Large | 2 | continued |
| 11 | [Sequence-to-expression models and plant foundation models evaluated on grape](11-sequence-to-function-models/) | Large | 1 | new |
| 12 | [Convergent domestication: grape compared with other crops in one pipeline](12-convergent-domestication-cross-crop/) | Large | 1 | new |
| 13 | [Somatic mutation spectra across grape cultivars, with rates where clone dates are known](13-somatic-mutation-spectra-across-cultivars/) | Medium | 2 | continued |
| 14 | [TE insertion polymorphisms in cultivated grape from graph genotyping](14-te-insertion-polymorphisms-cultivated/) | Medium | 2 | continued |
| 15 | [Introgression on a graph pangenome: wild-to-cultivated and hybrid cultivars](15-graph-introgression/) | Medium | 2 | new |
| 16 | [Inherited and clonal structural variants on a graph: where hemizygous SVs sit and why](16-graph-sv-load/) | Medium | 1 | continued |
| 17 | [Large inversions: discovery in assemblies, population genotyping and suppressed recombination](17-large-inversions-in-populations/) | Medium | 1 | continued |
| 18 | [Centromeres of Vitis and Muscadinia, and a check of the chr7 fusion point](18-vitis-muscadinia-centromeres/) | Medium | 2 | continued |
| 19 | [Cross-species allele-specific expression and cis/trans regulatory divergence](19-public-rnaseq-on-t2t/) | Medium | 3 | new |
| 20 | [Archaeological grape seeds: graph mapping and low-coverage imputation](20-ancient-seeds-on-graph/) | Medium | 1 | new |
| 21 | [Meta-analysis of public GWAS, cross-ancestry genomic prediction and SV markers](21-gwas-meta-and-cross-ancestry-prediction/) | Medium | 3 | new |
| 22 | [Population-level evolution of the sex-determining region (demoted)](22-sex-region-population-level/) | Medium | 1 | new |
| 23 | [Family parentage and relationship QC on public grape records](23-family-parentage/STATUS.md) | [to confirm] | [to confirm] | continued |
| 24 | [Pedigree and linkage-disequilibrium recombination maps in grape](24-recombination-maps/STATUS.md) | [to confirm] | [to confirm] | continued |
| 25 | [Transposable-element annotation methods, library curation and automation](25-te-annotation-methods/STATUS.md) | [to confirm] | [to confirm] | continued |
| 26 | [Grapevine mitochondrial genomes, nuclear mitochondrial insertions and heteroplasmy](26-mitochondrial-genomes/STATUS.md) | [to confirm] | [to confirm] | new |
| 27 | [Model-based analysis of transposable elements and tandem repeats across Vitaceae reference genomes](27-model-based-te-and-tandem-repeats/STATUS.md) | [to confirm] | [to confirm] | new |
| 28 | [Inclusion rules and versioned panels for public high-quality Vitaceae genomes](28-hq-genome-inclusion-panels/) | Tier 0, not scored | 1 | new |
| 29 | [Concordance of republished assemblies of the same grape genotype](29-assembly-republish-concordance/) | Tier 1, not scored | 1 | new |
| 30 | [Haplotype structure of known resistance loci in chromosome-level grape hybrid rootstocks](30-rootstock-resistance-haplotypes/) | Tier 1, not scored | 1 | new |
| 31 | [Genome-wide short tandem repeat variation in grapevine: mutation spectra, population structure and allele-specific effects](31-vitis-str-variation/) | New direction, not scored | 1 | new |
| 32 | [De novo gene birth and turnover across the genus Vitis](32-vitis-de-novo-genes/) | New direction, not scored | 1 | new |
| 33 | [Cell-type-resolved evolutionary constraint in grapevine](33-vitis-celltype-constraint/) | New direction, not scored | 1 | new |
| 34 | [Sequence-resolved copy-number haplotypes of duplicated grape genes](34-vitis-paralog-resolved-cnv/) | New direction, not scored | 1 | new |
| 35 | [Allelic and ectopic gene conversion in grapevine genomes](35-vitis-gene-conversion/) | New direction, not scored | 1 | new |
| 36 | [Context-dependent mutation spectra and methylation-associated mutagenesis in grapevine](36-vitis-mutation-spectra/) | New direction, not scored | 1 | new |
| 37 | [Protein-structure-aware constraint on coding variation in grapevine](37-vitis-structural-constraint/) | New direction, not scored | 1 | new |
| 38 | [Retention and domestication of ancient triplication-derived genes across Vitaceae](38-vitaceae-paleologs/) | New direction, not scored | 1 | new |

Layer note, 2026-12-16: current layers are in [RANKING.md](../RANKING.md). The tier column above is the frozen effort tier, or "not scored", and is not the 2026-12-16 layer. The working count is 30 projects: 17 active/gated + 13 archived.
