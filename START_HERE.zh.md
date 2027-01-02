# 从这里开始

本页供接手本仓库的研究者、维护者或新模型快速上手。[English](START_HERE.md)

各项目页面靠前位置均附有对应配图，[配图页](figures/verified_20261224/README.zh.md)按项目汇总全部配图并注明来源与许可。

![30 个公开数据项目的分层图：17 个在办或门控，13 个已归档。](figures/diagrams_20261227/vod_30_projects_tier_map.png)

*30 个公开数据项目分为四层：第 0 层数据底座（2 个）、第 1 层优先主线（8 个）、第 2 层门控（7 个）、已归档或关闭（13 个）。分层依据 [examples/vitis/RANKING.md](examples/vitis/RANKING.md)。* 本图为本仓库原创示意图。

本仓库收录仅基于公开数据的葡萄（*Vitis*）基因组学项目。每个项目都是一份研究路线图与预注册框架，列出研究设计、公开数据清单和命令提纲（Command sketch），不附带可直接运行的分析脚本或 Snakemake/Nextflow 工作流，也不包含任何分析结果。部分项目承接自早先尚未产出确认结果的尝试；本页记录各条线的当前状态、起步顺序与执行规则。

状态快照截至 2026-11-21（UTC+8）。标注 [待确认] 的条目尚未核实，与英文文件中的 [to confirm] 含义相同。

## 2026-12-28 翻新：38 个项目

项目目录现包含 38 个公开数据项目：原有 30 个项目已全部对照 2025–2026 年文献重新查重，另新增 8 个方向（31–38）。原有 30 个项目中，9 个仍为 `OPEN`，14 个归为 `PARTIAL_OVERLAP_REFRAME`，7 个归为 `SCOOPED_OR_CROWDED`。每个项目均按可独立执行、对照严格、面向 1 区期刊的标准划定范围；各项目页上的期刊建议在投稿前须对照当年分区再次核对。

### 建议执行顺序

1. 基础底座：先跑 [28 组装面板](examples/vitis/projects/28-hq-genome-inclusion-panels/README.md) 和 [08 样本面板](examples/vitis/projects/08-harmonised-sample-panel/README.md)，再推进 [23 亲本核验](examples/vitis/projects/23-family-parentage/README.md)、[24 重组图谱](examples/vitis/projects/24-recombination-maps/README.md) 和 [25 TE 文库](examples/vitis/projects/25-te-annotation-methods/README.md)。
2. 优先新方向：[31 STR 变异](examples/vitis/projects/31-vitis-str-variation/README.md)、[32 从头起源基因](examples/vitis/projects/32-vitis-de-novo-genes/README.md)、[33 细胞类型约束](examples/vitis/projects/33-vitis-celltype-constraint/README.md)、[34 序列分辨拷贝数](examples/vitis/projects/34-vitis-paralog-resolved-cnv/README.md) 和 [35 基因转换](examples/vitis/projects/35-vitis-gene-conversion/README.md)。建议从带有长读长真值集的 31 入手；32 排在 05 之后，35 排在 24 之后。
3. 翻新后的重点旧项目：[05](examples/vitis/projects/05-gene-pav-across-pangenomes/README.md)+[29](examples/vitis/projects/29-assembly-republish-concordance/README.md) PAV 误差审计、[13 体细胞突变](examples/vitis/projects/13-somatic-mutation-spectra-across-cultivars/README.md)、[17](examples/vitis/projects/17-large-inversions-in-populations/README.md)+[10](examples/vitis/projects/10-arg-domestication-timing/README.md) 大倒位、[18](examples/vitis/projects/18-vitis-muscadinia-centromeres/README.md)+[01](examples/vitis/projects/01-telomere-and-interstitial-telomeric-repeats/README.md)+[02](examples/vitis/projects/02-rdna-arrays/README.md) 重复 DNA、[16 SV 负荷](examples/vitis/projects/16-graph-sv-load/README.md) 和 [20 古 DNA](examples/vitis/projects/20-ancient-seeds-on-graph/README.md)。
4. 后续新方向：[36 突变谱](examples/vitis/projects/36-vitis-mutation-spectra/README.md)、[37 结构约束](examples/vitis/projects/37-vitis-structural-constraint/README.md) 和 [38 古三倍化基因](examples/vitis/projects/38-vitaceae-paleologs/README.md)。

### 在 Cursor 中运行项目

1. 打开对应项目的 `README.md`，并查看 `STATUS.md` 中的最新记录，确认当前范围与状态。
2. 将 [cursor-project-kit](templates/cursor-project-kit/README.md) 复制到新的工作目录。31–38 号项目已预填 `manifest.yaml`、`gates.yaml` 和 `stop_rules.yaml`。
3. 锁定预注册方案与门槛阈值，先在单条染色体试点上运行 `00_preflight.sh`。
4. 预检门槛通过后，再按步骤推进全量分析。

群体分析固定使用三档样本面板：`panel_dedup_clone`、`panel_unrelated_2nd`（KING kinship < 0.0884）和 `panel_single_callset`。经过 MAF 过滤的 PRJEB123002 变异集不得与重新 calling 的 WGS 数据合并。核验过的文献与数据来源记录在 [SOURCES_CHECKED_20261228.tsv](docs/SOURCES_CHECKED_20261228.tsv)，跨仓库协作说明见 [CROSS_REPO_INTEGRATION.md](docs/CROSS_REPO_INTEGRATION.md)。

**2027-01-02 状态。** 最后一列是当前状态。38 个课题中，开放 26 个，关闭 11 个，暂停 1 个。开放（26）：01、02、10 重新开放，因为 2026-12-28 的审查把它们归为 OPEN；31 开放但部分已被抢先；其余开放，其中归为 PARTIAL_OVERLAP_REFRAME 的课题继续按重新定位后的计划进行。关闭（11）：04、07、09、15、21、22 保持关闭，09 作为教学示例保留；06 因已被抢先而关闭；11、12、20、26 保持关闭，只有在重新定位之后才能重新启动。暂停（1）：18，因为 TRASH 未能安装。课题 31–38 的新颖性审查见 [examples/vitis/NOVELTY_AUDIT_31_38_20270102.md](examples/vitis/NOVELTY_AUDIT_31_38_20270102.md)。下面较早的带日期说明作为记录保留。

### 项目目录

| # | 项目 | 2026-12-28 分类 | 2027-01-02 状态 |
|---|---|---|---|
| 01 | [近完整葡萄单倍型的端粒与间质端粒重复](examples/vitis/projects/01-telomere-and-interstitial-telomeric-repeats/README.md) | OPEN | 已重新开放 |
| 02 | [近完整葡萄组装中的 45S/5S rDNA 阵列](examples/vitis/projects/02-rdna-arrays/README.md) | OPEN | 已重新开放 |
| 03 | [葡萄泛基因组中的内源 florendovirus](examples/vitis/projects/03-endogenous-florendoviruses/README.md) | OPEN | 开放 |
| 04 | [在全部公开葡萄测序数据中找病毒](examples/vitis/projects/04-virus-discovery-in-public-data/README.md) | SCOOPED_OR_CROWDED（拥挤，建议转向） | 已关闭 |
| 05 | [统一流程下的葡萄基因有/无：哪些是真的](examples/vitis/projects/05-gene-pav-across-pangenomes/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 06 | [带塌缩核查和整合结构域的葡萄属泛 NLR 组](examples/vitis/projects/06-vitis-pan-nlrome/README.md) | SCOOPED_OR_CROWDED（拥挤，建议转向） | 已关闭 / 已被抢先 |
| 07 | [芪合酶与香气基因家族（STS、TPS、CCD、LOX）的拷贝数与生灭](examples/vitis/projects/07-metabolic-gene-families/README.md) | SCOOPED_OR_CROWDED（拥挤，建议转向） | 已关闭 |
| 08 | [公开重测序群体的统一样本身份表](examples/vitis/projects/08-harmonised-sample-panel/README.md) | OPEN | 开放 |
| 09 | [果皮颜色位点的图基因组分型](examples/vitis/projects/09-berry-colour-locus-graph/README.md) | SCOOPED_OR_CROWDED（拥挤，建议转向） | 已关闭；教学示例 |
| 10 | [数百样本级祖先重组图（ARG）与驯化定年](examples/vitis/projects/10-arg-domestication-timing/README.md) | OPEN | 已重新开放 |
| 11 | [葡萄序列到表达模型与植物基础模型的跨物种迁移评估](examples/vitis/projects/11-sequence-to-function-models/README.md) | PARTIAL_OVERLAP_REFRAME | 已关闭；重新定位后才能重启 |
| 12 | [葡萄与其他作物统一流程的趋同驯化比较](examples/vitis/projects/12-convergent-domestication-cross-crop/README.md) | PARTIAL_OVERLAP_REFRAME | 已关闭；重新定位后才能重启 |
| 13 | [跨品种体细胞突变谱（有日期时估速率）](examples/vitis/projects/13-somatic-mutation-spectra-across-cultivars/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 14 | [栽培葡萄的图泛基因组 TE 插入多态（含 solo-LTR）](examples/vitis/projects/14-te-insertion-polymorphisms-cultivated/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 15 | [图泛基因组上的野生到栽培渗入与杂交品种单倍型着色](examples/vitis/projects/15-graph-introgression/README.md) | SCOOPED_OR_CROWDED（拥挤，建议转向） | 已关闭 |
| 16 | [图上分型的结构变异：有性起源继承的与克隆期新增的半合子 SV 分布与负担](examples/vitis/projects/16-graph-sv-load/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 17 | [大倒位：组装发现、群体分型与重组抑制](examples/vitis/projects/17-large-inversions-in-populations/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 18 | [Vitis 与 Muscadinia 着丝粒比较及 chr7 融合点核查](examples/vitis/projects/18-vitis-muscadinia-centromeres/README.md) | PARTIAL_OVERLAP_REFRAME | 暂停 |
| 19 | [跨物种等位特异表达与顺式/反式调控分化](examples/vitis/projects/19-public-rnaseq-on-t2t/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 20 | [古葡萄种子：图参照比对与低覆盖填补](examples/vitis/projects/20-ancient-seeds-on-graph/README.md) | PARTIAL_OVERLAP_REFRAME | 已关闭；重新定位后才能重启 |
| 21 | [公开 GWAS 荟萃、跨祖先基因组预测与 SV 标记](examples/vitis/projects/21-gwas-meta-and-cross-ancestry-prediction/README.md) | SCOOPED_OR_CROWDED（拥挤，建议转向） | 已关闭 |
| 22 | [性别决定区的群体层面演化（降级）](examples/vitis/projects/22-sex-region-population-level/README.md) | SCOOPED_OR_CROWDED（拥挤，建议转向） | 已关闭 |
| 23 | [公开葡萄记录上的亲子与亲缘关系质控](examples/vitis/projects/23-family-parentage/README.md) | OPEN | 开放 |
| 24 | [葡萄的系谱与连锁不平衡重组图谱](examples/vitis/projects/24-recombination-maps/README.md) | OPEN | 开放 |
| 25 | [转座子注释方法、文库整理与自动化](examples/vitis/projects/25-te-annotation-methods/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 26 | [葡萄线粒体基因组、核内线粒体插入与异质](examples/vitis/projects/26-mitochondrial-genomes/README.md) | PARTIAL_OVERLAP_REFRAME | 已关闭；重新定位后才能重启 |
| 27 | [基于模型的葡萄科参考基因组转座元件与串联重复序列演化分析](examples/vitis/projects/27-model-based-te-and-tandem-repeats/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 28 | [葡萄科公开高质量基因组的纳入标准与版本化面板](examples/vitis/projects/28-hq-genome-inclusion-panels/README.md) | OPEN | 开放 |
| 29 | [同一葡萄基因型再发布组装的一致性与流程噪声](examples/vitis/projects/29-assembly-republish-concordance/README.md) | OPEN | 开放 |
| 30 | [葡萄杂交砧木已知抗性位点的单倍型结构目录](examples/vitis/projects/30-rootstock-resistance-haplotypes/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 31 | [葡萄全基因组短串联重复变异：突变谱、群体结构与等位特异效应](examples/vitis/projects/31-vitis-str-variation/README.md) | 新增 | 开放；部分已被抢先 |
| 32 | [葡萄属从头起源基因的产生与周转](examples/vitis/projects/32-vitis-de-novo-genes/README.md) | 新增 | 开放 |
| 33 | [葡萄细胞类型分辨的演化约束](examples/vitis/projects/33-vitis-celltype-constraint/README.md) | 新增 | 开放 |
| 34 | [葡萄重复基因的序列分辨拷贝数单倍型](examples/vitis/projects/34-vitis-paralog-resolved-cnv/README.md) | 新增 | 开放 |
| 35 | [葡萄基因组中的等位与异位基因转换](examples/vitis/projects/35-vitis-gene-conversion/README.md) | 新增 | 开放 |
| 36 | [葡萄序列背景依赖的突变谱与甲基化相关突变](examples/vitis/projects/36-vitis-mutation-spectra/README.md) | 新增 | 开放 |
| 37 | [基于蛋白质结构的葡萄编码变异约束](examples/vitis/projects/37-vitis-structural-constraint/README.md) | 新增 | 开放 |
| 38 | [葡萄科古三倍化来源基因的保留与驯化](examples/vitis/projects/38-vitaceae-paleologs/README.md) | 新增 | 开放 |

## 阅读顺序

1. 先读 [README.md](README.md)，了解本仓库的范围以及项目排序方式。
2. 阅读本页，掌握状态快照、重启顺序、工作规则与早先尝试的教训。
3. 查看 [examples/vitis/EARLIER_LINES.md](examples/vitis/EARLIER_LINES.md)（英文），核对早期工作与各项目目录的对应关系。
4. 进入目标项目目录：先读 `projects/NN-.../README.md` 明确研究设计，再读 `projects/NN-.../STATUS.md` 确认现状与下一步任务。
5. 对照该项目调用的模块，在 [examples/vitis/data/](examples/vitis/data/) 核对公开数据集，在 [examples/vitis/analyses/](examples/vitis/analyses/) 核对工具、命令与算力估算。
6. 查阅通用模板：[templates/PREREGISTRATION.md](templates/PREREGISTRATION.md)、[templates/EVIDENCE_LOG_TEMPLATE.md](templates/EVIDENCE_LOG_TEMPLATE.md)、[templates/HPC_JOBS.md](templates/HPC_JOBS.md) 和 [templates/DATA_PREP.md](templates/DATA_PREP.md)。
7. 查阅 [examples/vitis/RANKING.md](examples/vitis/RANKING.md) 和 [examples/vitis/NOT_KEPT.md](examples/vitis/NOT_KEPT.md)，了解排序依据与排除方向。

## 目录结构

| 文件夹 | 内容 |
|---|---|
| [examples/vitis/data/](examples/vitis/data/) | DS01 至 DS23，每个子目录对应一个公开数据集，记录登录号、数据量、许可、下载步骤与质控标准 |
| [examples/vitis/analyses/](examples/vitis/analyses/) | AM01 至 AM26，可复用分析模块，记录工具、命令模板、输出文件与大致资源估算 |
| [examples/vitis/projects/](examples/vitis/projects/) | 38 个项目（30 个已查重 + 8 个新增），各占一个目录，内含 README（方案）与 STATUS（现状） |
| [examples/vitis/](examples/vitis/) | 项目排序、索引、预注册模板、作业模板、证据日志模板与未收入清单 |

## 各项目状态

状态标签分四类：**未开始**表示仅有研究方案；**方案已定**表示早先已完成详细设计但尚无确认结果；**跑过部分**表示早期版本仅运行过部分流程，无法直接续接，须作为新研究重启；**暂停**表示因技术障碍中止。

| # | 项目 | 状态 | 一句话 |
|---|---|---|---|
| 01 | [端粒与间质端粒重复](examples/vitis/projects/01-telomere-and-interstitial-telomeric-repeats/STATUS.md) | 跑过部分 | 早期扫描因诱饵对照未通过，已按描述性研究收尾；须作为新研究重做 |
| 02 | [rDNA 阵列](examples/vitis/projects/02-rdna-arrays/STATUS.md) | 跑过部分 | 仅跑完元数据与部分合并步骤；先构建描述性的闭合/开放目录 |
| 03 | [florendovirus 插入](examples/vitis/projects/03-endogenous-florendoviruses/STATUS.md) | 未开始 | 方案已就绪；先在两个组装上试跑 |
| 04 | [公开 RNA-seq 里的病毒](examples/vitis/projects/04-virus-discovery-in-public-data/STATUS.md) | 未开始 | 方案已就绪；先设定防 index hopping 对照 |
| 05 | [基因有无变异审计](examples/vitis/projects/05-gene-pav-across-pangenomes/STATUS.md) | 方案已定 | 完整设计已定稿，工具仅装了一半，尚无产出；重启时只保留一份预注册 |
| 06 | [NLR 目录](examples/vitis/projects/06-vitis-pan-nlrome/STATUS.md) | 方案已定 | 设计已定稿；先统计技术重复对数量 |
| 07 | [STS、TPS、CCD、LOX 家族](examples/vitis/projects/07-metabolic-gene-families/STATUS.md) | 跑过部分 | 早期 STS 检验统计功效不足，香气稿件暂停；在公开单倍型上重启 |
| 08 | [统一的样本身份表](examples/vitis/projects/08-harmonised-sample-panel/STATUS.md) | 跑过部分 | 身份核验流程已设计完成，正式运行未收尾；基于公开面板重建 |
| 09 | [浆果颜色位点图基因组](examples/vitis/projects/09-berry-colour-locus-graph/STATUS.md) | 未开始 | 快速项目；先定位该位点并建局部图 |
| 10 | [ARG 与驯化定年](examples/vitis/projects/10-arg-domestication-timing/STATUS.md) | 跑过部分 | 校准结果不支持直接定年；先写校准方案，以方法学论文作备选 |
| 11 | [序列到表达模型](examples/vitis/projects/11-sequence-to-function-models/STATUS.md) | 未开始 | 依赖项目 19 的表达表，且需要 GPU |
| 12 | [跨作物趋同驯化](examples/vitis/projects/12-convergent-domestication-cross-crop/STATUS.md) | 未开始 | 先确定对比作物与零模型 |
| 13 | [体细胞突变谱](examples/vitis/projects/13-somatic-mutation-spectra-across-cultivars/STATUS.md) | 未开始 | 先整理克隆清单与掩蔽区；2 号染色体 LOH 构想暂存 |
| 14 | [TE 插入多态](examples/vitis/projects/14-te-insertion-polymorphisms-cultivated/STATUS.md) | 方案已定 | 设计与对照已写好，因注释工具环境报错无产出；需明确与 TE-Lib 目录的分工 |
| 15 | [图基因组上的渐渗](examples/vitis/projects/15-graph-introgression/STATUS.md) | 未开始 | 先确定供体面板 |
| 16 | [图上的遗传和克隆结构变异](examples/vitis/projects/16-graph-sv-load/STATUS.md) | 未开始 | 结合图基因分型与三联体数据；ROH 与负荷分支并入 AM12 |
| 17 | [大倒位](examples/vitis/projects/17-large-inversions-in-populations/STATUS.md) | 跑过部分 | 跨越读段检验已设计，代码未通过核查；依赖项目 08 的样本池 |
| 18 | [着丝粒](examples/vitis/projects/18-vitis-muscadinia-centromeres/STATUS.md) | 暂停 | TRASH 未装通，ChIP 数据下载未完成 |
| 19 | [T2T 上的公开 RNA-seq](examples/vitis/projects/19-public-rnaseq-on-t2t/STATUS.md) | 未开始 | 2026-12-28 改写为跨物种等位特异表达，原 QTL 方案停用 |
| 20 | [古代种子上图](examples/vitis/projects/20-ancient-seeds-on-graph/STATUS.md) | 未开始 | 先逐个登录号核实原始读段是否存在 |
| 21 | [GWAS 元分析](examples/vitis/projects/21-gwas-meta-and-cross-ancestry-prediction/STATUS.md) | 未开始 | 先做数据清点；若数据未公开则终止 |
| 22 | [性别决定区](examples/vitis/projects/22-sex-region-population-level/STATUS.md) | 未开始 | 已降级；先核查性别记录 |
| 23 | [亲子与亲缘关系质控（公开记录）](examples/vitis/projects/23-family-parentage/STATUS.md) | 方案已定 | 设计已写好未运行；仅用公开记录，排除私有家系，以 DS18 三联体作阳性对照 |
| 24 | [系谱与连锁不平衡重组图谱](examples/vitis/projects/24-recombination-maps/STATUS.md) | 方案已定 | 设计已写好未运行；区分系谱估计量与 LD 估计量，依托已发表图谱与公开面板走公开路线 |
| 25 | [TE 注释方法、整理与自动化](examples/vitis/projects/25-te-annotation-methods/STATUS.md) | 方案已定 | 方法综述提纲已写好，本仓库尚无文稿；与项目 14 及 TE-Lib 的默认分工见 docs/DEFAULTS.md |
| 26 | [线粒体基因组、核内线粒体插入与异质](examples/vitis/projects/26-mitochondrial-genomes/STATUS.md) | 未开始 | 已列出起步设计与公开输入，核心研究问题待定 |
| 27 | [基于模型的转座元件与串联重复](examples/vitis/projects/27-model-based-te-and-tandem-repeats/STATUS.md) | 未开始 | 方案已写好未运行；157 个组装的表格与文献文件已在目录内，预注册未填 |

## 建议的重启顺序

> 以上文 2026-12-28 的执行顺序为准，下文保留为早先排期。

以下排期依据项目评分与模块依赖整理，供参考而非硬性顺序，维护者可按需调整。

1. 先打基础：对 DS01、DS02、DS03 和 DS16 运行 AM01（带校验和下载）与 AM05（组装质控），为项目 01、02、03、05、06、07、14、17 和 18 提供上游输入。
2. 推进仅依赖组装、算力开销小的项目：将 01、02、18 合并执行（三者共用 AM10 与 7 号染色体融合点检查），随后跑 03。
3. 推进注释与泛基因组分析：05 与 06 合并推进（同一篇稿件的两节），随后依次做 07 和 14。
4. 构建项目 08 的样本表，为下游群体项目提供去克隆样本池；先处理元数据与小型面板，大体积下载放在后面。
5. 运行依赖样本表的项目：先做周期较短的 09，再推进 17、15、16 和 13。
6. 体量较大或风险较高的方向延后：10（先做校准）、19 及其下游 11，以及 12、20、21（先清点）和 22（已降级）。
7. 对于 2026-11-21 新增的方法线：从公开记录入手先跑 23 再跑 24，同时结合已发表文献并行起草 25，在启动 26 前先确定其核心研究问题。

## 工作规则

- 先定判据，再看结果。每次运行前须填写 [templates/PREREGISTRATION.md](templates/PREREGISTRATION.md) 并带日期提交；每次重启都须重新撰写预注册，早先尝试的判据仅作参考。
- 查看结果后再作的任何改动均算事后修改，须在日志中标明，对应产出按探索性结果处理。
- 每个项目维护一份仅追加的证据日志（[templates/EVIDENCE_LOG_TEMPLATE.md](templates/EVIDENCE_LOG_TEMPLATE.md)），禁止修改历史条目；发现错误时追加新条目并指向原条目。
- 每条引用都须是本人亲自打开核验过的 DOI 或网址，其中 DOI 须经 Crossref 或 DataCite 校验；未核验内容一律标为 [待确认]，严禁编造文献、登录号或数值。
- 查看主结果前须先运行阳性与阴性对照，并事先固定通过阈值。
- 编写与核查分离：写代码的人员或程序不得自行验审，须由另一方复核。
- 禁止覆盖或删除已有输出。每次运行新建独立目录并以 .DONE 或 .FAILED 结尾（见 [templates/HPC_JOBS.md](templates/HPC_JOBS.md)），同时为所有下载文件维护 sha256 清单。
- 仅使用公开数据，禁止提交私有数据、样本明细、分析结果、主机名、本地路径或密钥。
- 行文平实客观，不点名也不批评其他研究团队，以中性语气引用既有文献。
- 更新 STATUS.md 时仅在文末追加带日期的新节，保留全部历史正文；其余变更交由 Git 记录。

## 早先尝试的教训

- 阈值与样本清单须提前锁定；看到结果后再调整，曾导致多条早期研究线被迫降格为探索性工作。
- 阴性对照一旦失败，研究只能转为描述性报告，设计阶段就应预留这一出口。
- 基因组数量过少时，精确置换检验无法得到较小的 p 值（9 个基因组仅有 36 种分配），设计阶段须先评估统计功效。
- 葡萄群体中克隆与重复样本十分常见，开展群体分析前须先运行 AM04。
- 将一批测序读段用作证据前，须核对 BioSample 与样本名称，确认其确实属于预期基因型。
- 软件环境报错比分析本身更常见，例如 TRASH 的依赖冲突、EDTA 缺失数据库分区与 RepeatMasker 引擎配置问题，以及计算节点连不上数据主机。应先用极小测试集验证安装与网络连通性，并预设备用工具。
- 脚本中不要写死路径，路径应统一放进本地配置文件，输入通过清单文件驱动。
- 零散补丁叠多了会让设计难以通读；每次重启只保留一份预注册文件，最终规则全部写进同一份文档。

## 需要仓库维护者定的事 [待确认]

- 敲定拟开展的项目及先后顺序。
- 确定项目 14 与 TE-Lib 目录合并还是拆分。
- 确定 LOX、MLO、PPO、CBF 四个家族中哪些纳入项目 07。
- 确定突变率与世代时间的参考来源。（OMArk 谱系数据已有在案来源，见 data/DOWNLOADS.md 和 docs/DEFAULTS.md。）
- 核实项目 13 中 2 号染色体 LOH 构想是否存在公开读段。
- 确认 DS11 读段能否从 NGDC 手动导出（涉及项目 08、10、23、24）。
- 明确项目 26 的核心研究问题，并确认项目 25 是否保持方法综述定位、与项目 14 及 TE-Lib 目录并行。
- 确认项目 23 和 24 的公开坐标体系是否采用 PN_T2T [待确认]。

所有 [待确认] 事项均同步登记在对应项目的 STATUS.md 中。

已核对的公开下载链接清单见 [examples/vitis/data/DOWNLOADS.md](examples/vitis/data/DOWNLOADS.md)。

状态补记，2026-11-21（UTC+8）：新增方法层面的项目 23 至 26。待定事项默认选项见 [examples/vitis/DEFAULTS.md](examples/vitis/DEFAULTS.md)（英文），四条方法线说明见 [examples/vitis/METHOD_LINES.md](examples/vitis/METHOD_LINES.md)（英文）。STATUS 页仅指向 README 的项目，其已核对来源汇总在 [examples/vitis/SOURCES_CHECKED_20261121.md](examples/vitis/SOURCES_CHECKED_20261121.md)。本补记与上文较早表述（如项目总数）有冲突之处，以本补记为准。

状态补记，2026-12-04（UTC+8）：新增项目 27，附研究方案与 STATUS 页。该项目不属于方法线，也未参与打分。

## 2026-11-21 起的目录结构和阅读顺序

自 2026-11-21 起，葡萄相关内容迁入 [examples/vitis/](examples/vitis/)，通用模板迁入 [templates/](templates/)，并在 [framework/](framework/) 下新增适用于任意物种的框架方法。本页链接已同步更新，正文中如 `projects/NN-.../README.md` 之类的纯文本路径现均对应 `examples/vitis/projects/NN-.../README.md`。上方目录结构表中的 `examples/vitis/` 一行对应原来的 `docs/` 目录：排序、索引与未收入清单现位于 `examples/vitis/`，预注册、作业与证据日志模板位于 `templates/`。

读完 [README.zh.md](README.zh.md) 与本页后，按任务走以下两条路线之一：

- 迁移至其他物种（路线 A）：先读 [framework/GAP_FRAMEWORK.zh.md](framework/GAP_FRAMEWORK.zh.md) 和 [framework/EVALUATION_RUBRIC.zh.md](framework/EVALUATION_RUBRIC.zh.md)，再参照 [framework/SPECIES_TRANSFER_GUIDE.zh.md](framework/SPECIES_TRANSFER_GUIDE.zh.md) 并配合 [templates/](templates/) 中的模板推进。无外网环境下，所有未经实测的登录号与 DOI 均须标为 [待确认]，并按指南写好可在登录节点运行的查询命令。
- 开展葡萄项目（路线 B）：按 [examples/vitis/README.zh.md](examples/vitis/README.zh.md) 中「怎样开始一个葡萄项目」的步骤执行。项目 23 至 27 均配有 README 和 STATUS 且在 RANKING.md 中未打分；启动高分项目前须先读该页 2026-12-15 的现状对照注记，推进项目 23 至 26 时须将 [examples/vitis/METHOD_LINES.md](examples/vitis/METHOD_LINES.md) 与各自的 README、STATUS 合并对照。

[examples/vitis/EARLIER_LINES.md](examples/vitis/EARLIER_LINES.md) 主要用于追溯项目来历。将项目 01 至 27 映射到六个维度的总表（其中建议合并与降级的条目均标为 [待确认]）位于 [examples/vitis/README.zh.md](examples/vitis/README.zh.md)。

导航更新，2026-12-16（UTC+8）：现行工作清单包含 30 个项目（17 个在办或门控 + 13 个已归档），当前分层维护在 [examples/vitis/RANKING.md](examples/vitis/RANKING.md) 和 [examples/vitis/INDEX.md](examples/vitis/INDEX.md)。上文的维度表与状态快照保留为历史记录；凡其中仍标注合并或降级待确认的表述，一律以 2026-12-16 的排序页为准。
