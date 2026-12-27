# Moving the framework to another species

Written on 2026-11-21 (UTC+8). [中文](SPECIES_TRANSFER_GUIDE.zh.md)

The workflow below takes a new species from an empty starting point to a ranked set of research directions ready for preregistration. See the grapevine example in [examples/vitis/](../examples/vitis/) for a completed reference set.

## Steps

1. Review the working rules in [README.md](../README.md) and [START_HERE.md](../START_HERE.md): complete preregistration before analysis, treat evidence logs as append-only, mark any unopened DOI as [to confirm], rely exclusively on public data, and never fabricate numbers.
2. Complete [templates/SPECIES_INTAKE_CHECKLIST.md](../templates/SPECIES_INTAKE_CHECKLIST.md), documenting reference genomes, panels, transcriptomes, organelle genomes, phenotypes, reproductive system, and access limits.
3. Verify every listed input through archive APIs and assign one status (`available`, `portal`, `blocked`, or `not found`; see [GAP_FRAMEWORK.md](GAP_FRAMEWORK.md)), recording the accession, API, date, and file sizes.
4. Work through all six dimensions in [GAP_FRAMEWORK.md](GAP_FRAMEWORK.md) and complete one [templates/GAP_AUDIT_TEMPLATE.md](../templates/GAP_AUDIT_TEMPLATE.md) for each candidate gap.
5. Verify prior literature using Crossref or DataCite records together with full texts, recording the exact query strings and the search date.
6. Compile the species not-kept list (directions already covered or unsupported by public data, paired with their covering publications) alongside the list of candidate directions.
7. Score all candidates according to [EVALUATION_RUBRIC.md](EVALUATION_RUBRIC.md), including the independent second scoring, and freeze the scores with a date.
8. Draft a project page for each kept direction covering the gap, existing work, question, hypotheses and criteria, datasets, analysis steps, paper split, risks, and cluster plan, together with a status page.
9. Complete [templates/PREREGISTRATION.md](../templates/PREREGISTRATION.md) before inspecting any main results. Follow [templates/DATA_PREP.md](../templates/DATA_PREP.md) and [templates/HPC_JOBS.md](../templates/HPC_JOBS.md) for downloads, checksums, and pilot jobs, and append every step to the project evidence log ([templates/EVIDENCE_LOG_TEMPLATE.md](../templates/EVIDENCE_LOG_TEMPLATE.md)).

A recommended directory layout for a new species is `examples/<species>/`, mirroring the grapevine structure with `data/`, `analyses/`, and `projects/` alongside an index, a ranking page, a defaults page, and a not-kept list.

## Without internet access

Many model sessions and cluster compute nodes lack outbound access to public archives. When working offline:

- Mark every accession and DOI that could not be tested live as [to confirm].
- Write out explicit lookup commands so they can be run on a login node with internet access, for example:

```bash
# read runs and FASTQ sizes of a project (ENA portal API)
curl -s "https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJNAxxxxxx&result=read_run&fields=run_accession,instrument_platform,fastq_bytes,fastq_md5&format=tsv"
# assembly summary (NCBI Datasets command-line tool)
datasets summary genome accession GCF_xxxxxxxxx.x
# file list of a Zenodo record
curl -s "https://zenodo.org/api/records/RECORD_ID"
# DOI record
curl -s "https://api.crossref.org/works/DOI_HERE"
```

- Wait for those verification results before scoring candidate directions or completing preregistration.
