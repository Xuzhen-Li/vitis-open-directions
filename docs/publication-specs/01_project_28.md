# 课题 28：高质量葡萄科基因组纳入规则与版本化面板（可投稿规格）

- **状态**：OPEN（Tier 0 底座，全仓库所有比较基因组与泛基因组课题的唯一入口）
- **投稿定位**：资源与方法基准论文（可独立作为开放数据资源发表，亦可与 `05+29` 协同配套）
- **跨物种参照**：人类 HPRC 与作物泛基因组版本化组装面板及读长错误掩膜范式（`HMM-Flagger`、`PG-SCUnK`）

---

## 1. One-sentence claim

A rule-based inclusion audit paired with read-backed error masking (`HMM-Flagger` and `PG-SCUnK`) turns 300+ heterogeneous public Vitaceae genome assemblies into four versioned, contamination-free, karyotype-stratified reference panels whose error masks directly separate assembly collapse from biological structural variation.

## 2. Paper type

- Resource and methods benchmark paper, plant genomics: genome resources and bioinformatics data benchmarks（资源与方法基准论文，植物基因组学：基因组资源与生物信息数据基准）。

## 3. Expected results

- **若成立（Positive outcome）**：
  1. 在 2026-12 规则 D（290 份）基础上纳入 2026 年 4–11 月 ENA 新增组装后，形成约 310–320 份公开核基因组总表，自动检出并剔除细菌污染记录（如 `PRJEB88780` 中的 `GCA_965260645`）与次级单倍型残留（`HapSolo2` 风格筛查）。
  2. ≥ 95% 的 T1 主组装达到 `BUSCO` (`embryophyta_odb10`) / `compleasm` 完整度 ≥ 95%；`P1_t2t_core` 与 `P2_pilot_12` 上 `HMM-Flagger` 标记的塌缩（collapsed）和错误重复区间在旧版对照（如 12X.v0）显著高于 T2T 组装（`PN40024.v5` / `CHT2T_AGIS1`），并能直接解释下游 `05+29` 的假性 PAV。
  3. 冻结四档带 `SHA256SUMS` 的版本化面板（`P1_t2t_core`、`P2_pilot_12`、`P3_vitis_pure`、`P4_vitaceae_all`），实现下游课题零返工复用。
- **若否定（Negative / fallback outcome）**：
  1. 若 2026 年新增 contig 级外类群组装（如 5 份 *Tetrastigma* `PRJNA1255605`）`BUSCO` < 80% 或次级单倍型残留 > 15%，直接降入 T3 仅作基因组大小与远缘外类群对照，不强行纳入共线性面板。
  2. 若部分已发布组装缺乏公开配对长读长无法跑 `HMM-Flagger`，严格区分「读长掩膜已验证子集（read-masked tier）」与「仅组装指标子集（assembly-only tier）」，绝不外推掩膜覆盖率。

## 4. Paper skeleton

- **Working title**: Versioned, Error-Masked Reference Panels for Public Vitaceae Genomes Eliminate Assembly Artifacts in Pangenomics
- **Abstract beats**:
  - **Background**：葡萄科公开组装已突破 300 份，涵盖 *Euvitis* ($2n=38$)、*Muscadinia* ($2n=40$)、种间杂交砧木及多倍体属（*Tetrastigma*、*Nekemias* 等），但连续性、单倍型分相与元数据高度参差。
  - **Gap**：现有比较研究多靠手工挑选基因组，既未按核型与杂交背景分箱，也缺少读长支持的组装错误掩膜，导致塌缩和残留单倍型被误读为基因缺失或结构变异。
  - **Method**：建立可复现的规则 D v2 纳入标准，统一运行 `Merqury` / `BUSCO` / `compleasm` / `HapSolo2` 质控与 `HMM-Flagger` / `PG-SCUnK` 错误掩膜，冻结四档版本化面板。
  - **Main results**：(1) 审计 310+ 份公开组装，清除细菌污染与同槽冗余，量化 6 属 48+ 名称的分相与配对注释缺口；(2) 在核心长读长组装上绘出全基因组塌缩与误重复图谱，定位着丝粒周边与串联抗性阵列高危区；(3) 示范在下游基因 PAV 与倒位调用中叠加错误掩膜后，假阳性率大幅下降。
  - **Significance**：为葡萄科比较基因组与泛基因组提供统一、可追溯、带校验和的输入底座。
- **Main figures (F1–F4)**:
  - **F1**：葡萄科 310+ 份公开组装全景与规则 D v2 纳入流程。面板：A) 筛选漏斗（总检出→剔除污染/异常→T1/T2/T3 分档）；B) 按属/核型（$2n=38$ vs $2n=40$ vs 杂交 vs 多倍体）统计的组装增长；C) Contig N50 vs `compleasm`/`BUSCO` 完整度散点图。
  - **F2**：单倍型分相质量、次级单倍型残留与配对注释缺口。面板：A) 分相类型占比；B) `Merqury` QV 与次级单倍型重复率分布；C) FASTA 与公开 GFF 配对覆盖矩阵。
  - **F3**：读长支持的组装错误掩膜图谱（`HMM-Flagger` + `PG-SCUnK`）。面板：A) `PN40024.v5`、`CHT2T_AGIS1` 与旧版对照 12X.v0 的四类状态（haploid/collapsed/duplicated/erroneous）占比对比；B) 染色体尺度错误热图（标注着丝粒、rDNA 与 NLR 串联阵列）；C) 错误掩膜区与重复序列/高杂合区的富集倍数。
  - **F4**：四档版本化面板架构与下游纠偏效果。面板：A) `P1–P4` 包含关系与下游课题映射；B) 在 `P2_pilot_12` 上叠加错误掩膜前后，假性基因缺失与假性倒位断点下降幅度。
- **Supplementary figures / tables**:
  - **Table S1**：`assemblies_v2_manifest.tsv`（全部 310+ 份组装的 GCA、BioProject、物种、核型、倍性、分相类型、配对长读长登录号、GFF 来源、sha256）。
  - **Table S2**：剔除与降档记录表（含 `GCA_965260645` 细菌污染等异常说明）。
  - **Table S3**：`qc_metrics_v2.tsv`（`BUSCO`、`compleasm`、`Merqury` QV、N50、gap 数、次级单倍型残留率）。
  - **Table S4**：`mask_coverage_summary.tsv`（各核心组装 `HMM-Flagger` 各状态 bp 与占比）。
  - **Figure S1**：按测序平台（HiFi vs ONT vs 混合）分层的组装质量对比。
  - **Figure S2**：2026 年新增组装（Chardonnay T2T、*V. piasezkii* T2T、*V. amurensis*、*Tetrastigma* 等）的逐份质量剖面。
- **Results section outline**:
  1. *Inventory and rule-based filtering of public Vitaceae assemblies*：公开库里到底有多少可用核基因组？哪些存在污染、元数据错误或同槽重复？
  2. *Karyotype, phasing, and annotation completeness across genera*：不同属和杂交种的连续性、分相质量与配对注释缺口在哪里？
  3. *Read-backed error masking pinpoints collapse-prone genomic regions*：即使在高质量染色体级组装里，哪些区间依然存在读长不支持的塌缩或误重复？
  4. *Four versioned panels and downstream artifact reduction*：四档冻结面板如何直接接入 TE、PAV、倒位与重复基因分析并压低假阳性？
- **Discussion points**:
  1. 为什么「把所有葡萄科基因组混跑一次全基因组比对」必然出错（$2n=38$ vs $2n=40$ 核型差异与种间杂交单倍型切换）。
  2. 读长掩膜（`HMM-Flagger`）应当成为植物泛基因组分析的默认前置步骤，而不是事后解释。
  3. 公开库中「有 FASTA 无 GFF」和「有组装无配对长读长」的结构性缺口及数据提交建议。
  4. 局限：欧洲野生葡萄（*V. vinifera* ssp. *sylvestris*）仍缺 T2T 级代表；*Tetrastigma* 等多倍体属目前多为 contig 级，暂无法进入共线性核心。

## 5. AI-executable task list

| Task ID | 输入路径 / 登录号 | 命令级工具 | 产出文件名 | 成功判据 | 失败则停 / 换路 |
|---|---|---|---|---|---|
| `P28-T1` | 规则 D 基线 290 份 + ENA `tax_tree(3602)` 2026 增量（`PRJNA1274132/1274134`, `PRJNA1274135/1274137`, `PRJEB102557`, `PRJNA784320`, `PRJEB114684/114685`, `PRJNA1272278-1272285`, `PRJNA1255605`, `PRJNA1063483/1063484/1063510/1063511`, `PRJNA1139400`） | `curl` (ENA Portal API) + `datasets` (NCBI) + Python 元数据脚本 | `assemblies_v2_manifest.tsv` | 零重复 GCA；`GCA_965260645` 等污染记录已剔除；每条含核型、分相类型、读长标志与 URL | 若接口限流则分批退避；某组装缺核型元数据则标 `[待确认]` 暂归 T3 |
| `P28-T2` | `assemblies_v2_manifest.tsv` 中 T1/T2 组装 FASTA | `seqkit stats`, `compleasm`, `busco` (`embryophyta_odb10`) | `qc_metrics_v2.tsv` | ≥ 95% T1 组装 `compleasm` 完整度 ≥ 95%；全表无 NaN | 单份组装 `compleasm` < 80% 自动降入 T3 列表，不中断批处理 |
| `P28-T3` | `P1_t2t_core` 与 `P2_pilot_12` 配对 HiFi/ONT 原始读长（含 `PN40024.v5` `GCF_030704535.1` 与 12X.v0 对照） | `meryl`, `merqury.sh`, `minimap2 -x map-hifi`, `samtools`, `hmm_flagger`, `PG-SCUnK` | `masks/*.error_mask.bed`, `mask_coverage_summary.tsv` | 12X.v0 对照塌缩占比显著高于 `PN40024.v5`；每个核心组装输出合法 BED | 若某样本无公开长读长则移出 `read-masked` 子集并记录；内存超限则按染色体切分 |
| `P28-T4` | `assemblies_v2_manifest.tsv` + `qc_metrics_v2.tsv` + `mask_coverage_summary.tsv` | Python 冻结脚本 + `sha256sum` | `panels_v2/P1_t2t_core.list`, `P2_pilot_12.list`, `P3_vitis_pure.list`, `P4_vitaceae_all.list`, `SHA256SUMS` | 四档面板包含关系校验通过，全部文件有 sha256 | 校验失败立刻停止发布，回溯 `P28-T1` 元数据冲突 |

## 6. Data & methods already locked

- **核心参考与对照**：`PN40024.v5 (PN_T2T)` (`GCF_030704535.1`, Shi et al. 2023, `doi:10.1093/hr/uhad061`)；三口之家 `PRJNA1244791`；异常剔除记录 `GCA_965260645` (`PRJEB88780`)。
- **2026 新增已核验组装**：Chardonnay T2T (`PRJNA1274132/1274134`, `GCA_062042557/062042554`)；*V. piasezkii* T2T (`PRJNA1274135/1274137`, `GCA_062042556/062042555`)；Chasselas 芽变 (`PRJEB102557`, `GCA_978850055/978846395`)；*V. zhejiang-adstricta* (`PRJNA784320`, `GCA_062034298`)；Sanger `drVitVini1` (`PRJEB114684/114685`, `GCA_984886605/984886625`)；8 份 *V. amurensis* (`PRJNA1272278-1272285`)；5 份 *Tetrastigma* (`PRJNA1255605`, Burger 2026, `doi:10.64898/2026.12.09.772619`)；'Börner' (Laker 2026, `doi:10.3389/fpls.2026.2009269`, PMID `43247263`)；*Nekemias* (`PRJNA1139400`, Han 2025, `doi:10.1093/hr/uhaf307`, PMID `41768899`)；Cabernet Sauvignon T2T (`PRJNA1286075`, Khan 2025, `doi:10.1101/2025.07.26.666927`)。
- **关键方法引用**：`Merqury` (Rhie et al. 2020, `doi:10.1186/s13059-020-02134-9`)；`HapSolo2` (Yin et al. 2026, `doi:10.64898/2026.10.02.756147`)；其余工具基线引用见仓库 `docs/SOURCES_CHECKED_20261228.tsv`。
- **待确认项**：Ensembl Plants 与 Genesys 2026 年底具体版本号 `[待确认]`（GrapeGenomics、VIVC、Phytozome 已确认 HTTP 200 可达）。

## 7. Handoff to existing Jason repos

- **`vitis-pangenome`**：用 `panels_v2/*.list` 替代旧 157 份组装清单作为图构建输入表（按 `CROSS_REPO_INTEGRATION.md`，不直接裸路径调用该仓脚本，生产步骤在项目工作目录锁定工具版本）。
- **`TE-Lib` & `gene-structure-annotation`**：直接读取 `masks/*.error_mask.bed` 作为 TE 注释与基因结构 QA 的高危区掩膜。
- **`paper-viz`**：复用只读染色体分布图模板绘制 F3 错误掩膜热图。