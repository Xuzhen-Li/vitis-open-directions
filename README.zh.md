# vitis-open-directions

**vitis-open-directions** 是一套可迁移至单个物种的研究缺口框架，用于仅依托公开数据识别、核查并排序尚未解决的研究问题，并以葡萄（*Vitis*）作为完整范例。

本仓库围绕六个维度开展缺口审计：数据与资源；基因组结构与细胞器；变异与可移动元件；群体、驯化与繁殖系统；表达、调控与表观遗传；表型、功能与跨物种比较。每个候选方向在分析启动前均须经过四项核查：依据已打开的 DOI 核查既有文献、通过数据库 API 验证公开数据的可用性、预注册研究假设与对照，以及设定明确的止损规则。葡萄范例（`examples/vitis/`）将这一流程应用于公开基因组组装、图泛基因组、重测序群体、RNA-seq 数据集和古 DNA 数据。所有保留方向均附有已核实的登录号与可复用分析模块，同时记录经核查后未予收入的方向。

## 2026-12-28 翻新：38 个项目

项目目录现有 38 个公开数据项目：原有 30 个项目都已对照 2025–2026 年文献做了查重，另新增 8 个方向（31–38）。原有 30 个项目中，9 个为 `OPEN`，14 个为 `PARTIAL_OVERLAP_REFRAME`，7 个为 `SCOOPED_OR_CROWDED`。目标是准备一批对照严格、可以逐个执行并写成 1 区论文的研究。各项目页上的期刊建议在投稿前需按当年分区核对。

### 建议执行顺序

1. 底座：[28 组装面板](examples/vitis/projects/28-hq-genome-inclusion-panels/README.md) 和 [08 样本面板](examples/vitis/projects/08-harmonised-sample-panel/README.md)，随后是 [23 亲本核验](examples/vitis/projects/23-family-parentage/README.md)、[24 重组图谱](examples/vitis/projects/24-recombination-maps/README.md) 和 [25 TE 文库](examples/vitis/projects/25-te-annotation-methods/README.md)。
2. 优先新方向：[31 STR 变异](examples/vitis/projects/31-vitis-str-variation/README.md)、[32 从头起源基因](examples/vitis/projects/32-vitis-de-novo-genes/README.md)、[33 细胞类型约束](examples/vitis/projects/33-vitis-celltype-constraint/README.md)、[34 序列分辨拷贝数](examples/vitis/projects/34-vitis-paralog-resolved-cnv/README.md) 和 [35 基因转换](examples/vitis/projects/35-vitis-gene-conversion/README.md)。先做有长读长真值集的 31。32 排在 05 之后，35 排在 24 之后。
3. 翻新后的重点旧项目：[05](examples/vitis/projects/05-gene-pav-across-pangenomes/README.md)+[29](examples/vitis/projects/29-assembly-republish-concordance/README.md) PAV 误差审计、[13 体细胞突变](examples/vitis/projects/13-somatic-mutation-spectra-across-cultivars/README.md)、[17](examples/vitis/projects/17-large-inversions-in-populations/README.md)+[10](examples/vitis/projects/10-arg-domestication-timing/README.md) 大倒位、[18](examples/vitis/projects/18-vitis-muscadinia-centromeres/README.md)+[01](examples/vitis/projects/01-telomere-and-interstitial-telomeric-repeats/README.md)+[02](examples/vitis/projects/02-rdna-arrays/README.md) 重复 DNA、[16 SV 负荷](examples/vitis/projects/16-graph-sv-load/README.md) 和 [20 古 DNA](examples/vitis/projects/20-ancient-seeds-on-graph/README.md)。
4. 后续新方向：[36 突变谱](examples/vitis/projects/36-vitis-mutation-spectra/README.md)、[37 结构约束](examples/vitis/projects/37-vitis-structural-constraint/README.md) 和 [38 古三倍化基因](examples/vitis/projects/38-vitaceae-paleologs/README.md)。

### 在 Cursor 中运行项目

1. 阅读项目的 `README.md` 和 `STATUS.md` 中最新一条记录。
2. 把 [cursor-project-kit](templates/cursor-project-kit/README.md) 复制到新的工作目录。31–38 号项目已附预填的 `manifest.yaml`、`gates.yaml` 和 `stop_rules.yaml`。
3. 锁定预注册和门槛数值，再对单条染色体的试点运行 `00_preflight.sh`。
4. 门槛通过后再逐步执行。

群体分析使用三档面板：`panel_dedup_clone`、`panel_unrelated_2nd`（KING kinship < 0.0884）和 `panel_single_callset`。经过 MAF 过滤的 PRJEB123002 变异集不与重新 calling 的 WGS 合并。核验过的来源见 [SOURCES_CHECKED_20261228.tsv](docs/SOURCES_CHECKED_20261228.tsv)，关联仓库说明见 [CROSS_REPO_INTEGRATION.md](docs/CROSS_REPO_INTEGRATION.md)。

### 项目目录

| # | 项目 | 2026-12-28 分类 |
|---|---|---|
| 01 | [近完整葡萄单倍型的端粒与间质端粒重复](examples/vitis/projects/01-telomere-and-interstitial-telomeric-repeats/README.md) | OPEN |
| 02 | [近完整葡萄组装中的 45S/5S rDNA 阵列](examples/vitis/projects/02-rdna-arrays/README.md) | OPEN |
| 03 | [葡萄泛基因组中的内源 florendovirus](examples/vitis/projects/03-endogenous-florendoviruses/README.md) | OPEN |
| 04 | [在全部公开葡萄测序数据中找病毒](examples/vitis/projects/04-virus-discovery-in-public-data/README.md) | SCOOPED_OR_CROWDED（拥挤，建议转向） |
| 05 | [统一流程下的葡萄基因有/无：哪些是真的](examples/vitis/projects/05-gene-pav-across-pangenomes/README.md) | PARTIAL_OVERLAP_REFRAME |
| 06 | [带塌缩核查和整合结构域的葡萄属泛 NLR 组](examples/vitis/projects/06-vitis-pan-nlrome/README.md) | SCOOPED_OR_CROWDED（拥挤，建议转向） |
| 07 | [芪合酶与香气基因家族（STS、TPS、CCD、LOX）的拷贝数与生灭](examples/vitis/projects/07-metabolic-gene-families/README.md) | SCOOPED_OR_CROWDED（拥挤，建议转向） |
| 08 | [公开重测序群体的统一样本身份表](examples/vitis/projects/08-harmonised-sample-panel/README.md) | OPEN |
| 09 | [果皮颜色位点的图基因组分型](examples/vitis/projects/09-berry-colour-locus-graph/README.md) | SCOOPED_OR_CROWDED（拥挤，建议转向） |
| 10 | [数百样本级祖先重组图（ARG）与驯化定年](examples/vitis/projects/10-arg-domestication-timing/README.md) | OPEN |
| 11 | [葡萄序列到表达模型与植物基础模型的跨物种迁移评估](examples/vitis/projects/11-sequence-to-function-models/README.md) | PARTIAL_OVERLAP_REFRAME |
| 12 | [葡萄与其他作物统一流程的趋同驯化比较](examples/vitis/projects/12-convergent-domestication-cross-crop/README.md) | PARTIAL_OVERLAP_REFRAME |
| 13 | [跨品种体细胞突变谱（有日期时估速率）](examples/vitis/projects/13-somatic-mutation-spectra-across-cultivars/README.md) | PARTIAL_OVERLAP_REFRAME |
| 14 | [栽培葡萄的图泛基因组 TE 插入多态（含 solo-LTR）](examples/vitis/projects/14-te-insertion-polymorphisms-cultivated/README.md) | PARTIAL_OVERLAP_REFRAME |
| 15 | [图泛基因组上的野生到栽培渗入与杂交品种单倍型着色](examples/vitis/projects/15-graph-introgression/README.md) | SCOOPED_OR_CROWDED（拥挤，建议转向） |
| 16 | [图上分型的结构变异：有性起源继承的与克隆期新增的半合子 SV 分布与负担](examples/vitis/projects/16-graph-sv-load/README.md) | PARTIAL_OVERLAP_REFRAME |
| 17 | [大倒位：组装发现、群体分型与重组抑制](examples/vitis/projects/17-large-inversions-in-populations/README.md) | PARTIAL_OVERLAP_REFRAME |
| 18 | [Vitis 与 Muscadinia 着丝粒比较及 chr7 融合点核查](examples/vitis/projects/18-vitis-muscadinia-centromeres/README.md) | PARTIAL_OVERLAP_REFRAME |
| 19 | [跨物种等位特异表达与顺式/反式调控分化](examples/vitis/projects/19-public-rnaseq-on-t2t/README.md) | PARTIAL_OVERLAP_REFRAME |
| 20 | [古葡萄种子：图参照比对与低覆盖填补](examples/vitis/projects/20-ancient-seeds-on-graph/README.md) | PARTIAL_OVERLAP_REFRAME |
| 21 | [公开 GWAS 荟萃、跨祖先基因组预测与 SV 标记](examples/vitis/projects/21-gwas-meta-and-cross-ancestry-prediction/README.md) | SCOOPED_OR_CROWDED（拥挤，建议转向） |
| 22 | [性别决定区的群体层面演化（降级）](examples/vitis/projects/22-sex-region-population-level/README.md) | SCOOPED_OR_CROWDED（拥挤，建议转向） |
| 23 | [公开葡萄记录上的亲子与亲缘关系质控](examples/vitis/projects/23-family-parentage/README.md) | OPEN |
| 24 | [葡萄的系谱与连锁不平衡重组图谱](examples/vitis/projects/24-recombination-maps/README.md) | OPEN |
| 25 | [转座子注释方法、文库整理与自动化](examples/vitis/projects/25-te-annotation-methods/README.md) | PARTIAL_OVERLAP_REFRAME |
| 26 | [葡萄线粒体基因组、核内线粒体插入与异质](examples/vitis/projects/26-mitochondrial-genomes/README.md) | PARTIAL_OVERLAP_REFRAME |
| 27 | [基于模型的葡萄科参考基因组转座元件与串联重复序列演化分析](examples/vitis/projects/27-model-based-te-and-tandem-repeats/README.md) | PARTIAL_OVERLAP_REFRAME |
| 28 | [葡萄科公开高质量基因组的纳入标准与版本化面板](examples/vitis/projects/28-hq-genome-inclusion-panels/README.md) | OPEN |
| 29 | [同一葡萄基因型再发布组装的一致性与流程噪声](examples/vitis/projects/29-assembly-republish-concordance/README.md) | OPEN |
| 30 | [葡萄杂交砧木已知抗性位点的单倍型结构目录](examples/vitis/projects/30-rootstock-resistance-haplotypes/README.md) | PARTIAL_OVERLAP_REFRAME |
| 31 | [葡萄全基因组短串联重复变异：突变谱、群体结构与等位特异效应](examples/vitis/projects/31-vitis-str-variation/README.md) | 新增 |
| 32 | [葡萄属从头起源基因的产生与周转](examples/vitis/projects/32-vitis-de-novo-genes/README.md) | 新增 |
| 33 | [葡萄细胞类型分辨的演化约束](examples/vitis/projects/33-vitis-celltype-constraint/README.md) | 新增 |
| 34 | [葡萄重复基因的序列分辨拷贝数单倍型](examples/vitis/projects/34-vitis-paralog-resolved-cnv/README.md) | 新增 |
| 35 | [葡萄基因组中的等位与异位基因转换](examples/vitis/projects/35-vitis-gene-conversion/README.md) | 新增 |
| 36 | [葡萄序列背景依赖的突变谱与甲基化相关突变](examples/vitis/projects/36-vitis-mutation-spectra/README.md) | 新增 |
| 37 | [基于蛋白质结构的葡萄编码变异约束](examples/vitis/projects/37-vitis-structural-constraint/README.md) | 新增 |
| 38 | [葡萄科古三倍化来源基因的保留与驯化](examples/vitis/projects/38-vitaceae-paleologs/README.md) | 新增 |

## 配图

各项目的配图分别置于对应的项目页面中，按项目汇总的完整配图见[配图页](figures/verified_20261224/README.zh.md)（[English](figures/verified_20261224/README.md)）。

![德国 Ketscher Rheininsel 自然保护区里罕见的野生葡萄（Vitis vinifera subsp. sylvestris）老藤。](figures/verified_20261224/P_vitis_sylvestris_wild_grape_cc0.jpg)

*德国 Ketscher Rheininsel 自然保护区里罕见的野生葡萄（Vitis vinifera subsp. sylvestris）老藤。* 图片：AnRo0002，2014 年。[Wikimedia Commons](https://commons.wikimedia.org/wiki/File%3A20140606Vitis_vinifera_subsp._sylvestris05.jpg)。许可：CC0；原样转载，未改动。

![山葡萄（Vitis amurensis）。](figures/verified_20261227/PH_vitis_amurensis.jpg)

*山葡萄（Vitis amurensis）。* 图片：Doronenko，2007 年。[Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Vitis_amurensis.jpg)。许可：CC BY 2.5；原样转载，未改动。

## 东西在哪（2026-11-21 起的目录结构）

| 路径 | 内容 | 原路径 |
|---|---|---|
| [framework/](framework/) | 六维方法（[GAP_FRAMEWORK.zh.md](framework/GAP_FRAMEWORK.zh.md)）、打分细则（[EVALUATION_RUBRIC.zh.md](framework/EVALUATION_RUBRIC.zh.md)）及迁移至其他物种的操作步骤（[SPECIES_TRANSFER_GUIDE.zh.md](framework/SPECIES_TRANSFER_GUIDE.zh.md)），提供中英文两版 | 新增 |
| [templates/](templates/) | 预注册、证据日志、数据准备、集群作业、缺口审计与物种数据盘点表等空白模板 | `docs/`（前四个） |
| [examples/vitis/](examples/vitis/) | 葡萄完整范例，包含数据集、分析步骤、38 个项目（30 个已查重 + 8 个新增）、索引、排序、默认值、未收入清单、一致性核查及项目至六个维度的映射；可从 [examples/vitis/README.zh.md](examples/vitis/README.zh.md) 开始 | `data/`、`analyses/`、`projects/`、`docs/`、`CHECK.md` |

旧页面正文中残留的纯文本路径（例如 `docs/RANKING.md` 或 `data/DOWNLOADS.md`）对应调整前的目录结构。在现行结构下，`data/`、`analyses/` 和 `projects/` 均已归入 `examples/vitis/`，`CHECK.md` 及原 `docs/` 中与葡萄相关的页面同样位于 `examples/vitis/`；四份通用模板（`docs/PREREGISTRATION.md`、`docs/EVIDENCE_LOG_TEMPLATE.md`、`docs/DATA_PREP.md`、`docs/HPC_JOBS.md`）现存放于 `templates/`。所有 Markdown 链接均已更新。

## 葡萄范例

葡萄（*Vitis*）范例汇集了仅依托公开数据即可开展的基因组学研究方向。每个方向都是一份研究路线图与预注册方案，列出研究设计、公开数据清单和命令提纲。本仓库不提供可直接运行的分析脚本，也不包含一键式的 Snakemake/Nextflow 流程；cursor-project-kit 只提供预检门槛脚本。[English](README.md)

本仓库作为以下三个工具与方法目录仓库的分析指南。这三个目录仓库负责介绍具体软件与流程，本仓库则说明选用的公开数据、执行的分析步骤以及各项目要回答的问题；具体工具的说明留在目录仓库中，此处仅作链接。

| 仓库 | 内容 |
|---|---|
| [vitis-pangenome](https://github.com/Xuzhen-Li/vitis-pangenome) | 葡萄泛基因组方法：组装、图基因组、结构变异与群体基因组 |
| [gene-structure-annotation](https://github.com/Xuzhen-Li/gene-structure-annotation) | 基因结构注释工具与流程 |
| [gene-function-annotation](https://github.com/Xuzhen-Li/gene-function-annotation) | 基因功能注释工具与流程 |
| vitis-open-directions（本仓库） | 公开数据集、共用分析步骤与排序后的项目 |

当前版本为草稿 v0.3.2（2026-11-14）。项目评分已于 2026-11-14 冻结，后续变动均记录在排序页；新颖性核查与工作量估计仍处于草稿阶段，各页面与状态表最后更新于 2026-11-21。

## 怎么找

- 按项目浏览请查看 [`examples/vitis/projects/`](examples/vitis/projects/)，每个项目单独建夹，涵盖研究缺口、已有工作、科学问题、假设与判据、数据集、分析步骤、论文拆分、风险评估及 SLURM 集群运行方案。
- 按数据集浏览请查看 [`examples/vitis/data/`](examples/vitis/data/)，每个公开数据集单独建夹，说明存放位置、数据规模、许可协议、下载方式、预处理流程与质控标准。
- 按分析步骤浏览请查看 [`examples/vitis/analyses/`](examples/vitis/analyses/)，每个可复用模块单独建夹，记录最新版本工具、运行命令、输出结果与大致的 HPC 资源需求。
- 按论文浏览请查看 [`examples/vitis/INDEX.md`](examples/vitis/INDEX.md)，汇总各项目调用的模块及向多篇论文的拆分方式。
- 项目得分与排序依据见 [`examples/vitis/RANKING.md`](examples/vitis/RANKING.md)。
- 经核查后未收入的方向及已涵盖这些题目的发表文献见 [`examples/vitis/NOT_KEPT.md`](examples/vitis/NOT_KEPT.md)。
- 启动分析前需填写的预注册模板见 [`templates/PREREGISTRATION.md`](templates/PREREGISTRATION.md)。
- 共用数据约定与集群作业模板见 [`templates/DATA_PREP.md`](templates/DATA_PREP.md) 和 [`templates/HPC_JOBS.md`](templates/HPC_JOBS.md)。
- 链接、DOI、登录号及一致性核查记录见 [`examples/vitis/CHECK.md`](examples/vitis/CHECK.md)。

## 项目

各项目按公开数据可行性、新颖性与工作量三项得分之和排序（见 docs/RANKING.md）。规模分级依据工作量估计的上限划定：快为不超过 6 周，中为超过 6 周至 4 个月，大为超过 4 个月或包含高风险步骤。来源一列中的「续做」表示该项目此前已启动，此处改为完全基于公开数据并按新的预注册方案重新开始。

| # | 项目 | 规模 | 文章数 | 来源 |
|---|---|---|---|---|
| 01 | [近完整葡萄单倍型的端粒与间质端粒重复](examples/vitis/projects/01-telomere-and-interstitial-telomeric-repeats/) | 快 | 2 | 续做 |
| 02 | [近完整葡萄组装中的 45S/5S rDNA 阵列](examples/vitis/projects/02-rdna-arrays/) | 快 | 1 | 续做 |
| 03 | [葡萄泛基因组中的内源 florendovirus](examples/vitis/projects/03-endogenous-florendoviruses/) | 中 | 1 | 新 |
| 04 | [在全部公开葡萄测序数据中找病毒](examples/vitis/projects/04-virus-discovery-in-public-data/) | 中 | 1 | 新 |
| 05 | [统一流程下的葡萄基因有/无：哪些是真的](examples/vitis/projects/05-gene-pav-across-pangenomes/) | 中 | 2 | 续做 |
| 06 | [带塌缩核查和整合结构域的葡萄属泛 NLR 组](examples/vitis/projects/06-vitis-pan-nlrome/) | 中 | 1 | 续做 |
| 07 | [芪合酶与香气基因家族（STS、TPS、CCD、LOX）的拷贝数与生灭](examples/vitis/projects/07-metabolic-gene-families/) | 中 | 2 | 续做 |
| 08 | [公开重测序群体的统一样本身份表](examples/vitis/projects/08-harmonised-sample-panel/) | 中 | 1 | 续做 |
| 09 | [果皮颜色位点的图基因组分型](examples/vitis/projects/09-berry-colour-locus-graph/) | 快 | 1 | 新 |
| 10 | [数百样本级祖先重组图（ARG）与驯化定年](examples/vitis/projects/10-arg-domestication-timing/) | 大 | 2 | 续做 |
| 11 | [葡萄序列到表达模型与植物基础模型的跨物种迁移评估](examples/vitis/projects/11-sequence-to-function-models/) | 大 | 1 | 新 |
| 12 | [葡萄与其他作物统一流程的趋同驯化比较](examples/vitis/projects/12-convergent-domestication-cross-crop/) | 大 | 1 | 新 |
| 13 | [跨品种体细胞突变谱（有日期时估速率）](examples/vitis/projects/13-somatic-mutation-spectra-across-cultivars/) | 中 | 2 | 续做 |
| 14 | [栽培葡萄的图泛基因组 TE 插入多态（含 solo-LTR）](examples/vitis/projects/14-te-insertion-polymorphisms-cultivated/) | 中 | 2 | 续做 |
| 15 | [图泛基因组上的野生到栽培渗入与杂交品种单倍型着色](examples/vitis/projects/15-graph-introgression/) | 中 | 2 | 新 |
| 16 | [图上分型的结构变异：有性起源继承的与克隆期新增的半合子 SV 分布与负担](examples/vitis/projects/16-graph-sv-load/) | 中 | 1 | 续做 |
| 17 | [大倒位：组装发现、群体分型与重组抑制](examples/vitis/projects/17-large-inversions-in-populations/) | 中 | 1 | 续做 |
| 18 | [Vitis 与 Muscadinia 着丝粒比较及 chr7 融合点核查](examples/vitis/projects/18-vitis-muscadinia-centromeres/) | 中 | 2 | 续做 |
| 19 | [跨物种等位特异表达与顺式/反式调控分化](examples/vitis/projects/19-public-rnaseq-on-t2t/) | 中 | 3 | 新 |
| 20 | [古葡萄种子：图参照比对与低覆盖填补](examples/vitis/projects/20-ancient-seeds-on-graph/) | 中 | 1 | 新 |
| 21 | [公开 GWAS 荟萃、跨祖先基因组预测与 SV 标记](examples/vitis/projects/21-gwas-meta-and-cross-ancestry-prediction/) | 中 | 3 | 新 |
| 22 | [性别决定区的群体层面演化（降级）](examples/vitis/projects/22-sex-region-population-level/) | 中 | 1 | 新 |
| 23 | [公开葡萄记录上的亲子与亲缘关系质控](examples/vitis/projects/23-family-parentage/STATUS.md) | [待确认] | [待确认] | 续做 |
| 24 | [葡萄的系谱与连锁不平衡重组图谱](examples/vitis/projects/24-recombination-maps/STATUS.md) | [待确认] | [待确认] | 续做 |
| 25 | [转座子注释方法、文库整理与自动化](examples/vitis/projects/25-te-annotation-methods/STATUS.md) | [待确认] | [待确认] | 续做 |
| 26 | [葡萄线粒体基因组、核内线粒体插入与异质](examples/vitis/projects/26-mitochondrial-genomes/STATUS.md) | [待确认] | [待确认] | 新 |
| 27 | [基于模型的葡萄科参考基因组转座元件与串联重复序列演化分析](examples/vitis/projects/27-model-based-te-and-tandem-repeats/STATUS.md) | [待确认] | [待确认] | 新 |
| 28 | [葡萄科公开高质量基因组的纳入标准与版本化面板](examples/vitis/projects/28-hq-genome-inclusion-panels/) | 第 0 层，未打分 | 1 | 新 |
| 29 | [同一葡萄基因型再发布组装的一致性与流程噪声](examples/vitis/projects/29-assembly-republish-concordance/) | 第 1 层，未打分 | 1 | 新 |
| 30 | [葡萄杂交砧木已知抗性位点的单倍型结构目录](examples/vitis/projects/30-rootstock-resistance-haplotypes/) | 第 1 层，未打分 | 1 | 新 |
| 31 | [葡萄全基因组短串联重复变异：突变谱、群体结构与等位特异效应](examples/vitis/projects/31-vitis-str-variation/) | 新方向，未打分 | 1 | 新 |
| 32 | [葡萄属从头起源基因的产生与周转](examples/vitis/projects/32-vitis-de-novo-genes/) | 新方向，未打分 | 1 | 新 |
| 33 | [葡萄细胞类型分辨的演化约束](examples/vitis/projects/33-vitis-celltype-constraint/) | 新方向，未打分 | 1 | 新 |
| 34 | [葡萄重复基因的序列分辨拷贝数单倍型](examples/vitis/projects/34-vitis-paralog-resolved-cnv/) | 新方向，未打分 | 1 | 新 |
| 35 | [葡萄基因组中的等位与异位基因转换](examples/vitis/projects/35-vitis-gene-conversion/) | 新方向，未打分 | 1 | 新 |
| 36 | [葡萄序列背景依赖的突变谱与甲基化相关突变](examples/vitis/projects/36-vitis-mutation-spectra/) | 新方向，未打分 | 1 | 新 |
| 37 | [基于蛋白质结构的葡萄编码变异约束](examples/vitis/projects/37-vitis-structural-constraint/) | 新方向，未打分 | 1 | 新 |
| 38 | [葡萄科古三倍化来源基因的保留与驯化](examples/vitis/projects/38-vitaceae-paleologs/) | 新方向，未打分 | 1 | 新 |

## 范围

所有项目均仅依托公开数据库，包括 INSDC（NCBI、ENA、DDBJ）、NGDC、GEO、Zenodo、figshare 及同类仓储。本仓库不包含任何未发表的数据或结果，计划图表仅用于呈现研究假设与判定标准。细胞器基因组、TE 文库构建和群体重组图谱在项目 23 至 26 中提供方法层面的说明页面（见 docs/METHOD_LINES.md）；项目 10 仅使用已发表的连锁图谱，或仅将基于 LD 估计的重组率作为输入。

标注 [待确认] 的条目尚未核实。各项目文件夹正文目前为英文。

## 许可

文字与表格采用 [CC BY 4.0](LICENSE) 协议发布；各公开数据集继续适用对应数据模块中声明的许可协议。

初次阅读本仓库可先查看 [START_HERE.zh.md](START_HERE.zh.md)，了解各项目现状、建议的重启顺序及工作规则。[English](START_HERE.md)

状态补记，2026-11-21（UTC+8）：新增方法层面的项目 23 至 26，均已列入上表。这四个项目涵盖亲子检验、重组图谱、TE 注释方法与线粒体基因组，对应上文范围一节中提及的另行处理主题，详见 [examples/vitis/METHOD_LINES.md](examples/vitis/METHOD_LINES.md)（英文）。待定事项的默认选项见 [examples/vitis/DEFAULTS.md](examples/vitis/DEFAULTS.md)（英文），截至 2026-11-21 的各项目状态见 [START_HERE.zh.md](START_HERE.zh.md)。排序页原有分数维持不变，项目 23 至 26 暂未打分。

状态补记，2026-12-04（UTC+8）：新增项目 27（基于模型的葡萄科转座元件与串联重复），附有项目方案与 STATUS 页面并已列入上表；排序页未对其进行打分。

导航更新，2026-12-16（UTC+8）：现行工作名单包含 30 个项目（17 个在办或门控 + 13 个已归档），当前分层维护在 [examples/vitis/RANKING.md](examples/vitis/RANKING.md) 与 [examples/vitis/INDEX.md](examples/vitis/INDEX.md) 中。上文的维度表与状态快照保留为历史记录；凡其中仍注明合并或降级待确认之处，均以 2026-12-16 的排序页为准。
