# Gap framework: six dimensions for one species

Written 2026-11-21 (UTC+8). [中文](GAP_FRAMEWORK.zh.md)

This document sets out a procedure for identifying, testing, and ranking open research gaps in a single species using public data alone. It is written to transfer across species. The grapevine pages in [examples/vitis/](../examples/vitis/) provide the worked example, and each dimension below lists the grapevine projects that illustrate it in practice. Scoring rules are defined in [EVALUATION_RUBRIC.md](EVALUATION_RUBRIC.md), and step-by-step instructions for adapting the workflow to a new species appear in [SPECIES_TRANSFER_GUIDE.md](SPECIES_TRANSFER_GUIDE.md).

![Diagram of the six-dimension public-data gap audit framework: the data and resources base, five biological dimensions, and four audit gates leading to a verified open research direction.](../figures/diagrams_20261227/vod_six_dim_gap_audit.png)

*The six-dimension public-data gap audit framework. Data and resources form the base; the other five dimensions are biological. Each candidate gap then passes four gates (literature, archive APIs, preregistration and stop rules) before it counts as a verified open research direction. Original schematic diagram for this repository.*

## Four checks for every candidate gap

No analysis begins until a candidate gap clears all four gates:

1. Check the literature against papers whose DOI record (via Crossref or DataCite) or full text has been opened directly. The absence of a paper from this repository is not evidence that the work remains undone; any DOI or claim not directly opened must be marked [to confirm].
2. Verify public data through archive APIs (ENA filereport, NCBI Datasets, Zenodo API) rather than relying solely on statements in published papers. Assign each input one of four statuses: `available` when the API lists the files, `portal` when only web search is possible without a closed file list, `blocked` when an access check or empty list prevents retrieval, or `not found`. Every candidate requires an initial closed subset that runs without private access.
3. Complete preregistration by recording hypotheses, controls, pass thresholds, and statistical tests in [templates/PREREGISTRATION.md](../templates/PREREGISTRATION.md) before inspecting any main result.
4. Specify stop rules in advance, stating the conditions under which the work stops or falls back to a smaller paper.

Record each candidate using [templates/GAP_AUDIT_TEMPLATE.md](../templates/GAP_AUDIT_TEMPLATE.md).

## Why these six dimensions

Data and resources form the base; the other five dimensions are biological: genome structure and organelles; variation and mobile elements; population, domestication and reproductive system; expression, regulation and epigenetics; and phenotype, function and cross-species comparison. In plant genomes such as grapevine, repeat arrays (telomeres, rDNA, centromeres), organelle genomes, and transposable elements (TEs) pose distinct bottlenecks for both assembly and analytical methods, while the reproductive system (clonal propagation and the transition from separate sexes to hermaphrodite flowers) determines whether standard population statistics and dating calibrations remain valid. The same six-way split applies to any plant or animal species that has a reference genome, a resequenced population, and public transcriptomes.

Across all six dimensions, the audit asks the same four questions: what to search for, whether the gap is real, whether it is worth doing, and whether public data are enough.

## 1. Data and resources (the base)

Begin by cataloguing available assemblies, resequencing panels, long-read libraries, RNA-seq datasets, epigenomes, and phenotype records across INSDC (NCBI, ENA, DDBJ), NGDC, GEO, Zenodo, figshare, and species portals, watching for samples repeated across studies, clonal redundancy, fragmented coordinate systems, and missing metadata. Do not stop at a paper's claim that a panel exists: query archive APIs to check whether accessions resolve, whether file lists can be read, and whether access is blocked or links are dead, and verify whether a unified sample identity table and de-duplicated baseline already exist across panels.

Infrastructure gaps carry high value when several population, graph, or QTL projects depend on the same sample pool or reference coordinates, but low priority when they serve only one side question. To judge whether public data suffice, classify every input with the four status labels defined above and require an initial closed subset that runs without private access. Worked grapevine examples are in [data/DOWNLOADS.md](../examples/vitis/data/DOWNLOADS.md), [data/README.md](../examples/vitis/data/README.md), [DEFAULTS.md](../examples/vitis/DEFAULTS.md), and project [08](../examples/vitis/projects/08-harmonised-sample-panel/).

## 2. Genome structure and organelles

Survey the genome region by region, covering telomeres and interstitial telomeric repeats (ITS), 45S and 5S rDNA, centromeric satellites and chromosome fusion points, synteny and gene-family copy number across haplotypes, and mitochondrial and plastid genomes together with nuclear insertions of organelle DNA (NUMT, NUPT) and heteroplasmy. To test whether a gap is real, check whether existing single-genome T2T and pangenome papers describe only one reference without a uniform comparison across haplotypes or genera, and watch for technical artefacts mistaken for biology, such as missed annotations producing false gene presence/absence or collapsed assemblies producing false copy-number variation in resistance genes.

Favour questions that separate genuine evolution from assembly or annotation artefacts, or that provide a shared mask for nuclear analyses across the species (such as a NUMT mask or centromere coordinates). Confirm that the number of near-complete haplotypes provides adequate statistical power; with 9 genomes including 2 outgroups, for example, the smallest exact permutation p-value is 1/36, which is too coarse. Verify also that validation data, such as long reads from the same BioSample and CENH3 ChIP-seq, cover the target taxa. Worked grapevine examples are projects [01](../examples/vitis/projects/01-telomere-and-interstitial-telomeric-repeats/), [02](../examples/vitis/projects/02-rdna-arrays/), [05](../examples/vitis/projects/05-gene-pav-across-pangenomes/), [06](../examples/vitis/projects/06-vitis-pan-nlrome/), [07](../examples/vitis/projects/07-metabolic-gene-families/), [18](../examples/vitis/projects/18-vitis-muscadinia-centromeres/), and [26](../examples/vitis/projects/26-mitochondrial-genomes/STATUS.md).

## 3. Variation and mobile elements

Look beyond SNPs and indels to structural variants (SVs) on graph pangenomes, large inversions, TE insertion polymorphisms and solo-LTRs, endogenous viral elements, and clonal or somatic mutation spectra. To confirm that a gap is real, check whether existing work is limited to a linear reference (introducing reference bias) or restricted to a single wild or cultivated group.

A direction is worth doing only when a change of method, such as moving from a linear to a graph reference or from single samples to population genotyping, can change the biological conclusion, for instance by separating sexually inherited hemizygous SVs from variants that arose during clonal propagation; changing tools alone is not enough. Verify that public data provide long reads to validate breakpoints, a suitable outgroup for polarisation, and family trios to separate inherited from new variants, and check that key software tools install on the cluster. Worked grapevine examples are projects [03](../examples/vitis/projects/03-endogenous-florendoviruses/), [13](../examples/vitis/projects/13-somatic-mutation-spectra-across-cultivars/), [14](../examples/vitis/projects/14-te-insertion-polymorphisms-cultivated/), [16](../examples/vitis/projects/16-graph-sv-load/), [17](../examples/vitis/projects/17-large-inversions-in-populations/), [25](../examples/vitis/projects/25-te-annotation-methods/STATUS.md), and [27](../examples/vitis/projects/27-model-based-te-and-tandem-repeats/STATUS.md).

## 4. Population, domestication and reproductive system

Examine parentage and pedigree QC, pedigree and linkage-disequilibrium recombination maps, ancestral recombination graphs (ARGs) and allele dating, graph-based introgression and hybrid cultivar painting, evolution of the sex-determining region, and graph mapping and imputation of ancient DNA. When checking whether a gap is real, separate work already completed on a linear reference from questions not yet addressed on a graph or at the SV level, and keep distinct statistics apart: a pedigree recombination rate is not the same quantity as a historical LD-based rate.

Where a basic methodological barrier exists, such as clonal propagation breaking the calibration of ARG dating, set a methods-paper fallback in advance. Conversely, when published studies already cover the core question and the remaining gap depends on scarce phenotype or sex records, downgrade the direction. Verify that public resources provide a de-duplicated sample pool free of clones, verifiable public families or trios, ancient DNA accessions whose raw reads have been checked one by one, and complete donor panels. Worked grapevine examples are projects [08](../examples/vitis/projects/08-harmonised-sample-panel/), [10](../examples/vitis/projects/10-arg-domestication-timing/), [15](../examples/vitis/projects/15-graph-introgression/), [20](../examples/vitis/projects/20-ancient-seeds-on-graph/), [22](../examples/vitis/projects/22-sex-region-population-level/), [23](../examples/vitis/projects/23-family-parentage/STATUS.md), and [24](../examples/vitis/projects/24-recombination-maps/STATUS.md).

## 5. Expression, regulation and epigenetics

Search for uniform re-analyses of public RNA-seq on the newest reference (covering expression atlases, splicing, eQTL and sQTL mapping, and allele-specific expression), small RNA and phasiRNA, DNA methylation, 3D genome organisation (Hi-C, TADs), and sequence-to-expression models. To assess whether a gap is real, check whether existing expression platforms and single-study eQTL work rely on an older reference or omit sQTLs, and whether recent papers already cover the epigenetic and 3D-genome directions.

Prioritise resource work that gives models and genetic mapping a shared base, such as a T2T expression atlas feeding sequence-to-expression models, and split the work by risk into separate outputs so the atlas stands apart from the QTL analysis. Check whether genotype, tissue, and study are so confounded that QTL mapping is not feasible, whether public methylome or single-cell sample sizes support population analysis (listing the direction as not kept if they do not), and whether GPUs and leakage-proof data splits by chromosome and by gene family are available. Worked grapevine examples are projects [11](../examples/vitis/projects/11-sequence-to-function-models/) and [19](../examples/vitis/projects/19-public-rnaseq-on-t2t/); directions left out are listed in [NOT_KEPT.md](../examples/vitis/NOT_KEPT.md).

## 6. Phenotype, function and cross-species comparison

Search for graph genotyping of individual key agronomic loci, meta-analysis of public GWAS and cross-ancestry genomic prediction, SV marker panels, convergent domestication across crops, and discovery of pathogens and viruses in unmapped public reads. To verify whether a gap is real, check whether a classic locus has already been studied repeatedly (leaving low novelty) and whether a functional gap actually requires wet-lab work.

Where phenotypes depend on external databases, make an inventory of public phenotypes and summary statistics a hard stop gate; for cross-species work, confirm that the null model and the definition of orthologous groups are sound. Verify that phenotypes and GWAS summary statistics are publicly available in machine-readable form rather than embedded only inside a PDF, and that raw FASTQ files for every panel in a cross-crop comparison are in ENA and can be down-sampled to matched sizes. Worked grapevine examples are projects [04](../examples/vitis/projects/04-virus-discovery-in-public-data/), [09](../examples/vitis/projects/09-berry-colour-locus-graph/), [12](../examples/vitis/projects/12-convergent-domestication-cross-crop/), and [21](../examples/vitis/projects/21-gwas-meta-and-cross-ancestry-prediction/).

## Possible gaps outside the current grapevine projects [to confirm]

Two additional candidates were proposed on 2026-11-21 and have not yet undergone a literature search. Before either is added, it requires a completed [gap audit](../templates/GAP_AUDIT_TEMPLATE.md) backed by Crossref searches:

- Plastid pangenome and cytonuclear interaction, analysed together with the mitochondrial genome [to confirm].
- Evolution of protein structure across haplotypes, using structure prediction to identify structural variants of proteins or novel functions [to confirm].

## When this framework changes

After any edit to `framework/` or `templates/`, rerun the relative-link check and public-text screen described in [examples/vitis/CHECK.md](../examples/vitis/CHECK.md).
