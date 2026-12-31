# 课题 34：葡萄重复基因的序列分辨拷贝数单倍型（承接 06/07 阵列，可投稿规格）

- **状态**：NEW · OPEN（经 2026-12-31 Europe PMC 定向检索 `ctyper` / `copy-number haplotype` / `paralog-resolved` 在葡萄中为 0 命中；把已退役的 `06` NLR 阵列与 `07` STS/TPS 代谢阵列升级为序列分辨单倍型框架，并呼应 Lin 2026 *J Exp Bot* `doi:10.1093/jxb/erag448` 的单倍型特异 TPS 表达发现）
- **定位**：植物比较基因组与方法迁移原创研究论文
- **跨物种参照**：
  - Ma et al. 2025 (*Nat Genet*, `doi:10.1038/s41588-025-02346-4`, `ctyper` 方法、泛基因组等位数据库、分型基准与表达效应)
  - Wei et al. 2025 (*Mol Biol Evol*, `doi:10.1093/molbev/msaf191`, 野生番茄 CNV 与生态适应)
  - Xiong et al. 2026 (*bioRxiv*, `doi:10.64898/2026.09.10.750634`, NLR 阵列 DNA 拷贝扩张快于完整编码拷贝积累)

---

## 1. One-sentence claim

Adapting pangenome allele-specific copy-number genotyping (`ctyper`) to 72 long-read grapevine assemblies resolves sequence-distinct paralog haplotypes within tandem NLR, STS, TPS, and MYB arrays, revealing cultivar-group differentiation and array-level expression divergence among accessions carrying identical total copy numbers—with explicit residual-error controls for out-of-database alleles.

## 2. Scientific domain & positioning

- **Plant genomics / Bioinformatics methods & evolutionary genomics**（方法迁移、串联阵列演化与表达分析原创研究）。

## 3. Expected results

- **若成立（Positive outcome）**：
  1. 在 `PRJNA1021789` 实测 72 份长读长组装（剔除 `28` `HMM-Flagger` 塌缩区）上构建 NLR（承接 `06`）、STS/TPS（承接 `07`）与 MYB 串联阵列的序列分辨单倍型数据库（`ctyper` 架构），量化完整编码拷贝 vs 截短/假基因拷贝比例（呼应 Xiong 2026）。
  2. 在去亲缘留出的 72 对配对长短读长留一交叉验证中，按阵列复杂度分层评估 $R^2$、MAE 与 **k-mer 拟合残差（检测库外未见单倍型）**：通过 $R^2 \ge 0.85$（对标 Ma 2025 人类高可信基准门槛）且 `PRJNA1244791` 三口之家孟德尔一致率 ≥ 95%、邻近单拷贝对照 CN ≈ 2.0 的阵列进入短读长分型集；**短读长群体扩展严格限定于参考库覆盖度高的欧亚栽培核心群（`>=15x`）并剔除高残差库外样本**，不在远缘野生种上盲跑投影。
  3. 在通过验证的阵列中发现 ≥ 3 个关键阵列存在「总拷贝数相同但序列单倍型构成显著不同（iso-copy-number distinct haplotypes）」的群体分化；结合实测可下载配对 RNA-seq（`PRJNA1244791` + `PRJEB107006` + `GSE279795`），采用**阵列聚合表达 + 单倍型指示变量模型**（诚实避开短读长 RNA-seq 在 > 98% 一致旁系间无法唯一比对的陷阱），证明序列单倍型模型解释的表达方差 $R^2$ 显著高于总拷贝数模型（1,000 次置换 $p < 0.01$）。
- **若否定（Negative / fallback outcome）**：
  1. **硬降级路径（清晰止损）**：若高杂合葡萄复杂阵列导致短读长留一验证整体 $R^2 < 0.85$ 或库外单倍型残差普遍过高，**立即停止短读长群体分型**，直接基于 72+ 份长读长分相组装发表「葡萄 NLR 与 STS/TPS 串联阵列的完整长读长序列单倍型演化、假基因化失衡与结构重排图谱」。

## 4. Paper skeleton

- **Working title**: Sequence-Resolved Copy-Number Haplotypes of Tandem Resistance and Secondary-Metabolism Gene Arrays in Grapevine
- **Abstract beats**:
  - **Background**：葡萄抗病（NLR）与风味代谢（STS/TPS/MYB）高度依赖串联重复基因阵列，但近期多项研究（含 Petersen 2026 与 Lin 2026 *J Exp Bot*）发现单纯统计「总拷贝数」几乎无法解释品种间表达或表型差异。
  - **Gap**：短读长深度法只能给出模糊的总拷贝数，无法分辨同一阵列中完整功能拷贝、假基因化拷贝与调控变异拷贝的具体组合；同时把人类 `ctyper` 迁移到高杂合木本作物时，库外单倍型偏倚和短读长 RNA-seq 旁系多重比对尚未解决。
  - **Method**：基于 72 份长读长组装构建葡萄核心串联阵列单倍型库，引入 k-mer 残差质控在 72 对配对长短读长上做去亲缘留一验证与三口之家孟德尔核验，仅在参考覆盖充分的栽培高深度群体上运行短读长分型，并用阵列聚合表达模型检验单倍型 vs 总拷贝数的解释力。
  - **Main results**：(1) 揭示葡萄 NLR/STS/TPS/MYB 阵列中完整编码拷贝与截短/假基因拷贝的失衡扩张；(2) 界定 `ctyper` 在高杂合葡萄上的可分型阵列边界（$R^2 \ge 0.85$）与库外单倍型残差预警机制；(3) 识别多个「等拷贝数、异单倍型」关键位点，证明单倍型构成比总拷贝数更准确预测阵列转录水平。
  - **Significance**：把停滞于「数总拷贝数」的植物基因家族研究升级为带库外质控的序列分辨单倍型框架。
- **Main figures (F1–F4)**:
  - **F1**：72 份长读长串联阵列数据库与完整/假基因拷贝失衡。面板：A) NLR、STS、TPS、MYB 目标阵列的结构多样性与总 DNA 拷贝 vs 完整编码拷贝比例（呼应 Xiong 2026）；B) `ctyper` k-mer 矩阵与库外残差质控示意；C) 邻近单拷贝阳性对照（CN = 2）与三口之家孟德尔验证。
  - **F2**：去亲缘留一交叉验证、短读长可分型边界与库外单倍型审计。面板：A) 按阵列类型与复杂度分层的留一 $R^2$ 与 MAE（标出 $R^2 = 0.85$ 门槛）；B) 栽培欧亚核心群 vs 远缘野生种的 k-mer 拟合残差对比（证明必须限定参考覆盖域）；C) 传统总深度 CNV 法 vs `ctyper` 误差对比。
  - **F3**：栽培葡萄群体「等拷贝数、异单倍型」频率分化。面板：A) 不同栽培品种群中通过验证阵列的序列单倍型构成堆叠图；B) 3 个典型阵列中「总拷贝数相同但主单倍型不同」的品种分化案例；C) 单倍型多样性与驯化/抗病育种谱系的关系。
  - **F4**：序列单倍型（而非总拷贝数）解释阵列聚合转录差异。面板：A) 总拷贝数模型 vs 序列单倍型指示变量模型对阵列聚合表达方差解释率（$R^2$）对比与 1,000 次标签置换对照；B) 代表性 TPS（呼应 Lin 2026 *J Exp Bot*）与 NLR 位点单倍型结构 + 表达分布。
- **Supplementary figures / tables**:
  - **Table S1**：目标串联阵列目录（坐标、基因家族、完整 vs 截短/假基因计数、承接 `06`/`07` 来源）。
  - **Table S2**：72 对留一交叉验证逐阵列 $R^2$、MAE、k-mer 残差分布与通过/降级标志。
  - **Table S3**：栽培高深度核心群序列单倍型频率矩阵与等拷贝数分化检验表。
  - **Table S4**：单倍型 vs 总拷贝数聚合表达模型结果与置换 p 值。
  - **Figure S1**：未通过 $R^2 \ge 0.85$ 门槛的超复杂阵列在 72 份长读长中的完整结构单倍型图。
  - **Figure S2**：短读长 RNA-seq 旁系多重比对模拟，说明为何必须采用阵列聚合表达而非逐拷贝短读长定量。
- **Results section outline**:
  1. *Long-read sequence-resolved architecture and pseudogenisation of tandem arrays*：72 份长读长组装里核心 NLR/STS/TPS/MYB 阵列藏着多少序列单倍型？完整拷贝与假基因拷贝比例如何？
  2. *Cross-validation bounds and out-of-database residual controls for `ctyper` in grapevine*：哪些阵列能稳过 $R^2 \ge 0.85$，库外单倍型残差如何防止远缘样本误分型？
  3. *Hidden cultivar differentiation among equal-copy-number accessions*：总拷贝数相同的品种间，序列单倍型呈现怎样的群体结构？
  4. *Paralog haplotype composition outperforms total copy number in predicting array expression*：采用无多重比对偏倚的阵列聚合表达模型后，单倍型构成比总拷贝数多解释多少转录方差？
- **Discussion points**:
  1. 直接解释为何既往植物「数总拷贝数」研究屡屡失效（Lin 2026 *J Exp Bot*、Petersen 2026 与退役课题 `06`/`07` 的共同根源）。
  2. 将 `ctyper` 从人类迁移到高杂合木本作物必须引入库外单倍型残差门控，不能无条件外推到参考库未覆盖的野生种。
  3. 与课题 `35`（异位基因转换）的自然衔接：长读长序列单倍型库可直接检出旁系间的异位转换片段。
  4. 局限：短读长 RNA-seq 无法可靠拆分 > 98% 一致的串联拷贝逐个定量，未来需长读长全长转录组（Iso-Seq/ONT cDNA）补齐单拷贝级表达解析。

## 5. AI-executable task list

| Task ID | 输入路径 / 登录号 | 命令级工具 | 产出文件名 | 成功判据 | 失败则停 / 换路 |
|---|---|---|---|---|---|
| `P34-T1` | `PN40024.v5` (`GCF_030704535.1`) + `PRJNA1021789` 实测 72 份长读长组装 + `28` 错误掩膜 | `miniprot`, `InterProScan` / `NLR-Annotator`, `bedtools`, Python 阵列提取脚本 | `target_tandem_arrays.bed`, `longread_array_haplotypes_72.fa`, `intact_vs_pseudo_counts.tsv` | 覆盖核心 NLR、STS、TPS、MYB 阵列及单拷贝阳性对照；过滤 `28` 塌缩区；量化完整 vs 假基因拷贝 | 任何单倍型命中 `HMM-Flagger` 塌缩掩膜即剔除不入库 |
| `P34-T2` | `longread_array_haplotypes_72.fa` + `PRJNA1021789` 实测 72 对配对短读长 + `PRJNA1244791` 三口之家 | `ctyper`, Python 亲缘剔除留一验证（每次验证同时从参考库移除自身及所有 `PC-Relate` kinship ≥ 0.0884 的近亲/克隆）与 k-mer 残差质控脚本 | `ctyper_vitis_db/`, `ctyper_loocv_benchmark.tsv`, `out_of_db_residual_thresholds.tsv` | 单拷贝对照 CN ≈ 2.0；三口之家孟德尔一致率 ≥ 95%；无亲缘泄露 LOOCV 划定 $R^2 \ge 0.85$ 通过阵列与库外残差阈值 | **硬降级**：若无亲缘泄露 LOOCV 整体 $R^2 < 0.85$ 或残差普遍失控，停止短读长分型，改发表 72+ 份长读长单倍型演化论文 |
| `P34-T3` | `ctyper_vitis_db/`（仅 $R^2 \ge 0.85$ 阵列）+ `08` 欧亚栽培核心 `>=15x` CRAM（剔除高残差库外样本） | `ctyper`, Python 等拷贝数单倍型分化与全基因组背景 $F_{ST}$ 经验分位数对照脚本 | `pop_paralog_haplotypes.tsv`, `iso_cn_differentiation.tsv` | 发现 ≥ 3 个关键阵列存在等拷贝数但单倍型分化超出全基因组同杂合度背景 $F_{ST}$ 95% 分位数且 BH-FDR < 0.05 | 若过滤后有效样本量 < 100，限定展示 72 份长读长 + 高置信短读长核心集 |
| `P34-T4` | `pop_paralog_haplotypes.tsv` + 实测可下载配对 RNA-seq（`PRJNA1244791`, `PRJEB107006`, `GSE279795`；排除零读长 `PRJNA1332388`） | `STAR` / `salmon`, R `lme4` 嵌套似然比检验（LRT）与 AIC（纳入组织/发育期与品种 PC 协变量）+ 1,000 次品种块置换 | `haplotype_vs_totalcn_expr.tsv` | 控制组织与品种背景后，序列单倍型模型相对总拷贝数模型 LRT $p < 0.01$ 且品种块置换 $p < 0.01$ | 绝不做高同源旁系短读长逐拷贝强行定量；仅对序列分化 > 3% 拷贝附探索性等位分析 |

## 6. Data & methods already locked

- **核心长短读长、家系与转录组（均已 ENA/GEO 实核）**：`PRJNA1021789` (实测 72 对)；`PRJNA984685`；`PRJNA1244791` (实测 57 样本，含三口之家 WGS+RNA-seq+WGBS)；`GCF_030704535.1` (`PN40024.v5`)；群体 `PRJNA393611` (476)、`PRJNA994294` (324)、`PRJEB95058` (205)；转录组 `PRJEB107006` (72 RNA-seq)、`GSE279795` (11 RNA-seq)；严禁混入 `PRJEB123002`；零读长 `PRJNA1332388` 已移除。
- **核心文献**：`ctyper` (Ma 2025, `doi:10.1038/s41588-025-02346-4`)；Wei 2025 (`doi:10.1093/molbev/msaf191`)；Xiong 2026 (`doi:10.64898/2026.09.10.750634`)；**Lin 2026 正式版** (*J Exp Bot*, `doi:10.1093/jxb/erag448`)；原 `06`/`07` 参照 (`doi:10.3389/fpls.2023.1112214`, `doi:10.1186/s12870-024-04778-2`)。

## 7. Handoff to existing Jason repos

- **`vitis-pangenome` & `gene-function-annotation`**：参考 `F8_run.sh` 定位 NLR 阵列起点，生产直接锁定上游 `ctyper` 与 `InterProScan` 版本。
- **`paper-viz`**：复用多单倍型结构对比与表达箱线图模板。

## 8. Known risks and open objections

- **库外单倍型（out-of-database alleles）的系统性限制**：72 份长读长参考库无法穷尽全球尤其是东亚/北美野生葡萄的串联阵列结构；因此短读长 `ctyper` 仅适用于残差通过门控的欧亚栽培核心群，野生种只能靠长读长组装直接解析。
- **短读长 RNA-seq 无法逐拷贝分辨高度同源串联旁系**：本规格主动改为「阵列聚合表达 + 单倍型指示变量」建模以保证统计诚实，但这意味着无法直接回答「阵列里具体哪一个拷贝被沉默」，需留待后续长读长全长转录组数据解决。
- **阵列内部高频率异位基因转换可能制造嵌合单倍型**：会在留一验证中抬高 k-mer 残差，成为触发降级路径的主要生物学原因之一。