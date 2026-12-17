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
