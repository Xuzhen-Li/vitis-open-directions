# Cursor project kit

中文：Cursor 项目执行套件

This kit turns a project page into a working directory that a coding agent in Cursor can run one step at a time. It fixes inputs, thresholds and figure sources before any result is seen.

## Files

| File | Purpose |
|---|---|
| [PREREGISTRATION.md](PREREGISTRATION.md) | Hypotheses, pilot sample list, seed, test families and deviation rules |
| [manifest.yaml](manifest.yaml) | Locked reference, inputs, blacklist and population-panel policy |
| [gates.yaml](gates.yaml) | Quantitative Go/No-Go gates |
| [stop_rules.yaml](stop_rules.yaml) | Conditions that end or redirect a run |
| [00_preflight.sh](00_preflight.sh) | Checks the lock and the reference, then evaluates the gates |
| [00_check_prereg_gate.py](00_check_prereg_gate.py) | Gate evaluator used by the preflight script |
| [AGENT_GUARDRAILS.md](AGENT_GUARDRAILS.md) | Rules for the coding agent |
| [FIGURE_TABLE_BLUEPRINT.yaml](FIGURE_TABLE_BLUEPRINT.yaml) | One frozen input table per figure panel |

## Working layout

```text
my-project/
  PREREGISTRATION.md
  AGENT_GUARDRAILS.md
  EVIDENCE_LOG.md
  config/manifest.yaml
  config/gates.yaml
  config/stop_rules.yaml
  config/chr_name_map.tsv
  docs/FIGURE_TABLE_BLUEPRINT.yaml
  scripts/00_preflight.sh
  scripts/00_check_prereg_gate.py
  scripts/01_...
  logs/
  results/00_preflight/
  results/tables_for_figures/
```

## How to start

1. Create a new working directory and copy these files into the layout above. For projects 31–38, use the pre-filled `manifest.yaml`, `gates.yaml` and `stop_rules.yaml` from the project folder.
2. Copy `AGENT_GUARDRAILS.md` into `.cursor/rules/` of the working directory.
3. Fill in `PREREGISTRATION.md`, set the reference sha256 and software versions in `manifest.yaml`, and confirm every gate threshold.
4. Set `lock_status` in `gates.yaml` to `locked` and record the sha256 of `PREREGISTRATION.md`, `manifest.yaml`, `gates.yaml` and `stop_rules.yaml` in `config/LOCK.sha256` (`sha256sum PREREGISTRATION.md config/*.yaml > config/LOCK.sha256`).
5. Run the pilot on chr19 and write its metrics to `results/00_preflight/pilot_metrics.json` as a flat JSON object.
6. Run `bash scripts/00_preflight.sh path/to/reference.fa`. Only a `GATE_PASSED.json` unlocks the full run.

Thresholds marked `proposed_default_lock_before_run` are starting values chosen when the plan was written. They are not published standards. Confirm or replace them before locking.
