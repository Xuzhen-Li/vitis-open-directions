# Agent guardrails

1. Do not run full-genome steps until `results/00_preflight/GATE_PASSED.json` exists and matches the locked `gates.yaml`.
2. If an input is missing or a tool fails, exit with an error and report the real stderr. Never substitute simulated or placeholder data.
3. Do not hide failures with `|| true` or bare `except: pass`.
4. After each step write `logs/step_XX_audit.json` with input and output counts, sample counts, missingness, output sha256, the command and tool versions. Check the previous step's audit before starting the next.
5. When a stop rule fires, stop and show `STOP_TRIGGERED.md`. Do not relax thresholds and rerun.
6. Never merge the pre-called PRJEB123002 VCF with re-called WGS for SFS, diversity, rare variants, load, STR or CNV work.
7. Use `panel_unrelated_2nd` for primary population analyses.
8. Check whether grapevine is in a foundation model's training set before using its scores.
9. Plotting scripts read only frozen tables in `results/tables_for_figures/`. Do not hard-code p-values, effect sizes or sample sizes.
10. Write new outputs to new paths. Do not overwrite or delete earlier results.
11. Do not commit private data, local paths, host names or credentials.
