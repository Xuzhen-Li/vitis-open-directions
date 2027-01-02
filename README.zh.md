# vitis-open-directions

[English](README.md) | 中文


每个课题第一周就能上手的步骤见[操作手册](handbooks/README.md)。环境和课题选择先看[操作手册入门](handbooks/GETTING_STARTED.md)。第一天的输入和容易卡住的地方也汇总在[第一天补充说明](handbooks/FIRST_DAY_COMPANION.md)。
本仓库收录了 38 个仅使用公开数据的葡萄（*Vitis*）基因组学研究项目。每个项目页面都给出了研究问题、经核验编号的公开数据集、分析步骤、计划图表以及停止规则。同样的方法也可迁移到其他物种，具体步骤见 [framework/SPECIES_TRANSFER_GUIDE.zh.md](framework/SPECIES_TRANSFER_GUIDE.zh.md)。

本仓库存放的是研究计划，不是分析结果，也不附带分析脚本或 Snakemake/Nextflow 流程。[cursor-project-kit](templates/cursor-project-kit/README.md) 只负责检查项目是否已锁定并通过预检门槛。

## 从这里开始

1. 先阅读 [START_HERE.zh.md](START_HERE.zh.md)，或直接从下方的[项目目录](#catalogue)中选一个项目，按[推荐顺序](#recommended-order)推进。
2. 打开该项目的 `README.md`，阅读其 `STATUS.md` 中的最新记录。
3. 把 [templates/cursor-project-kit/](templates/cursor-project-kit/README.md) 复制到一个干净的工作目录里。项目 31 到 38 已经填好了 `manifest.yaml`、`gates.yaml` 和 `stop_rules.yaml`。
4. 锁定预注册方案和门槛阈值，然后在单条染色体试运行上执行 `00_preflight.sh`。
5. 预检门槛通过后，再一步一步往下做。

8 个优先项目（28、08、31、25+27、05+29、17、14、34）的论文方案见 [docs/publication-specs/](docs/publication-specs/README.md)，其中包括预期结果、论文大纲、主要图表和任务清单。

群体分析将样本分为三个面板：`panel_dedup_clone`、`panel_unrelated_2nd`（KING kinship < 0.0884）和 `panel_single_callset`。不要把经过 MAF 过滤的 PRJEB123002 变异集与重新检测的 WGS 数据合并。

## 38 个项目的状态（2026-12-28）

原有的 30 个项目已对照 2025 和 2026 年文献重新核查，并新增了 8 个新方向（31 到 38）。在原有 30 个项目中，9 个为 `OPEN`，14 个为 `PARTIAL_OVERLAP_REFRAME`，7 个为 `SCOOPED_OR_CROWDED`。每个项目都界定为一项可独立开展的完整研究。

<a id="recommended-order"></a>
### 推荐顺序

1. 基础层：先做 [28 组装面板](examples/vitis/projects/28-hq-genome-inclusion-panels/README.md)和 [08 样本面板](examples/vitis/projects/08-harmonised-sample-panel/README.md)，再跑 [23 亲本关系](examples/vitis/projects/23-family-parentage/README.md)、[24 重组图谱](examples/vitis/projects/24-recombination-maps/README.md)和 [25 TE 文库](examples/vitis/projects/25-te-annotation-methods/README.md)。
2. 优先新方向：[31 STR 变异](examples/vitis/projects/31-vitis-str-variation/README.md)、[32 de novo 基因](examples/vitis/projects/32-vitis-de-novo-genes/README.md)、[33 细胞类型约束](examples/vitis/projects/33-vitis-celltype-constraint/README.md)、[34 paralog 解析的 CNV](examples/vitis/projects/34-vitis-paralog-resolved-cnv/README.md) 和 [35 gene conversion](examples/vitis/projects/35-vitis-gene-conversion/README.md)。先从 31 开始，它带有长读长真值集；32 在 05 之后跑，35 在 24 之后跑。
3. 重构核心研究：[05](examples/vitis/projects/05-gene-pav-across-pangenomes/README.md)+[29](examples/vitis/projects/29-assembly-republish-concordance/README.md) PAV 误差审计、[13 体细胞突变](examples/vitis/projects/13-somatic-mutation-spectra-across-cultivars/README.md)、[17](examples/vitis/projects/17-large-inversions-in-populations/README.md)+[10](examples/vitis/projects/10-arg-domestication-timing/README.md) 倒位、[18](examples/vitis/projects/18-vitis-muscadinia-centromeres/README.md)+[01](examples/vitis/projects/01-telomere-and-interstitial-telomeric-repeats/README.md)+[02](examples/vitis/projects/02-rdna-arrays/README.md) 重复 DNA、[16 SV 负荷](examples/vitis/projects/16-graph-sv-load/README.md)以及 [20 古 DNA](examples/vitis/projects/20-ancient-seeds-on-graph/README.md)。
4. 次优先新方向：[36 突变谱](examples/vitis/projects/36-vitis-mutation-spectra/README.md)、[37 结构约束](examples/vitis/projects/37-vitis-structural-constraint/README.md)和 [38 古三倍化基因](examples/vitis/projects/38-vitaceae-paleologs/README.md)。

<a id="catalogue"></a>
**2027-01-02 状态。** 最后一列是当前状态。38 个课题中，开放 26 个，关闭 11 个，暂停 1 个。开放（26）：01、02、10 重新开放，因为 2026-12-28 的审查把它们归为 OPEN；31 开放但部分已被抢先；其余开放，其中归为 PARTIAL_OVERLAP_REFRAME 的课题继续按重新定位后的计划进行。关闭（11）：04、07、09、15、21、22 保持关闭，09 作为教学示例保留；06 因已被抢先而关闭；11、12、20、26 保持关闭，只有在重新定位之后才能重新启动。暂停（1）：18，因为 TRASH 未能安装。课题 31–38 的新颖性审查见 [examples/vitis/NOVELTY_AUDIT_31_38_20270102.md](examples/vitis/NOVELTY_AUDIT_31_38_20270102.md)。下面较早的带日期说明作为记录保留。

## 项目目录

| # | 项目 | 2026-12-28 分类 | 2027-01-02 状态 |
| --- | --- | --- | --- |
| 01 | [近完整葡萄单倍型中的端粒与间质端粒重复序列](examples/vitis/projects/01-telomere-and-interstitial-telomeric-repeats/README.md) | OPEN | 已重新开放 |
| 02 | [近完整葡萄组装中的 45S 与 5S rDNA 阵列](examples/vitis/projects/02-rdna-arrays/README.md) | OPEN | 已重新开放 |
| 03 | [葡萄单倍型中的内源性 florendovirus 插入](examples/vitis/projects/03-endogenous-florendoviruses/README.md) | OPEN | 开放 |
| 04 | [基于公开葡萄 RNA-seq 与未比对读长的病毒发现](examples/vitis/projects/04-virus-discovery-in-public-data/README.md) | SCOOPED_OR_CROWDED (拥挤，建议转向) | 已关闭 |
| 05 | [统一流程下的葡萄泛基因组基因 PAV 分析](examples/vitis/projects/05-gene-pav-across-pangenomes/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 06 | [葡萄属 NLR 目录：整合结构域及序列折叠塌缩核查](examples/vitis/projects/06-vitis-pan-nlrome/README.md) | SCOOPED_OR_CROWDED (拥挤，建议转向) | 已关闭 / 已被抢先 |
| 07 | [芪类与香气基因家族（STS、TPS、CCD、LOX）的拷贝数与生灭演化](examples/vitis/projects/07-metabolic-gene-families/README.md) | SCOOPED_OR_CROWDED (拥挤，建议转向) | 已关闭 |
| 08 | [公开葡萄重测序面板的统一身份表](examples/vitis/projects/08-harmonised-sample-panel/README.md) | OPEN | 开放 |
| 09 | [果皮颜色位点的图基因组分型](examples/vitis/projects/09-berry-colour-locus-graph/README.md) | SCOOPED_OR_CROWDED (拥挤，建议转向) | 已关闭；教学示例 |
| 10 | [数百份葡萄基因组的 ARG 构建与驯化时间推断](examples/vitis/projects/10-arg-domestication-timing/README.md) | OPEN | 已重新开放 |
| 11 | [序列到表达模型与植物基础模型在葡萄中的评估](examples/vitis/projects/11-sequence-to-function-models/README.md) | PARTIAL_OVERLAP_REFRAME | 已关闭；重新定位后才能重启 |
| 12 | [趋同驯化：统一流程下葡萄与其他作物的比较](examples/vitis/projects/12-convergent-domestication-cross-crop/README.md) | PARTIAL_OVERLAP_REFRAME | 已关闭；重新定位后才能重启 |
| 13 | [不同葡萄品种的体细胞突变谱及已知无性系年代的突变率](examples/vitis/projects/13-somatic-mutation-spectra-across-cultivars/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 14 | [基于图基因组分型的栽培葡萄 TE 插入多态性](examples/vitis/projects/14-te-insertion-polymorphisms-cultivated/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 15 | [图泛基因组上的基因渐渗：野生到栽培及杂交品种](examples/vitis/projects/15-graph-introgression/README.md) | SCOOPED_OR_CROWDED (拥挤，建议转向) | 已关闭 |
| 16 | [图上的遗传与无性系结构变异：半合子 SV 的分布位置与成因](examples/vitis/projects/16-graph-sv-load/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 17 | [大片段倒位：组装发现、群体分型与重组抑制](examples/vitis/projects/17-large-inversions-in-populations/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 18 | [Vitis 与 Muscadinia 的着丝粒及 chr7 融合点核查](examples/vitis/projects/18-vitis-muscadinia-centromeres/README.md) | PARTIAL_OVERLAP_REFRAME | 暂停 |
| 19 | [跨物种等位基因特异性表达与 cis/trans 调控分化](examples/vitis/projects/19-public-rnaseq-on-t2t/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 20 | [考古葡萄种子：图比对与低深度基因型填充](examples/vitis/projects/20-ancient-seeds-on-graph/README.md) | PARTIAL_OVERLAP_REFRAME | 已关闭；重新定位后才能重启 |
| 21 | [公开 GWAS 荟萃分析、跨祖源基因组预测与 SV 标记](examples/vitis/projects/21-gwas-meta-and-cross-ancestry-prediction/README.md) | SCOOPED_OR_CROWDED (拥挤，建议转向) | 已关闭 |
| 22 | [性别决定区的群体水平演化（已降级）](examples/vitis/projects/22-sex-region-population-level/README.md) | SCOOPED_OR_CROWDED (拥挤，建议转向) | 已关闭 |
| 23 | [公开葡萄记录的家系亲本与亲缘关系质控](examples/vitis/projects/23-family-parentage/README.md) | OPEN | 开放 |
| 24 | [葡萄家系与 LD 重组图谱](examples/vitis/projects/24-recombination-maps/README.md) | OPEN | 开放 |
| 25 | [TE 注释方法、文库整理与自动化](examples/vitis/projects/25-te-annotation-methods/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 26 | [葡萄线粒体基因组、核内线粒体插入与异质性](examples/vitis/projects/26-mitochondrial-genomes/README.md) | PARTIAL_OVERLAP_REFRAME | 已关闭；重新定位后才能重启 |
| 27 | [基于模型分析葡萄科参考基因组中的 TE 与串联重复序列](examples/vitis/projects/27-model-based-te-and-tandem-repeats/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 28 | [公开高质量葡萄科基因组的纳入规则与版本化面板](examples/vitis/projects/28-hq-genome-inclusion-panels/README.md) | OPEN | 开放 |
| 29 | [同一葡萄基因型重复发表组装之间的一致性](examples/vitis/projects/29-assembly-republish-concordance/README.md) | OPEN | 开放 |
| 30 | [染色体级葡萄杂交砧木中已知抗性位点的单倍型结构](examples/vitis/projects/30-rootstock-resistance-haplotypes/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 31 | [葡萄全基因组 STR 变异：突变谱、群体结构与等位基因特异性效应](examples/vitis/projects/31-vitis-str-variation/README.md) | NEW | 开放；部分已被抢先 |
| 32 | [葡萄属中 de novo 基因的起源与周转](examples/vitis/projects/32-vitis-de-novo-genes/README.md) | NEW | 开放 |
| 33 | [葡萄细胞类型分辨率的进化约束](examples/vitis/projects/33-vitis-celltype-constraint/README.md) | NEW | 开放 |
| 34 | [葡萄重复基因的序列级拷贝数单倍型](examples/vitis/projects/34-vitis-paralog-resolved-cnv/README.md) | NEW | 开放 |
| 35 | [葡萄基因组中的等位与异位基因转换](examples/vitis/projects/35-vitis-gene-conversion/README.md) | NEW | 开放 |
| 36 | [葡萄上下文依赖突变谱与甲基化相关诱变](examples/vitis/projects/36-vitis-mutation-spectra/README.md) | NEW | 开放 |
| 37 | [葡萄编码变异的蛋白结构感知约束](examples/vitis/projects/37-vitis-structural-constraint/README.md) | NEW | 开放 |
| 38 | [葡萄科古三倍化来源基因的保留与驯化](examples/vitis/projects/38-vitaceae-paleologs/README.md) | NEW | 开放 |

## 配图

各项目配图分布在对应的项目页面中，按项目汇总的完整图集见[配图页](figures/verified_20261224/README.zh.md)（[English](figures/verified_20261224/README.md)）。

![德国 Ketscher Rheininsel 自然保护区里罕见的野生葡萄（Vitis vinifera subsp. sylvestris）老藤。](figures/verified_20261224/P_vitis_sylvestris_wild_grape_cc0.jpg)

*德国 Ketscher Rheininsel 自然保护区里罕见的野生葡萄（Vitis vinifera subsp. sylvestris）老藤。* 图片：AnRo0002，2014 年。[Wikimedia Commons](https://commons.wikimedia.org/wiki/File%3A20140606Vitis_vinifera_subsp._sylvestris05.jpg)。许可：CC0；原样转载，未改动。

![山葡萄（Vitis amurensis）。](figures/verified_20261227/PH_vitis_amurensis.jpg)

*山葡萄（Vitis amurensis）。* 图片：Doronenko，2007 年。[Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Vitis_amurensis.jpg)。许可：CC BY 2.5；原样转载，未改动。

## 方法说明

候选方向通过六维审计筛选：数据与资源；基因组结构与细胞器；变异与移动元件；群体、驯化与繁殖系统；表达、调控与表观遗传；表型、功能与跨物种比较。在启动任何分析前，每个候选方向都要经过四项核查：按打开的 DOI 阅读既有文献，通过档案库 API 确认公开数据可用性，预注册假设与对照，并写明停止规则。方法详见 [framework/GAP_FRAMEWORK.zh.md](framework/GAP_FRAMEWORK.zh.md)，评分细则见 [framework/EVALUATION_RUBRIC.zh.md](framework/EVALUATION_RUBRIC.zh.md)。

## 目录结构

| 路径 | 内容 |
| --- | --- |
| [framework/](framework/) | 六维方法、评分细则及其他物种迁移步骤（中英文版） |
| [templates/](templates/) | 预注册、证据记录、数据准备与集群作业空白模板，以及 cursor-project-kit |
| [examples/vitis/](examples/vitis/) | 葡萄示例：数据集、分析步骤、38 个项目、索引、排序及排除方向，可从 [中文概览](examples/vitis/README.zh.md) 开始 |
| [docs/](docs/) | 2026-12-28 核查的资料来源与配套仓库说明 |
| [figures/](figures/verified_20261224/README.md) | 按项目汇总的图片，附带来源与许可信息 |

较早的页面可能仍会提到 `docs/RANKING.md` 或 `data/DOWNLOADS.md` 这类路径。这些目录现已移至 `examples/vitis/` 下，模板也已从 `docs/` 迁至 `templates/`。

## 其他入口

- 按项目浏览 [`examples/vitis/projects/`](examples/vitis/projects/)：每个文件夹都列出了知识空白、前人工作、研究问题、假设与判据、公开数据集、分析步骤、论文拆分、失败风险以及 SLURM 集群计划。
- 按数据集浏览 [`examples/vitis/data/`](examples/vitis/data/)：每个公开数据集对应一个文件夹，包含档案位置、文件大小、许可协议、下载流程、预处理与 QC。
- 按分析步骤浏览 [`examples/vitis/analyses/`](examples/vitis/analyses/)：可复用模块，列出最新版工具、命令模板、输出结果以及大致的 HPC 资源估算。
- 按论文浏览 [`examples/vitis/INDEX.md`](examples/vitis/INDEX.md)：追踪各项目用到的分析模块及项目如何拆分为论文。
- 阅读 [`examples/vitis/RANKING.md`](examples/vitis/RANKING.md)，查看项目排序的评分与理由。
- 查看 [`examples/vitis/NOT_KEPT.md`](examples/vitis/NOT_KEPT.md)，了解经审计后排除的候选方向及已覆盖它们的已发表研究。
- 在开始任何分析前，先填写 [`templates/PREREGISTRATION.md`](templates/PREREGISTRATION.md)。
- 查阅 [`templates/DATA_PREP.md`](templates/DATA_PREP.md) 和 [`templates/HPC_JOBS.md`](templates/HPC_JOBS.md)，了解共享数据规范与 SLURM 作业模板。
- 已核验的文献与数据来源见 [docs/SOURCES_CHECKED_20261228.tsv](docs/SOURCES_CHECKED_20261228.tsv)，跨仓库协作说明见 [docs/CROSS_REPO_INTEGRATION.md](docs/CROSS_REPO_INTEGRATION.md)。
- 查看 [`examples/vitis/CHECK.md`](examples/vitis/CHECK.md)，获取链接、DOI、编号及一致性核查记录。

配套目录：[vitis-pangenome](https://github.com/Xuzhen-Li/vitis-pangenome)、[gene-structure-annotation](https://github.com/Xuzhen-Li/gene-structure-annotation) 和 [gene-function-annotation](https://github.com/Xuzhen-Li/gene-function-annotation) 介绍软件与通用流程。本仓库则给出每个项目对应的数据集、分析顺序和研究问题。

## 范围

所有项目均只使用公开档案库，包括 INSDC（NCBI、ENA、DDBJ）、NGDC、GEO、Zenodo 和 figshare。不包含任何未发表数据或结果，计划图表仅用于说明假设与评估标准。细胞器基因组、TE 文库构建与群体重组图谱在项目 23 到 26 中限定在方法层面（见 [examples/vitis/METHOD_LINES.md](examples/vitis/METHOD_LINES.md)）。项目 10 使用已发表连锁图谱，或将基于 LD 的重组率作为外部输入。

标有 [待确认] 的条目尚未核验。各项目文件夹正文目前为英文。

## 许可协议

文本与表格采用 [CC BY 4.0](LICENSE) 发布。各数据集沿用其数据模块中声明的许可协议。
