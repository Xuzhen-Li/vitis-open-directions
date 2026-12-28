# 从这里开始

本页供接手本仓库的新维护者或新模型阅读。[English](START_HERE.md)

各项目页面靠前位置均附有对应配图，[配图页](figures/verified_20261224/README.zh.md)按项目汇总全部配图并注明来源与许可。

![30 个公开数据项目的分层图：17 个在办或门控，13 个已归档。](figures/diagrams_20261227/vod_30_projects_tier_map.png)

*30 个公开数据项目分为四层：第 0 层数据底座（2 个）、第 1 层优先主线（8 个）、第 2 层门控（7 个）、已归档或关闭（13 个）。分层依据 [examples/vitis/RANKING.md](examples/vitis/RANKING.md)。* 本图为本仓库原创示意图。

本仓库收录仅使用公开数据的葡萄（*Vitis*）基因组学项目。每个项目都是一份路线图与预注册框架，包含研究设计、公开数据清单和命令提纲（Command sketch），不包含可直接一键运行的分析脚本或 Snakemake/Nextflow 工作流，也不包含任何结果。部分项目延续了更早的尝试，但那些尝试在得出确认结果前已停止；本页说明各项目的当前进展、起步顺序以及应当遵守的规则。

状态截至 2026-11-21（UTC+8）。标注 [待确认] 的条目尚未核实，英文文件中的 [to confirm] 含义相同。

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

## 阅读顺序

1. 先阅读 [README.md](README.md)，了解本仓库的定位及项目排序方式。
2. 阅读本页，查看状态总表、建议的重启顺序、工作规则以及早先尝试的教训。
3. 查阅 [examples/vitis/EARLIER_LINES.md](examples/vitis/EARLIER_LINES.md)（英文），了解早先工作与各项目文件夹的对应关系。
4. 进入拟开展的项目目录，先读 `projects/NN-.../README.md` 掌握研究方案，再读 `projects/NN-.../STATUS.md` 确认现状与第一步任务。
5. 查看该项目调用的模块，在 [examples/vitis/data/](examples/vitis/data/) 中核对公开数据集，在 [examples/vitis/analyses/](examples/vitis/analyses/) 中核对工具、命令与资源。
6. 查阅模板文件 [templates/PREREGISTRATION.md](templates/PREREGISTRATION.md)、[templates/EVIDENCE_LOG_TEMPLATE.md](templates/EVIDENCE_LOG_TEMPLATE.md)、[templates/HPC_JOBS.md](templates/HPC_JOBS.md) 和 [templates/DATA_PREP.md](templates/DATA_PREP.md)。
7. 查阅 [examples/vitis/RANKING.md](examples/vitis/RANKING.md) 与 [examples/vitis/NOT_KEPT.md](examples/vitis/NOT_KEPT.md)，了解排序依据以及未收入的方向。

## 目录结构

| 文件夹 | 内容 |
|---|---|
| [examples/vitis/data/](examples/vitis/data/) | DS01 至 DS23，每个子文件夹对应一个公开数据集，记录登录号、数据量、许可、下载方式与质控步骤 |
| [examples/vitis/analyses/](examples/vitis/analyses/) | AM01 至 AM26，包含可复用的分析模块，记录工具、命令、输出与大致资源需求 |
| [examples/vitis/projects/](examples/vitis/projects/) | 共 38 个项目（30 个已查重 + 8 个新增），每个项目独立建目录，内含 README（方案）与 STATUS（现状） |
| [examples/vitis/](examples/vitis/) | 项目排序、索引、预注册模板、作业模板、证据日志模板与未收入清单 |

## 各项目状态

各项状态含义如下：**未开始**表示仅有研究方案；**方案已定**表示早先已完成详细设计但尚无确认结果；**跑过部分**表示早期版本仅运行过部分流程，无法继续衔接，须作为新研究重启；**暂停**表示因技术问题而中止。

| # | 项目 | 状态 | 一句话 |
|---|---|---|---|
| 01 | [端粒与间质端粒重复](examples/vitis/projects/01-telomere-and-interstitial-telomeric-repeats/STATUS.md) | 跑过部分 | 早期扫描因诱饵对照未通过，已按描述性研究收尾；须作为新研究重做 |
| 02 | [rDNA 阵列](examples/vitis/projects/02-rdna-arrays/STATUS.md) | 跑过部分 | 仅完成了元数据和部分合并步骤；先构建描述性的闭合/开放目录 |
| 03 | [florendovirus 插入](examples/vitis/projects/03-endogenous-florendoviruses/STATUS.md) | 未开始 | 方案已完整；先在两个组装上进行试跑 |
| 04 | [公开 RNA-seq 里的病毒](examples/vitis/projects/04-virus-discovery-in-public-data/STATUS.md) | 未开始 | 方案已完整；先确定防 index hopping 的对照方案 |
| 05 | [基因有无变异审计](examples/vitis/projects/05-gene-pav-across-pangenomes/STATUS.md) | 方案已定 | 完整设计已定稿，工具仅安装一半，无结果产出；重启时仅保留一份预注册 |
| 06 | [NLR 目录](examples/vitis/projects/06-vitis-pan-nlrome/STATUS.md) | 方案已定 | 设计已写好；先统计技术重复对的数量 |
| 07 | [STS、TPS、CCD、LOX 家族](examples/vitis/projects/07-metabolic-gene-families/STATUS.md) | 跑过部分 | 早期 STS 检验功效不足，香气稿件暂停；在公开单倍型上重启 |
| 08 | [统一的样本身份表](examples/vitis/projects/08-harmonised-sample-panel/STATUS.md) | 跑过部分 | 身份核验流程已设计完成，但正式运行未结束；基于公开面板重建 |
| 09 | [浆果颜色位点图基因组](examples/vitis/projects/09-berry-colour-locus-graph/STATUS.md) | 未开始 | 快速项目；先定位该位点并构建局部图 |
| 10 | [ARG 与驯化定年](examples/vitis/projects/10-arg-domestication-timing/STATUS.md) | 跑过部分 | 校准结果不支持直接定年；先撰写校准方案，以方法学论文作为备选 |
| 11 | [序列到表达模型](examples/vitis/projects/11-sequence-to-function-models/STATUS.md) | 未开始 | 依赖项目 19 的表达表，且需要 GPU |
| 12 | [跨作物趋同驯化](examples/vitis/projects/12-convergent-domestication-cross-crop/STATUS.md) | 未开始 | 先确定纳入的作物及零模型 |
| 13 | [体细胞突变谱](examples/vitis/projects/13-somatic-mutation-spectra-across-cultivars/STATUS.md) | 未开始 | 先整理克隆清单与掩蔽区；2 号染色体 LOH 的构想暂存 |
| 14 | [TE 插入多态](examples/vitis/projects/14-te-insertion-polymorphisms-cultivated/STATUS.md) | 方案已定 | 设计与对照已写好，但因注释工具环境失败而无产出；需明确与 TE-Lib 目录的分工 |
| 15 | [图基因组上的渐渗](examples/vitis/projects/15-graph-introgression/STATUS.md) | 未开始 | 先确定供体面板 |
| 16 | [图上的遗传和克隆结构变异](examples/vitis/projects/16-graph-sv-load/STATUS.md) | 未开始 | 结合图基因分型与三联体数据；ROH 与负荷分支并入 AM12 |
| 17 | [大倒位](examples/vitis/projects/17-large-inversions-in-populations/STATUS.md) | 跑过部分 | 跨越读段检验已设计，但代码未通过核查；依赖项目 08 的样本池 |
| 18 | [着丝粒](examples/vitis/projects/18-vitis-muscadinia-centromeres/STATUS.md) | 暂停 | TRASH 未安装成功，ChIP 数据下载尚未完成 |
| 19 | [T2T 上的公开 RNA-seq](examples/vitis/projects/19-public-rnaseq-on-t2t/STATUS.md) | 未开始 | 2026-12-28 改为跨物种等位特异表达，原 QTL 方案停用 |
| 20 | [古代种子上图](examples/vitis/projects/20-ancient-seeds-on-graph/STATUS.md) | 未开始 | 先逐个登录号核实原始读段是否存在 |
| 21 | [GWAS 元分析](examples/vitis/projects/21-gwas-meta-and-cross-ancestry-prediction/STATUS.md) | 未开始 | 仅做清点；若数据未公开则停止 |
| 22 | [性别决定区](examples/vitis/projects/22-sex-region-population-level/STATUS.md) | 未开始 | 已降级；先核查性别记录 |
| 23 | [亲子与亲缘关系质控（公开记录）](examples/vitis/projects/23-family-parentage/STATUS.md) | 方案已定 | 设计已写好但未运行；仅用公开记录，不纳入私有家系，以 DS18 三联体作为阳性对照 |
| 24 | [系谱与连锁不平衡重组图谱](examples/vitis/projects/24-recombination-maps/STATUS.md) | 方案已定 | 设计已写好但未运行；区分系谱估计量与 LD 估计量，经由已发表图谱与公开面板走公开路线 |
| 25 | [TE 注释方法、整理与自动化](examples/vitis/projects/25-te-annotation-methods/STATUS.md) | 方案已定 | 方法调查提纲已写好，本仓库尚无文稿；与项目 14 及 TE-Lib 的默认分工见 docs/DEFAULTS.md |
| 26 | [线粒体基因组、核内线粒体插入与异质](examples/vitis/projects/26-mitochondrial-genomes/STATUS.md) | 未开始 | 已列出拟定的起步设计与公开输入，但决定项目走向的问题尚未确定 |
| 27 | [基于模型的转座元件与串联重复](examples/vitis/projects/27-model-based-te-and-tandem-repeats/STATUS.md) | 未开始 | 方案已写好但未运行；157 个组装的表格与文献文件已在项目目录内，预注册尚未填写 |

## 建议的重启顺序

> 以上文 2026-12-28 的执行顺序为准，下面保留为早先的顺序。

以下顺序依据项目排序和依赖关系拟定，仅供参考而非定论，仓库维护者可根据需要自行调整。

1. 先做基础准备，对 DS01、DS02、DS03 和 DS16 执行 AM01（带校验和下载）与 AM05（组装质控），为项目 01、02、03、05、06、07、14、17 和 18 提供上游输入。
2. 优先推进仅依赖组装且算力需求较小的项目，将 01、02、18 一并运行（三者共用 AM10 及 7 号染色体融合点检查），随后开展 03。
3. 接着开展注释与泛基因组相关分析，将 05 与 06 合并推进（同一篇文章的两节），再依次推进 07 和 14。
4. 构建项目 08 的样本表，为众多群体项目提供去克隆后的样本池；操作上先处理元数据与小型面板，体量最大的下载延后进行。
5. 运行依赖该样本表的项目，先完成较快的 09，随后推进 17、15、16 和 13。
6. 将体量较大或风险较高的方向放在后期，包括 10（先做校准）、19 及其后续项目 11，以及 12、20、21（先做清点）和 22（已降级）。
7. 对于 2026-11-21 补入的方法线，先从公开记录入手依次推进 23 与 24，同时可依据已发表文献并行起草 25，并在启动 26 前先明确决定该项目走向的问题。

## 工作规则

- 先确定判据，再查看结果。每次运行前先填写 [templates/PREREGISTRATION.md](templates/PREREGISTRATION.md) 并附日期提交；每次重启都必须重新撰写预注册，早先尝试的判据仅作参考。
- 查看结果之后作出的任何调整均属于事后修改，须在日志中明确注明，对应结果仅按探索性结果处理。
- 为每个项目维护一份仅追加的证据日志（[templates/EVIDENCE_LOG_TEMPLATE.md](templates/EVIDENCE_LOG_TEMPLATE.md)），不得修改旧条目；若发现错误，则追加一条指向原条目的更正记录。
- 每条引用都必须是本人亲自打开核验过的 DOI 或网址，其中 DOI 须经 Crossref 或 DataCite 核对；未经核对的内容一律标注 [待确认]，不得编造文献、登录号或数字。
- 在查看主要结果之前先运行阳性与阴性对照，并事先固定通过标准。
- 编写与核查分离，撰写代码的人员或程序不得自行检查，应交由另一方复核。
- 不覆盖、不删除已有输出。每次运行单独建立新目录，并以 .DONE 或 .FAILED 结尾（见 [templates/HPC_JOBS.md](templates/HPC_JOBS.md)），同时为每个下载的文件记录 sha256 清单。
- 严格限定使用公开数据，不得提交私有数据、样本明细、结果、主机名、本地路径或密钥。
- 行文保持平实客观，不点名也不贬低其他研究团队，以中性语气引用他人论文。
- 更新 STATUS.md 时，仅在文末追加带日期的新小节并保留原有内容，其余版本变迁交由 Git 历史记录。

## 早先尝试的教训

- 阈值与样本清单须事先敲定；在看到结果后再作调整，曾导致多条早期研究线转为探索性工作。
- 若阴性对照未通过，研究将转为描述性报告，设计阶段就应提前规划这一结果。
- 基因组数量过少时，精确置换检验无法达到较小的 p 值（9 个基因组仅有 36 种分配），因此必须在设计阶段评估统计功效。
- 葡萄材料中克隆和重复样本普遍存在，开展任何群体分析之前都应先运行 AM04。
- 将某批读段作为证据使用前，须先核对 BioSample 信息与样本名称，确认其确实对应预期的基因型。
- 软件安装失败往往比分析本身更常见，例如 TRASH 的依赖问题、EDTA 的数据库分区缺失与 RepeatMasker 引擎配置问题，以及计算站点无法连通的数据主机。应先用极小体量的输入测试安装与网络连通性，并预先指定备用工具。
- 避免在脚本中写死路径，应将路径统一置于本地配置文件中，并通过清单文件管理输入。
- 多次零散补充会使整套设计难以通读；每次重启只保留一份预注册文档，并将最终规则统一写入其中。

## 需要仓库维护者定的事 [待确认]

- 确定要开展的项目及其先后顺序。
- 确定项目 14 与 TE-Lib 目录应当合并还是分工。
- 确定 LOX、MLO、PPO、CBF 四个家族中哪些纳入项目 07。
- 确定突变率与世代时间的参考来源。（OMArk 谱系数据已有记录在案的来源，见 data/DOWNLOADS.md 和 docs/DEFAULTS.md。）
- 核实项目 13 中 2 号染色体 LOH 构想是否存在公开读段。
- 确认 DS11 的读段能否从 NGDC 手动导出（涉及项目 08、10、23、24）。
- 明确决定项目 26 走向的问题，并确认项目 25 是否维持方法调查定位、与项目 14 及 TE-Lib 目录并行。
- 确认项目 23 和 24 的公开坐标系统是否采用 PN_T2T [待确认]。

所有 [待确认] 事项均同步记录在对应项目的 STATUS.md 中。

已核对的公开下载链接清单见 [examples/vitis/data/DOWNLOADS.md](examples/vitis/data/DOWNLOADS.md)。

状态补记，2026-11-21（UTC+8）：新增项目 23 至 26，目前仅写至方法层面。待定事项的默认选项见 [examples/vitis/DEFAULTS.md](examples/vitis/DEFAULTS.md)（英文），四条方法线的说明见 [examples/vitis/METHOD_LINES.md](examples/vitis/METHOD_LINES.md)（英文）。对于 STATUS 页仅指向 README 的项目，其已核对来源汇总于 [examples/vitis/SOURCES_CHECKED_20261121.md](examples/vitis/SOURCES_CHECKED_20261121.md)。本补记与上文较早表述不一致之处（例如项目总数），均以本补记为准。

状态补记，2026-12-04（UTC+8）：新增项目 27，已附研究方案与 STATUS 页。该项目不属于方法线，也未参与打分。

## 2026-11-21 起的目录结构和阅读顺序

自 2026-11-21 起，葡萄相关内容迁入 [examples/vitis/](examples/vitis/)，通用模板迁入 [templates/](templates/)，并在 [framework/](framework/) 下新增了适用于任意物种的方法。本页链接已同步更新，文中如 `projects/NN-.../README.md` 之类的纯文本路径现均指向 `examples/vitis/projects/NN-.../README.md`。上方目录结构表中的 `examples/vitis/` 一行对应原来的 `docs/` 目录：排序、索引与未收入清单现位于 `examples/vitis/`，预注册、作业与证据日志模板则位于 `templates/`。

读完 [README.zh.md](README.zh.md) 与本页后，可按任务走向两条分支：

- 若要迁移至其他物种（路线 A），先阅读 [framework/GAP_FRAMEWORK.zh.md](framework/GAP_FRAMEWORK.zh.md) 和 [framework/EVALUATION_RUBRIC.zh.md](framework/EVALUATION_RUBRIC.zh.md)，再参照 [framework/SPECIES_TRANSFER_GUIDE.zh.md](framework/SPECIES_TRANSFER_GUIDE.zh.md) 配合 [templates/](templates/) 中的模板推进。在无外网环境下，所有未经实测的登录号与 DOI 均须标注 [待确认]，并按指南写出可在登录节点运行的查询命令。
- 若要开展葡萄项目（路线 B），按 [examples/vitis/README.zh.md](examples/vitis/README.zh.md) 中「怎样开始一个葡萄项目」的步骤执行。项目 23 至 27 均配有 README 和 STATUS，且在 RANKING.md 中未设评分；启动高分项目前应先阅读该页 2026-12-15 的现状对照注记，推进项目 23 至 26 时则需结合 [examples/vitis/METHOD_LINES.md](examples/vitis/METHOD_LINES.md) 以及各自的 README 与 STATUS 一并阅读。

[examples/vitis/EARLIER_LINES.md](examples/vitis/EARLIER_LINES.md) 主要用于追溯各项目的来历。将项目 01 至 27 归入六个维度的映射表（其中建议合并与降级的条目均标为 [待确认]）位于 [examples/vitis/README.zh.md](examples/vitis/README.zh.md)。

导航更新，2026-12-16（UTC+8）：现行清单共 30 个项目（17 个在办或门控 + 13 个已归档），当前分层见 [examples/vitis/RANKING.md](examples/vitis/RANKING.md) 和 [examples/vitis/INDEX.md](examples/vitis/INDEX.md)。上述维度表与状态快照作为历史记录保留；凡仍标注合并或降级待确认的表述，一律以 2026-12-16 的排序页为准。
