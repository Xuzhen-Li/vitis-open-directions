# Handbook 10 · Ancestral recombination graphs as relative time and structure
# 操作手册 10 · 用祖先重组图描述相对时间和结构

Project page / 课题页: [README.md](../examples/vitis/projects/10-arg-domestication-timing/README.md) · Support for / 支持: [handbook 17](17_large_inversions.md)

**Status / 状态.** Audit class on the project page: `OPEN`. The earlier line was archived because its dating calibration failed. The updated plan says: do not restart direct dating. Ask about relative time and structure as support for project 17, using SINGER and POLEGON, and assess phasing error.
课题页上的审查分类是 `OPEN`。先前的路线因定年校准失败而归档。更新后的计划写明：不要重新开始直接定年。改为询问相对时间和结构，作为课题 17 的支持，使用 SINGER 和 POLEGON，并评估定相误差。

**Status decision (2027-01-02).** Reopened. The 2026-12-28 audit class is OPEN. The 2026-12-16 closed marker on the project page is kept as a record and no longer applies. Direct dating stays closed because its calibration failed; the reopened work asks about relative time and structure, as support for project 17.
**状态决定（2027-01-02）。** 已重新开放。2026-12-28 审查分类为 OPEN。课题页上 2026-12-16 的关闭标记作为记录保留，不再适用。直接定年因校准失败仍保持关闭；重新开放的工作研究相对时间和结构，作为课题 17 的支持。

## 1. Question in one sentence / 一句话科学问题

**EN.** Without converting branch lengths into calendar years, what relative coalescence times and local tree structure do ancestral recombination graphs show between wild and cultivated grapes, and can that structure support the inversion analysis in project 17?

**中文。** 不把分支长度换算成日历年份时，祖先重组图在野生和栽培葡萄之间显示怎样的相对溯祖时间和局部树结构？这些结构能否支持课题 17 的倒位分析？

The older question on the page asks what ARGs say about domestication timing and allele ages under a calibration that accounts for clonal propagation. The updated plan replaces direct dating.
课题页上的旧问题是：在考虑无性繁殖的校准下，ARG 对葡萄驯化时间和受选择等位基因年龄说明了什么。更新后的计划不再做直接定年。

## 2. Why it can be done now / 为什么现在能做

- **EN.** No 2025–2026 grapevine ARG study was found in the 2026-12-28 audit.
- **EN.** Public genotypes, the project 08 panels, and ARG tools that estimate branch lengths (SINGER, POLEGON) are available. Phasing-error checks and scans for recombination-suppressed segments are part of the updated plan.
- **中文。** 2026-12-28 的审查没有发现 2025–2026 年葡萄 ARG 研究。
- **中文。** 公开基因型、课题 08 的面板，以及估计分支长度的 ARG 工具（SINGER、POLEGON）可以使用。定相误差检查和重组受抑制片段的扫描属于更新后的计划。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Input: the project 08 panels. Day-1 output: `sample_list.tsv`, one sample per clone group, using the preregistered selection. μ and g stay [待确认].
- **开始第一天之前。** 输入是课题 08 的面板。第一天的输出：`sample_list.tsv`，按预注册的选择，每个克隆组一个样本。μ 和 g 仍为 [待确认]。

### Day 1 · Sample selection / 第 1 天：样本选择

```bash
mkdir -p ~/vod_work/p10 && cd ~/vod_work/p10
# write the day-1 table as a new file; set -C refuses to replace an existing file
set -C
printf 'sample\tclone_group\tpanel\n' > sample_list.tsv
set +C
# one sample per clone group, from the project 08 panels
```

- Use the preregistered sample selection. Keep one sample per clone group.
- 使用预注册的样本选择。每个克隆组保留一个样本。

### Day 2 · Variants / 第 2 天：变异

- Call variants on PN_T2T with DeepVariant or GATK (AM03), re-check identity, and filter likely somatic calls.
- Do not merge the MAF-filtered PRJEB123002 call set with re-called WGS data.
- 用 DeepVariant 或 GATK（AM03）在 PN_T2T 上分型，复核身份，并过滤可能的体细胞位点。不要把按 MAF 过滤的 PRJEB123002 分型集与重新分型的 WGS 数据合并。

### Day 3 · Phase and polarise / 第 3 天：定相与极化

```bash
SHAPEIT5_phase_common --input unphased.bcf --output phased.bcf --thread 16
```

- Polarise with two or more outgroups (est-sfs, AM26). A single *Muscadinia* outgroup is deeply diverged and is never used alone.
- Assess phasing error before interpreting local trees.
- 用两个或更多外类群极化（est-sfs，AM26）。单一的 *Muscadinia* 外类群分化很深，不能单独使用。解释局部树之前先评估定相误差。

### Day 4 · Recombination map input / 第 4 天：重组图谱输入

- Interpolate published linkage maps to PN_T2T (AM26). Population recombination maps are not a product of this project; project 24 builds those.
- 把已发表的连锁图谱插值到 PN_T2T（AM26）。群体重组图谱不是本课题的产物，由课题 24 构建。

### Day 5 · Simulation check, then relative structure / 第 5 天：模拟检查，再看相对结构

- Simulate grape-like histories with clonal generations (SLiM 4, msprime, AM14) and benchmark Relate, tsinfer+tsdate and SINGER on relative branch lengths, not on calendar dates.
- Infer ARGs with the method that recovers relative structure in the simulation. Use SINGER and POLEGON as named in the updated plan.
- Scan for recombination-suppressed segments and compare them with project 17 inversions.
- Do not report dates in years. μ and g intervals are [待确认]; if they are discussed at all, report intervals, not point values.
- 用带无性世代的葡萄式历史做模拟（SLiM 4、msprime、AM14），在相对分支长度上比较 Relate、tsinfer+tsdate 和 SINGER，而不是比较日历日期。用在模拟中能恢复相对结构的方法推断 ARG。按更新后的计划使用 SINGER 和 POLEGON。扫描重组受抑制的片段，并与课题 17 的倒位比较。不要报告以年为单位的日期。μ 和 g 的区间为 [待确认]；如果讨论它们，报告区间而不是点值。

## 4. Links / 链接

- Data / 数据: panels from [handbook 08](08_harmonised_sample_panel.md); [DS10](../examples/vitis/data/DS10-reseq-472-vitis/README.md), [DS11](../examples/vitis/data/DS11-reseq-3525-dong2023/README.md), [DS12](../examples/vitis/data/DS12-reseq-204-magris2021/README.md)
- Code / 代码: [SINGER](https://github.com/popgenmethods/SINGER), [POLEGON](https://github.com/YunDeng98/POLEGON), [tskit](https://github.com/tskit-dev/tskit), [SHAPEIT5](https://github.com/odelaneau/shapeit5), [AM14](../examples/vitis/analyses/AM14-ancestral-recombination-graph/README.md)
- Reference studies and their figures / 参考研究及其图: Speidel et al. 2019, Relate, [doi:10.1038/s41588-019-0484-x](https://doi.org/10.1038/s41588-019-0484-x) (method overview, simulation accuracy, population sizes and split times); Kelleher et al. 2019, tsinfer, [doi:10.1038/s41588-019-0483-y](https://doi.org/10.1038/s41588-019-0483-y) (tree sequences, inference steps, ancestor inference accuracy); Lu et al. 2022, rice genealogies, [doi:10.1186/s12284-022-00556-6](https://doi.org/10.1186/s12284-022-00556-6) (gene genealogies and recombinant alleles). Updated-plan tools: Deng 2025 SINGER, [doi:10.1038/s41588-025-02317-9](https://doi.org/10.1038/s41588-025-02317-9); Deng 2025 POLEGON, [doi:10.1073/pnas.2504461122](https://doi.org/10.1073/pnas.2504461122)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: simulation check that each ARG method recovers relative split structure under clonal propagation.
- Fig. 2: relative coalescence between wild and cultivated groups, not calendar dates.
- Fig. 3: local tree structure around inversions from project 17.
- Deliverables: sample list, phased and polarised VCF, simulation benchmark, relative-time summaries, phasing-error report.
- 交付物：样本清单、定相并极化的 VCF、模拟基准、相对时间汇总、定相误差报告。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Restarting direct dating / 重新开始直接定年 | The updated plan forbids it; report relative time only |
| One deeply diverged outgroup / 只用一个深度分化的外类群 | Use two or more outgroups; never *Muscadinia* alone |
| Phasing error read as recombination / 把定相误差当作重组 | Assess phasing error first |
| Clones counted as independent samples / 把克隆当作独立样本 | One sample per clone group |
| μ and g treated as known / 把 μ 和 g 当作已知 | Intervals only; values remain [待确认] |

**Failure criteria / 失败判据.** If simulations do not recover relative structure under clonal propagation, stop before interpreting real ARGs. A methods-only comparison of ARG tools is the fallback already named on the project page. Calendar dates are not a deliverable.
如果模拟在无性繁殖下不能恢复相对结构，在解释真实 ARG 之前停止。课题页已写明的备选是只做 ARG 工具的方法比较。日历日期不是交付物。
