# 缺口框架：单物种的六个维度

写于 2026-11-21（UTC+8）。[English](GAP_FRAMEWORK.md)

本页说明如何仅依靠公开数据，在单一物种中识别、检验并排序尚未开展的研究方向。整套框架不绑定特定物种，可适用于任意物种。[examples/vitis/](../examples/vitis/) 中的葡萄页面是完整范例，下文每个维度均列出对应的葡萄项目。打分规则见 [EVALUATION_RUBRIC.zh.md](EVALUATION_RUBRIC.zh.md)，迁移至新物种的步骤见 [SPECIES_TRANSFER_GUIDE.zh.md](SPECIES_TRANSFER_GUIDE.zh.md)。

![六维度公开数据缺口审查框架示意图：数据与资源底座、五个生物学维度，以及通向已核验开放研究方向的四道审查关口。](../figures/diagrams_20261227/vod_six_dim_gap_audit.png)

*六维度公开数据缺口审查框架。数据与资源是底座，其余五个维度属于生物学维度。每个候选缺口依次经过文献、归档数据库接口、预注册和停止规则四道关口，之后才算作已核验的开放研究方向。本图为本仓库原创示意图。*

## 每个候选缺口都要过的四道核查

候选缺口在全部通过以下四道核查前，不启动任何分析：

1. 核查文献时，仅以本人打开过 DOI 记录（经 Crossref 或 DataCite）或原文的论文作为判断依据。某篇论文未在本仓库提及，不能当作这项工作无人做过的证据；所有未亲自打开核验的 DOI 或说法均标 [待确认]。
2. 核查公开数据时，须通过归档数据库 API（ENA filereport、NCBI Datasets、Zenodo API）实测输入，不能只看论文描述。每个输入归入四种状态之一：`available` 表示 API 可直接列出文件，`portal` 表示只能网页检索而无闭合文件列表，`blocked` 表示存在访问校验或返回空列表，`not found` 表示未找到。可行项目必须具备一个无需私有权限就能跑通的首个闭合子集。
3. 在查看任何主结果前完成预注册，将假设、对照、通过线与统计检验写入 [templates/PREREGISTRATION.md](../templates/PREREGISTRATION.md)。
4. 事先写明止损规则，明确在何种条件下停止，或退回为一篇更小的论文。

每个候选方向均使用 [templates/GAP_AUDIT_TEMPLATE.md](../templates/GAP_AUDIT_TEMPLATE.md) 记录。

## 为什么是这六个维度

数据与资源构成底座，其余五个为生物学维度：基因组结构与细胞器；多尺度变异与可移动元件；群体演化、驯化与繁殖系统；表达、调控与表观遗传；表型、功能与跨物种比较。在葡萄这类植物基因组中，重复序列阵列（端粒、rDNA、着丝粒）、细胞器基因组以及转座子（TE）各自构成独立的组装与方法瓶颈。繁殖系统（克隆繁殖以及从雌雄异株向两性花的转变）则直接决定群体统计量与定年校准能否成立。凡是拥有参考基因组、重测序群体和公开转录组的动植物物种，都可沿用这套划分。

六个维度均按同一组问题审查：查什么、缺口是否真实、是否值得做，以及公开数据是否充足。

## 1. 数据与资源（底座）

先盘点该物种在 INSDC（NCBI、ENA、DDBJ）、NGDC、GEO、Zenodo、figshare 及物种专属门户中的组装、重测序、长读长、RNA-seq、表观组与表型数据，重点核查跨研究重复的样本、克隆冗余、坐标系碎片化与元数据缺失。判断缺口是否真实时，不能仅凭文献声称已有面板作结。须通过 API 实测登录号能否解析、文件列表能否读取、是否存在访问拦截或断链，并核查各面板间是否已有统一的样本身份表和去重基线。

当多个群体、图基因组或 QTL 项目依赖同一个样本池或参考坐标时，基础设施类缺口的价值很高；若仅服务于单一边缘问题，优先级则较低。评估公开数据是否充足时，须用上文四个状态词为全部输入分类，并要求具备无需私有权限就能跑通的首个闭合子集。葡萄范例见 [data/DOWNLOADS.md](../examples/vitis/data/DOWNLOADS.md)、[data/README.md](../examples/vitis/data/README.md)、[DEFAULTS.md](../examples/vitis/DEFAULTS.md) 以及项目 [08](../examples/vitis/projects/08-harmonised-sample-panel/)。

## 2. 基因组结构与细胞器

按区域逐层扫描基因组，覆盖端粒与间质端粒重复（ITS）、45S 与 5S rDNA、着丝粒卫星与染色体融合点、单倍型间共线性与基因家族拷贝数，以及线粒体与叶绿体基因组、核内细胞器 DNA 插入（NUMT、NUPT）和异质性。核验缺口是否真实时，先看单基因组 T2T 论文与泛基因组论文是否只描述单一参考，缺少跨单倍型或跨属的统一比较。同时排查被当成生物学结论的技术假象，例如注释漏检造成的假基因有无变异，或组装塌缩造成的假抗病基因拷贝数变异。

选题应优先面向能区分真实演化与组装或注释假象的问题，或者能为全物种核基因组分析提供掩蔽区（如 NUMT 掩蔽或着丝粒坐标）的工作。评估公开数据是否充足时，需检查近完整单倍型的数量能否提供足够的统计功效。例如 9 个基因组中包含 2 个外群时，精确置换检验的最小 p 值为 1/36，尺度过粗。还需检查同一 BioSample 的长读长、CENH3 ChIP-seq 等验证数据是否覆盖目标类群。葡萄范例见项目 [01](../examples/vitis/projects/01-telomere-and-interstitial-telomeric-repeats/)、[02](../examples/vitis/projects/02-rdna-arrays/)、[05](../examples/vitis/projects/05-gene-pav-across-pangenomes/)、[06](../examples/vitis/projects/06-vitis-pan-nlrome/)、[07](../examples/vitis/projects/07-metabolic-gene-families/)、[18](../examples/vitis/projects/18-vitis-muscadinia-centromeres/) 和 [26](../examples/vitis/projects/26-mitochondrial-genomes/STATUS.md)。

## 3. 多尺度变异与可移动元件

检索范围需越过 SNP 和 Indel，覆盖图泛基因组上的结构变异（SV）、大倒位、转座子插入多态与 solo-LTR、内源病毒元件，以及无性系或体细胞突变谱。判断缺口是否真实，应核查已有研究是否局限于存在参考偏倚的线性参考，或仅覆盖单一野生或栽培类群。

方法升级只有在能够改变生物学结论时才值得立项。例如从线性参考转向图参考、从单样本转向群体分型，借此区分有性遗传的半合子 SV 与克隆繁殖期间新出现的半合子 SV；单纯更换工具并不足够。核查公开数据时，需确认是否存在用于断点验证的长读长、用于极化的合适外群、能区分遗传与新发变异的家系三联体，以及关键工具能否在集群上安装。葡萄范例见项目 [03](../examples/vitis/projects/03-endogenous-florendoviruses/)、[13](../examples/vitis/projects/13-somatic-mutation-spectra-across-cultivars/)、[14](../examples/vitis/projects/14-te-insertion-polymorphisms-cultivated/)、[16](../examples/vitis/projects/16-graph-sv-load/)、[17](../examples/vitis/projects/17-large-inversions-in-populations/)、[25](../examples/vitis/projects/25-te-annotation-methods/STATUS.md) 和 [27](../examples/vitis/projects/27-model-based-te-and-tandem-repeats/STATUS.md)。

## 4. 群体演化、驯化与繁殖系统

这一维度涵盖亲子与系谱质控、系谱与连锁不平衡（LD）重组图谱、祖先重组图（ARG）与等位基因定年、图上渐渗与杂交品种着色、性别决定区演化，以及古 DNA 的图比对与填补。核实缺口是否真实时，须区分线性参考上已完成的工作与图参考或 SV 层面尚未开展的工作。不同统计量同样不能混淆：系谱重组率不等同于基于 LD 的历史重组率。

若存在根本性的方法学障碍（例如克隆繁殖导致 ARG 定年校准失败），应事先设定方法学论文作为兜底。若已发表工作已覆盖核心问题，而剩余缺口又依赖稀缺的表型或性别记录，则应将该方向降级。核查公开数据时，需确认是否存在去克隆的去重样本池、可核实的公开家系或三联体、逐个核实过原始读段的古 DNA 登录号，以及完整的供体面板。葡萄范例见项目 [08](../examples/vitis/projects/08-harmonised-sample-panel/)、[10](../examples/vitis/projects/10-arg-domestication-timing/)、[15](../examples/vitis/projects/15-graph-introgression/)、[20](../examples/vitis/projects/20-ancient-seeds-on-graph/)、[22](../examples/vitis/projects/22-sex-region-population-level/)、[23](../examples/vitis/projects/23-family-parentage/STATUS.md) 和 [24](../examples/vitis/projects/24-recombination-maps/STATUS.md)。

## 5. 表达、调控与表观遗传

这一维度重点检索公开 RNA-seq 在最新参考上的统一重算（涵盖表达图谱、可变剪接、eQTL 与 sQTL 以及等位特异表达），同时覆盖小 RNA 与 phasiRNA、DNA 甲基化、三维基因组（Hi-C、TAD）和序列到表达模型。判断缺口是否真实，需核查现有表达平台和单研究 eQTL 是否基于旧参考、是否缺少 sQTL，并核查表观遗传与三维基因组方向是否已被近期论文覆盖。

立项应优先选择能为模型和遗传定位提供统一基座的资源型工作，例如将 T2T 表达图谱供给序列到表达模型，并按风险拆成独立产出，把图谱与 QTL 工作分开。核查公开数据时，需检查基因型、组织和研究之间的混杂是否严重到无法开展 QTL 定位，以及公开甲基化组或单细胞样本量能否支撑群体分析（不够则列入未收入方向）。同时确认 GPU 算力及按染色体、按基因家族划分的防信息泄露切分方案是否具备。葡萄范例见项目 [11](../examples/vitis/projects/11-sequence-to-function-models/) 与 [19](../examples/vitis/projects/19-public-rnaseq-on-t2t/)，未收入的方向见 [NOT_KEPT.md](../examples/vitis/NOT_KEPT.md)。

## 6. 表型、功能与跨物种比较

检索重点涵盖单个关键农艺位点的图分型、公开 GWAS 荟萃分析与跨祖先基因组预测、SV 标记面板、跨作物趋同驯化，以及在公开测序未比对读段中发现病原和病毒。判断缺口是否真实时，需核查经典位点是否已被反复研究（导致新颖性偏低），并确认功能类缺口是否实际需要湿实验。

对于表型依赖外部数据库的方向，应将公开表型与汇总统计量清点设为硬止损门槛；开展跨物种比较前，应确认零模型和同源群定义足够严密。核查公开数据时，需检查表型与 GWAS 汇总统计量是否以机器可读格式公开（不能只嵌在 PDF 里），并检查跨作物比较中每个面板的原始 FASTQ 是否均在 ENA 且可下采样至相近规模。葡萄范例见项目 [04](../examples/vitis/projects/04-virus-discovery-in-public-data/)、[09](../examples/vitis/projects/09-berry-colour-locus-graph/)、[12](../examples/vitis/projects/12-convergent-domestication-cross-crop/) 和 [21](../examples/vitis/projects/21-gwas-meta-and-cross-ancestry-prediction/)。

## 现有葡萄项目之外可能的缺口 [待确认]

2026-11-21 提出以下两个候选，目前尚未做文献检索。每个方向在决定是否纳入前，均须按 [缺口审计模板](../templates/GAP_AUDIT_TEMPLATE.md) 完成 Crossref 检索：

- 叶绿体泛基因组与核质互作，结合线粒体基因组开展联合分析 [待确认]。
- 跨单倍型的蛋白质结构演化，通过结构预测识别蛋白结构变异或新功能化 [待确认]。

## 框架改动之后

每次修改 `framework/` 或 `templates/` 后，须重跑 [examples/vitis/CHECK.md](../examples/vitis/CHECK.md) 中说明的相对链接检查和公开文本筛查。
