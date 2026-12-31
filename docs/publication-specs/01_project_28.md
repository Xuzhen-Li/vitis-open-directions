# 课题 28：高质量葡萄科基因组纳入规则与版本化面板（可投稿规格）

- **状态**：OPEN（Tier 0 底座，全仓库所有比较基因组与泛基因组课题的唯一入口）
- **定位**：基因组数据资源与组装质控基准论文（独立作为开放资源发表，或与 `05+29` 配套）
- **跨物种参照**：人类 HPRC 与作物泛基因组版本化组装面板及读长错误掩膜范式（`HMM-Flagger`、`PG-SCUnK`）

---

## 1. One-sentence claim

A rule-based inclusion audit paired with diploid-aware read-backed error masking (`HMM-Flagger` and `PG-SCUnK`) turns 300+ heterogeneous public Vitaceae genome assemblies into four versioned, contamination-free, karyotype-stratified reference panels that separate assembly collapse from biological structural variation within the read-backed subset.

## 2. Scientific domain & positioning

- **Plant genomics / Genome resources & bioinformatics data benchmarks**（资源与质控基准论文；提供可复现纳入规则、校验和面板与错误掩膜）。

## 3. Expected results

- **若成立（Positive outcome）**：
  1. 在 2026-12 规则 D（290 份）基础上纳入 2026 年 4–11 月 ENA 实测可下载新增组装后，形成约 305–315 份公开核基因组总表，自动剔除细菌污染记录（如 `PRJEB88780` 中的 `GCA_965260645`）与异常冗余记录，并量化次级单倍型残留率（`HapSolo2` 风格筛查）。
  2. 在纯种 T1 主组装中，`compleasm` (`embryophyta_odb10`) 单拷贝完整度分布清晰区分 T1/T2/T3 档位（目标 T1 中位数 ≥ 97%、≥ 95% 的 T1 达到 ≥ 95% 完整度，参照植物 T2T 组装通用基准）。
  3. 在**有公开配对长读长的核心子集**（`read-masked tier`）上，对分相双单倍型组装采用 `hap1+hap2` 联合比对并**按测序平台（HiFi vs ONT）分别调用对应的 `HMM-Flagger` 参数模型**（避免平台覆盖度波动混用导致 ONT 假报 `erroneous`），避免高杂合葡萄（1%–2% 杂合度）单参考比对导致的假性覆盖度腰斩；同时以**1,000 次等面积随机区间掩膜置换**验证真实掩膜清除假阳性的富集倍数显著高于随机掩膜（排除「掩膜越宽删得越多」的循环偏倚）；在旧版参考（12X.v0 阳性对照）上的塌缩占比显著高于 T2T 组装（`PN40024.v5`、`CHT2T_AGIS1`），且该掩膜能显著降低下游 `05+29` 与 `17` 的假阳性。
  4. 冻结四档带 `SHA256SUMS` 的版本化面板（`P1_t2t_core`、`P2_pilot_12`、`P3_vitis_pure`、`P4_vitaceae_all`），并在每档显式标注 `read_masked=TRUE/FALSE`。
- **若否定（Negative / fallback outcome）**：
  1. 若部分 contig 级外类群组装（如 5 份 *Tetrastigma* `PRJNA1255605`）`compleasm` < 80% 或重复度 > 15%，不强行纳入共线性面板，直接归入 T3 仅作基因组大小与远缘外类群对照。
  2. 若超过一半的 T1/T2 公开组装缺少可下载配对长读长（2026-12-31 实测 `PRJNA1286075` 与 `PRJNA1453060` 均为 0 runs），不外推错误掩膜，直接把「公开基因组缺乏配对原始读长的结构性缺口」作为资源审计的核心发现之一。

## 4. Paper skeleton

- **Working title**: Versioned, Diploid-Aware Error-Masked Reference Panels for Public Vitaceae Genomes
- **Abstract beats**:
  - **Background**：葡萄科公开组装已逾 300 份，涵盖 *Euvitis* ($2n=38$)、*Muscadinia* ($2n=40$)、种间杂交砧木与多倍体属（*Tetrastigma*、*Nekemias*），但连续性、分相口径和元数据高度碎片化。
  - **Gap**：现有比较研究多凭经验手工选基因组，未按核型与杂交背景分箱，也未对高杂合植物做双单倍型感知的读长错误掩膜，导致塌缩与残留单倍型被误读为基因缺失或结构变异。
  - **Method**：建立可复现的规则 D v2 纳入审计，统一运行 `compleasm`/`BUSCO`/`Merqury`/`HapSolo2` 质控，对具备配对长读长的组装以双单倍型联合比对执行 `HMM-Flagger`/`PG-SCUnK` 错误掩膜，冻结四档版本化面板。
  - **Main results**：(1) 审计 305+ 份公开组装，清除污染与元数据异常，量化 6 属 48+ 名称的连续性、分相与配对读长/GFF 缺口；(2) 证明高杂合葡萄必须采用双单倍型联合比对运行 `HMM-Flagger` 才能区分真实杂合 SV 与组装塌缩，并绘出着丝粒周边与串联抗性阵列高危图谱；(3) 在 `P2_pilot_12` 下游基因 PAV 与倒位测试中量化叠加掩膜后的假阳性降幅。
  - **Significance**：为葡萄科比较与泛基因组研究提供统一、可追溯、带校验和的输入底座。
- **Main figures (F1–F4)**:
  - **F1**：葡萄科 305+ 份公开组装全景与规则 D v2 纳入漏斗。面板：A) 纳入筛选漏斗（总检出→剔除污染/异常→T1/T2/T3）；B) 按属与核型（$2n=38$ / $2n=40$ / 杂交 / 多倍体）统计的组装增长；C) Contig N50 vs `compleasm` 单拷贝与重复完整度散点图。
  - **F2**：单倍型分相质量、次级单倍型残留与元数据/读长缺口。面板：A) 分相类型占比；B) `Merqury` QV 与次级单倍型重复率分布；C) FASTA × 公开 GFF × 公开可下载长读长的三维覆盖缺口矩阵。
  - **F3**：双单倍型感知的读长错误掩膜图谱（`HMM-Flagger` + `PG-SCUnK`）。面板：A) 单参考比对 vs `hap1+hap2` 联合比对在高杂合品种上的假错误率对比（方法学关键对照）；B) `PN40024.v5`、`CHT2T_AGIS1` 与 12X.v0 的四类状态占比；C) 染色体尺度错误热图及着丝粒/rDNA/NLR 阵列富集倍数。
  - **F4**：四档版本化面板架构与下游纠偏效果。面板：A) `P1–P4` 包含关系、`read_masked` 覆盖度与下游课题路由；B) 在 `P2_pilot_12` 上叠加真实错误掩膜 vs 1,000 次等面积随机掩膜的假性 PAV/倒位清除富集倍数与阳性真变异保留率（附 95% bootstrap 置信区间）。
- **Supplementary figures / tables**:
  - **Table S1**：`assemblies_v2_manifest.tsv`（全部组装的 GCA、BioProject、物种、核型、倍性、分相类型、实测可下载长读长 run 数、GFF 来源、sha256）。
  - **Table S2**：剔除、降档与零读长占位 BioProject 清单（含 `GCA_965260645` 污染记录及 `PRJNA1286075`/`PRJNA1453060` 零公开读长记录）。
  - **Table S3**：`qc_metrics_v2.tsv`（`compleasm`、`BUSCO`、`Merqury` QV、N50、gap 数、次级单倍型残留率）。
  - **Table S4**：`mask_coverage_summary.tsv`（`read-masked` 子集各组装 `HMM-Flagger` 四类状态 bp 与占比）。
  - **Figure S1**：HiFi vs ONT vs 混合平台组装质量与错误掩膜占比对比。
  - **Figure S2**：未分相 primary 组装上 `Merqury` k-mer 拷贝数谱与 `HMM-Flagger` 交叉验证。
- **Results section outline**:
  1. *Inventory, contamination screening, and read-availability audit of public Vitaceae assemblies*：公开库到底有多少可下载核组装？有多少是污染、重复或无配对原始读长的？
  2. *Karyotype stratification, phasing quality, and annotation gaps*：不同属和杂交种的连续性、残留单倍型和 GFF 缺口在哪里？
  3. *Diploid-aware read-backed error masking in highly heterozygous genomes*：为什么高杂合葡萄不能直接单参考跑 `HMM-Flagger`？双单倍型联合掩膜定位出哪些高危塌缩区？
  4. *Four versioned panels and quantified artifact reduction downstream*：四档冻结面板如何直接服务于 TE、PAV、倒位与重复基因分析并压低假阳性？
- **Discussion points**:
  1. 核型分箱（$2n=38$ vs $2n=40$ vs 杂交/多倍体）是葡萄科比较基因组的第一条红线。
  2. 高杂合植物做读长错误掩膜时，单参考比对会把杂合结构变异误报为组装错误；双单倍型联合比对 + k-mer 校验是必要前提。
  3. 公共库中「只发 BioProject 号或只发 FASTA、不放配对原始长读长与 GFF」的结构性缺口对泛基因组可重复性的伤害。
  4. 局限：欧洲野生葡萄（*V. vinifera* ssp. *sylvestris*）仍缺 T2T 代表；*Tetrastigma* 5 份新组装为 contig 级，暂无法进入共线性核心。

## 5. AI-executable task list

| Task ID | 输入路径 / 登录号 | 命令级工具 | 产出文件名 | 成功判据 | 失败则停 / 换路 |
|---|---|---|---|---|---|
| `P28-T1` | 规则 D 基线 290 份 + ENA `tax_tree(3602)` 2026 实测增量（`PRJNA1274132/1274134`, `PRJNA1274135/1274137`, `PRJEB102557`, `PRJNA784320`, `PRJEB114684/114685`, `PRJNA1272278-1272285`, `PRJNA1255605`, `PRJNA1063483/1063484/1063510/1063511`, `PRJNA1139400`） | `curl` (ENA Portal API) + `datasets` (NCBI) + `minimap2` 细胞器（cpDNA/mtDNA）contig 剥离 + Python 元数据脚本 | `assemblies_v2_manifest.tsv` | 零重复 GCA；剔除 `GCA_965260645` 与未标注细胞器 contig；每行实测记录可下载长读长 run 数 | 接口限流用指数退避；核型缺失标 `[待确认]` 归 T3；零读长项目标 `read_masked=FALSE` |
| `P28-T2` | `assemblies_v2_manifest.tsv` 中 T1/T2 组装 FASTA | `seqkit stats`, `compleasm`, `busco` (`embryophyta_odb10`) | `qc_metrics_v2.tsv` | ≥ 95% 纯种 T1 组装 `compleasm` ≥ 95%；重复率与 N50 全表无 NaN | 单份组装 `compleasm` < 80% 自动降入 T3，不中断批处理 |
| `P28-T3` | `read_masked=TRUE` 的 `P1_t2t_core` 与 `P2_pilot_12` 配对 HiFi/ONT 原始读长 + `PN40024.v5` (`GCF_030704535.1`) + 12X.v0 对照 | `meryl`, `merqury.sh`, `minimap2`（HiFi 用 `-x map-hifi`、ONT 用 `-x map-ont`，分相组装联合比对 `hap1+hap2`）, `samtools`, `hmm_flagger`（按平台参数）, `PG-SCUnK`, Python 等面积随机掩膜置换脚本 | `masks/*.error_mask.bed`, `mask_coverage_summary.tsv`, `diploid_vs_haploid_flagger_ctrl.tsv`, `random_mask_enrichment.tsv` | 联合比对压低假性单倍体错误；真实掩膜清除假阳性的富集倍数显著高于等面积随机掩膜（$p < 0.01$）且不误删阳性真变异 | 无公开长读长组装不外推掩膜；内存超限按染色体切分；未分相 primary 组装以 `Merqury` k-mer 谱辅助标注 |
| `P28-T4` | `assemblies_v2_manifest.tsv` + `qc_metrics_v2.tsv` + `mask_coverage_summary.tsv` | Python 冻结脚本 + `sha256sum` | `panels_v2/P1_t2t_core.list`, `P2_pilot_12.list`, `P3_vitis_pure.list`, `P4_vitaceae_all.list`, `SHA256SUMS` | 四档面板包含关系与 `read_masked` 标志校验通过，全部文件有 sha256 | 校验冲突立即停发，回溯 `P28-T1` 元数据 |

## 6. Data & methods already locked

- **核心参考与对照**：`PN40024.v5 (PN_T2T)` (`GCF_030704535.1`, Shi et al. 2023, `doi:10.1093/hr/uhad061`)；三口之家 `PRJNA1244791`（2026-12-31 ENA 实测 182 runs / 57 samples，含 PacBio WGS + Bisulfite-Seq + RNA-Seq）；异常剔除 `GCA_965260645` (`PRJEB88780`)。
- **2026 新增实测可下载组装**：Chardonnay T2T (`PRJNA1274132/1274134`, `GCA_062042557/062042554`, ENA 实测 asm=1+1)；*V. piasezkii* T2T (`PRJNA1274135/1274137`, `GCA_062042556/062042555`)；Chasselas 芽变 (`PRJEB102557`, `GCA_978850055/978846395`, ENA 实测 54 runs 含 PacBio+DNBSEQ)；*V. zhejiang-adstricta* (`PRJNA784320`, `GCA_062034298`)；Sanger `drVitVini1` (`PRJEB114684/114685`, `GCA_984886605/984886625`)；8 份 *V. amurensis* (`PRJNA1272278-1272285`)；5 份 *Tetrastigma* (`PRJNA1255605`, ENA 实测 asm=5, Burger 2026, `doi:10.64898/2026.12.09.772619`)；'Börner' (Laker 2026, `doi:10.3389/fpls.2026.2009269`, PMID `43247263`)；*Nekemias* (`PRJNA1139400`, Han 2025, `doi:10.1093/hr/uhaf307`, PMID `41768899`)。
- **降级为 `[待确认]` 的零公开数据占位号**：`PRJNA1286075`（Cabernet Sauvignon T2T, Khan 2025 `doi:10.1101/2025.07.26.666927`）与 `PRJNA1453060/1453061`（Riesling FPS24）于 2026-12-31 实测 ENA 与 NCBI 均为 0 runs / 0 assemblies `[待确认]`，暂不计入必选输入。
- **关键方法引用**：`Merqury` (Rhie et al. 2020, `doi:10.1186/s13059-020-02134-9`)；`HapSolo2` (Yin et al. 2026, `doi:10.64898/2026.10.02.756147`)；其余基线引用见 `docs/SOURCES_CHECKED_20261228.tsv`。
- **门户待确认项**：Ensembl Plants 与 Genesys 2026 年底具体版本号 `[待确认]`。

## 7. Handoff to existing Jason repos

- **`vitis-pangenome`**：用 `panels_v2/*.list` 替代旧 157 份组装清单（按 `CROSS_REPO_INTEGRATION.md`，生产步骤在项目工作目录锁定工具版本，不裸路径调用仓内脚本）。
- **`TE-Lib` & `gene-structure-annotation`**：直接读取 `masks/*.error_mask.bed` 作为高危区掩膜。
- **`paper-viz`**：复用只读染色体分布图模板绘制 F3 错误掩膜热图。

## 8. Known risks and open objections

- **无配对原始读长的组装无法生成 `HMM-Flagger` 掩膜**：这是公共数据提交现状决定的硬边界，无法靠算法事后补救；本规格通过将面板拆分为 `read_masked=TRUE/FALSE` 两层来防止下游误用。
- **未分相 collapsed primary 组装上的假阳性错误标记**：即使辅助 `Merqury` k-mer 谱，collapsed primary 组装在高杂合 SV 区仍可能残留部分假性塌缩标记，因此下游对 SV/倒位极度敏感的课题（`17`, `34`）只允许在双单倍型分相组装上做发现。
- **欧洲野生葡萄 (*V. vinifera* ssp. *sylvestris*) 缺少 T2T 参考**：属于全领域公开数据缺口，必须在所有下游论文局限节中统一声明。