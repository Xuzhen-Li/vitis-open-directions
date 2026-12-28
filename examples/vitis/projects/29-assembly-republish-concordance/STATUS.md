# Status: Concordance of republished assemblies of the same grape genotype

**Status: Not started** (opened 2026-12-16; no computation has been started). Plan: [README.md](README.md). Entry file: [START_HERE.md](../../../../START_HERE.md).

## Where it stands

The comparison set is fixed on the README: 26 materials, 40 haplotype slots, 81 comparison rows, 41 alternate assemblies, plus eight unphased multi-copy assemblies kept off the floor. No projection and no SyRI run has been done in this repository. The number of slots with a gene annotation on both copies has not been counted, so the presence/absence floor is not yet a number.

## Next steps

1. Write the preregistration, then open the slot table and record how many slots have annotation on both sides.
2. If that count is below five, stop at a case report.
3. Hand the floor, once it exists, to [project 05](../05-gene-pav-across-pangenomes/README.md), [project 06](../06-vitis-pan-nlrome/README.md) and [project 17](../17-large-inversions-in-populations/README.md) before those projects write a biological sentence.

## Open items

- Both-sides annotation count [to confirm from the slot table; not guessed here].

## Public inputs

| Module | What it provides |
| --- | --- |
| [DS01](../../data/DS01-pn40024-references/) | PN40024 query reference |
| [DS16](../../data/DS16-vitaceae-assembly-index/) | Public assembly index |

Panel membership is rule D, [project 28](../28-hq-genome-inclusion-panels/README.md).

## 2026-12-28 Overhaul & Overlap Audit

**Audit class:** `OPEN`

**Overlap (2025–2026):** No concordance audit of repeatedly published assemblies of the same grapevine genotype was found.

**Updated plan:** Join [project 05](../05-gene-pav-across-pangenomes/README.md) as its noise-floor section and use HMM-Flagger to separate assembly errors from real differences.

**Required changes and references:**

- Enter the joint hierarchical variance decomposition of [project 05](../05-gene-pav-across-pangenomes/README.md).
- Starter: [gene-structure-annotation/pipeline/structure_qa/qa08_te_overlap.py](https://github.com/Xuzhen-Li/gene-structure-annotation/blob/main/pipeline/structure_qa/qa08_te_overlap.py); plot template: [paper-viz/figures/schematic/assembly-compare](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/schematic/assembly-compare).

Before running, lock quantitative gates with the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md). Where the older text below conflicts with this section, this section applies.
