# 06. A genus-wide NLR catalogue with integrated domains and collapse checks

中文：带塌缩核查和整合结构域的葡萄属泛 NLR 组

> **Closed / scooped (2027-01-02).** A genus-wide NLR catalogue is already published: Guo 2025 (Nature Genetics, [doi:10.1038/s41588-025-02111-7](https://doi.org/10.1038/s41588-025-02111-7)) built an NLR repertoire across 72 accessions, and the preprint of Wang 2026 (bioRxiv, [doi:10.64898/2026.04.20.719760](https://doi.org/10.64898/2026.04.20.719760); published in Nature Plants, [doi:10.1038/s41477-026-02442-1](https://doi.org/10.1038/s41477-026-02442-1)) has a dedicated pan-NLRome section. The usable remainder, the ratio of DNA copies to intact coding copies in NLR neighbourhoods, moves to project 34.
> **已关闭 / 已被抢先（2027-01-02）。** 葡萄属范围的 NLR 目录已经发表：Guo 2025（Nature Genetics，[doi:10.1038/s41588-025-02111-7](https://doi.org/10.1038/s41588-025-02111-7)）在 72 份材料中建立了 NLR 组成，Wang 2026 的预印本（bioRxiv，[doi:10.64898/2026.04.20.719760](https://doi.org/10.64898/2026.04.20.719760)；已发表于 Nature Plants，[doi:10.1038/s41477-026-02442-1](https://doi.org/10.1038/s41477-026-02442-1)）有专门的泛 NLR 组部分。仍可用的部分，即 NLR 邻近区域中 DNA 拷贝与完整编码拷贝的比例，移到课题 34。

Rank 6 of 22 (score F 3 + N 2 + E 2 = 7; see docs/RANKING.md) · Tier: Medium (E = 2, effort range ending after 6 weeks and by 4 months) · Origin: continued: started earlier and restarted here from public data under a new preregistration · Status: draft v0.3.2, 2026-11-14

## 2026-12-28 Overhaul & Overlap Audit

**Audit class:** `SCOOPED_OR_CROWDED` · **Crowded / Pivot recommended**

**Overlap (2025–2026):** Guo 2025 (Nat Genet, [doi:10.1038/s41588-025-02111-7](https://doi.org/10.1038/s41588-025-02111-7)) already built an NLR repertoire across 72 accessions. The preprint Wang 2026 (bioRxiv, [doi:10.64898/2026.04.20.719760](https://doi.org/10.64898/2026.04.20.719760)) of Wang 2026 (Nat Plants, [doi:10.1038/s41477-026-02442-1](https://doi.org/10.1038/s41477-026-02442-1)) has a dedicated Pan-NLRome section and links NLR expansion to Helitrons. See also Massonnet 2025 (G3, [doi:10.1093/g3journal/jkaf250](https://doi.org/10.1093/g3journal/jkaf250)) and Marsan 2025 (Theor Appl Genet, [doi:10.1007/s00122-025-04959-z](https://doi.org/10.1007/s00122-025-04959-z)).

**Updated plan:** Crowded / Pivot recommended. Archive or keep only as a methods validation set. The usable remainder, the ratio of DNA copies to intact coding copies in NLR neighbourhoods following Xiong 2026 (bioRxiv, [doi:10.64898/2026.09.10.750634](https://doi.org/10.64898/2026.09.10.750634)) and Teasdale 2025 (Cell Host Microbe, [doi:10.1016/j.chom.2025.07.011](https://doi.org/10.1016/j.chom.2025.07.011)), moves to [project 34](../34-vitis-paralog-resolved-cnv/README.md).

**Required changes and references:**

- [gene-function-annotation/pipeline/F8_run.sh](https://github.com/Xuzhen-Li/gene-function-annotation/blob/main/pipeline/F8_run.sh) and [gene-function-annotation/pipeline/F8b_nlr_to_families.py](https://github.com/Xuzhen-Li/gene-function-annotation/blob/main/pipeline/F8b_nlr_to_families.py) give a candidate list from InterProScan output, not an NLR cluster CNV pipeline.

The older plan below is kept as a record.

## Figures

Illustrations from published open-access papers and public photograph collections, shown here for background. They are not results of this project. Sources and licences are given under each figure; all figures are also listed on the [figure gallery](../../../../figures/verified_20261224/README.md).

![Domain classes of NLR immune receptors.](../../../../figures/verified_20261224/G13_M102_nlr_domain_classes_PMC13666908_fig1.png)

*Domain classes of NLR immune receptors.* Huang J (2026). *Plants*, Fig. 1. [doi:10.3390/plants15193007](https://doi.org/10.3390/plants15193007) (PMC13666908). Licence: CC BY 4.0; converted from WebP to PNG, content unchanged.


## Scope update (2026-12-16)

Added 2026-12-16. Where this section differs from the plan below, this section applies. Earlier text is kept unchanged.

This folder stays its own directory and is section 2 of one paper with [project 05](../05-gene-pav-across-pangenomes/README.md). The sample list, the deduplication key and the projection rules are the 2026-12-16 scope update on that page: the **49** rule D gene-annotation assemblies from balanced panel P3, not the old 51. The two excluded assemblies are the T4 *V. hancockii* and *V. berlandieri* assemblies.

The technical replicates this page asked for and never counted are the same-slot republications in [project 29](../29-assembly-republish-concordance/README.md) (26 materials, 40 slots, 81 comparison rows, 41 alternates). Identification stays the two methods already written below, NLR-Annotator and PF00931 hmmsearch, with the same gap rules. The strong-evidence layer counts only clusters where both methods agree and the copy-number difference on those technical replicates falls inside the project 29 floor. North American wild species may appear in a descriptive table (four species, 21 chromosome-level assemblies). The text does not call that table a North American wild NLR pangenome. *Sylvestris* is not in the assembly panel.

If the copy-number difference on technical replicates cannot be separated from the biological difference, section 2 becomes a descriptive catalogue and the title says so. CDS for translation come from the same `gffread -x` extraction named on the project 05 page. No copy-number claim is reported before that extraction and before the floor exists.

## Gap

NLR genes were catalogued for single references, selected loci, or within one pangenome. A catalogue across the whole genus, with integrated decoy domains and checks for collapsed arrays, was not found.

**Existing work**

- [Guo et al. 2025](https://doi.org/10.1038/s41588-025-02111-7): resistance genes from the Vitis super-pangenome.
- [Massonnet et al. 2022](https://doi.org/10.1093/g3journal/jkac148): haplotype-resolved powdery mildew resistance loci in Muscadinia.
- [Van de Weyer et al. 2019](https://doi.org/10.1016/j.cell.2019.07.038): pan-NLRome method in Arabidopsis.

**How this project differs**

One annotation pipeline across lineages, read-depth checks for collapsed NLR clusters, and integrated-domain discovery.

**Background survey (literature read for this plan)**

Plant NLR immune receptors are the main class of cloned resistance genes ([Kourelis and van der Hoorn 2018](https://doi.org/10.1105/tpc.17.00579)). Some NLRs carry extra domains that act as integrated decoys for pathogen effectors; comparative surveys found such domains widely across plant genomes ([Sarris et al. 2016](https://doi.org/10.1186/s12915-016-0228-7); [Kroj et al. 2016](https://doi.org/10.1111/nph.13869)). At species scale, the *Arabidopsis* pan-NLRome largely saturates with about 40 well-chosen wild accessions, with half of the pan-NLRome present in most accessions ([Van de Weyer et al. 2019](https://doi.org/10.1016/j.cell.2019.07.038)), and an analysis of 62 accessions found a subset of highly variable NLRs whose variable residues predict binding sites ([Prigozhin and Krasileva 2021](https://doi.org/10.1093/plcell/koab013)). NLR-Annotator ([Steuernagel et al. 2020](https://doi.org/10.1104/pp.19.01273)) and the RefPlantNLR collection of experimentally validated receptors ([Kourelis et al. 2021](https://doi.org/10.1371/journal.pbio.3001124)) give standard annotation and benchmarks.

In grape, NBS-LRR genes were catalogued in the reference and linked to powdery mildew response ([Goyal et al. 2020](https://doi.org/10.1016/j.ygeno.2019.02.011)). Cloned resistance loci come mostly from *Muscadinia*: the MrRUN1/MrRPV1 TIR-NB-LRR locus ([Feechan et al. 2013](https://doi.org/10.1111/tpj.12327)), haplotype-resolved Run1.2 and Run2.2 loci ([Massonnet et al. 2022](https://doi.org/10.1093/g3journal/jkac148)) and the Rpv2 NLR cluster specific to *V. rotundifolia* ([Marsan et al. 2025](https://doi.org/10.1007/s00122-025-04959-z)). The *Vitis* super-pangenome and the North American super-pangenome both described resistance genes across many haplotypes ([Guo et al. 2025](https://doi.org/10.1038/s41588-025-02111-7); [Cochetel et al. 2023](https://doi.org/10.1186/s13059-023-03133-2)), and the *Muscadinia* assembly showed expansion of resistance genes ([Cochetel et al. 2021](https://doi.org/10.1093/g3journal/jkab033)).

**Specific gap.** No genus-wide NLR catalogue with one annotation pipeline across cultivated, wild Eurasian, North American, East Asian *Vitis* and *Muscadinia*, with integrated-domain discovery and read-depth checks of clustered arrays, was found [待确认].

## Question

How large is the grape NLR repertoire across lineages, which integrated domains occur, and does the repertoire saturate?

## Scope update (2026-11-26)

Added 2026-11-26. This section narrows or reframes the plan above; where the two differ, this section applies. Earlier text is kept unchanged.

**What grape adds beyond existing work.** The *Arabidopsis* pan-NLRome ([Van de Weyer et al. 2019](https://doi.org/10.1016/j.cell.2019.07.038)) covers one species; the Vitaceae preprint ([Wang et al. 2026](https://doi.org/10.64898/2026.04.20.719760), preprint) studies NLR expansion across the family. Grape adds a genus-level saturation curve within *Vitis* and *Muscadinia*, with checks for collapsed clusters, and a test of whether resistant lineages differ in NLR architecture.

Target: a first-quartile (Q1) journal in plant science, genetics or evolution. Quartile lists change each year, so the journal is chosen from the current list at submission [to confirm]. The points below are what the paper needs to compete at that level.

- A saturation curve and core and accessory split across lineages, from assemblies with read-depth checks.
- An integrated-domain catalogue with the new architectures confirmed by read support.
- Selection statistics by NLR class, as in the reference study below.
- A clear statement of what is not in the Vitaceae preprint, written after re-reading it at submission.

**Fallback.** If the preprint is published with the same within-genus analyses, merge this project into project 05 as its second part.

## Hypotheses, planned figures and criteria

No results are given here. Each row says what would count as support; the exact thresholds go into the preregistration.

| Figure or table | Hypothesis or purpose | Criterion |
|---|---|---|
| Fig 1. NLR count per haplotype before and after collapse checks | Raw counts underestimate clustered NLRs. | Read-depth ratio over clusters; a cluster is flagged when depth exceeds the preregistered multiple of the genome median. |
| Fig 2. Integrated domains by lineage | Some integrated domains are lineage-specific. | A domain is counted only if found in at least two haplotypes of the lineage; the number of haplotypes per lineage is reported because small lineages have a lower chance of passing. |
| Fig 3. Saturation curves by lineage | At equal numbers of haplotypes, the cultivated repertoire is closer to saturation than wild lineages. | Orthogroup accumulation compared at the same number of haplotypes per lineage (rarefied), with bootstrap resampling by accession. |

**Expected results and how they will be read**

- Fig 1: if counts rise after collapse correction, raw pangenome NLR counts are lower bounds; the size of the correction per lineage is reported.
- Fig 2: integrated domains found in one lineage only are listed as candidates for lineage-specific effector recognition; no function is claimed.
- Fig 3: saturation curves at equal numbers of haplotypes show whether more wild sampling would add many new orthogroups; if cultivated grapes saturate earlier, that is read as reduced diversity, not as fewer genes in the genus.

## Preregistration

Before any data are analysed, fill in [`docs/PREREGISTRATION.md`](../../../../templates/PREREGISTRATION.md) for this project: hypotheses, primary outcome, sample inclusion rules, thresholds, stop rules and what will be reported if a hypothesis fails. Commit it with a date. Criteria from any earlier attempt are reference only and are not carried over.

## Data

| Module | Dataset |
|---|---|
| [DS01](../../data/DS01-pn40024-references/) | PN40024 references: PN_T2T (v5), PN40024.v4 and 12X |
| [DS02](../../data/DS02-grapepan-v1/) | Grapepan v1.0: T2T haplotypes, graphs and a 466-accession resequencing panel |
| [DS03](../../data/DS03-vitis-super-pangenome-72/) | Vitis super-pangenome: 72 haplotype-resolved accessions |
| [DS04](../../data/DS04-na-vitis-super-pangenome/) | North American Vitis super-pangenome and wild resequencing |
| [DS06](../../data/DS06-vitis-amurensis-pangenome/) | Vitis amurensis haplotype assemblies and 330-sample resequencing |
| [DS08](../../data/DS08-muscadinia-genomes/) | Muscadinia rotundifolia assemblies and reads |

**How each dataset is used**

| Module | Role in this project |
|---|---|
| DS01 | PN_T2T NLR set as anchor |
| DS02, DS03 | Cultivated and wild *Vitis* haplotypes |
| DS04 | North American species haplotypes |
| DS06 | *V. amurensis* haplotypes (East Asian lineage) |
| DS08 | *Muscadinia* haplotypes carrying cloned loci (positive controls) |

New public data: none needed. Long reads for collapse checks exist for some haplotypes only [待确认 per accession].

## Analysis steps

Shared modules, in order:

1. [AM01 · Download and verify](../../analyses/AM01-download-and-verify/)
2. [AM05 · Assembly QC](../../analyses/AM05-assembly-qc/)
3. [AM08 · Gene-family search across haplotypes](../../analyses/AM08-gene-family-annotation/)
4. [AM09 · Gene presence/absence and copy number](../../analyses/AM09-gene-pav-and-cnv/)
5. [AM18 · Long-read SV calling](../../analyses/AM18-long-read-sv/)

Project-specific steps:

- Annotate NLRs with miniprot, HMMER and InterProScan (AM08).
- Check clusters with long-read depth (AM18) where reads exist.
- Cluster into orthogroups; list integrated domains; build saturation curves.

**Stepwise work plan with tools**

| Step | Work | Tools (paper) | Output |
|---|---|---|---|
| 1 | Collect haplotypes; QC | AM01, AM05 | Manifest |
| 2 | Annotate NLR loci from genome sequence and from proteins | NLR-Annotator, miniprot, HMMER, InterProScan (AM08) | NLR table per haplotype |
| 3 | Benchmark on cloned grape loci (Run1, Rpv1, Run1.2, Run2.2, Rpv2) and RefPlantNLR | BLASTP | Recall on known genes |
| 4 | Check clustered arrays with long-read depth and k-mer copy number | minimap2, mosdepth (AM18) | Collapse flags and corrected counts |
| 5 | List non-canonical (integrated) domains | InterProScan, Pfam | Domain table |
| 6 | Orthogroups and saturation curves by lineage | OrthoFinder ([Emms and Kelly 2019](https://doi.org/10.1186/s13059-019-1832-y)), R | Fig 3 |

## Paper design and split

| Paper | Working title | Type | Figures |
|---|---|---|---|
| G1 | A genus-wide grape NLR catalogue | main paper | Fig 1–3 |

Each paper: introduction from the gap above; one results section per figure; methods with tool versions from the modules; data availability listing every accession used and the derived tables.

## Risks and novelty check

- Risk: Collapsed clusters remain where long reads are not public.
- Risk: Integrated-domain calls depend on domain database versions.
- Novelty: checked against the existing work above (Crossref-verified DOIs). Repeat the search before writing; anything marked [待确认] is not yet verified.

## Risks and how to handle them

Added 2026-11-26. Each row names a risk, the evidence behind it, and a concrete check or fallback. Sources cited here were read for this section and their DOIs were checked on Crossref; preprints are marked.

| Area | Risk | Check or mitigation |
|---|---|---|
| Data access and licence | Assemblies are listed as available; long reads and transcript data are public only for some accessions ([data/DOWNLOADS.md](../../data/DOWNLOADS.md)). | Record per accession whether long reads and full-length transcripts exist; this sets which clusters can be checked for collapse. |
| Annotation failure | In *Arabidopsis*, a full NLR annotation needed genome-specific full-length transcripts, homology and TE information, and several metrics were needed to describe NLR diversity ([Teasdale et al. 2025](https://doi.org/10.1016/j.chom.2025.07.011)). Homology-only calls miss or split genes. | Use accessions with Iso-Seq annotation, such as Chasselas ([Djari et al. 2024](https://doi.org/10.1073/pnas.2403750121)), as a benchmark for NLR-Annotator calls; report sensitivity there before applying the pipeline elsewhere. |
| Assembly collapse | The *Rpv3* locus arose by tandem segmental duplication and TE movement shaped its haplotypes ([Foria et al. 2020](https://doi.org/10.1111/tpj.14551)); such loci are prone to collapse. | Check read depth over every NLR cluster where long reads exist; flag clusters with depth above the haplotype mean. |
| Domain database versions | Integrated-domain calls change with database release (see above). | Fix database versions; re-run on the newest release as a sensitivity check. |
| Clones, synonyms and pedigree | Repeated genotypes inflate saturation curves. | Collapse by genotype before rarefaction. |
| Sample size and power | Saturation curves depend on how evenly lineages are sampled. | Rarefy within lineages and report curves per lineage. |
| Computing cost | Moderate: domain searches on all proteomes. | Time one haplotype first. |
| Alternative methods and sensitivity | One NLR caller can miss truncated genes. | Compare two callers and report genes found by only one. |

**Recent and competing work (search of 2024 to 2026 literature on 2026-11-26)**

- A Vitaceae-wide study of 29 assemblies reported that Helitron transposons drive NLR expansion and expression regulation in *Vitis* and identified a downy mildew resistance NLR from a wild species ([Wang et al. 2026](https://doi.org/10.64898/2026.04.20.719760), preprint). This overlaps directly with the catalogue aim; read its methods and data before fixing this design.
- A T2T Thompson Seedless assembly already includes an NLR analysis ([Wang et al. 2024](https://doi.org/10.1093/hr/uhad260)), and the *Vitis* super-pangenome is centred on downy mildew resistance genes (see Background).
- In *Arabidopsis*, NLRs were organised into 121 pangenomic neighbourhoods ([Teasdale et al. 2025](https://doi.org/10.1016/j.chom.2025.07.011)). A grape catalogue now needs this neighbourhood view plus collapse checks to be new.

**What would end the idea, and the fallback.** If the preprint above publishes a genus-wide catalogue with integrated domains, the catalogue itself is no longer new. The fallback is the collapse audit and the saturation analysis by lineage, framed as a quality layer over published catalogues.

**Journal-level realism.** The *Arabidopsis* neighbourhood study used transcript evidence and appeared in *Cell Host & Microbe*. A grape catalogue without such evidence fits a specialty or mid-field plant journal.

## Reference study in another species

Added 2026-11-26. Published studies that already did this kind of work in another species, to plan the grape version against. Every DOI was checked on Crossref. Figures are described, not copied; a figure redrawn for a grape paper would be marked "Redrawn after" its source. The last bullet for each study lists what a grape results section would need; it is a planning suggestion, not a finding of that study.

### Van de Weyer et al. 2019

- **Paper:** [Van de Weyer et al. 2019](https://doi.org/10.1016/j.cell.2019.07.038), *Cell* (PMC6709784). Licence CC BY 4.0: figures may be reused with credit; none are copied here.
- **Species:** *Arabidopsis thaliana*, 64 accessions.
- **What was done:** NLR genes were captured by sequence enrichment and long-read sequencing to define a species-wide pan-NLRome; it largely saturated with about 40 well-chosen accessions, and half of it was present in most accessions; domain architectures, new integrated domains and selection on NLRs and NLR domains were charted.
- **Figures:** Fig. 1 NLR complements of the 64 accessions; Fig. 2 integrated domains and architectures; Fig. 3 orthogroup sizes, saturation and core, shell and cloud NLRs; Fig. 4 positions in the reference genome; Fig. 5 diversity and selection; Fig. 6 positive selection by NLR class and group; Fig. 7 pathogen lifestyle and paired NLRs.
- **What its results section needed:** a saturation curve, a core and accessory split, a domain-architecture catalogue, and selection statistics by NLR class.
- **Grape version and what grape adds:** the same panels across cultivated and wild *Vitis* and *Muscadinia* from assemblies rather than enrichment, with read-depth checks for collapsed clusters; grape adds a genus-level saturation curve and a test of whether resistance-rich lineages differ in architecture (see Scope update above).
- **Further results a grape version would need:** NLR count and subclass per haplotype; a catalogue of integrated domains; orthogroup saturation curves with core, shell and cloud classes; checks for collapsed arrays; diversity and selection.

### Teasdale et al. 2025

Added 2026-11-27. Figure numbers, figure contents and the results below were read in the paper text and figure legends.

- **Paper:** [Teasdale et al. 2025](https://doi.org/10.1016/j.chom.2025.07.011), *Cell Host & Microbe*, volume 33, issue 8, pages 1291-1305.e9. Licence CC BY 4.0 as stated by the publisher (no copy was found in PubMed Central): figures may be reused with credit; none are copied here.
- **Species:** *Arabidopsis thaliana*, 17 accessions chosen to represent the Western Palearctic.
- **What was done:** Genomes from PacBio HiFi reads were annotated with genome-specific full-length transcripts (Iso-Seq), homology and transposable element (TE) evidence; 3,789 NLRs were annotated, with pseudogenes and partial copies checked by hand. NLRs were grouped into 121 pangenomic neighbourhoods, each bordered by single-copy syntenic anchors found on a pangenome graph. Neighbourhoods were compared by length (1.9 kb to over 900 kb, most under 50 kb), NLR content (about a third hold one conserved single-copy NLR) and local graph complexity; NLR groups were compared on sequence diversity, copy number, domains, isoforms, severe mutations and gene-body methylation. Just over half of intact NLR genes contained a TE sequence, against about a quarter of other genes.
- **Figures:** Fig. 1 the 17 accessions and how anchors define an NLR neighbourhood; Fig. 2 neighbourhood length, NLR length, composition and graph-based local complexity; Fig. 3 the complex RPP4/RPP5 neighbourhood; Fig. 4 diversity of NLR groups along several axes, with a principal-component view and the position of groups across the 121 neighbourhoods; Fig. 5 the ADR2 neighbourhood as an example of NLR birth, death and pseudogenisation.
- **What its results section needed:** a neighbourhood definition that holds under presence and absence variation, size and content per neighbourhood, a measure of local structural complexity, several separate diversity measures instead of one, and worked examples of single neighbourhoods. The annotation needed full-length transcripts from each genome.
- **Grape version and what grape adds:** the same neighbourhood table for *Vitis* and *Muscadinia* haplotypes, with the project collapse checks reported per neighbourhood, so that copy-number differences can be told from assembly errors; one worked neighbourhood at a known resistance locus as the equivalent of Fig. 3 or Fig. 5; and full-length transcript support where public grape data allow it (project 19). For a Q1 journal this neighbourhood view, together with the saturation curve and integrated-domain catalogue, is what lifts the work above a homology-only catalogue (see Scope update above).
- **Further results a grape version would need:** the number of neighbourhoods and their size range; the share of single-copy conserved neighbourhoods against clustered ones; diversity measures per orthogroup shown separately; at least one neighbourhood shown in full with its pseudogenes.

### Q1-level bar

Target: a first-quartile (Q1) journal in plant science, genetics or evolution. Quartile lists change each year, so the journal is chosen from the current list at submission [to confirm]. To compete at that level, the grape paper needs the points listed in the Scope update section above, which applies to this project.

## Rough estimates

- Compute: medium [draft]
- Effort: 2–3 months for one person [draft]
- Target: plant pathology or genome journal [draft]

## Suggested journal level (suggestion only)

**Mid-field journal (plant pathology or plant genomics).** NLR resource and method papers read here appeared in *Plant Physiology*, *PLOS Biology*, *New Phytologist* and *BMC Biology*; species-wide NLRome studies appeared in *Cell* and *The Plant Cell*; grape resistance-locus papers in *The Plant Journal*, *G3* and *Theoretical and Applied Genetics*. A genus-wide grape catalogue with collapse checks fits a mid-field plant journal; a broad venue would need new biology beyond the catalogue. This is a suggestion, not a decision; impact factors are not used.

## Continue on HPC

Run each step as its own job, in this order. Every job writes `.DONE` or `.FAILED` and a log; the next step starts only after `.DONE`. Template and rules: [`docs/HPC_JOBS.md`](../../../../templates/HPC_JOBS.md).

| Order | Step | Main tools | Resources (rough) |
|---|---|---|---|
| 1 | [AM01](../../analyses/AM01-download-and-verify/) Download and verify | ncbi-datasets-cli, sra-tools, ENA FTP / Aspera | 1–4 CPU, 4 GB, network; array over files |
| 2 | [AM05](../../analyses/AM05-assembly-qc/) Assembly QC | compleasm, BUSCO, Merqury | 16 CPU, 64 GB, 1–3 h per assembly; array |
| 3 | [AM08](../../analyses/AM08-gene-family-annotation/) Gene-family search across haplotypes | miniprot, HMMER, InterProScan | 16 CPU, 32 GB, < 2 h per haplotype |
| 4 | [AM09](../../analyses/AM09-gene-pav-and-cnv/) Gene presence/absence and copy number | Liftoff, OrthoFinder, mosdepth | 8 CPU, 32 GB per haplotype |
| 5 | [AM18](../../analyses/AM18-long-read-sv/) Long-read SV calling | Sniffles2, cuteSV, pbsv | 16 CPU, 64 GB per sample |

Public inputs: [DS01](../../data/DS01-pn40024-references/), [DS02](../../data/DS02-grapepan-v1/), [DS03](../../data/DS03-vitis-super-pangenome-72/), [DS04](../../data/DS04-na-vitis-super-pangenome/), [DS06](../../data/DS06-vitis-amurensis-pangenome/), [DS08](../../data/DS08-muscadinia-genomes/).

## References

- Guo et al. 2025. Super pangenome of Vitis empowers identification of downy mildew resistance genes for grapevine improvement. *Nature Genetics*. [doi:10.1038/s41588-025-02111-7](https://doi.org/10.1038/s41588-025-02111-7)
- Massonnet et al. 2022. Haplotype-resolved powdery mildew resistance loci reveal the impact of heterozygous structural variation on NLR genes in Muscadinia rotundifolia. *G3 Genes|Genomes|Genetics*. [doi:10.1093/g3journal/jkac148](https://doi.org/10.1093/g3journal/jkac148)
- Van de Weyer et al. 2019. A Species-Wide Inventory of NLR Genes and Alleles in Arabidopsis thaliana. *Cell*. [doi:10.1016/j.cell.2019.07.038](https://doi.org/10.1016/j.cell.2019.07.038)
- Cochetel et al. 2021. Diploid chromosome-scale assembly of the Muscadinia rotundifolia genome supports chromosome fusion and disease resistance gene expansion during Vitis and Muscadinia divergence. *G3 Genes|Genomes|Genetics*. [doi:10.1093/g3journal/jkab033](https://doi.org/10.1093/g3journal/jkab033)
- Cochetel et al. 2023. A super-pangenome of the North American wild grape species. *Genome Biology*. [doi:10.1186/s13059-023-03133-2](https://doi.org/10.1186/s13059-023-03133-2)
- Emms et al. 2019. OrthoFinder: phylogenetic orthology inference for comparative genomics. *Genome Biology*. [doi:10.1186/s13059-019-1832-y](https://doi.org/10.1186/s13059-019-1832-y)
- Feechan et al. 2013. Genetic dissection of a TIR ‐ NB ‐ LRR locus from the wild N orth A merican grapevine species M uscadinia rotundifolia identifies paralogous genes conferring resistance to major fungal and oomycete pathogens in cultivated grapevine. *The Plant Journal*. [doi:10.1111/tpj.12327](https://doi.org/10.1111/tpj.12327)
- Goyal et al. 2020. Genome-wide characterization revealed role of NBS-LRR genes during powdery mildew infection in Vitis vinifera. *Genomics*. [doi:10.1016/j.ygeno.2019.02.011](https://doi.org/10.1016/j.ygeno.2019.02.011)
- Kourelis et al. 2018. Defended to the Nines: 25 Years of Resistance Gene Cloning Identifies Nine Mechanisms for R Protein Function. *The Plant Cell*. [doi:10.1105/tpc.17.00579](https://doi.org/10.1105/tpc.17.00579)
- Kourelis et al. 2021. RefPlantNLR is a comprehensive collection of experimentally validated plant disease resistance proteins from the NLR family. *PLOS Biology*. [doi:10.1371/journal.pbio.3001124](https://doi.org/10.1371/journal.pbio.3001124)
- Kroj et al. 2016. Integration of decoy domains derived from protein targets of pathogen effectors into plant immune receptors is widespread. *New Phytologist*. [doi:10.1111/nph.13869](https://doi.org/10.1111/nph.13869)
- Marsan et al. 2025. Rpv2 is part of a cluster of NLRs specific to Vitis rotundifolia and confers total resistance to grapevine downy mildew. *Theoretical and Applied Genetics*. [doi:10.1007/s00122-025-04959-z](https://doi.org/10.1007/s00122-025-04959-z)
- Prigozhin et al. 2021. Analysis of intraspecies diversity reveals a subset of highly variable plant immune receptors and predicts their binding sites. *The Plant Cell*. [doi:10.1093/plcell/koab013](https://doi.org/10.1093/plcell/koab013)
- Sarris et al. 2016. Comparative analysis of plant immune receptor architectures uncovers host proteins likely targeted by pathogens. *BMC Biology*. [doi:10.1186/s12915-016-0228-7](https://doi.org/10.1186/s12915-016-0228-7)
- Steuernagel et al. 2020. The NLR-Annotator Tool Enables Annotation of the Intracellular Immune Receptor Repertoire. *Plant Physiology*. [doi:10.1104/pp.19.01273](https://doi.org/10.1104/pp.19.01273)
- Teasdale et al. 2025. Pangenomic context reveals the extent of intraspecific plant NLR evolution. *Cell Host & Microbe*. [doi:10.1016/j.chom.2025.07.011](https://doi.org/10.1016/j.chom.2025.07.011)
- Djari et al. 2024. Haplotype-resolved genome assembly and implementation of VitExpress, an open interactive transcriptomic platform for grapevine. *Proceedings of the National Academy of Sciences*. [doi:10.1073/pnas.2403750121](https://doi.org/10.1073/pnas.2403750121)
- Foria et al. 2020. Gene duplication and transposition of mobile elements drive evolution of the Rpv3 resistance locus in grapevine. *The Plant Journal*. [doi:10.1111/tpj.14551](https://doi.org/10.1111/tpj.14551)
- Wang et al. 2026. Origin and evolution of grapevine genomes. *bioRxiv* (preprint). [doi:10.64898/2026.04.20.719760](https://doi.org/10.64898/2026.04.20.719760)
- Wang et al. 2024. Telomere-to-telomere and gap-free genome assembly of a susceptible grapevine species (Thompson Seedless) to facilitate grape functional genomics. *Horticulture Research*. [doi:10.1093/hr/uhad260](https://doi.org/10.1093/hr/uhad260)
