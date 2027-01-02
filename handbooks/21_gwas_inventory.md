# Handbook 21 · Inventory of public grape GWAS data, archived
# 操作手册 21 · 公开葡萄 GWAS 数据清单：已归档

Project page / 课题页: [README.md](../examples/vitis/projects/21-gwas-meta-and-cross-ancestry-prediction/README.md)

**Status / 状态.** Audit class on the project page: `SCOOPED_OR_CROWDED` and says: leave archived; no new run is planned. Grapevine genomic prediction and GWAS are crowded, including VitisGP (1,197 cultivars, 26 phenotype tasks).
课题页上的审查分类是 `SCOOPED_OR_CROWDED`，并写明：保持归档，不计划新的运行。葡萄基因组预测和 GWAS 已经很拥挤，其中包括 VitisGP（1,197 个品种，26 个表型任务）。

**Status decision (2027-01-02).** Closed. The project stays closed. The steps below are kept as a record.
**状态决定（2027-01-02）。** 已关闭。本课题保持关闭。下面的步骤作为记录保留。

## 1. Question in one sentence / 一句话科学问题

**EN.** Is there enough public phenotype and summary-statistic data for a grape GWAS meta-analysis and for cross-ancestry prediction?

**中文。** 公开的表型和汇总统计数据，是否足以做葡萄 GWAS 荟萃分析和跨祖先群体预测？

## 2. Why it can be done now / 为什么现在能做

- **EN.** Phenotype and GWAS summary resources are indexed in DS22. The first step is an inventory with a stop rule, not a meta-analysis.
- **EN.** Because later prediction studies already cover many cultivars and traits, the updated plan leaves the project archived and plans no new run.
- **中文。** 表型和 GWAS 汇总资源收录在 DS22。第一步是带停止规则的清单，而不是荟萃分析。
- **中文。** 由于后续预测研究已经覆盖许多品种和性状，更新后的计划保持该课题归档，并且不计划新的运行。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Start from [DS22](../examples/vitis/data/DS22-phenotypes-and-gwas-summaries/README.md). Day-1 output: `gwas_inventory.tsv`. This is the stop-rule check, not a new analysis.
- **开始第一天之前。** 从 [DS22](../examples/vitis/data/DS22-phenotypes-and-gwas-summaries/README.md) 开始。第一天的输出：`gwas_inventory.tsv`。这是停止规则检查，不是新的分析。

Archived. The inventory below is the stop-rule check, not a new analysis.
已归档。下面的清单是停止规则检查，不是新的分析。

### Day 1 · Inventory / 第 1 天：清单

```bash
mkdir -p ~/vod_work/p21 && cd ~/vod_work/p21
# write the day-1 table as a new file; set -C refuses to replace an existing file
set -C
printf 'study\ttrait\tn\tplatform\tsummary_statistics_public\turl\n' > gwas_inventory.tsv
set +C
```

- Inventory phenotypes and summary statistics in DS22.
- Apply the stop rule: if fewer than the preregistered number of studies share a trait with public data, stop.
- 清点 DS22 中的表型和汇总统计。执行停止规则：如果共享同一性状且有公开数据的研究少于预注册数量，就停止。

### Day 2 · Sample overlap / 第 2 天：样本重叠

- Check identity and overlap of samples across studies (AM04). Overlap would make a meta-analysis count the same plants twice.
- 检查各研究之间的样本身份和重叠（AM04）。重叠会使荟萃分析把同一植株计数两次。

### Day 3 · Coordinates and alleles / 第 3 天：坐标和等位基因

- Lift over to PN_T2T and harmonise alleles (AM24), only if the inventory passes the stop rule.
- 只有清单通过停止规则时，才提升到 PN_T2T 并统一等位基因（AM24）。

### Day 4 · Meta-analysis, if feasible / 第 4 天：若可行再做荟萃分析

- Meta-analysis in discovery and replication sets with METAL. Use LDSC only under the preregistered limits (AM24).
- Phenotypes may not be public, and trait definitions differ between studies.
- 用 METAL 在发现集和重复集中做荟萃分析。只在预注册限制下使用 LDSC（AM24）。表型可能不公开，不同研究的性状定义也不同。

### Day 5 · Prediction check / 第 5 天：预测检查

- If prediction is checked, compare within and across ancestry groups with BGLR or rrBLUP, after deduplicating with AM04.
- Graph-genotyped SVs in LD with reported loci are a resource table, not a new association scan.
- 如果检查预测，在用 AM04 去重后，用 BGLR 或 rrBLUP 比较祖先群体内和群体间的预测。与已报告位点连锁的图分型 SV 是资源表，不是新的关联扫描。

## 4. Links / 链接

- Data / 数据: [DS22](../examples/vitis/data/DS22-phenotypes-and-gwas-summaries/README.md), panels from [handbook 08](08_harmonised_sample_panel.md)
- Code / 代码: [METAL](https://github.com/statgen/METAL), [BGLR](https://github.com/gdlc/BGLR), [AM24](../examples/vitis/analyses/AM24-gwas-meta-and-prediction/README.md)
- Reference studies and their figures / 参考研究及其图: Yang et al. 2025, [doi:10.1038/s41467-025-58081-1](https://doi.org/10.1038/s41467-025-58081-1) (study design, trait-associated variants from the meta-analysis); Minamikawa et al. 2017, [doi:10.1038/s41598-017-05100-x](https://doi.org/10.1038/s41598-017-05100-x) (LD decay, genetic and phenotypic structure, Manhattan plots, prediction models compared). Overlap includes VitisGP, [arXiv:2610.40668](https://arxiv.org/abs/2610.40668)

## 5. Expected figures and deliverables / 预期图表与交付物

- Table 1: inventory of public GWAS data, with the stop rule applied.
- Fig. 1: meta-analysis, only if feasible.
- Fig. 2: prediction across ancestry groups, only if feasible.
- Table 2: SV marker panel, as a resource.
- Deliverables if the inventory is checked: inventory table, overlap table.
- 若核对清单，交付物为：清单表、重叠表。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Phenotypes not public / 表型不公开 | Stop rule |
| Different trait definitions / 性状定义不同 | Do not pool unlike traits |
| Sample overlap / 样本重叠 | Deduplicate with AM04 |
| Restarting a crowded prediction study / 重新启动已拥挤的预测研究 | Leave archived; no new run |

**Failure criteria / 失败判据.** If the inventory fails the stop rule, the meta-analysis is not run. The project stays archived and no new run is planned.
如果清单未通过停止规则，就不做荟萃分析。本课题保持归档，不计划新的运行。
