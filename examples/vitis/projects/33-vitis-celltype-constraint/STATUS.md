# Status: Cell-type-resolved evolutionary constraint in grapevine

> **Novelty audit (2027-01-02).** Open. Grapevine single-cell and single-nucleus studies from 2023 to 2027 describe development and disease, including the multi-organ atlas of Bonarota 2026 (Plant Journal, [10.1111/tpj.71277](https://doi.org/10.1111/tpj.71277)), whose abstract covers cell identity across organs and does not report evolutionary constraint. A search combining grapevine, cell type and evolution, selection or constraint returned no grapevine cell-type constraint study.
> **新颖性审查（2027-01-02）。** 开放。2023 年至 2027 年的葡萄单细胞和单核研究描述发育和病害，包括 Bonarota 2026（Plant Journal，[10.1111/tpj.71277](https://doi.org/10.1111/tpj.71277)）的多器官图谱；其摘要讨论跨器官的细胞身份，没有报告演化约束。把葡萄、细胞类型与进化、选择或约束组合检索，没有找到葡萄细胞类型层面的约束研究。

**Status: Not started** (opened 2026-12-28, UTC+8; no computation has been started). Plan: [README.md](README.md). Entry file: [START_HERE.md](../../../../START_HERE.md).

## Where it stands

The plan, input manifest, gates and stop rules are written. Gate thresholds are in draft until they are locked in a preregistration.

## Next steps

1. Copy the [cursor-project-kit](../../../../templates/cursor-project-kit/README.md) into a new working directory and place this folder's manifest, gates and stop rules under `config/`.
2. Rerun the literature overlap search.
3. Fill in and lock `PREREGISTRATION.md`, then run `scripts/00_preflight.sh`.

## Open items

- Number of uninoculated control samples in PRJNA1295527. [to confirm]
- Definition of the gibberellin/DELLA target set. [to confirm]

## Dependencies

- [project 08](../08-harmonised-sample-panel/README.md)
- [project 28](../28-hq-genome-inclusion-panels/README.md)
- [project 24](../24-recombination-maps/README.md)
