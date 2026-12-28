# 25. Transposable-element annotation methods, library curation and automation

中文：转座元件注释方法、文库整理与自动化

Not scored (see docs/RANKING.md; projects 23 to 26 were added after the ranking) · Tier: Medium [draft] · Origin: continued: outline written earlier, restarted here from published sources · Status: draft, 2026-11-25 · Progress: [STATUS.md](STATUS.md)

## 2026-12-28 Overhaul & Overlap Audit

**Audit class:** `PARTIAL_OVERLAP_REFRAME`

**Overlap (2025–2026):** Wang 2025 (Research Square, [doi:10.21203/rs.3.rs-5867196/v1](https://doi.org/10.21203/rs.3.rs-5867196/v1)) introduced PanTE and reports about 26% more TE annotation than EDTA on grapevine; Kania 2026 (Mobile DNA, [doi:10.1186/s13100-026-00405-z](https://doi.org/10.1186/s13100-026-00405-z)) provides a general TE benchmarking workflow.

**Updated plan:** Keep as internal infrastructure that releases a versioned TE library for [project 14](../14-te-insertion-polymorphisms-cultivated/README.md) and [project 27](../27-model-based-te-and-tandem-repeats/README.md). Compare [panHiTE](https://github.com/CSU-KangHu/HiTE) (Hu 2026 (Plant Commun, [doi:10.1016/j.xplc.2025.101669](https://doi.org/10.1016/j.xplc.2025.101669); registered online 2025-12-10, issue year 2026)), [EarlGrey](https://github.com/TobyBaril/EarlGrey), [TEtrimmer](https://github.com/qjiangzhao/TEtrimmer) and [EDTA](https://github.com/oushujun/EDTA).

**Required changes and references:**

- Record the sha256 of each library version. Soft-masking uses the trusted curated library with RepeatMasker `-xsmall`.
- Reference: [TE-Lib/docs/WORKFLOW.md](https://github.com/Xuzhen-Li/TE-Lib/blob/main/docs/WORKFLOW.md), [TE-Lib/docs/detection/tools_and_pipelines.md](https://github.com/Xuzhen-Li/TE-Lib/blob/main/docs/detection/tools_and_pipelines.md), [gene-structure-annotation/docs/TRUSTED_TE_PATH.md](https://github.com/Xuzhen-Li/gene-structure-annotation/blob/main/docs/TRUSTED_TE_PATH.md). [TE-Lib/scripts/03_run_edta.sh](https://github.com/Xuzhen-Li/TE-Lib/blob/main/scripts/03_run_edta.sh), [TE-Lib/scripts/04_run_repeatmodeler_repeatmasker.sh](https://github.com/Xuzhen-Li/TE-Lib/blob/main/scripts/04_run_repeatmodeler_repeatmasker.sh) and [TE-Lib/scripts/05_run_tesorter.sh](https://github.com/Xuzhen-Li/TE-Lib/blob/main/scripts/05_run_tesorter.sh) are command wrappers.

Before running, lock quantitative gates with the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md). Where the older text below conflicts with this section, this section applies.

## Figures

Illustrations from published open-access papers and public photograph collections, shown here for background. They are not results of this project. Sources and licences are given under each figure; all figures are also listed on the [figure gallery](../../../../figures/verified_20261224/README.md).

![The Extensive de-novo TE Annotator (EDTA) pipeline.](../../../../figures/verified_20261227/P25_ou2019_fig5_edta_workflow.jpg)

*The Extensive de-novo TE Annotator (EDTA) pipeline.* Ou, Su, Liao, Chougule, Agda, Hellinga et al. (2019). *Genome Biology*, Fig. 5. [doi:10.1186/s13059-019-1905-y](https://doi.org/10.1186/s13059-019-1905-y) (PMC6913007). Licence: CC BY 4.0; reproduced unchanged.

![Annotation and classification performance of general repeat annotators compared with the curated rice TE annotation.](../../../../figures/verified_20261227/P25_ou2019_fig2_repeat_annotator_benchmark.jpg)

*Annotation and classification performance of general repeat annotators compared with the curated rice TE annotation.* Ou, Su, Liao, Chougule, Agda, Hellinga et al. (2019). *Genome Biology*, Fig. 2. [doi:10.1186/s13059-019-1905-y](https://doi.org/10.1186/s13059-019-1905-y) (PMC6913007). Licence: CC BY 4.0; reproduced unchanged.

![Overview of the steps in manual curation of a putative TE family.](../../../../figures/verified_20261227/P25_goubert2022_fig2_manual_curation_overview.jpg)

*Overview of the steps in manual curation of a putative TE family.* Goubert, Craig, Bilat, Peona, Vogan, Protasio (2022). *Mobile DNA*, Fig. 2. [doi:10.1186/s13100-021-00259-7](https://doi.org/10.1186/s13100-021-00259-7) (PMC8969392). Licence: CC BY 4.0; reproduced unchanged.

![TEtrimmer improves the discovery of intact TEs compared with EDTA and RepeatModeler2.](../../../../figures/verified_20261227/P25_qian2025_fig6_tetrimmer_benchmark_intact_tes.jpg)

*TEtrimmer improves the discovery of intact TEs compared with EDTA and RepeatModeler2.* Qian, Xue, Ou, Mann, Storer, Fürtauer et al. (2025). *Nature Communications*, Fig. 6. [doi:10.1038/s41467-025-63889-y](https://doi.org/10.1038/s41467-025-63889-y) (PMC12462492). Licence: CC BY 4.0; reproduced unchanged.


## Scope update (2026-12-16)

Added 2026-12-16. Where this section differs from the scope update of 2026-11-26 or from the plan below, this section applies. Earlier text is kept unchanged.

The 2026-11-26 decision still holds: the broad methods survey stays an appendix, and the paper is a grape benchmark plus a versioned recommended library. The benchmark set is widened from PN_T2T plus one wild haplotype to the **18** T1 TE annotations that already exist. Those 18 files are not produced by a new EDTA run. All 18 are T1: 14 Eurasian cultivated, two East Asian wild (*V. retordii*) and two Shine Muscat. CDS extracted with `gffread -x` from the **205** paired gene annotations of [project 28](../28-hq-genome-inclusion-panels/README.md) mask coding sequence, so gene fragments are not collected into the library. Until that extraction, gene-region filtering is unfinished. The 17 protein files do not replace the CDS. The two Shine Muscat annotations stay in the benchmark as a hybrid positive control. A pure-species file of the other 16 may be released beside it. Both files carry a version.

The pilot is still P2, 12 assemblies. If the pipeline choice flips a downstream gene overlap, or an insertion call in [project 14](../14-te-insertion-polymorphisms-cultivated/README.md), that flip is a main result. If it does not flip, robustness is the main result, as the 2026-11-26 fallback said. No new de novo annotation is opened on the 249 primaries until the P2 library version is frozen.

Order: this P2 library is frozen first, project 14 then uses it for cultivated insertions, and [project 27](../27-model-based-te-and-tandem-repeats/README.md) only then measures content and genome size on the 249. The three steps do not open de novo annotation in parallel.

The working target remains a methods case study beside Kania et al. 2026 and Ou et al. 2019, at the level of *Mobile DNA* or *BMC Genomics*. If the library changes a conclusion of project 05 or project 14, the target of the methods paper can be reconsidered. That reconsideration is not made in advance. No impact factor is stated here.

## Gap

TE annotation methods are described tool by tool, and benchmarks compare a few tools at a time. A methods-centred survey that treats detection, manual curation, curation automation and the evidence used to judge annotation quality as one connected topic, with plant assemblies as the main thread and published grape annotations as case studies, was not found [待确认: repeat the search before writing].

**Existing work and background survey**

The Wicker system and its 80-80-80 family rule are the common classification frame ([Wicker et al. 2007](https://doi.org/10.1038/nrg2165)); it is a convention, not a biological boundary. Variation in TE annotation between projects can change biological conclusions on new assemblies ([Platt et al. 2016](https://doi.org/10.1093/gbe/evw009)).

Detection: Dfam holds TE families, sequence models and genome annotations for many species ([Storer et al. 2021](https://doi.org/10.1186/s13100-020-00230-y)); RepeatModeler2 automates de novo family discovery ([Flynn et al. 2020](https://doi.org/10.1073/pnas.1921046117)); LTR_retriever identifies LTR retrotransposons with high specificity and builds LTR libraries ([Ou and Jiang 2018](https://doi.org/10.1104/pp.17.01310)); TEsorter classifies LTR retrotransposons in plant genomes ([Zhang et al. 2022](https://doi.org/10.1093/hr/uhac017)); a benchmark of annotation methods led to the EDTA pipeline ([Ou et al. 2019](https://doi.org/10.1186/s13059-019-1905-y)); TE families can be identified from pangenome polymorphisms ([Sierra and Durbin 2024](https://doi.org/10.1186/s13100-024-00323-y)).

Curation: a practical guide sets out manual curation of TE consensus sequences ([Goubert et al. 2022](https://doi.org/10.1186/s13100-021-00259-7)); MCHelper automates curation of TE libraries across eukaryotes ([Orozco-Arias et al. 2024](https://doi.org/10.1101/gr.278821.123)); TEtrimmer automates and replaces key steps of manual curation ([Qian et al. 2025](https://doi.org/10.1038/s41467-025-63889-y)).

Grape case study: a retrotransposon insertion in VvmybA1 is associated with loss of skin pigmentation in white cultivars ([Kobayashi et al. 2004](https://doi.org/10.1126/science.1095011)); PN_T2T released a TE annotation with the assembly ([Shi et al. 2023](https://doi.org/10.1093/hr/uhad061)).

**How this project differs**

The current plan is the scope update of 2026-11-26 below, not the earlier survey-only wording. That update releases a versioned recommended grape TE library from the TE_Bench case study. This project does not produce an insertion-polymorphism catalogue; project 14 remains that analysis.

## Question

How have TE detection, curation and automation methods developed, what evidence is used to judge whether an annotation is good, and what do published grape annotations show about current practice?

## Scope update (2026-11-26)

Added 2026-11-26. This section narrows or reframes the plan above; where the two differ, this section applies. Earlier text is kept unchanged.

**New scope: a grape case study with TE_Bench only.** The broad methods survey is dropped because general surveys and benchmarks exist ([Kania et al. 2026](https://doi.org/10.1186/s13100-026-00405-z); [Ou et al. 2019](https://doi.org/10.1186/s13059-019-1905-y)). The project now benchmarks current TE annotation pipelines on PN_T2T and one wild haplotype, and measures how the choice of pipeline changes downstream grape results.

Target: a first-quartile (Q1) journal in plant science, genetics or evolution. Quartile lists change each year, so the journal is chosen from the current list at submission [to confirm]. The points below are what the paper needs to compete at that level.

- Recall and precision per TE class from TE_Bench simulations, plus a curated grape family set as a partial standard.
- At least one downstream test: how TE insertion polymorphism calls (project 14) and gene PAV (project 05) change with the pipeline.
- A recommended grape TE library released with versioned files.
- A short comparison with the rice benchmark in the reference study below.

**Fallback.** If downstream calls do not change with the pipeline, report that robustness as the main result.

## Planned figures and tables

No results are given here. A survey article has no hypotheses in the test sense; each row says what the item must contain and how it is checked.

| Figure or table | Purpose | Criterion |
|---|---|---|
| Fig 1. Timeline of method families | Show generations of detection, curation and automation methods. | Only tools with a published paper that was opened; preprint-only tools in a separate note. |
| Table 1. Tools by task | Compare inputs, outputs, TE classes covered and evaluation used in each tool paper. | Quoted from the tool paper or official documentation; no performance claims beyond what the paper reports. |
| Table 2. Evaluation evidence | List benchmark designs and quality measures (for example family completeness, false positives, classification accuracy). | From published benchmarks only. |
| Table 3. Published grape TE annotations and libraries | Case study. | Only deposits whose accession was opened; DS01 Zenodo 7751391 and pangenome deposits [待确认: which include TE annotations]. |

## Preregistration

Before drafting, fill in [`docs/PREREGISTRATION.md`](../../../../templates/PREREGISTRATION.md) for this project as an outline lock: scope, inclusion rules for papers and tools, cut-off date for preprints, and the journal's limits. Commit it with a date. Plans from any earlier attempt are reference only and are not carried over.

## Data

| Module | Dataset |
|---|---|
| [DS01](../../data/DS01-pn40024-references/) | PN40024 references: PN_T2T (v5), PN40024.v4 and 12X |
| [DS02](../../data/DS02-grapepan-v1/) | Grapepan v1.0: T2T haplotypes, graphs and a 466-accession resequencing panel |
| [DS03](../../data/DS03-vitis-super-pangenome-72/) | Vitis super-pangenome: 72 haplotype-resolved accessions |

The TE annotation file of PN_T2T is in Zenodo 7751391 (DS01). The main input is the published literature. New public data: none needed.

## Analysis steps

**Stepwise work plan**

| Step | Work | Tools or sources | Output |
|---|---|---|---|
| 1 | Lock scope, inclusion rules and journal in the outline lock | PREREGISTRATION template | Locked outline |
| 2 | Systematic literature search; record every DOI opened | Crossref, OpenAlex, publisher pages | Source table |
| 3 | Extract tool features from tool papers and documentation | manual extraction | Table 1 |
| 4 | Extract benchmark designs and measures | manual extraction | Table 2 |
| 5 | List grape TE annotations and libraries with accessions | DS01, DS02, DS03 | Table 3 |
| 6 | Draft sections: detection, curation, automation, evaluation, long-read and pangenome annotation | text | Manuscript |

## Expected results and how they will be read

- The article gives a map of methods and the evidence behind them; it makes no new performance claims.
- Table 3 shows how grape annotations were made and deposited; gaps (for example missing libraries) are reported as observations, not as errors of the source projects.
- Where this section differs from the scope update of 2026-11-26, that update applies: the current plan releases a versioned recommended grape TE library and reports TE_Bench recall and precision on public grape assemblies. It still does not produce an insertion-polymorphism catalogue.

## Paper design and split

| Paper | Working title | Type | Figures |
|---|---|---|---|
| M1 | Transposable-element annotation in plant genomes: detection, curation and automation | methods survey article | Fig 1, Tables 1–3 |

Each paper: introduction from the gap above; one section per method family; data availability listing every accession named in the case study.

## Risks and novelty check

- Risk: The field moves fast; a preprint cut-off date must be fixed.
- Risk: Overlap with project 14 and the TE-Lib catalogue; the split in docs/DEFAULTS.md applies.
- Risk: Several recent survey articles on TE annotation may exist [待确认].
- Novelty: checked against the existing work above (Crossref-verified DOIs). Repeat the search before writing; anything marked [待确认] is not yet verified.

## Risks and how to handle them

Added 2026-11-26. Each row names a risk, the evidence behind it, and a concrete check or fallback. Sources cited here were read for this section and their DOIs were checked on Crossref; preprints are marked.

| Area | Risk | Check or mitigation |
|---|---|---|
| Crowded topic | A survey of TE annotation software with best practices exists ([Loreto et al. 2023](https://doi.org/10.1590/1678-4685-gmb-2023-0138)), as does a benchmarking workflow for annotation pipelines ([Kania et al. 2026](https://doi.org/10.1186/s13100-026-00405-z)). | Narrow the scope to what grape annotations show about practice, and to evidence for judging annotation quality; cite the general surveys rather than repeating them. |
| No ground truth | Gold-standard TE databases are incomplete even for well-studied species ([Hu et al. 2024](https://doi.org/10.1038/s41467-024-49912-8)), and automatic consensus sequences are often incomplete, so manual curation is still considered essential ([Peona et al. 2024](https://doi.org/10.1186/s13100-024-00319-8)). | Use simulated genomes from TE_Bench for recall and precision; use curated grape families only as a partial truth set. |
| Classification granularity | Lineage-level LTR classification from protein domains (DANTE and DANTE_LTR) is finer than superfamily labels ([Novák et al. 2024](https://doi.org/10.1093/nargab/lqae113)). | Report results at superfamily and at lineage level; state which level each grape annotation used. |
| Fast-moving field | New tools keep appearing (see above). | Fix a literature cut-off date and list later tools in an appendix without evaluating them. |
| Data access and licence | Published grape TE annotations are part of assembly releases (DS01 and others, [data/DOWNLOADS.md](../../data/DOWNLOADS.md)). | Record the version of each annotation file used. |
| Sample size, clones and pooling | This is a methods study, not a population sample, so these risks do not apply. | None. |
| Computing cost | Running several pipelines on several grape genomes is the main cost. | Benchmark on one chromosome first. |

**Recent and competing work (search of 2024 to 2026 literature on 2026-11-26)**

- The general survey and benchmark space is occupied by the works above. A grape-specific comparison of published annotations was not found.

**What would end the idea, and the fallback.** If a comprehensive plant TE annotation survey appears before writing, the general part is redundant. The fallback is a grape case study benchmarking pipelines on PN_T2T with TE_Bench.

**Journal-level realism.** Specialty mobile DNA or plant genome journal.

## Reference study in another species

Added 2026-11-26. Published studies that already did this kind of work in another species, to plan the grape version against. Every DOI was checked on Crossref. Figures are described, not copied; a figure redrawn for a grape paper would be marked "Redrawn after" its source. The last bullet for each study lists what a grape results section would need; it is a planning suggestion, not a finding of that study.

### Ou et al. 2019

- **Paper:** [Ou et al. 2019](https://doi.org/10.1186/s13059-019-1905-y), *Genome Biology* (PMC6913007). Licence CC BY 4.0: figures may be reused with credit; none are copied here.
- **Species:** rice (curated library as the standard), with maize and *Drosophila* to test the resulting pipeline.
- **What was done:** TE annotation programs were scored against a curated rice library for LTR retrotransposons, TIR elements, MITEs and Helitrons with sensitivity, specificity, accuracy, precision, FDR and F1; the best programs were combined into EDTA, which was then shown to be robust in maize and *Drosophila*.
- **Figures:** Fig. 1 the scoring metrics; Fig. 2 general repeat annotators against the curated annotation; Fig. 3 LTR programs; Fig. 4 DNA transposon programs; Fig. 5 the EDTA workflow; Fig. 6 misclassification rates with curated rice and maize libraries.
- **What its results section needed:** a curated standard, per-class metrics for every program, and a test in species not used for tuning.
- **Grape version:** Fig. 1 to 4 equivalents for current pipelines on PN_T2T, with TE_Bench simulations as the standard and curated grape families as a partial one; the added result is how much annotation choice changes downstream calls in projects 05 and 14 (see Scope update above).
- **Further results a grape version would need:** a curated reference annotation; a tool benchmark; a pipeline; quality checks of the library.

### Kania et al. 2026

Added 2026-11-27. Figure numbers, figure contents and the results below were read in the paper text and figure legends.

- **Paper:** [Kania et al. 2026](https://doi.org/10.1186/s13100-026-00405-z), *Mobile DNA*, volume 17, article 27 (PMC13656589). Licence CC BY-NC-ND 4.0: figures may not be adapted; none are copied here, and any grape figure is drawn from grape results. The journal quartile was not checked [to confirm].
- **Species:** simulated 100 Mb sequences modelled on *Arabidopsis thaliana*, *Drosophila melanogaster*, human, the bat *Myotis lucifugus* and *Saccharomyces cerevisiae*; real *D. melanogaster* sequence for a second test.
- **What was done:** TE_Bench is a Snakemake workflow with three stages: simulate DNA with artificially evolved TEs, build the reference annotation, and benchmark. EDTA, RepeatModeler2 and Earl Grey were scored per base pair on sensitivity, specificity, accuracy, precision, false discovery rate, F1 and Matthews correlation coefficient (MCC), and by TE class, nesting and divergence from the family consensus. With default settings RepeatModeler2 and Earl Grey scored similarly and above EDTA. Earl Grey missed many LINE-dependent elements because an internal RepeatMasker step masked small tRNA-derived SINEs. On real *D. melanogaster* data, consensus sequences built from different read types and mappers gave different annotations; long reads mapped with BWA scored best, but long reads mapped with minimap2 or pbmm2 scored below short reads mapped with BWA.
- **Figures:** Fig. 1 the workflow; Fig. 2 how the metrics are calculated and MCC; Fig. 3 radar plots of performance on the five simulated sequences; Fig. 4 coverage of each TE subclass in the bat sequence; Fig. 5 coverage of nested against host TEs; Fig. 6 coverage against identity to the consensus; Fig. 7 heatmaps of misclassification and redundancy for EDTA. Table 1 gives the real-data comparison by read type and mapper.
- **What its results section needed:** a simulation with known truth, per-class metrics for each pipeline, views by subclass, nesting and divergence, and one real-data example.
- **Grape version and what grape adds:** the project already adopts TE_Bench (see Scope update above), so this paper is the method reference. The equivalents of Fig. 3 (one radar per genome: PN_T2T and a wild haplotype), Fig. 4 and Fig. 7 follow from running it on grape. TE_Bench is a methods resource, and the grape paper cannot stop at a run on a new genome: for a Q1 journal the added result is how much the pipeline changes the downstream calls of projects 05 and 14, together with the released grape library (see Scope update above).
- **Further results a grape version would need:** metrics per TE class on a grape-modelled simulation; a nesting and divergence view for the pipelines used; a real-data check on one grape haplotype with the curated families as the partial standard.

### Q1-level bar

Target: a first-quartile (Q1) journal in plant science, genetics or evolution. Quartile lists change each year, so the journal is chosen from the current list at submission [to confirm]. To compete at that level, the grape paper needs the points listed in the Scope update section above, which applies to this project.

## Rough estimates

- Compute: none to small [draft]
- Effort: 2–3 months for one person [draft]
- Target: genome biology or mobile DNA journal [draft]

## Suggested journal level (suggestion only)

**Specialty journal (mobile DNA or plant genome biology).** Comparable methods guides and benchmarks read here appeared in *Mobile DNA*, *Genome Biology and Evolution* and *Genome Biology*; the classification frame appeared in *Nat Rev Genet*. A methods survey with a grape case study fits a specialty venue; a broad survey journal is possible only if the scope covers all eukaryotes [待确认]. This is a suggestion, not a decision; impact factors are not used.

## Continue on HPC

No HPC jobs are needed. Optional: run AM01 only to fetch and checksum the grape annotation files named in Table 3. Template and rules: [`docs/HPC_JOBS.md`](../../../../templates/HPC_JOBS.md).

| Order | Step | Main tools | Resources (rough) |
|---|---|---|---|
| 1 | [AM01](../../analyses/AM01-download-and-verify/) Download and verify (optional) | Zenodo API, ncbi-datasets-cli | 1–4 CPU, 4 GB, network |

Public inputs: [DS01](../../data/DS01-pn40024-references/), [DS02](../../data/DS02-grapepan-v1/), [DS03](../../data/DS03-vitis-super-pangenome-72/).

## References

- Flynn et al. 2020. RepeatModeler2 for automated genomic discovery of transposable element families. *Proceedings of the National Academy of Sciences*. [doi:10.1073/pnas.1921046117](https://doi.org/10.1073/pnas.1921046117)
- Goubert et al. 2022. A beginner’s guide to manual curation of transposable elements. *Mobile DNA*. [doi:10.1186/s13100-021-00259-7](https://doi.org/10.1186/s13100-021-00259-7)
- Kobayashi et al. 2004. Retrotransposon-Induced Mutations in Grape Skin Color. *Science*. [doi:10.1126/science.1095011](https://doi.org/10.1126/science.1095011)
- Orozco-Arias et al. 2024. MCHelper automatically curates transposable element libraries across eukaryotic species. *Genome Research*. [doi:10.1101/gr.278821.123](https://doi.org/10.1101/gr.278821.123)
- Ou et al. 2018. LTR_retriever: A Highly Accurate and Sensitive Program for Identification of Long Terminal Repeat Retrotransposons. *Plant Physiology*. [doi:10.1104/pp.17.01310](https://doi.org/10.1104/pp.17.01310)
- Ou et al. 2019. Benchmarking transposable element annotation methods for creation of a streamlined, comprehensive pipeline. *Genome Biology*. [doi:10.1186/s13059-019-1905-y](https://doi.org/10.1186/s13059-019-1905-y)
- Platt et al. 2016. Accurate Transposable Element Annotation Is Vital When Analyzing New Genome Assemblies. *Genome Biology and Evolution*. [doi:10.1093/gbe/evw009](https://doi.org/10.1093/gbe/evw009)
- Qian et al. 2025. TEtrimmer: a tool to automate the manual curation of transposable elements. *Nature Communications*. [doi:10.1038/s41467-025-63889-y](https://doi.org/10.1038/s41467-025-63889-y)
- Shi et al. 2023. The complete reference genome for grapevine (Vitis vinifera L.) genetics and breeding. *Horticulture Research*. [doi:10.1093/hr/uhad061](https://doi.org/10.1093/hr/uhad061)
- Sierra et al. 2024. Identification of transposable element families from pangenome polymorphisms. *Mobile DNA*. [doi:10.1186/s13100-024-00323-y](https://doi.org/10.1186/s13100-024-00323-y)
- Storer et al. 2021. The Dfam community resource of transposable element families, sequence models, and genome annotations. *Mobile DNA*. [doi:10.1186/s13100-020-00230-y](https://doi.org/10.1186/s13100-020-00230-y)
- Wicker et al. 2007. A unified classification system for eukaryotic transposable elements. *Nat Rev Genet*. [doi:10.1038/nrg2165](https://doi.org/10.1038/nrg2165)
- Zhang et al. 2022. TEsorter: An accurate and fast method to classify LTR-retrotransposons in plant genomes. *Horticulture Research*. [doi:10.1093/hr/uhac017](https://doi.org/10.1093/hr/uhac017)
- Loreto et al. 2023. The good, the bad and the ugly of transposable elements annotation tools. *Genetics and Molecular Biology*. [doi:10.1590/1678-4685-gmb-2023-0138](https://doi.org/10.1590/1678-4685-gmb-2023-0138)
- Kania et al. 2026. TE_Bench: a foundational benchmarking workflow for transposable element annotation pipelines. *Mobile DNA*. [doi:10.1186/s13100-026-00405-z](https://doi.org/10.1186/s13100-026-00405-z)
- Hu et al. 2024. HiTE: a fast and accurate dynamic boundary adjustment approach for full-length transposable element detection and annotation. *Nature Communications*. [doi:10.1038/s41467-024-49912-8](https://doi.org/10.1038/s41467-024-49912-8)
- Peona et al. 2024. Teaching transposon classification as a means to crowd source the curation of repeat annotation – a tardigrade perspective. *Mobile DNA*. [doi:10.1186/s13100-024-00319-8](https://doi.org/10.1186/s13100-024-00319-8)
- Novák et al. 2024. DANTE and DANTE_LTR: lineage-centric annotation pipelines for long terminal repeat retrotransposons in plant genomes. *NAR Genomics and Bioinformatics*. [doi:10.1093/nargab/lqae113](https://doi.org/10.1093/nargab/lqae113)
