# Status: Genome-wide short tandem repeat variation in grapevine: mutation spectra, population structure and allele-specific effects

**Status: Not started** (opened 2026-12-28, UTC+8; no computation has been started). Plan: [README.md](README.md). Entry file: [START_HERE.md](../../../../START_HERE.md).

## Where it stands

The plan, input manifest, gates and stop rules are written. Gate thresholds are in draft until they are locked in a preregistration.

## Next steps

1. Copy the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md) into a new working directory and place this folder's manifest, gates and stop rules under `config/`.
2. Rerun the literature overlap search.
3. Fill in and lock `PREREGISTRATION.md`, then run `scripts/00_preflight.sh`.

## Open items

- Exact list of paired samples and whether each pair comes from the same tissue. [to confirm]
- Whether PlantCAD2 pretraining includes grapevine. [to confirm]

## Dependencies

- [project 08](../08-harmonised-sample-panel/README.md)
- [project 28](../28-hq-genome-inclusion-panels/README.md)
- [project 13](../13-somatic-mutation-spectra-across-cultivars/README.md)
