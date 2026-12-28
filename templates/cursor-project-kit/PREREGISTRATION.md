# Preregistration

Fill this in and lock it before looking at any pilot or main result. The writer and the reviewer are different people or agents.

## 1. Project

- Project folder:
- Date:
- Author:
- Reviewer:

## 2. Hypotheses

- Primary (H1):
- Secondary:
- Exploratory:

## 3. Pilot

- Fixed pilot sample list (file and sha256):
- Pilot chromosome: chr19
- Random seed: 20261228

## 4. Inputs and panels

- Reference accession and sha256:
- Population panel used for the primary analysis: `panel_unrelated_2nd` within `panel_single_callset`
- Inclusion and exclusion rules:
- Software versions:

## 5. Gates

List each gate from `config/gates.yaml` with its metric definition, threshold and the action taken on failure.

| Gate | Metric definition | Threshold | On failure |
|---|---|---|---|

## 6. Test families

- Primary test family and its members:
- Multiple-testing control: Benjamini-Hochberg, q < 0.05 within each declared family
- Unit of analysis:
- Resampling unit: 1–5 Mb genomic blocks or chromosomes
- Covariates:
- Negative controls and their pass lines:
- Sensitivity analyses (these can only weaken a conclusion):

## 7. Deviations

Record each deviation in a new file. Give the original text and its sha256, the change, whether it strengthens or weakens the conclusion, whether results had been seen, and who approved it. Results affected by an unregistered change are labelled post hoc.
