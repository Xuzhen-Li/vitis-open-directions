# 20. Archaeological grape seeds: graph mapping and low-coverage imputation

中文：古葡萄种子：图参照比对与低覆盖填补

> **Status decision (2027-01-02).** Closed. The project can restart only after it is reframed.
> **状态决定（2027-01-02）。** 已关闭。只有在重新定位之后，本课题才能重新启动。

> **Archived / Closed (2026-12-16)**
> This folder has left the main recommended list. The folder, the preregistration and the failure record stay here for audit.
> Closed because: Graph mapping and imputation of ancient seeds has left the main line. The project was not started, and coverage may sit below an analysable threshold.
> Continued by: No successor project.
> Results already written on this page stay as lessons or description. They are not confirmatory evidence, and they do not enter the main tables of later projects.


Rank 20 of 22 (score F 2 + N 2 + E 2 = 6; see docs/RANKING.md) · Tier: Medium (E = 2, effort range ending after 6 weeks and by 4 months) · Origin: new · Status: draft v0.3.2, 2026-11-14

## 2026-12-28 Overhaul & Overlap Audit

**Audit class:** `PARTIAL_OVERLAP_REFRAME`

**Overlap (2025–2026):** Noraz 2026 (Nat Commun, [doi:10.1038/s41467-026-70166-z](https://doi.org/10.1038/s41467-026-70166-z)) (49 ancient seeds from France) and Pérez-Jordà 2026 (Curr Biol, [doi:10.1016/j.cub.2026.08.039](https://doi.org/10.1016/j.cub.2026.08.039)) (28 seeds from Iberia and Sardinia) are published; see also the commentary Ramos-Madrigal 2026 (Curr Biol, [doi:10.1016/j.cub.2026.09.054](https://doi.org/10.1016/j.cub.2026.09.054)).

**Updated plan:** If restarted, genotype complex loci in low-coverage ancient samples with [COSIGT](https://github.com/davidebolo1993/cosigt) (Bolognini 2026 (Genome Biol, [doi:10.1186/s13059-026-04242-4](https://doi.org/10.1186/s13059-026-04242-4))), estimate ancient–modern kinship with [mixKIN](https://github.com/mskilic/mixKIN) (Kılıç 2026 (bioRxiv, [doi:10.64898/2026.10.13.758828](https://doi.org/10.64898/2026.10.13.758828))) and evaluate by simulation following Lefeuvre 2026 (Genome Biol, [doi:10.1186/s13059-026-04016-y](https://doi.org/10.1186/s13059-026-04016-y)). Data: [PRJEB94459](https://www.ebi.ac.uk/ena/browser/view/PRJEB94459), [PRJNA489970](https://www.ebi.ac.uk/ena/browser/view/PRJNA489970). A stronger biological option is a time series of diversity and clonal accumulation across the combined ancient seed sets.

**Required changes and references:**

- Trim damaged ends or confirm with transversions only, so that deamination is not read as somatic mutation or load.
- Calibrate graph mapping and imputation false positives on modern samples downsampled to 0.1×–2×.
- [grapevine-adna/docs/WORKFLOW.md](https://github.com/Xuzhen-Li/grapevine-adna/blob/main/docs/WORKFLOW.md) and [grapevine-adna/docs/04_capture_shotgun_lowcov.md](https://github.com/Xuzhen-Li/grapevine-adna/blob/main/docs/04_capture_shotgun_lowcov.md) are workflow notes; [grapevine-adna/scripts/02_map_adna.v2.sh](https://github.com/Xuzhen-Li/grapevine-adna/blob/main/scripts/02_map_adna.v2.sh) and [grapevine-adna/scripts/06_pseudohaploid.py](https://github.com/Xuzhen-Li/grapevine-adna/blob/main/scripts/06_pseudohaploid.py) are starter scripts, not a validated pipeline. Plot template: [paper-viz/figures/genome/damage-curve](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/genome/damage-curve).

Before running, lock quantitative gates with the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md). Where the older text below conflicts with this section, this section applies.

## Figures

Illustrations from published open-access papers and public photograph collections, shown here for background. They are not results of this project. Sources and licences are given under each figure; all figures are also listed on the [figure gallery](../../../../figures/verified_20261224/README.md).

![Workflow of a plant ancient DNA study: sample recording, decontamination, extraction, single-stranded library preparation, mapping, damage authentication and metagenomic assessment.](../../../../figures/verified_20261224/S05_paleogenomics2019_fig3_plant_adna_workflow.png)

*Workflow of a plant ancient DNA study: sample recording, decontamination, extraction, single-stranded library preparation, mapping, damage authentication and metagenomic assessment.* Pont C, Wagner S, Kremer A, Orlando L, Plomion C, Salse J (2019). *Genome Biology* 20, Fig. 3. [doi:10.1186/s13059-019-1627-1](https://doi.org/10.1186/s13059-019-1627-1) (PMC6369560). Licence: CC BY 4.0; cropped from the published figure, content otherwise unchanged.

![Principle of hybridisation capture: labelled probes bind target DNA fragments, which are then pulled down and sequenced.](../../../../figures/verified_20261224/S06_capture2021_fig1_hybridisation_capture_schematic.png)

*Principle of hybridisation capture: labelled probes bind target DNA fragments, which are then pulled down and sequenced.* Armbrecht L et al. (2021). *Scientific Reports* 11, Fig. 1. [doi:10.1038/s41598-021-82578-6](https://doi.org/10.1038/s41598-021-82578-6) (PMC7864908). Licence: CC BY 4.0; cropped from the published figure, content otherwise unchanged.

![Precision and recall of different mapping strategies in DNAharvester on simulated samples.](../../../../figures/verified_20261224/dnaharvester2026_fig3_mapping_precision_recall.png)

*Precision and recall of different mapping strategies in DNAharvester on simulated samples.* Sharif MB, Kutschera VE, Oskolkov N et al. (2026). DNAharvester: a nextflow pipeline for analysing highly degraded DNA from ancient and historical specimens. *Bioinformatics* 42, Fig. 3. [doi:10.1093/bioinformatics/btag782](https://doi.org/10.1093/bioinformatics/btag782). Licence: CC BY 4.0; reproduced unchanged.

![Loess-smoothed trend of archaeological grape pip length through time in Italy, with five key points including the emergence of domesticated forms.](../../../../figures/verified_20261224/italypips2025_fig5_pip_length_domestication.png)

*Loess-smoothed trend of archaeological grape pip length through time in Italy, with five key points including the emergence of domesticated forms.* Ucchesu M, Ivorra S, Bonhomme V et al. (2025). Tracing the emergence of domesticated grapevine in Italy. *PLOS ONE* 20, Fig. 5. [doi:10.1371/journal.pone.0321653](https://doi.org/10.1371/journal.pone.0321653). Licence: CC BY 4.0; reproduced unchanged.

![Researchers in a clean room at the Max Planck Institute for Evolutionary Anthropology in Leipzig, taking precautions to avoid contaminating Neanderthal DNA samples.](../../../../figures/verified_20261224/P_neanderthal_dna_extraction_mpi_eva.jpg)

*Researchers in a clean room at the Max Planck Institute for Evolutionary Anthropology in Leipzig, taking precautions to avoid contaminating Neanderthal DNA samples.* Photo: Max Planck Institute for Evolutionary Anthropology (credit: National Human Genome Research Institute), 2005. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File%3ANeanderthal_DNA_extraction.jpg). Licence: Public domain; reproduced unchanged.


## Gap

Archaeological grape seeds were analysed on linear references. Graph-based mapping, which reduces reference bias, and imputation from a modern panel were not found for grape.

**Existing work**

- [Ramos-Madrigal et al. 2019](https://doi.org/10.1038/s41477-019-0437-5): archaeological seeds and French grape diversity.
- [Cohen et al. 2023](https://doi.org/10.1073/pnas.2213563120): ancient DNA of a Negev Highlands grape.
- [Noraz et al. 2026](https://doi.org/10.1038/s41467-026-70166-z): 4000 years of grape diversity and clonal propagation in France.
- [Inanli et al. 2026](https://doi.org/10.1016/j.jas.2026.106605): seeds from Cetamura del Chianti.

**How this project differs**

Tests reference bias and imputation accuracy on downsampled modern data before applying them to seeds.

**Background survey (literature read for this plan)**

Archaeological grape seeds preserve DNA, but at low and variable endogenous content ([Wales et al. 2016](https://doi.org/10.1016/j.jas.2016.05.014)). Palaeogenomes from French sites linked ancient seeds to modern cultivars and showed long clonal histories ([Ramos-Madrigal et al. 2019](https://doi.org/10.1038/s41477-019-0437-5)); a Negev Highlands seed revealed a Late Antiquity wine lineage ([Cohen et al. 2023](https://doi.org/10.1073/pnas.2213563120)); 49 pips spanning about 4,000 years in France showed local wild grapes in the Bronze Age, early domesticated grapes by about 625-500 BCE and vegetative propagation ([Noraz et al. 2026](https://doi.org/10.1038/s41467-026-70166-z)); multiproxy evidence including seeds documented centuries of cultivation at Cetamura del Chianti ([Inanli et al. 2026](https://doi.org/10.1016/j.jas.2026.106605)).

Ancient reads are short and damaged, which increases reference bias; mapping to a variation graph reduced this bias and improved indel calls in human ancient DNA ([Martiniano et al. 2020](https://doi.org/10.1186/s13059-020-02160-7)). GLIMPSE2 imputes low-coverage genomes from large reference panels ([Rubinacci et al. 2023](https://doi.org/10.1038/s41588-023-01438-3)), and nf-core/eager standardises ancient-genome processing ([Fellows Yates et al. 2021](https://doi.org/10.7717/peerj.10947)). A grape graph and large modern panels now exist ([Liu et al. 2024](https://doi.org/10.1038/s41588-024-01967-5)).

**Specific gap.** Grape seed genomes were analysed on linear references; graph mapping and imputation from a modern panel have not been tested for grape, so it is unknown how much reference bias and missing data affect seed-to-cultivar matches [待确认].

## Question

Does graph mapping reduce reference bias for ancient grape seeds, and how accurate is imputation at their depths?

## Hypotheses, planned figures and criteria

No results are given here. Each row says what would count as support; the exact thresholds go into the preregistration.

| Figure or table | Hypothesis or purpose | Criterion |
|---|---|---|
| Fig 1. Reference bias, linear vs graph | Graph mapping reduces allele-balance bias. | Allele balance at known heterozygous sites. |
| Fig 2. Imputation accuracy on downsampled modern samples | Accuracy is acceptable above a depth threshold. | r² by allele-frequency bin; threshold fixed in advance. |
| Fig 3. Matches of seeds to modern cultivars | Some assignments change after graph mapping and imputation. | Changes reported with their support. |

**Expected results and how they will be read**

- Fig 1: lower allele-balance bias on the graph, measured on simulated damage and on real seeds, would justify graph mapping for grape ancient DNA.
- Fig 2 gives the depth above which imputation reaches the preregistered accuracy; seeds below it are analysed without imputation.
- Fig 3: changed assignments after graph mapping and imputation are listed; stable assignments strengthen the published conclusions; neither outcome is read as a new historical claim without support from the source papers.

## Preregistration

Before any data are analysed, fill in [`docs/PREREGISTRATION.md`](../../../../templates/PREREGISTRATION.md) for this project: hypotheses, primary outcome, sample inclusion rules, thresholds, stop rules and what will be reported if a hypothesis fails. Commit it with a date. Criteria from any earlier attempt are reference only and are not carried over.

## Data

| Module | Dataset |
|---|---|
| [DS14](../../data/DS14-ancient-grape-seeds/) | Archaeological grape seed sequencing |
| [DS02](../../data/DS02-grapepan-v1/) | Grapepan v1.0: T2T haplotypes, graphs and a 466-accession resequencing panel |
| [DS10](../../data/DS10-reseq-472-vitis/) | Resequencing of 472 Vitis accessions (and the 2017 domestication panel) |
| [DS12](../../data/DS12-reseq-204-magris2021/) | Resequencing of 204 V. vinifera accessions (Magris et al. 2021) |

**How each dataset is used**

| Module | Role in this project |
|---|---|
| DS14 | Archaeological seed reads |
| DS02 | Graph reference and haplotypes |
| DS10, DS12 | Modern panels: imputation reference and downsampling test samples |

New public data: none needed. Which recent seed studies have released reads is listed in DS14 [待确认 for 2026 studies].

## Analysis steps

Shared modules, in order:

1. [AM01 · Download and verify](../../analyses/AM01-download-and-verify/)
2. [AM17 · Ancient DNA processing](../../analyses/AM17-ancient-dna/)
3. [AM07 · Pangenome graph build and genotyping](../../analyses/AM07-graph-build-and-genotype/)
4. [AM13 · Ancestry and introgression](../../analyses/AM13-ancestry-and-introgression/)

Project-specific steps:

- Process seeds with nf-core/eager (AM17).
- Map to linear and graph references; measure bias.
- Downsample modern samples; test GLIMPSE2; then impute seeds.

**Stepwise work plan with tools**

| Step | Work | Tools (paper) | Output |
|---|---|---|---|
| 1 | Process seed reads: adapter removal, merging, damage profiles | nf-core/eager (AM17) | Clean BAMs |
| 2 | Map to PN_T2T and to the graph | bwa aln, vg giraffe or vg map (AM07) | Linear and graph BAMs |
| 3 | Reference bias on simulated damaged reads and real seeds | custom, gargammel-type simulation | Fig 1 |
| 4 | Downsample modern samples to seed depths; impute | GLIMPSE2 | Fig 2 |
| 5 | Impute seeds above the depth threshold; match to modern cultivars | GLIMPSE2, KING, AM13 | Fig 3 |

## Paper design and split

| Paper | Working title | Type | Figures |
|---|---|---|---|
| T1 | Graph mapping and imputation for ancient grape seeds | methods/application paper | Fig 1–3 |

Each paper: introduction from the gap above; one results section per figure; methods with tool versions from the modules; data availability listing every accession used and the derived tables.

## Risks and novelty check

- Risk: Very low coverage limits every analysis.
- Risk: Gains over linear mapping may be small.
- Risk: Whether raw reads for each ancient-seed dataset are public must be confirmed accession by accession [待确认].
- Novelty: checked against the existing work above (Crossref-verified DOIs). Repeat the search before writing; anything marked [待确认] is not yet verified.

## Risks and how to handle them

Added 2026-11-26. Each row names a risk, the evidence behind it, and a concrete check or fallback. Sources cited here were read for this section and their DOIs were checked on Crossref; preprints are marked.

| Area | Risk | Check or mitigation |
|---|---|---|
| Data access and form | Graph alignment and masking removed reference bias in low-coverage ancient genomes, but only when starting from raw reads; the authors urge publication of FASTQ files ([Koptekin et al. 2025](https://doi.org/10.1186/s13059-024-03462-w)). If only filtered BAMs are public, reads already lost to linear mapping cannot be recovered. | Check accession by accession whether raw FASTQ is public (DS14); test the graph gain only on datasets with raw reads. |
| New data | 49 pips from about 4,000 years in France now have genome-wide data ([Noraz et al. 2026](https://doi.org/10.1038/s41467-026-70166-z)). | Add these if raw reads are public; they also give independent samples for the test. |
| Reference bias | Low coverage and short fragments can strengthen reference bias in ancient data ([Günther et al. 2019](https://doi.org/10.1371/journal.pgen.1008302)). | Measure bias as the reference-allele fraction at known heterozygous sites, by mapping method. |
| Damage and contamination | Post-mortem damage and contamination from related DNA affect imputation; an ancient-DNA genotype caller (ATLAS) improved results on a heavily damaged genome ([Garrido Marques et al. 2024](https://doi.org/10.1038/s41598-024-56584-3)). | Trim or rescale damaged bases before imputation and compare with and without; estimate modern grape contamination where possible. |
| Imputation accuracy | In cattle, imputation from a 171-genome modern panel reached above 99.1% accuracy at variant sites at 0.25x, but recovered only about 58% of sites ([Erven et al. 2024](https://doi.org/10.1093/molbev/msae076)). Grape panels and haplotype structure differ. | Downsample high-coverage modern and ancient grape genomes to the observed depths and measure accuracy and recovery for grape directly. |
| Clones, synonyms and pedigree | Ancient pips can be clones of each other or of modern cultivars ([Noraz et al. 2026](https://doi.org/10.1038/s41467-026-70166-z)). | Run kinship and identity tests before treating pips as independent. |
| Sample size and power | Few pips have usable coverage. | Report per-sample results; pool only for the bias measurement. |
| Computing cost | Small for the pips; building the imputation panel is the larger step. | Reuse the project 08 panel. |

**Recent and competing work (search of 2024 to 2026 literature on 2026-11-26)**

- The French pip study is the main new dataset; methods for reducing reference bias in ancient genomes ([Koptekin et al. 2025](https://doi.org/10.1186/s13059-024-03462-w)) already show that graph alignment removes reference bias in low-coverage paleogenomes, so the grape test is an application.

**What would end the idea, and the fallback.** If raw reads are not public for most pips, or graph gains are below the preregistered threshold, the methods claim fails. The fallback is a short note on imputation accuracy for grape pips at low depth.

**Journal-level realism.** Specialty archaeogenomics or archaeological science journal.

## Reference study in another species

Added 2026-11-26. Published studies that already did this kind of work in another species, to plan the grape version against. Every DOI was checked on Crossref. Figures are described, not copied; a figure redrawn for a grape paper would be marked "Redrawn after" its source. The last bullet for each study lists what a grape results section would need; it is a planning suggestion, not a finding of that study.

### Martiniano et al. 2020

- **Paper:** [Martiniano et al. 2020](https://doi.org/10.1186/s13059-020-02160-7), *Genome Biology*.
- **Species:** Human (ancient DNA).
- **What was done:** Ancient DNA reads were mapped to a 1000 Genomes variation graph with vg and compared with linear mapping for reference bias and indel calling.
- **Figures:** Fig. 1 a sequence tube map of linear and graph mapping; Fig. 2 vg compared with bwa on simulated ancient DNA; Fig. 3 downsampling of high-coverage ancient samples; Fig. 4 indel calling.
- **What a grape results section would need:** reference bias measured by simulation; graph mapping of real samples; downsampling; population genetic analysis.

### Kistler et al. 2020

- **Paper:** [Kistler et al. 2020](https://doi.org/10.1073/pnas.2015560117), *PNAS* (PMC7777085). Licence CC BY-NC-ND 4.0: figures are not copied here; any redraw is marked "Redrawn after Kistler et al. 2020".
- **Species:** maize, archaeological cobs from El Gigante rock shelter (Honduras) compared with modern and other ancient maize.
- **What was done:** genome-wide data from archaeological maize suggested that improved South American varieties were reintroduced to Central America.
- **Figures:** Fig. 1 the cobs and a map; Fig. 2 genetic affinities (outgroup f3 statistics) and domestication status; Fig. 3 an admixture graph and genome size features.
- **What its results section needed:** affinity statistics that work at low coverage, a domestication status read from known loci, and an admixture graph with a reported fit.
- **Grape version:** the same three figures for ancient grape seeds, with graph alignment as the added step; affinity statistics are compared between linear and graph alignment to show whether reference bias changes the result (risk above).

### Q1-level bar

Target: a first-quartile (Q1) journal in plant science, genetics or evolution. Quartile lists change each year, so the journal is chosen from the current list at submission [to confirm]. To compete at that level, the grape paper needs: graph versus linear mapping on real ancient grape samples with downsampling and simulated reference bias, and a historical conclusion that is either confirmed or changed by the better mapping, as in the human ancient DNA study.

## Rough estimates

- Compute: small to medium [draft]
- Effort: 2–3 months for one person [draft]
- Target: archaeogenomics journal [draft]

## Suggested journal level (suggestion only)

**Specialty journal (archaeogenomics or archaeological science); mid-field if assignments change.** Grape seed papers read here appeared in *Nature Plants*, *PNAS*, *Nature Communications* and *Journal of Archaeological Science*; the method papers in *Genome Biology*, *Nature Genetics* and *PeerJ*. A methods test on existing seeds fits a specialty venue. This is a suggestion, not a decision; impact factors are not used.

## Continue on HPC

Run each step as its own job, in this order. Every job writes `.DONE` or `.FAILED` and a log; the next step starts only after `.DONE`. Template and rules: [`docs/HPC_JOBS.md`](../../../../templates/HPC_JOBS.md).

| Order | Step | Main tools | Resources (rough) |
|---|---|---|---|
| 1 | [AM01](../../analyses/AM01-download-and-verify/) Download and verify | ncbi-datasets-cli, sra-tools, ENA FTP / Aspera | 1–4 CPU, 4 GB, network; array over files |
| 2 | [AM17](../../analyses/AM17-ancient-dna/) Ancient DNA processing | nf-core/eager, mapDamage2, vg | 8 CPU, 32 GB per sample |
| 3 | [AM07](../../analyses/AM07-graph-build-and-genotype/) Pangenome graph build and genotyping | Minigraph-Cactus, PGGB, vg | 32–64 CPU, 256–512 GB for graph builds; 16 CPU, 64 GB per sample for giraffe |
| 4 | [AM13](../../analyses/AM13-ancestry-and-introgression/) Ancestry and introgression | ADMIXTURE, Dsuite, ADMIXTOOLS 2 | 8 CPU, 32 GB |

Public inputs: [DS14](../../data/DS14-ancient-grape-seeds/), [DS02](../../data/DS02-grapepan-v1/), [DS10](../../data/DS10-reseq-472-vitis/), [DS12](../../data/DS12-reseq-204-magris2021/).

## References

- Ramos-Madrigal et al. 2019. Palaeogenomic insights into the origins of French grapevine diversity. *Nature Plants*. [doi:10.1038/s41477-019-0437-5](https://doi.org/10.1038/s41477-019-0437-5)
- Cohen et al. 2023. Ancient DNA from a lost Negev Highlands desert grape reveals a Late Antiquity wine lineage. *Proceedings of the National Academy of Sciences*. [doi:10.1073/pnas.2213563120](https://doi.org/10.1073/pnas.2213563120)
- Noraz et al. 2026. Ancient DNA reveals 4000 years of grapevine diversity, viticulture and clonal propagation in France. *Nature Communications*. [doi:10.1038/s41467-026-70166-z](https://doi.org/10.1038/s41467-026-70166-z)
- Inanli et al. 2026. Grapevine cultivation at Cetamura del Chianti: multiproxy evidence for centuries of continuity from the Etruscans to the Romans. *Journal of Archaeological Science*. [doi:10.1016/j.jas.2026.106605](https://doi.org/10.1016/j.jas.2026.106605)
- Fellows Yates et al. 2021. Reproducible, portable, and efficient ancient genome reconstruction with nf-core/eager. *PeerJ*. [doi:10.7717/peerj.10947](https://doi.org/10.7717/peerj.10947)
- Liu et al. 2024. Grapevine pangenome facilitates trait genetics and genomic breeding. *Nature Genetics*. [doi:10.1038/s41588-024-01967-5](https://doi.org/10.1038/s41588-024-01967-5)
- Martiniano et al. 2020. Removing reference bias and improving indel calling in ancient DNA data analysis by mapping to a sequence variation graph. *Genome Biology*. [doi:10.1186/s13059-020-02160-7](https://doi.org/10.1186/s13059-020-02160-7)
- Rubinacci et al. 2023. Imputation of low-coverage sequencing data from 150,119 UK Biobank genomes. *Nature Genetics*. [doi:10.1038/s41588-023-01438-3](https://doi.org/10.1038/s41588-023-01438-3)
- Wales et al. 2016. The limits and potential of paleogenomic techniques for reconstructing grapevine domestication. *Journal of Archaeological Science*. [doi:10.1016/j.jas.2016.05.014](https://doi.org/10.1016/j.jas.2016.05.014)
- Koptekin et al. 2025. Pre-processing of paleogenomes: mitigating reference bias and postmortem damage in ancient genome data. *Genome Biology*. [doi:10.1186/s13059-024-03462-w](https://doi.org/10.1186/s13059-024-03462-w)
- Günther et al. 2019. The presence and impact of reference bias on population genomic studies of prehistoric human populations. *PLOS Genetics*. [doi:10.1371/journal.pgen.1008302](https://doi.org/10.1371/journal.pgen.1008302)
- Garrido Marques et al. 2024. Assessing the impact of post-mortem damage and contamination on imputation performance in ancient DNA. *Scientific Reports*. [doi:10.1038/s41598-024-56584-3](https://doi.org/10.1038/s41598-024-56584-3)
- Erven et al. 2024. A High-Coverage Mesolithic Aurochs Genome and Effective Leveraging of Ancient Cattle Genomes Using Whole Genome Imputation. *Molecular Biology and Evolution*. [doi:10.1093/molbev/msae076](https://doi.org/10.1093/molbev/msae076)
- Kistler et al. 2020. Archaeological Central American maize genomes suggest ancient gene flow from South America. *Proceedings of the National Academy of Sciences*. [doi:10.1073/pnas.2015560117](https://doi.org/10.1073/pnas.2015560117)
