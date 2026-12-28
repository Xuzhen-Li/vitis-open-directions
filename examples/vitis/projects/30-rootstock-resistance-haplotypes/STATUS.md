# Status: Haplotype structure of known resistance loci in chromosome-level grape hybrid rootstocks

**Status: Not started** (opened 2026-12-16; no computation has been started). Plan: [README.md](README.md). Entry file: [START_HERE.md](../../../../START_HERE.md).

## Where it stands

The folder continues the rootstock-haplotype part of archived [project 15](../15-graph-introgression/README.md). The input is the 73 chromosome-level hybrid assemblies in rule D, of which 48 have a gene annotation. No locus has been coordinate-checked, and no alignment has been run. Frequency, introgression painting and phenotype association stay closed.

## Next steps

1. Write the preregistration with the three-locus minimum.
2. Open published phylloxera, disease and abiotic-stress papers and keep only loci whose coordinates check out.
3. If fewer than three loci check out, stop at the 73-assembly list.

## Open items

- Which published loci survive the coordinate check [to confirm; none are pre-listed].

## Public inputs

| Module | What it provides |
| --- | --- |
| [DS16](../../data/DS16-vitaceae-assembly-index/) | Public assembly index |

Panel membership is rule D, [project 28](../28-hq-genome-inclusion-panels/README.md).

## 2026-12-28 Overhaul & Overlap Audit

**Audit class:** `PARTIAL_OVERLAP_REFRAME`

**Overlap (2025–2026):** The conference poster [IVES 63934](https://ives-openscience.eu/63934/) (2026-06-22) assembled 54 haplotypes of 27 rootstock cultivars and analysed parental haplotypes; Massonnet 2026 (G3, [doi:10.1093/g3journal/jkag115](https://doi.org/10.1093/g3journal/jkag115)) built a PdR1 haplotype map; Chedid 2025 (bioRxiv, [doi:10.1101/2025.03.31.646340](https://doi.org/10.1101/2025.03.31.646340)) studied agronomic effects of resistance-locus introgression.

**Updated plan:** Move from a resource catalogue to the length distribution of wild introgressed segments and linkage drag in hybrid rootstocks, screening segments with [KCFtools](https://github.com/sivasubramanics/kcftools).

**Required changes and references:**

- Measure segment length in genetic distance (cM) from [project 24](../24-recombination-maps/README.md), not only Mb, and control for hybrid generation (F1, BC1, complex) and local recombination.
- Notes: [vitis-pangenome/docs/NA_VITIS_PARAMS.md](https://github.com/Xuzhen-Li/vitis-pangenome/blob/main/docs/NA_VITIS_PARAMS.md), [vitis-popgen/docs/ideas/03_local_ancestry_spatial.md](https://github.com/Xuzhen-Li/vitis-popgen/blob/main/docs/ideas/03_local_ancestry_spatial.md). [qbar/src/qbar/chromopainter.py](https://github.com/Xuzhen-Li/qbar/blob/main/src/qbar/chromopainter.py) reads ChromoPainter output, not raw VCFs. Plot template: [paper-viz/figures/genome/haplotype-landscape](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/genome/haplotype-landscape).

Before running, lock quantitative gates with the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md). Where the older text below conflicts with this section, this section applies.
