# Handbook 11 · Sequence-to-function models as a shared scoring module
# 操作手册 11 · 序列到功能模型：作为共用打分模块

Project page / 课题页: [README.md](../examples/vitis/projects/11-sequence-to-function-models/README.md) · Expression input / 表达输入: [handbook 19](19_cross_species_ase.md)

**Status / 状态.** Audit class on the project page: `PARTIAL_OVERLAP_REFRAME`. An IVES poster (2026-06-22) retrained DeepCRE on 163 public grapevine RNA-seq samples. The updated plan drops the standalone transfer benchmark and uses plant DNA foundation models only as a shared scoring module.
课题页上的审查分类是 `PARTIAL_OVERLAP_REFRAME`。一份 IVES 海报（2026-06-22）在 163 个公开葡萄 RNA-seq 样本上重新训练了 DeepCRE。更新后的计划不再做独立的迁移基准，只把植物 DNA 基础模型作为共用打分模块。

**Status decision (2027-01-02).** Closed. The project stays closed and can restart only after it is reframed.
**状态决定（2027-01-02）。** 已关闭。本课题保持关闭，只有在重新定位之后才能重新启动。

## 1. Question in one sentence / 一句话科学问题

**EN.** Do models trained on other plants score grape sequence in a way that beats a grape-only model and a simple k-mer baseline, when splits keep paralogues together?

**中文。** 在划分时把旁系同源基因放在同一侧的前提下，在其他植物上训练的模型对葡萄序列的打分，是否优于只在葡萄上训练的模型和简单的 k-mer 基线？

## 2. Why it can be done now / 为什么现在能做

- **EN.** Public grape expression can come from project 19, and plant models (PlantCAD2, AgroNT, GPN, Evo 2) are public. AlphaGenome is a method reference only.
- **EN.** The standalone benchmark is no longer the aim. Scores are useful only if they can be reused by other projects without leakage.
- **中文。** 公开葡萄表达可来自课题 19，植物模型（PlantCAD2、AgroNT、GPN、Evo 2）已公开。AlphaGenome 只作为方法参考。
- **中文。** 独立基准不再是目标。只有在不泄漏、并能被其他课题复用时，这些分数才有用。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Input: gene-level expression from project 19, or a rebuild with salmon and tximport. Day-1 output: `target_table.tsv`. If project 19 has no expression table yet, record that and do not invent values.
- **开始第一天之前。** 输入：课题 19 的基因水平表达，或用 salmon 和 tximport 重建。第一天的输出：`target_table.tsv`。如果课题 19 还没有表达表，记下这一点，不要编造数值。

### Day 1 · Targets / 第 1 天：目标值

```bash
mkdir -p ~/vod_work/p11 && cd ~/vod_work/p11
# write the day-1 table as a new file; set -C refuses to replace an existing file
set -C
printf 'gene\ttissue\texpression_source\n' > target_table.tsv
set +C
```

- Take gene-level expression from project 19, or rebuild it with salmon and tximport (AM15). Record tissue mix; tissue mixing adds noise.
- 从课题 19 取基因水平表达，或用 salmon 和 tximport（AM15）重建。记录组织混合情况；组织混合会增加噪声。

### Day 2 · Leakage-controlled splits / 第 2 天：控制泄漏的划分

- Fix splits by chromosome and gene family. Keep paralogues in the same split (OrthoFinder families).
- Write the split file before any model is scored.
- 按染色体和基因家族固定划分。旁系同源基因留在同一划分中（OrthoFinder 家族）。在给任何模型打分之前写好划分文件。

### Day 3 · Baselines / 第 3 天：基线

Inputs: promoter FASTA per gene, the expression table from project 19, and the split file.
Outputs: `baseline_scores.tsv` with one held-out score per test gene.

```bash
# 1. Count k-mers (k = 4 to 6, locked before scoring) in each promoter.
# 2. Fit ridge regression on the training split only.
# 3. Predict the held-out split once and write baseline_scores.tsv.
# The script itself is written for the run; this handbook does not ship one.
```

- Record promoter length, k, and the ridge penalty in the preregistration.
- 记录启动子长度、k 和岭回归惩罚，写入预注册。

- Baselines: k-mer ridge regression and a grape-only CNN. Fit on the training split only.
- 基线：k-mer 岭回归和只在葡萄上训练的 CNN。只在训练划分上拟合。

### Day 4 · Zero-shot scores / 第 4 天：零样本分数

- Compute frozen embeddings with PlantCAD2, AgroNT or GPN (AM22) and train a linear probe on the training split.
- GPU access is needed. Use only compute already available; do not start paid API calls.
- 用 PlantCAD2、AgroNT 或 GPN（AM22）计算冻结嵌入，并在训练划分上训练线性探针。需要 GPU。只用已有的计算资源，不要调用付费 API。

### Day 5 · Compare once / 第 5 天：只比较一次

- Fine-tuning, if done, uses a fixed protocol written before scoring.
- Compare with a paired bootstrap on test genes: Spearman for expression, AUC for on/off.
- If no model beats the k-mer baseline, that is the result. Report it and stop.
- 如果做微调，使用打分前写好的固定方案。在测试基因上用配对 bootstrap 比较：表达用 Spearman，开/关用 AUC。如果没有模型超过 k-mer 基线，这就是结果。报告后停止。

## 4. Links / 链接

- Data / 数据: [DS15](../examples/vitis/data/DS15-rnaseq-public-vitis/README.md), [DS01](../examples/vitis/data/DS01-pn40024-references/README.md)
- Code / 代码: [PlantCAD2](https://github.com/plantcad/plantcad), [AgroNT](https://github.com/instadeepai/nucleotide-transformer), [GPN](https://github.com/songlab-cal/gpn), [Evo 2](https://github.com/ArcInstitute/evo2), [AM22](../examples/vitis/analyses/AM22-sequence-to-function-models/README.md)
- Reference studies and their figures / 参考研究及其图: Mendoza-Revilla et al. 2024, [doi:10.1038/s42003-024-06465-2](https://doi.org/10.1038/s42003-024-06465-2) (pretraining genomes, regulatory tasks, expression prediction across species, zero-shot variant effects); Washburn et al. 2019, [doi:10.1073/pnas.1814551116](https://doi.org/10.1073/pnas.1814551116) (figures not checked on the project page). Plant model references: Zhai 2026 PlantCAD2, [doi:10.1016/j.xgen.2026.101329](https://doi.org/10.1016/j.xgen.2026.101329); IVES poster, [IVES 64160](https://ives-openscience.eu/64160/)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: held-out performance against the k-mer baseline.
- Fig. 2: fine-tuned versus zero-shot, if fine-tuning is run.
- Fig. 3: variant-effect sign test against ASE sites, only if project 19 yields ASE sites.
- Deliverables: target table, split file, baseline scores, probe scores, comparison table.
- 交付物：目标表、划分文件、基线分数、探针分数、比较表。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Leakage between paralogues / 旁系同源基因之间泄漏 | Keep paralogues in the same split |
| Tuning on the test split / 在测试划分上调参 | Score the held-out split once |
| Tissue mixing / 组织混合 | Record tissues; do not pool silently |
| Paid model APIs / 付费模型 API | Do not use them |
| Treating a baseline win as a failed project / 把基线胜出当作课题失败 | If no model beats the baseline, that is the result |

**Failure criteria / 失败判据.** If splits cannot keep paralogues together, do not report model scores. If no model beats the k-mer baseline on the held-out split, report that result and do not add models after seeing the test scores.
如果划分无法把旁系同源基因放在一起，不要报告模型分数。如果在留出划分上没有模型超过 k-mer 基线，报告该结果，不要在看到测试分数后再增加模型。
