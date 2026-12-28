# Status: Inclusion rules and versioned panels for public high-quality Vitaceae genomes

**Status: Not started** (opened 2026-12-16; no computation has been started). Plan: [README.md](README.md). Entry file: [START_HERE.md](../../../../START_HERE.md).

## Where it stands

The inclusion rules, the 290-assembly screen (rule D), the 249 primaries, the 41 same-slot alternates, the panel sizes, and the 185 borrowed coordinate-matched FASTA pairs are written on the README. No checksum audit, no panel file and no CDS extraction has been run in this repository. The CDS directory is empty by design until a later preregistered extraction.

## Next steps

1. Fill in [templates/PREREGISTRATION.md](../../../../templates/PREREGISTRATION.md) with the panel version before another project freezes a sample list from this page.
2. Do not start `gffread -x` until that preregistration is committed. The 17 protein files do not replace CDS.

## Open items

- A dated recount, if a later public release changes membership. Add it as a new paragraph. Do not rewrite the 2026-12-16 counts in place.

## Public inputs

| Module | What it provides |
| --- | --- |
| [DS16](../../data/DS16-vitaceae-assembly-index/) | Public index of Vitaceae assemblies |

The working assembly input is rule D on the README, not a new dataset module.

## 2026-12-28 Overhaul & Overlap Audit

**Audit class:** `OPEN`

**Overlap (2025–2026):** Infrastructure; no competing study of the same kind.

**Updated plan:** Remains the assembly entry point for all projects. Add an [HMM-Flagger](https://github.com/mobinasri/flagger) error mask and a [PG-SCUnK](https://github.com/cumtr/PG-SCUnK) (Tristan 2025 (bioRxiv, [doi:10.1101/2025.04.03.646777](https://doi.org/10.1101/2025.04.03.646777))) representativeness assessment.

**Required changes and references:**

- Exclude GCA_965260645 (V046) in [PRJEB88780](https://www.ebi.ac.uk/ena/browser/view/PRJEB88780) until checked; ENA labels it Thermoanaerobacter sp. NA1.
- Stratify by karyotype and ploidy: Euvitis 2n=38, Muscadinia 2n=40 (diploid), polyploid Vitaceae lineages, and the 73 hybrid assemblies are kept apart from pure-species haplotypes.
- HMM-Flagger applies only to assemblies with matching long reads; record the rest as unmasked.
- For a shared Progressive Cactus alignment used by [project 32](../32-vitis-de-novo-genes/README.md), [project 35](../35-vitis-gene-conversion/README.md) and [project 36](../36-vitis-mutation-spectra/README.md), take one high-quality haplotype per species and pilot on one chromosome first.
- Notes: [gene-structure-annotation/pipeline/Asm1_assembly_qc.md](https://github.com/Xuzhen-Li/gene-structure-annotation/blob/main/pipeline/Asm1_assembly_qc.md), [vitis-pangenome/docs/PANGENOME_CATALOG.md](https://github.com/Xuzhen-Li/vitis-pangenome/blob/main/docs/PANGENOME_CATALOG.md); starter: [vitis-pangenome/pipeline/03_mash_divergence.sh](https://github.com/Xuzhen-Li/vitis-pangenome/blob/main/pipeline/03_mash_divergence.sh); plot template: [paper-viz/figures/genome/busco-bar](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/genome/busco-bar).

Before running, lock quantitative gates with the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md). Where the older text below conflicts with this section, this section applies.
