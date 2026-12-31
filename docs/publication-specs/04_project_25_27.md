# 课题 25 + 27：统一葡萄科 TE 文库与基于模型的 TE 出生—清除演化（可投稿规格）

- **状态**：PARTIAL_OVERLAP_REFRAME（Tier 1 核心主线；`25` 为内部基础设施，`27` 为旗舰演化论文，与 Wang 2026 描述性 TE 景观明确划界）
- **投稿定位**：演化基因组学原创研究论文（附版本化统一葡萄科 TE 文库作为开放资源）
- **跨物种参照**：
  - Ou et al. 2019 (*Genome Biol*, `doi:10.1186/s13059-019-1905-y`, 水稻精修 TE 文库与 EDTA 基准)
  - Ou et al. 2024 (*Genome Res*, `doi:10.1101/gr.278131.123`, 26 份玉米泛基因组 panEDTA 与年轻 LTR 爆发/清除拆解)

---

## 1. One-sentence claim

Using a CDS-decontaminated, cross-tool-curated Vitaceae TE library (`Vitaceae_TElib_v1`) across 250+ primary assemblies, phylogenetic generalised least squares modelling separates recent *Gypsy* burst dynamics from *Ne*-dependent solo-LTR removal as distinct drivers of genome size variation across *Vitis* and outgroup Vitaceae genera.

## 2. Paper type

- Original research article, evolutionary genomics and plant comparative genomics, with a versioned TE library released as an open resource（原创研究论文，演化基因组学与植物比较基因组学，附版本化 TE 文库作为开放资源）。

## 3. Expected results

- **若成立（Positive outcome）**：
  1. （`25` 底座）在 `P2_pilot_12` 上基准比较 `EDTA`、`panHiTE` 与 `EarlGrey` 并经 `TEsorter` + CDS 去污冻结 `Vitaceae_TElib_v1.fa` 后，单拷贝 BUSCO 基因 CDS 的假阳性 TE 掩膜重叠率压低至 0%（全基因组 CDS < 1%），经典逆转座子（`Gret1`、`VINE1`、`Tvv1`）完整边界召回率 ≥ 90%。
  2. （`27` 模型）在 250+ 主组装（含新增 *Nekemias*、*V. piasezkii*、*V. zhejiang-adstricta* 与 5 份 *Tetrastigma* 外类群对照）上，控制组装连续性（contig N50）、`28` 错误掩膜与系统发育非独立性（PGLS）后，`solo:intact` 比率或 LTR 插入半衰期与有效群体大小代理（$\pi_S$ 或 `GenomeScope2` 杂合度 $H$）呈显著相关（$p < 0.01$，留一属交叉验证方向一致）。
  3. 定量拆解出「少数近期活跃 *Gypsy* 亚家族爆发」vs「全基因组重组介导 solo-LTR 清除」各自解释葡萄科基因组大小方差的比例（$R^2$），并检验克隆栽培谱系 vs 野生异交谱系在近期 TE 积累上的偏移。
- **若否定（Negative / fallback outcome）**：
  1. 若 `panHiTE` + `EarlGrey` 合并后 `Unknown` 类占比仍 > 15%，先冻结已明确分类子集（LTR/TIR/LINE/Helitron）交付 `27` 与 `14`，未知类单列附录。
  2. 若加入 `contig N50` 与 `HMM-Flagger` 错误掩膜作为协变量后，所有 $N_e$ 与清除速率相关性归零（证明跨物种 TE 差异实为组装连续性伪影），立即停止演化叙事，转为技术警示论文。

## 4. Paper skeleton

- **Working title**: Birth-and-Removal Modelling of Transposable Elements Across 250+ Vitaceae Genomes Separates Lineage-Specific Bursts from Effective-Population-Size-Driven Clearance
- **Abstract beats**:
  - **Background**：转座元件（TE）占葡萄科基因组的 40%–70%，但跨属与跨物种基因组大小差异究竟由少数亚家族爆发驱动，还是由有效群体大小（$N_e$）决定的清除效率驱动，一直缺乏统一模型检验。
  - **Gap**：现有研究（含 Wang 2026）多对单个基因组独立运行自动注释器并做描述性统计，不同物种文库口径不统一、存在 CDS 误标，且未控制组装连续性与系统发育非独立性。
  - **Method**：先在 12 份代表组装上联合 `EDTA`/`panHiTE`/`EarlGrey` 精修去 CDS 污染的统一文库 `Vitaceae_TElib_v1`，再用一致口径注释 250+ 份葡萄科主组装，计算完整 LTR 插入年龄与 `solo:intact` 比率，并构建 PGLS 出生—清除模型。
  - **Main results**：(1) `Vitaceae_TElib_v1` 将 CDS 误标率压至 < 1%，消除跨组装注释口径噪声；(2) 控制 N50 与系统发育后，定量拆解 *Gypsy* 近期爆发与 *Ne*-依赖 solo-LTR 清除对基因组大小方差的贡献；(3) 纳入 *Nekemias* 与 5 种 *Tetrastigma* 大基因组外类群后，揭示大基因组扩张背后的亚家族特异性爆发模式，并检验栽培克隆系与野生异交系的 TE 清除差异。
  - **Significance**：为葡萄科提供首个跨属统一的精修 TE 文库，并将植物 TE 比较从含量描述推进到控制技术伪影的定量演化模型。
- **Main figures (F1–F4)**:
  - **F1**：统一文库 `Vitaceae_TElib_v1` 基准测试与去污效果（课题 `25` 核心）。面板：A) `EDTA` vs `panHiTE` vs `EarlGrey` vs 精修文库在 `P2_pilot_12` 上的完整 LTR 召回率与未知类占比；B) 205 份配对注释 CDS 与单拷贝 BUSCO 基因误标率下降对比；C) 经典元件（`Gret1`/`VINE1`/`Tvv1`）结构域完整性验证。
  - **F2**：葡萄科 250+ 主组装系统发育树与统一口径 TE 组成全景。面板：A) 单拷贝直系同源物种树 + 并列堆叠柱图；B) 同基因型重发布组装对（来自 `29`）上 `solo:intact` 与 TE 含量的技术方差阴性对照；C) *Vitis* vs *Muscadinia* vs *Nekemias* vs *Tetrastigma* 基因组大小与 TE 增量关系。
  - **F3**：LTR 插入年龄分布与出生—清除动力学。面板：A) 代表物种 *Gypsy* vs *Copia* 的 5'-3' LTR 分化度 $K$ 与插入时间密度曲线；B) 驱动基因组大小变异的 Top 10 活跃亚家族热图；C) 跨属 `solo:intact` 比率与局部重组率/染色体位置关系。
  - **F4**：PGLS 模型检验 $N_e$ 假说与栽培 vs 野生对比。面板：A) 控制 contig N50 与错误掩膜后，`solo:intact` / LTR 半衰期与 $N_e$ 代理的 PGLS 偏回归图及留一属交叉验证；B) 基因组大小方差 $R^2$ 拆解（爆发 vs 清除 vs 组装 N50）；C) 栽培克隆谱系与野生异交谱系近期插入负荷对比。
- **Supplementary figures / tables**:
  - **Table S1**：现有 18 份 T1 TE 注释的 CDS 假阳性污染审计表（`existing_18_te_audit.tsv`）。
  - **Table S2**：`Vitaceae_TElib_v1.fa` 家族谱系元数据表（超家族、结构域、长度、`clade` 标志、sha256）。
  - **Table S3**：250+ 份组装的完整 LTR 数、solo-LTR 数、`solo:intact`、中位插入年龄与 $N_e$ 代理汇总表。
  - **Table S4**：PGLS 全模型与敏感性分析（含/不含 T3 *Tetrastigma*、含/不含 N50 协变量）统计表。
  - **Figure S1**：外类群特异 LTR 家族（*Tetrastigma*/*Nekemias*）增量 `panHiTE` 补全效果。
  - **Figure S2**：`GenomeScope2` 杂合度 $H$ 与群体 $\pi_S$ 交叉校准散点图。
- **Results section outline**:
  1. *Benchmarking and curation of a CDS-free Vitaceae TE library*：现有自动注释误标了多少真实基因？统一精修文库能把噪声降到多低？
  2. *Assembly continuity versus true TE variation across 250+ genomes*：用同基因型重发布对做技术方差底线后，葡萄科跨属 TE 含量与基因组大小的真实格局是什么？
  3. *Subfamily-specific LTR bursts and solo-LTR removal kinetics*：是少数 *Gypsy* 亚家族推高基因组大小，还是所有家族同步扩张？
  4. *Phylogenetic modelling of Ne-dependent TE clearance and clonal propagation*：扣除系统发育和 N50 伪影后，$N_e$ 真的加速 LTR 清除吗？长期克隆繁殖有没有改变近期 TE 谱？
- **Discussion points**:
  1. 为什么泛基因组时代必须用「统一精修文库 + `RepeatMasker`」替代「每份组装各跑一遍 `EDTA`」。
  2. 与 Wang 2026（29 份基因组描述性 TE 景观）的本质差异：从含量描述推进到控制 N50 与系统发育的出生—清除因果拆解。
  3. 远缘外类群（*Tetrastigma*、*Nekemias*）加入后对葡萄科祖先基因组大小和 TE 清除速率推断的修正。
  4. 局限：部分野生种缺重测序群体数据，需用 k-mer 杂合度代理 $N_e$；*Tetrastigma* 5 份新组装目前为 contig 级，仅作基因组大小与敏感性对照。

## 5. AI-executable task list

| Task ID | 输入路径 / 登录号 | 命令级工具 | 产出文件名 | 成功判据 | 失败则停 / 换路 |
|---|---|---|---|---|---|
| `P25-T1` | 规则 D 已有 18 份 T1 TE 注释 + 205 份配对 GFF CDS | `bedtools intersect`, Python 审计脚本（参考 `qa08_te_overlap.py` 逻辑） | `existing_18_te_audit.tsv` | 量化每份现有注释的 CDS 重叠率与单拷贝 BUSCO 误标率 | 若配对 GFF 坐标失配，按 FASTA md5 校验跳过失配对 |
| `P25-T2` | `28` 冻结的 `P2_pilot_12.list` 组装 FASTA | `EDTA.pl`, `panHiTE`, `earlGrey`, `TEsorter`, `RepeatClassifier`, `cd-hit-est` (80-80-80) | `p2_benchmark_report.md`, `Vitaceae_TElib_v1.fa`, `SHA256SUMS` | BUSCO 单拷贝 CDS 重叠 = 0%，总 CDS 假阳性 < 1%，经典元件召回 ≥ 90% | 若 `Unknown` > 15%，先冻结已分类子集交付，未知类单列附录；外类群补跑 1 轮 `panHiTE` 标 `clade=outgroup_specific` |
| `P27-T1` | `28` 冻结的 `P3_vitis_pure` + `P4_vitaceae_all`（250+ 主组装，含 `PRJNA1139400`, `PRJNA1274135`, `PRJNA784320`, `PRJNA1255605`）+ `Vitaceae_TElib_v1.fa` | `RepeatMasker -lib`, `OrthoFinder`, `iqtree2`, `GenomeScope2` | `vitaceae_species_tree.nwk`, `ne_proxies.tsv`, `rm_out/*.out.gz` | 全量 T1/T2 组装注释完成；物种树核心分支支持率 ≥ 95%；$H$ 与 $\pi_S$ 校准 $R^2 \ge 0.7$ | 若部分外类群缺配对读长算 `GenomeScope2`，仅纳入有 $N_e$ 代理的子集跑 PGLS |
| `P27-T2` | `rm_out/*.out.gz` + 完整 LTR 序列 + `29` 同基因型对 | Python（参考 `TE-Lib/scripts/01_ltr_insertion_age.py`）+ `mafft` + R `phylolm` / `caper` (PGLS) | `ltr_age_and_solo_ratio.tsv`, `pgls_model_results.tsv` | 同基因型对技术方差明确量化；PGLS 残差诊断通过且完成留一属交叉验证 | 若加 N50 与 `HMM-Flagger` 协变量后生物学效应归零，停止演化叙事，切换技术警示稿 |

## 6. Data & methods already locked

- **核心组装与外类群**：`28` 规则 D v2（250+ 主组装）；新增 *Nekemias* (`PRJNA1139400`, Han 2025, `doi:10.1093/hr/uhaf307`, PMID `41768899`; Yao 2025, `doi:10.3389/fpls.2025.1580779`, PMID `40860744`)；5 种 *Tetrastigma* (`PRJNA1255605`, Burger 2026, `doi:10.64898/2026.12.09.772619`)；*V. piasezkii* T2T (`PRJNA1274135/1274137`)；*V. zhejiang-adstricta* (`PRJNA784320`)；8 份 *V. amurensis* (`PRJNA1272278-1272285`)。
- **竞品划界文献**：Wang 2026 (*Nat Plants*, `doi:10.1038/s41477-026-02442-1`)。
- **工具与跨物种参照**：`EDTA` (Ou 2019, `doi:10.1186/s13059-019-1905-y`)；`panHiTE` (Hu 2025/2026, `doi:10.1016/j.xplc.2025.101669` / `doi:10.1186/s13100-026-00405-z`)；Ou 2024 (`doi:10.1101/gr.278131.123`)。

## 7. Handoff to existing Jason repos

- **`TE-Lib`**：`Vitaceae_TElib_v1.fa` 与精修/年龄计算流程的核心归宿仓（按 `CROSS_REPO_INTEGRATION.md`，现有脚本为演示封装，生产步骤须锁定上游 `RepeatMasker`/`TEsorter` 版本）。
- **`gene-structure-annotation`**：复用 `qa08_te_overlap.py` 逻辑作 CDS 去污门控，反向为该仓提供可信软掩膜文库。
- **`paper-viz`**：复用系统发育树 + 堆叠柱图模板绘制 F2/F4。