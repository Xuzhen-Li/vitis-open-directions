# 葡萄（*Vitis*）完整范例

写于 2026-11-21（UTC+8）。[English](README.md)

本文件夹把[六维缺口框架](../../framework/GAP_FRAMEWORK.zh.md)完整地用在葡萄上，存放仓库里全部葡萄内容：公开数据、可复用分析步骤、38 个项目（30 个已查重 + 8 个新增），以及给它们排序、建索引和做核查的页面。所有项目都要遵守的工作规则见 [START_HERE.zh.md](../../START_HERE.zh.md)。

## 2026-12-28 翻新：38 个项目

项目目录现有 38 个公开数据项目：原有 30 个项目都已对照 2025–2026 年文献做了查重，另新增 8 个方向（31–38）。原有 30 个项目中，9 个为 `OPEN`，14 个为 `PARTIAL_OVERLAP_REFRAME`，7 个为 `SCOOPED_OR_CROWDED`。目标是准备一批对照严格、可以逐个执行并写成 1 区论文的研究。各项目页上的期刊建议在投稿前需按当年分区核对。

### 建议执行顺序

1. 底座：[28 组装面板](projects/28-hq-genome-inclusion-panels/README.md) 和 [08 样本面板](projects/08-harmonised-sample-panel/README.md)，随后是 [23 亲本核验](projects/23-family-parentage/README.md)、[24 重组图谱](projects/24-recombination-maps/README.md) 和 [25 TE 文库](projects/25-te-annotation-methods/README.md)。
2. 优先新方向：[31 STR 变异](projects/31-vitis-str-variation/README.md)、[32 从头起源基因](projects/32-vitis-de-novo-genes/README.md)、[33 细胞类型约束](projects/33-vitis-celltype-constraint/README.md)、[34 序列分辨拷贝数](projects/34-vitis-paralog-resolved-cnv/README.md) 和 [35 基因转换](projects/35-vitis-gene-conversion/README.md)。先做有长读长真值集的 31。32 排在 05 之后，35 排在 24 之后。
3. 翻新后的重点旧项目：[05](projects/05-gene-pav-across-pangenomes/README.md)+[29](projects/29-assembly-republish-concordance/README.md) PAV 误差审计、[13 体细胞突变](projects/13-somatic-mutation-spectra-across-cultivars/README.md)、[17](projects/17-large-inversions-in-populations/README.md)+[10](projects/10-arg-domestication-timing/README.md) 大倒位、[18](projects/18-vitis-muscadinia-centromeres/README.md)+[01](projects/01-telomere-and-interstitial-telomeric-repeats/README.md)+[02](projects/02-rdna-arrays/README.md) 重复 DNA、[16 SV 负荷](projects/16-graph-sv-load/README.md) 和 [20 古 DNA](projects/20-ancient-seeds-on-graph/README.md)。
4. 后续新方向：[36 突变谱](projects/36-vitis-mutation-spectra/README.md)、[37 结构约束](projects/37-vitis-structural-constraint/README.md) 和 [38 古三倍化基因](projects/38-vitaceae-paleologs/README.md)。

### 在 Cursor 中运行项目

1. 阅读项目的 `README.md` 和 `STATUS.md` 中最新一条记录。
2. 把 [cursor-project-kit](../../templates/cursor-project-kit/README.md) 复制到新的工作目录。31–38 号项目已附预填的 `manifest.yaml`、`gates.yaml` 和 `stop_rules.yaml`。
3. 锁定预注册和门槛数值，再对单条染色体的试点运行 `00_preflight.sh`。
4. 门槛通过后再逐步执行。

群体分析使用三档面板：`panel_dedup_clone`、`panel_unrelated_2nd`（KING kinship < 0.0884）和 `panel_single_callset`。经过 MAF 过滤的 PRJEB123002 变异集不与重新 calling 的 WGS 合并。核验过的来源见 [SOURCES_CHECKED_20261228.tsv](../../docs/SOURCES_CHECKED_20261228.tsv)，关联仓库说明见 [CROSS_REPO_INTEGRATION.md](../../docs/CROSS_REPO_INTEGRATION.md)。

**2027-01-02 状态。** 最后一列是当前状态。38 个课题中，开放 26 个，关闭 11 个，暂停 1 个。开放（26）：01、02、10 重新开放，因为 2026-12-28 的审查把它们归为 OPEN；31 开放但部分已被抢先；其余开放，其中归为 PARTIAL_OVERLAP_REFRAME 的课题继续按重新定位后的计划进行。关闭（11）：04、07、09、15、21、22 保持关闭，09 作为教学示例保留；06 因已被抢先而关闭；11、12、20、26 保持关闭，只有在重新定位之后才能重新启动。暂停（1）：18，因为 TRASH 未能安装。课题 31–38 的新颖性审查见 [examples/vitis/NOVELTY_AUDIT_31_38_20270102.md](NOVELTY_AUDIT_31_38_20270102.md)。下面较早的带日期说明作为记录保留。

### 项目目录

| # | 项目 | 2026-12-28 分类 | 2027-01-02 状态 |
|---|---|---|---|
| 01 | [近完整葡萄单倍型的端粒与间质端粒重复](projects/01-telomere-and-interstitial-telomeric-repeats/README.md) | OPEN | 已重新开放 |
| 02 | [近完整葡萄组装中的 45S/5S rDNA 阵列](projects/02-rdna-arrays/README.md) | OPEN | 已重新开放 |
| 03 | [葡萄泛基因组中的内源 florendovirus](projects/03-endogenous-florendoviruses/README.md) | OPEN | 开放 |
| 04 | [在全部公开葡萄测序数据中找病毒](projects/04-virus-discovery-in-public-data/README.md) | SCOOPED_OR_CROWDED（拥挤，建议转向） | 已关闭 |
| 05 | [统一流程下的葡萄基因有/无：哪些是真的](projects/05-gene-pav-across-pangenomes/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 06 | [带塌缩核查和整合结构域的葡萄属泛 NLR 组](projects/06-vitis-pan-nlrome/README.md) | SCOOPED_OR_CROWDED（拥挤，建议转向） | 已关闭 / 已被抢先 |
| 07 | [芪合酶与香气基因家族（STS、TPS、CCD、LOX）的拷贝数与生灭](projects/07-metabolic-gene-families/README.md) | SCOOPED_OR_CROWDED（拥挤，建议转向） | 已关闭 |
| 08 | [公开重测序群体的统一样本身份表](projects/08-harmonised-sample-panel/README.md) | OPEN | 开放 |
| 09 | [果皮颜色位点的图基因组分型](projects/09-berry-colour-locus-graph/README.md) | SCOOPED_OR_CROWDED（拥挤，建议转向） | 已关闭；教学示例 |
| 10 | [数百样本级祖先重组图（ARG）与驯化定年](projects/10-arg-domestication-timing/README.md) | OPEN | 已重新开放 |
| 11 | [葡萄序列到表达模型与植物基础模型的跨物种迁移评估](projects/11-sequence-to-function-models/README.md) | PARTIAL_OVERLAP_REFRAME | 已关闭；重新定位后才能重启 |
| 12 | [葡萄与其他作物统一流程的趋同驯化比较](projects/12-convergent-domestication-cross-crop/README.md) | PARTIAL_OVERLAP_REFRAME | 已关闭；重新定位后才能重启 |
| 13 | [跨品种体细胞突变谱（有日期时估速率）](projects/13-somatic-mutation-spectra-across-cultivars/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 14 | [栽培葡萄的图泛基因组 TE 插入多态（含 solo-LTR）](projects/14-te-insertion-polymorphisms-cultivated/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 15 | [图泛基因组上的野生到栽培渗入与杂交品种单倍型着色](projects/15-graph-introgression/README.md) | SCOOPED_OR_CROWDED（拥挤，建议转向） | 已关闭 |
| 16 | [图上分型的结构变异：有性起源继承的与克隆期新增的半合子 SV 分布与负担](projects/16-graph-sv-load/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 17 | [大倒位：组装发现、群体分型与重组抑制](projects/17-large-inversions-in-populations/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 18 | [Vitis 与 Muscadinia 着丝粒比较及 chr7 融合点核查](projects/18-vitis-muscadinia-centromeres/README.md) | PARTIAL_OVERLAP_REFRAME | 暂停 |
| 19 | [跨物种等位特异表达与顺式/反式调控分化](projects/19-public-rnaseq-on-t2t/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 20 | [古葡萄种子：图参照比对与低覆盖填补](projects/20-ancient-seeds-on-graph/README.md) | PARTIAL_OVERLAP_REFRAME | 已关闭；重新定位后才能重启 |
| 21 | [公开 GWAS 荟萃、跨祖先基因组预测与 SV 标记](projects/21-gwas-meta-and-cross-ancestry-prediction/README.md) | SCOOPED_OR_CROWDED（拥挤，建议转向） | 已关闭 |
| 22 | [性别决定区的群体层面演化（降级）](projects/22-sex-region-population-level/README.md) | SCOOPED_OR_CROWDED（拥挤，建议转向） | 已关闭 |
| 23 | [公开葡萄记录上的亲子与亲缘关系质控](projects/23-family-parentage/README.md) | OPEN | 开放 |
| 24 | [葡萄的系谱与连锁不平衡重组图谱](projects/24-recombination-maps/README.md) | OPEN | 开放 |
| 25 | [转座子注释方法、文库整理与自动化](projects/25-te-annotation-methods/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 26 | [葡萄线粒体基因组、核内线粒体插入与异质](projects/26-mitochondrial-genomes/README.md) | PARTIAL_OVERLAP_REFRAME | 已关闭；重新定位后才能重启 |
| 27 | [基于模型的葡萄科参考基因组转座元件与串联重复序列演化分析](projects/27-model-based-te-and-tandem-repeats/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 28 | [葡萄科公开高质量基因组的纳入标准与版本化面板](projects/28-hq-genome-inclusion-panels/README.md) | OPEN | 开放 |
| 29 | [同一葡萄基因型再发布组装的一致性与流程噪声](projects/29-assembly-republish-concordance/README.md) | OPEN | 开放 |
| 30 | [葡萄杂交砧木已知抗性位点的单倍型结构目录](projects/30-rootstock-resistance-haplotypes/README.md) | PARTIAL_OVERLAP_REFRAME | 开放；已重新定位 |
| 31 | [葡萄全基因组短串联重复变异：突变谱、群体结构与等位特异效应](projects/31-vitis-str-variation/README.md) | 新增 | 开放；部分已被抢先 |
| 32 | [葡萄属从头起源基因的产生与周转](projects/32-vitis-de-novo-genes/README.md) | 新增 | 开放 |
| 33 | [葡萄细胞类型分辨的演化约束](projects/33-vitis-celltype-constraint/README.md) | 新增 | 开放 |
| 34 | [葡萄重复基因的序列分辨拷贝数单倍型](projects/34-vitis-paralog-resolved-cnv/README.md) | 新增 | 开放 |
| 35 | [葡萄基因组中的等位与异位基因转换](projects/35-vitis-gene-conversion/README.md) | 新增 | 开放 |
| 36 | [葡萄序列背景依赖的突变谱与甲基化相关突变](projects/36-vitis-mutation-spectra/README.md) | 新增 | 开放 |
| 37 | [基于蛋白质结构的葡萄编码变异约束](projects/37-vitis-structural-constraint/README.md) | 新增 | 开放 |
| 38 | [葡萄科古三倍化来源基因的保留与驯化](projects/38-vitaceae-paleologs/README.md) | 新增 | 开放 |

## 这里有什么

| 路径 | 内容 | 原路径 |
|---|---|---|
| [data/](data/) | DS01 到 DS23：每个公开数据集一个文件夹；[data/DOWNLOADS.md](data/DOWNLOADS.md) 列出已核查的下载链接 | `data/` |
| [analyses/](analyses/) | AM01 到 AM26：可复用步骤，含工具、命令、输出和大致资源 | `analyses/` |
| [projects/](projects/) | 38 个项目（30 个已查重 + 8 个新增）；每个文件夹都有 README（方案）和 STATUS。项目 23 到 30 没有打分 | `projects/` |
| [INDEX.md](INDEX.md) | 每个项目用哪些模块，以及项目怎样拆成论文 | `docs/INDEX.md` |
| [RANKING.md](RANKING.md) | 冻结的分数、独立复评和调整登记表 | `docs/RANKING.md` |
| [DEFAULTS.md](DEFAULTS.md) | 待定项的默认做法 | `docs/DEFAULTS.md` |
| [NOT_KEPT.md](NOT_KEPT.md) | 核查后未收入的方向及覆盖它们的论文 | `docs/NOT_KEPT.md` |
| [METHOD_LINES.md](METHOD_LINES.md) | 四条方法线（项目 23 到 26） | `docs/METHOD_LINES.md` |
| [SOURCES_CHECKED_20261121.md](SOURCES_CHECKED_20261121.md) | 2026-11-21 的 Crossref 核查记录 | `docs/SOURCES_CHECKED_20261121.md` |
| [EARLIER_LINES.md](EARLIER_LINES.md) | 早先尝试与项目文件夹的对应关系，主要用于追溯项目来历 | `docs/EARLIER_LINES.md` |
| [CHECK.md](CHECK.md) | 2026-11-14 的链接、DOI、登录号和一致性核查，2026-11-21 在文末加了说明 | `CHECK.md` |

这些页面正文里以纯文本写出的路径（例如 `docs/DEFAULTS.md`、`data/DOWNLOADS.md`）指的是原来的目录结构，当时 `data/`、`analyses/`、`projects/` 和 `docs/` 都在仓库顶层。`docs/X.md` 现在是 `examples/vitis/X.md`；PREREGISTRATION、EVIDENCE_LOG_TEMPLATE、DATA_PREP 和 HPC_JOBS 例外，现在在 [templates/](../../templates/)。链接都已更新。

## 方向映射

> **2026-12-16。** 下表是 2026-11-21 的提议，连同其中的 [待确认] 一并保留。现行名单是 30 个项目：17 个在办或门控 + 13 个已归档。分层见 [RANKING.md](RANKING.md)。

下表把 27 个项目放进六个维度。项目 27 于 2026-12-04 放入维度 3，未打分。项目 01 到 26 的位置是 2026-11-21 写的提议：没有合并、改名或删除任何文件夹，[RANKING.md](RANKING.md) 里冻结的分数不变。建议的合并、项目 21 和 26 的降级、以及对项目 09 的提议，都等维护者决定 [待确认]。项目 22 在 RANKING.md 里本来就已降级。

| 维度 | 保留 | 建议合并或联动 | 降级（满足条件才启动） | 建议移出主线 |
|---|---|---|---|---|
| 1. 数据与资源 | [08](projects/08-harmonised-sample-panel/) 统一样本身份表，所有群体项目的底座；[23](projects/23-family-parentage/STATUS.md) 亲子与亲缘质控，紧接 08 | 08 与 23 共用去重样本池和 SNP 集，可以作为上下游联动 | 无 | 无 |
| 2. 基因组结构与细胞器 | [01](projects/01-telomere-and-interstitial-telomeric-repeats/) 端粒与 ITS；[02](projects/02-rdna-arrays/) rDNA 阵列；[07](projects/07-metabolic-gene-families/) STS、TPS、CCD、LOX 家族；[18](projects/18-vitis-muscadinia-centromeres/) 着丝粒与 chr7 融合点，解除暂停后与 01、02 并行 | [05](projects/05-gene-pav-across-pangenomes/) + [06](projects/06-vitis-pan-nlrome/) 合为一篇两节的论文（共用去重与距离矩阵）[待确认]；01 + 02 可选合为一篇重复阵列论文（[INDEX.md](INDEX.md) 中的 A2）[待确认] | [26](projects/26-mitochondrial-genomes/README.md) 线粒体组装图、NUMT/NUPT 屏蔽与异质性；母系系统发育（原选项 c）已不在范围内（README，2026-11-26）；在 (a)(b)(d) 中定下主问题之前仍降级 [待确认] | 无 |
| 3. 多尺度变异与可移动元件 | [03](projects/03-endogenous-florendoviruses/) 内源 florendovirus；[13](projects/13-somatic-mutation-spectra-across-cultivars/) 跨品种体细胞突变谱（chr2 LOH 想法继续搁置）；[14](projects/14-te-insertion-polymorphisms-cultivated/) 图上 TE 插入多态；[16](projects/16-graph-sv-load/) 遗传与克隆半合子 SV；[17](projects/17-large-inversions-in-populations/) 大倒位；[27](projects/27-model-based-te-and-tandem-repeats/STATUS.md) 基于模型的葡萄科转座元件与串联重复 | [25](projects/25-te-annotation-methods/README.md) 与 14 明确分工：2026-11-26 的范围是 TE_Bench 案例并发布带版本的推荐葡萄 TE 文库，不另建插入多态目录 | 无 | 线性参考有害负荷方向在 [NOT_KEPT.md](NOT_KEPT.md)，方法保留在 AM12 |
| 4. 群体演化、驯化与繁殖系统 | [10](projects/10-arg-domestication-timing/) ARG 与驯化定年，校准优先，方法学论文 K1 兜底；[15](projects/15-graph-introgression/) 图上 SV 渐渗；[20](projects/20-ancient-seeds-on-graph/) 古葡萄种子图比对 | [24](projects/24-recombination-maps/STATUS.md) 作为方法线与 23、10 衔接；基于 LD 的重组率与系谱重组率严格分开 | [22](projects/22-sex-region-population-level/) 性别决定区，除非找到足够的野生性别记录，否则维持降级 | 无 |
| 5. 表达、调控与表观遗传 | [19](projects/19-public-rnaseq-on-t2t/) 公开 RNA-seq，2026-12-28 改为跨物种等位特异表达；[11](projects/11-sequence-to-function-models/) 序列到表达模型，依赖 19 | 无 | 无 | 群体 WGBS、单细胞调控、Hi-C/TAD 和移动 mRNA 维持在 [NOT_KEPT.md](NOT_KEPT.md) |
| 6. 表型、功能与跨物种比较 | [04](projects/04-virus-discovery-in-public-data/) 公开数据病毒发现；[12](projects/12-convergent-domestication-cross-crop/) 跨作物趋同驯化 | 无 | [21](projects/21-gwas-meta-and-cross-ancestry-prediction/) GWAS 荟萃与预测，公开表型清点通过后才启动 [待确认] | [09](projects/09-berry-colour-locus-graph/) 浆果颜色位点：建议改作图分型（AM07）的教学与测试范例，而不是主线项目 [待确认]；维护者决定之前仍是 Quick 项目 |

这 27 个之外可能的方向（叶绿体泛基因组与核质互作；跨单倍型蛋白结构演化）在框架里标为 [待确认]，没有建文件夹。

## 说明

- **项目 23 到 26** 各有 README 和 STATUS，并已在 2026-12-15 写入 [INDEX.md](INDEX.md) 矩阵。RANKING.md 里仍然没有 F/N/E 分数。请同时读 README、STATUS 和 [METHOD_LINES.md](METHOD_LINES.md)。是否补分数，[待确认]。
- **项目 27** 有 README 和 STATUS，并在 [INDEX.md](INDEX.md) 里有一行。RANKING.md 里没有给它打分。
- **ITS** 在本范例中指间质端粒重复（项目 01 和 18），不是 rDNA 单元里的内转录间隔区（ITS1、ITS2），后者属于项目 02 的 rDNA 话题。两种意思都可能被读到的地方，请写全称。
- **CHECK.md** 生成于 2026-11-14。那一次覆盖项目 01 到 22、DS01 到 DS22 和 103 个 DOI；不覆盖项目 23 到 26、DS23，也不覆盖 2026-11-21 仓库里约 150 个不重复的 DOI 字符串。在新目录结构上完整重跑一次 [待确认]。2026-12-15 的补记把公开文本扫描扩到全部 `.md` 与 `.tsv`，没有重扫 DOI；见 [CHECK.md](CHECK.md) 文末。

## 怎样开始一个葡萄项目

1. 读 [INDEX.md](INDEX.md)、[RANKING.md](RANKING.md) 和 [DEFAULTS.md](DEFAULTS.md)，确认该项目是否被建议合并、是否降级、待定项有没有默认做法（例如首轮不用 DS11、DS02 用精确列表）。
2. 读项目的 README 和 STATUS；STATUS 有带日期的补记时，以最新一条为准。项目 23 到 26 读 METHOD_LINES.md 和 STATUS。再读 [NOT_KEPT.md](NOT_KEPT.md)，避免重复已发表的工作。
3. 读 [data/DOWNLOADS.md](data/DOWNLOADS.md) 以及项目用到的 DS、AM 模块，确认每个输入都是 `available`。
4. 填写 [templates/PREREGISTRATION.md](../../templates/PREREGISTRATION.md)：样本清单、对照通过线、统计检验和止损规则。预注册提交、对照通过之前，不看主结果。
5. 按 [templates/HPC_JOBS.md](../../templates/HPC_JOBS.md) 和 [templates/DATA_PREP.md](../../templates/DATA_PREP.md) 做小规模试跑和校验和清单，每一步都追加写入项目证据日志（[templates/EVIDENCE_LOG_TEMPLATE.md](../../templates/EVIDENCE_LOG_TEMPLATE.md)）。


导航更新，2026-12-16（UTC+8）：现行名单是 30 个项目：17 个在办或门控 + 13 个已归档。分层见 [RANKING.md](RANKING.md) 和 [INDEX.md](INDEX.md)。上面的维度表和状态快照保留为历史。凡仍写着合并或降级待确认的句子，以 2026-12-16 的排序页为准。
