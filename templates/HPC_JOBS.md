# Running steps on a SLURM cluster

One analysis step is one job (or one job array). Steps run in the order listed in each project's "Continue on HPC" table.

## Job template

Every `<placeholder>` below is a template example. Replace it before submitting. The core count, wall time, array size and paths are examples, not values for a particular cluster.

```bash
#!/bin/bash
#SBATCH -J <step>_<run_id>          # template example
#SBATCH -p <partition>              # template example
#SBATCH -c 16                       # template example: core count
# Optional memory example. If the cluster assigns memory automatically from the core count and forbids an explicit --mem, delete the next line.
##SBATCH --mem=64G                  # template example only; not active while the extra # remains
#SBATCH -t 24:00:00                 # template example
#SBATCH -o logs/%x_%j.out           # template example
#SBATCH -e logs/%x_%j.err           # template example
set -euo pipefail
set -o noclobber                  # never overwrite an existing file
mkdir -p work/<step>              # parent folder; safe to repeat; <step> is a template example
OUT=work/<step>/<run_id>          # <run_id> is a template example
mkdir "$OUT"                      # run folder only: fails if it exists, so a run folder is never reused
trap 'touch "$OUT/.FAILED"' ERR
micromamba run -n <env> <command> --out "$OUT"   # <env> and <command> are template examples
sha256sum "$OUT"/* > "$OUT/SHA256SUMS"
touch "$OUT/.DONE"
```

Arrays (one task per sample, run or assembly). `<N>` and the throttle are template examples:

```bash
#SBATCH --array=1-<N>%20           # template example
mapfile -t IDS < samples.txt       # samples.txt is a template example
ID=${IDS[$((SLURM_ARRAY_TASK_ID-1))]}
```

Chain steps so the next one starts only after success:

```bash
j1=$(sbatch --parsable step1.sh)
sbatch --dependency=afterok:$j1 step2.sh
```

## Rules

- Create `logs/` before the first `sbatch`; SLURM does not create it.
- Download steps (AM01) run on a node with internet access (login or transfer node); many clusters lack internet access on compute nodes.

- Do not call `conda activate` inside job scripts. Use `micromamba run -n <env>` (or the cluster's module system).
- One environment file per project, with pinned versions.
- Every run writes to a new folder and ends with `.DONE` or `.FAILED`.
- Do not delete or overwrite outputs of earlier runs. Make a new run instead and note why.
- Keep the partition, account and paths in a local config file that is not committed.
