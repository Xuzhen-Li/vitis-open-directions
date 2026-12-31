# Open questions for Jason · 给 Jason 的待确认问题

These are contradictions or unresolved choices noticed while checking the handbooks. Nothing here was changed on the project pages.
以下是核对手册时看到的矛盾或尚未决定的选择。课题页没有改动。

## 31 · Short-read STR genotyper

- Handbook [31](31_vitis_str_variation.md) and the [project page](../examples/vitis/projects/31-vitis-str-variation/README.md) use ConSTRain for short-read STR genotyping.
- [docs/publication-specs/03_project_31.md](../docs/publication-specs/03_project_31.md) names HipSTR and ExpansionHunter instead.
- The handbook already notes this. Which tool, or which comparison, should be locked?
- 手册 31 和课题页用 ConSTRain 做短读长 STR 分型。发表规格写的是 HipSTR 和 ExpansionHunter。手册里已经注明。应锁定哪一个工具，还是锁定两者的比较？

## Archived / Closed banners versus later audit labels

Several project pages start with **Archived / Closed (2026-12-16)** and also carry a later 2026-12-28 audit class. The handbooks follow the later audit and the updated plan. Whether the closed banner still overrides that plan is for Jason to decide.

| Project | Banner | Later label used by the handbook |
|---|---|---|
| 01 | Archived / Closed; confirmatory scan closed; continued by 18 only for an ITS check | Audit `OPEN`; scan stays closed until a preregistered pilot passes |
| 02 | Archived / Closed; no successor | Audit `OPEN`; paired long reads now named |
| 04 | Archived / Closed | `SCOOPED_OR_CROWDED`; leave archived |
| 07 | Archived / Closed | `SCOOPED_OR_CROWDED`; leave archived |
| 09 | Archived / Closed; teaching example | `SCOOPED_OR_CROWDED`; leave archived |
| 10 | Archived / Closed; direct dating closed | Audit `OPEN`; do not restart direct dating |
| 11 | Archived / Closed | `PARTIAL_OVERLAP_REFRAME`; shared scoring module |
| 12 | Archived / Closed | `PARTIAL_OVERLAP_REFRAME`; leave archived |
| 15 | Archived / Closed | `SCOOPED_OR_CROWDED`; leave archived |
| 20 | Archived / Closed | `PARTIAL_OVERLAP_REFRAME`; if restarted |
| 21 | Archived / Closed | `SCOOPED_OR_CROWDED`; leave archived |
| 22 | Archived / Closed | `SCOOPED_OR_CROWDED`; demoted, parked |
| 26 | Archived / Closed | `PARTIAL_OVERLAP_REFRAME`; if restarted |

Handbooks 01 and 02 now mention the closed banner. The other handbooks in this table describe the later plan and do not quote the 2026-12-16 banner.

若干课题页开头是 **Archived / Closed (2026-12-16)**，后面又有 2026-12-28 的审查分类。手册按后面的审查和更新计划来写。关闭标记是否仍然优先，需要 Jason 决定。手册 01 和 02 已写明关闭标记；上表中其余手册写的是后续计划，没有引用 2026-12-16 的标记。

## 18 · Paused centromere project

- The project page says the project stays paused, and that TRASH never installed successfully.
- The updated plan drops the chr7 fusion as the main line and studies satellite mutation dynamics.
- Handbook [18](18_centromere_satellites.md) treats week 1 as a gate check. Confirm that the pause still holds.
- 课题页写明课题保持暂停，且 TRASH 从未成功安装。更新计划不再把 chr7 融合作为主线。手册 18 把第一周当作门槛检查。请确认暂停是否仍然有效。

## Items left as [待确认]

These were not filled in, because the project pages themselves mark them unverified.

- 03: exact *Caulimoviridae* seed protein set.
- 04: virus database release.
- 06: which haplotypes have public long reads for collapse checks.
- 10: intervals for μ and g.
- 12: which crop accessions in DS21.
- 16: whether public clone long reads are enough for clone-specific SVs.
- 20: whether raw reads of each ancient-seed dataset are public.
- 22: whether enough sexed wild samples exist.
- 24: Relate or SMC++ for demography; which published maps can be interpolated.
- 26: which organelle assembly tools install on the compute site.
