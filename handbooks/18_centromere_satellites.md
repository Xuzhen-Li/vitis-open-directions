# Handbook 18 · Centromeric satellite mutation dynamics
# 操作手册 18 · 着丝粒卫星的突变动态

Project page / 课题页: [README.md](../examples/vitis/projects/18-vitis-muscadinia-centromeres/README.md) · Shared with / 共用: [handbook 01](01_telomeres_and_its.md), [handbook 27](27_model_based_te_and_tandem_repeats.md)

**Status / 状态.** The project stays paused. The failed TRASH installation stays in the STATUS history. The updated plan drops the chr7 fusion as the main line and studies mutation dynamics of centromeric satellite arrays on T2T haplotypes and clonal long reads. No gap-free *Muscadinia* assembly is in NCBI. Week 1 below is the gate check, not a restart.
本课题保持暂停。TRASH 安装失败的记录保留在 STATUS 历史中。更新后的计划不再把 chr7 融合作为主线，改为在 T2T 单倍型和克隆长读长上研究着丝粒卫星阵列的突变动态。NCBI 中没有无缺口的 *Muscadinia* 组装。下面的第一周是门槛检查，不是重新启动。

**Status decision (2027-01-02).** Paused. TRASH could not be installed, so the project stays paused. Week 1 below stays a gate check.
**状态决定（2027-01-02）。** 暂停。TRASH 未能安装，因此本课题保持暂停。下面的第一周仍是门槛检查。

## 1. Question in one sentence / 一句话科学问题

**EN.** On T2T haplotypes and clonal long reads, how do centromeric satellite arrays change, and can those changes be measured without treating the *Vitis* chr7 fusion as the main question?

**中文。** 在 T2T 单倍型和克隆长读长上，着丝粒卫星阵列如何变化？能否在不把葡萄 chr7 融合作为主问题的情况下测量这些变化？

The older question on the page asks whether *Vitis* and *Muscadinia* use different centromeric satellites, and whether *Vitis* chr7 retains traces of a second centromere or of telomeres at its fusion point. The updated plan drops that fusion as the main line.
课题页上的旧问题是：*Vitis* 和 *Muscadinia* 是否使用不同的着丝粒卫星，以及 *Vitis* chr7 的融合点是否保留第二个着丝粒或端粒的痕迹。更新后的计划不再把该融合作为主线。

## 2. Why it can be done now / 为什么现在能做

- **EN.** T2T *Vitis* assemblies resolve centromeric arrays, and clonal long reads can show changes between clones. CENH3 ChIP-seq is public in [PRJNA1021789](https://www.ebi.ac.uk/ena/browser/view/PRJNA1021789), from one cultivar, Chardonnay.
- **EN.** A between-genus comparison is blocked while *Muscadinia* assemblies are gapped across centromeres. The fallback on the page is a within-*Vitis* satellite survey.
- **中文。** T2T 葡萄组装能解析着丝粒阵列，克隆长读长可以显示克隆之间的变化。CENH3 ChIP-seq 在 PRJNA1021789 中公开，但只来自一个品种 Chardonnay。
- **中文。** 只要 *Muscadinia* 组装在着丝粒处有缺口，属间比较就被挡住。课题页的备选是只在 *Vitis* 内做卫星调查。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** The project stays paused. Day-1 output: `n_gate.tsv`, the N-base count in the candidate centromere interval. The count does not need TRASH. This handbook does not decide to resume the project.
- **开始第一天之前。** 课题保持暂停。第一天的输出：`n_gate.tsv`，即候选着丝粒区间内的 N 碱基计数。这个计数不需要 TRASH。本手册不决定恢复该课题。

### Day 1 · Pause gate / 第 1 天：暂停门槛

```bash
mkdir -p ~/vod_work/p18 && cd ~/vod_work/p18
# count N bases in the candidate centromere interval of each Muscadinia assembly
```

- If a muscadine assembly used for a between-genus comparison is entirely N across the candidate interval, the project stays paused.
- The N count does not depend on TRASH.
- 如果用于属间比较的 muscadine 组装在候选区间内全部是 N，课题保持暂停。N 的计数不依赖 TRASH。

### Day 2 · Assembly QC / 第 2 天：组装质控

- Run assembly QC and mark gaps near centromeres (AM05).
- Rank *Muscadinia* assemblies by centromere completeness. Prefer gap-free chromosomes if any appear later; none is in NCBI now.
- 做组装质控，并标记着丝粒附近的缺口（AM05）。按着丝粒完整性给 *Muscadinia* 组装排序。如果以后出现无缺口染色体再优先使用；目前 NCBI 中没有。

### Day 3 · Satellite annotation without relying on TRASH / 第 3 天：不依赖 TRASH 的卫星注释

- TRASH was never installed successfully. quarTeT is considered only after the N gate passes and a new preregistration names the tool. SRF is listed on the page as another satellite tool.
- On *Vitis* T2T haplotypes, record satellite families and higher-order repeats only with a tool that is installed and named in the preregistration.
- TRASH 从未成功安装。只有 N 门槛通过、并且新的预注册写明工具之后，才考虑 quarTeT。课题页还列出 SRF 作为另一种卫星工具。在 *Vitis* T2T 单倍型上，只用已安装且预注册写明的工具记录卫星家族和高阶重复。

### Day 4 · Read-based abundance and CENH3 / 第 4 天：基于读长的丰度与 CENH3

```bash
# KMC takes one input file, then the output prefix, then a directory for temporary files
kmc -k21 -t8 -m16 muscadinia_reads.fq.gz muscadinia_k21 muscadinia_kmc_tmp
# map Chardonnay CENH3 ChIP-seq and input, then call enriched regions
```

- Count satellite k-mers in raw *Muscadinia* and *Vitis* reads. This compensates in part for gapped assemblies.
- CENH3 data come from one cultivar only. Do not generalise them to *V. vinifera*.
- 在原始 *Muscadinia* 和 *Vitis* 读长中计数卫星 k-mer。这在一定程度上弥补有缺口的组装。CENH3 数据只来自一个品种，不要推广到整个 *V. vinifera*。

### Day 5 · Clonal long reads, within Vitis / 第 5 天：克隆长读长，限于 Vitis

- If the pause is not lifted, stop after the gate record.
- If a within-*Vitis* survey is allowed by the status, compare satellite arrays between T2T haplotypes and between clones, and record array length, higher-order structure and nearby TE insertions.
- Do not make the chr7 fusion the main analysis.
- 如果暂停没有解除，在门槛记录之后停止。如果状态允许在 *Vitis* 内调查，就比较 T2T 单倍型之间以及克隆之间的卫星阵列，记录阵列长度、高阶结构和附近的 TE 插入。不要把 chr7 融合作为主分析。

## 4. Links / 链接

- Data / 数据: [DS01](../examples/vitis/data/DS01-pn40024-references/README.md), [DS02](../examples/vitis/data/DS02-grapepan-v1/README.md), [DS08](../examples/vitis/data/DS08-muscadinia-genomes/README.md), [DS13](../examples/vitis/data/DS13-clone-somatic-variation/README.md), [PRJNA1021789](https://www.ebi.ac.uk/ena/browser/view/PRJNA1021789)
- Code / 代码: [quarTeT](https://github.com/aaranyue/quarTeT), [ModDotPlot](https://github.com/marbl/ModDotPlot), [StainedGlass](https://github.com/vollgerlab/StainedGlass), [HiCAT](https://github.com/xjtu-omics/HiCAT), [AM10](../examples/vitis/analyses/AM10-repeat-arrays/README.md)
- Reference studies and their figures / 参考研究及其图: Wlodzimierz et al. 2023, Arabidopsis pan-centromeres, [doi:10.1038/s41586-023-06062-z](https://doi.org/10.1038/s41586-023-06062-z) (centromere diversity, array evolution, satellite turnover); Naish et al. 2021, [doi:10.1126/science.abi7489](https://doi.org/10.1126/science.abi7489) (complete centromere assembly, satellite library); Wlodzimierz et al. 2023, TRASH, [doi:10.1093/bioinformatics/btad308](https://doi.org/10.1093/bioinformatics/btad308) (higher-order repeat analysis); Dong 2026, [doi:10.1038/s41586-026-11046-w](https://doi.org/10.1038/s41586-026-11046-w)

## 5. Expected figures and deliverables / 预期图表与交付物

- Gate record: N content of candidate centromere intervals in *Muscadinia* assemblies.
- Within-*Vitis* survey, if allowed: satellite families on T2T haplotypes, array changes between clones, CENH3 enrichment in Chardonnay only.
- The older Figs. 3 and 4 on the fusion point are not the main line under the updated plan.
- Deliverables: QC table, N-gate table, tool record, satellite tables only if a named tool ran.
- 交付物：质控表、N 门槛表、工具记录；只有写明的工具实际运行后才有卫星表。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Restarting a paused project / 重新启动已暂停的课题 | Week 1 is the gate check |
| Assuming TRASH is available / 假定 TRASH 可用 | It never installed successfully; do not depend on it |
| Gapped Muscadinia centromeres / Muscadinia 着丝粒有缺口 | Stay paused for the between-genus comparison |
| CENH3 from one cultivar / CENH3 只来自一个品种 | Do not generalise |
| Fusion as the main line / 把融合作为主线 | Dropped by the updated plan |

**Failure criteria / 失败判据.** If the candidate interval is entirely N, the project stays paused. If no named satellite tool is installed, do not produce satellite calls. A within-*Vitis* survey is the fallback, and only if the status allows it.
如果候选区间全部是 N，课题保持暂停。如果没有已安装且写明的卫星工具，不要产出卫星判定。备选是 *Vitis* 内的调查，并且只在状态允许时进行。
