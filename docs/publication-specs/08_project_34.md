# 课题 34：葡萄重复基因的序列分辨拷贝数单倍型（承接 06/07 阵列，可投稿规格）

- **状态**：NEW · OPEN（2026-12-31 零撞车；把已退役的 `06` NLR 阵列与 `07` STS/TPS 代谢阵列升级到「序列分辨拷贝数单倍型」维度）
- **投稿定位**：植物比较基因组与方法迁移原创研究论文（`ctyper` 在高杂合多年生作物中的首次系统迁移与验证）
- **跨物种参照**：
  - Ma et al. 2025 (*Nat Genet*, `doi:10.1038/s41588-025-02346-4`, `ctyper` 方法、泛基因组等位数据库、分型基准、人群拷贝单倍型多样性与表达效应)
  - Wei et al. 2025 (*Mol Biol Evol*, `doi:10.1093/molbev/msaf191`, 野生番茄 CNV 与生态适应)
  - Xiong et al. 2026 (*bioRxiv*, `doi:10.64898/2026.09.10.750634`, NLR 阵列 DNA 拷贝扩张快于完整编码拷贝积累)

---

## 1. One-sentence claim

Adapting pangenome allele-specific copy-number genotyping (`ctyper`) to 72 long-read grapevine assemblies resolves sequence-distinct paralog haplotypes within tandem NLR, STS, TPS, and MYB arrays, revealing population differentiation and expression divergence among cultivars carrying identical total copy numbers.

## 2. Paper type

- Original research article, plant comparative genomics and bioinformatics methods（原创研究论文，植物比较基因组学与生物信息方法）。

## 3. Expected results

- **若成立（Positive outcome）**：
  1. 在 `PRJNA1021789` 72 份长读长组装上构建 NLR（承接 `06`）、STS/TPS（承接 `07`）与 MYB 串联阵列的序列分辨拷贝单倍型数据库（`ctyper` 架构），在去亲缘留出的配对长短读长留一交叉验证中达到 $R^2 \ge 0.85$，且邻近单拷贝阳性对照基因估算拷贝数严格收敛于 2.0。
  2. 在 `08` 面板上发现 ≥ 3 个核心串联阵列存在「总拷贝数相同但序列单倍型构成不同（iso-copy-number distinct haplotypes）」的显著群体频率分化（栽培 vs 野生或不同酿酒/鲜食谱系）。
  3. 结合配对 RNA-seq 证明，等拷贝数但不同序列单倍型的携带者在阵列总表达或特定旁系拷贝表达上存在显著差异（超过打乱单倍型标签的 1,000 次置换阴性对照），解释为何既往研究（Petersen 2026, Lin 2026）发现总拷贝数无法预测香气或抗性表型。
- **若否定（Negative / fallback outcome）**：
  1. **清晰硬止损 / 降级路径**：若短读长留一交叉验证 $R^2 < 0.85$（高杂合复杂阵列 k-mer 区分度不足），**立即放弃短读长分型扩展**，直接基于 72+ 份长读长分相单倍型发表「葡萄 NLR 与 STS/TPS 串联阵列的完整长读长序列单倍型演化、假基因化（对照 Xiong 2026）与结构重排图谱」。

## 4. Paper skeleton

- **Working title**: Sequence-Resolved Copy-Number Haplotypes of Tandem Resistance and Secondary-Metabolism Gene Arrays in Grapevine
- **Abstract beats**:
  - **Background**：葡萄的抗病（NLR）与风味代谢（STS/TPS/MYB）高度依赖串联重复基因阵列，但近年多项研究（含 Petersen 2026 与 Lin 2026）发现，单纯统计基因家族「总拷贝数」几乎无法解释品种间的表型或表达差异。
  - **Gap**：短读长深度法只能给出模糊的总拷贝数，无法分辨同一阵列里哪些具体序列单倍型（完整功能拷贝 vs 假基因化拷贝 vs 调控区变异拷贝）发生了扩增或替换。
  - **Method**：将 `ctyper` 序列分辨拷贝数分型框架迁移至 72 份葡萄长读长组装，构建 NLR/STS/TPS/MYB 旁系等位数据库，用去亲缘留一长短读长验证设定 $R^2 \ge 0.85$ 硬门槛，进而在 `08` 群体和配对转录组中解析单倍型分化与表达效应。
  - **Main results**：(1) 建成葡萄核心串联阵列的序列分辨单倍型库，揭示完整编码拷贝与假基因/截短拷贝的失衡扩张；(2) 在留一验证中界定 `ctyper` 短读长可精准分型的阵列子集（$R^2 \ge 0.85$）与必须依赖长读长的超复杂阵列边界；(3) 发现多个「等拷贝数、异单倍型」关键位点在栽培/野生群体间强烈分化并显著驱动表达差异。
  - **Significance**：把停滞于「数总拷贝数」的植物重复基因家族研究升级为序列分辨单倍型框架，直接盘活葡萄抗病与香气基因组学的核心靶点。
- **Main figures (F1–F4)**:
  - **F1**：葡萄串联阵列泛基因组单倍型数据库与 `ctyper` 迁移流程。面板：A) 目标阵列（NLR、STS、TPS、MYB）在 72 份长读长组装中的结构多样性、总 DNA 拷贝 vs 完整编码拷贝比例（呼应 Xiong 2026）；B) 序列分辨 k-mer 矩阵构建示意；C) 邻近单拷贝基因阳性对照（CN = 2）分布。
  - **F2**：去亲缘留一交叉验证与短读长可分型边界。面板：A) 72 对配对长短读长留一验证中，按阵列类型与重复复杂度分层的 $R^2$ 与 MAE（标出 $R^2 = 0.85$ 硬门槛）；B) 传统总深度 CNV 法 vs `ctyper` 序列分辨单倍型法的误差对比；C) 测序深度与杂合度对分型准确率的敏感性曲线。
  - **F3**：群体尺度「等拷贝数、异单倍型」频率分化景观。面板：A) 栽培、欧洲野生、东亚/北美野生群体中各阵列序列单倍型构成堆叠图；B) 展示 3 个典型阵列中「总拷贝数相同但主单倍型截然不同」的品种群分化案例；C) 单倍型多样性与驯化瓶颈/抗性育种渗入的关系。
  - **F4**：序列单倍型（而非总拷贝数）驱动阵列转录差异。面板：A) 总拷贝数模型 vs 序列单倍型模型对阵列表达方差解释率（$R^2$）对比及 1,000 次标签置换阴性对照；B) 代表性 TPS（呼应 Lin 2026 Riesling TPS 发现）与 NLR 位点的单倍型结构 + 等位表达轨道图。
- **Supplementary figures / tables**:
  - **Table S1**：目标串联阵列目录（坐标、基因家族、完整拷贝 vs 截短/假基因计数、来源承接 `06`/`07` 编号）。
  - **Table S2**：72 对长短读长留一交叉验证逐阵列 $R^2$、RMSE 与通过/降级标志。
  - **Table S3**：`08` 群体序列单倍型频率矩阵与栽培/野生分化检验表。
  - **Table S4**：单倍型 vs 总拷贝数表达关联模型结果与置换 p 值。
  - **Figure S1**：未通过 $R^2 \ge 0.85$ 门槛的超复杂阵列在 72 份长读长中的完整单倍型结构图。
  - **Figure S2**：`PRJNA1244791` 三口之家孟德尔遗传一致性检验。
- **Results section outline**:
  1. *Long-read sequence-resolved architecture of tandem NLR, STS, TPS, and MYB arrays*：在 72 份长读长组装里，这些核心串联阵列究竟藏着多少种序列单倍型？完整编码拷贝和假基因拷贝比例如何？
  2. *Cross-validation bounds for short-read paralog genotyping*：`ctyper` 在高杂合葡萄短读长上哪些阵列能稳过 $R^2 \ge 0.85$，哪些必须留给长读长？
  3. *Hidden population structure among equal-copy-number cultivars*：在总拷贝数一模一样的品种之间，序列单倍型藏着怎样的群体分化？
  4. *Paralog haplotype composition outperforms total copy number in predicting expression*：单倍型构成是否比总拷贝数更准确地解释香气与抗性阵列的转录差异？
- **Discussion points**:
  1. 直接解释为何过去十年植物基因家族「数拷贝数」论文屡屡撞墙（Lin 2026、Petersen 2026 与退役课题 `06`/`07` 的共同教训）。
  2. `ctyper` 从人类基因组迁移到高杂合木本作物时的工程难点（参考缺失单倍型、异位基因转换与单倍型嵌合体）。
  3. 与课题 `35`（异位基因转换）的自然接口：序列单倍型数据库直接揭示串联旁系间的转换片段。
  4. 局限：短读长无法解析未出现在 72 份长读长参考库中的稀有新单倍型，因此对北美/东亚稀有野生种应标明库外误差风险。

## 5. AI-executable task list

| Task ID | 输入路径 / 登录号 | 命令级工具 | 产出文件名 | 成功判据 | 失败则停 / 换路 |
|---|---|---|---|---|---|
| `P34-T1` | `PN40024.v5` (`GCF_030704535.1`) + `PRJNA1021789` 72 份长读长组装 + `28` 错误掩膜 | `miniprot`, `InterProScan` / `NLR-Annotator`, `bedtools`, Python 阵列提取脚本 | `target_tandem_arrays.bed`, `longread_array_haplotypes_72.fa`, `intact_vs_pseudo_counts.tsv` | 覆盖核心 NLR、STS、TPS、MYB 阵列及单拷贝阳性对照；过滤 `28` 塌缩区 | 若某组装在目标阵列内命中 `HMM-Flagger` 塌缩掩膜，剔除该单倍型不入库 |
| `P34-T2` | `longread_array_haplotypes_72.fa` + `PRJNA1021789` 72 对配对短读长 + `PRJNA1244791` 三口之家 | `ctyper` (建库与分型), Python 去亲缘留一验证脚本 | `ctyper_vitis_db/`, `ctyper_loocv_benchmark.tsv` | 单拷贝对照 CN ≈ 2.0；三口之家孟德尔一致率 ≥ 95%；标清通过 $R^2 \ge 0.85$ 的阵列子集 | 若全阵列留一 $R^2 < 0.85$，立即触发降级路径：停止短读长分型，改发表 72+ 份长读长单倍型演化论文 |
| `P34-T3` | `ctyper_vitis_db/`（仅通过 $R^2 \ge 0.85$ 子集）+ `08` 的 `panel_dedup_clone` & `panel_unrelated_2nd` CRAM | `ctyper`, Python 群体频率与等拷贝数分化检验脚本 | `pop_paralog_haplotypes.tsv`, `iso_cn_differentiation.tsv` | 发现 ≥ 3 个关键阵列存在等拷贝数但显著不同单倍型构成的群体分化（FDR < 0.05） | 若低深度样本分型方差过高，限定在 ≥ 15× 子集运行 |
| `P34-T4` | `pop_paralog_haplotypes.tsv` + 配对 RNA-seq（`PRJEB107006`, `GSE279795`, `PRJNA1332388`） | `salmon` / `STAR`, R/Python 表达方差解释比较 + 1,000 次标签置换 | `haplotype_vs_totalcn_expr.tsv` | 序列单倍型模型表达 $R^2$ 显著高于总拷贝数模型且置换 $p < 0.01$ | 若短读长 RNA-seq 在高同源旁系间多重比对过多，改用聚合阵列总表达 + 单倍型指示变量建模 |

## 6. Data & methods already locked

- **核心长短读长与家系**：`PRJNA1021789` (72 对)；`PRJNA984685`；`PRJNA1244791` (三口之家)；`GCF_030704535.1` (`PN40024.v5`)；群体 `PRJNA393611`、`PRJNA994294`、`PRJEB95058`；转录组 `PRJEB107006`、`GSE279795`、`PRJNA1332388`；严禁混入 `PRJEB123002`。
- **2026 关键背景与跨物种参照**：`ctyper` (Ma 2025, `doi:10.1038/s41588-025-02346-4`)；Wei 2025 (`doi:10.1093/molbev/msaf191`)；Xiong 2026 (`doi:10.64898/2026.09.10.750634`)；Lin 2026 Riesling TPS (`doi:10.64898/2026.04.26.720724`)；以及原课题 `06`/`07` 参照 (`doi:10.3389/fpls.2023.1112214`, `doi:10.1186/s12870-024-04778-2`)。

## 7. Handoff to existing Jason repos

- **`vitis-pangenome` & `gene-function-annotation`**：参考 `F8_run.sh`（从 InterProScan 输出列 NLR 候选）定位 NLR 阵列起点，生产直接锁定上游 `ctyper` 与 `InterProScan` 版本。
- **`paper-viz`**：复用多单倍型结构对比与表达箱线图模板绘制 F1–F4。