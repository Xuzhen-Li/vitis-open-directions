# 课题 25 + 27：统一葡萄科 TE 文库与基于模型的 TE 出生—清除演化（可投稿规格）

- **状态**：PARTIAL_OVERLAP_REFRAME（Tier 1 核心主线；`25` 为内部基础设施，`27` 为旗舰演化论文，与 Wang 2026 *Nat Plants* `doi:10.1038/s41477-026-02442-1` 的描述性 TE 景观明确划界）
- **定位**：演化与比较基因组学原创研究论文（附版本化去污统一葡萄科 TE 文库）
- **跨物种参照**：
  - Ou et al. 2019 (*Genome Biol*, `doi:10.1186/s13059-019-1905-y`, 水稻精修 TE 文库与 EDTA 基准)
  - Ou et al. 2024 (*Genome Res*, `doi:10.1101/gr.278131.123`, 26 份玉米泛基因组 panEDTA 与年轻 LTR 爆发/清除拆解)

---

## 1. One-sentence claim

Using a CDS-decontaminated, cross-tool-curated Vitaceae TE library (`Vitaceae_TElib_v1`) across 250+ primary assemblies, age-stratified birth-and-removal modelling under phylogenetic generalised least squares separates recent lineage-specific *Gypsy* bursts from background solo-LTR removal while controlling for assembly continuity and interspecific hybridisation.

## 2. Scientific domain & positioning

- **Evolutionary genomics / Plant comparative genomics**（演化与比较基因组学原创研究 + 开放 TE 文库资源）。

## 3. Expected results

- **若成立（Positive outcome）**：
  1. （`25` 底座）在 `P2_pilot_12` 上基准比较 `EDTA`、`panHiTE` 与 `EarlGrey` 并经 `TEsorter` + CDS 去污冻结 `Vitaceae_TElib_v1.fa` 后，单拷贝 BUSCO 核心基因 CDS 假阳性掩膜重叠率 = 0%（全基因组非 TE 蛋白编码 CDS < 1%，对标 Ou 2019 精修文库低假阳性标准），经典元件（`Gret1`、`VINE1`、`Tvv1`）完整边界召回率 ≥ 90%。
  2. （`27` 核心模型修正）为避免裸用全局 `solo:intact` 比率把「近期爆发导致的分母暴增」误读为「清除率下降」，改用**按 LTR 分化度 $K$ 分层的年龄谱出生—清除模型**（同时估计爆发通量与指数衰减清除率 $\lambda$）；并在**剔除种间杂交与高渗入种后的纯种核心子集**上检验 $\lambda$ 与长期 $N_e$ 代理（优先用群体同义多样性 $\pi_S$ 与 PSMC/SMC++ 调和均值；`GenomeScope2` 杂合度 $H$ 仅限无渗入纯种且经 $\pi_S$ 校验后使用，绝不用于杂交种）。
  3. 在控制 `contig N50`、`28` 错误掩膜覆盖率与系统发育非独立性（PGLS）后，定量拆解「少数近期 *Gypsy* 亚家族爆发」vs「全基因组重组介导 solo-LTR 清除」各自解释葡萄科基因组大小方差的比例（$R^2$），并在同基因型重发布对（`29`）上给出组装连续性的技术方差底线。
- **若否定（Negative / fallback outcome）**：
  1. 若 `panHiTE` + `EarlGrey` 合并后 `Unknown` 类仍 > 15%，先冻结已分类子集（LTR/TIR/LINE/Helitron）交付 `27` 与 `14`，未知类单列附录。
  2. 若纯种且有可靠 $\pi_S$ 的物种数不足（如 < 12 种）导致跨物种 $N_e$ 检验功效不足，或加入 `contig N50` 与 `HMM-Flagger` 协变量后 $N_e$ 效应消失，则不硬推 $N_e$ 假说，改以「少数 *Gypsy* 亚家族爆发驱动基因组大小方差 + 跨属清除速率异质性 + 组装连续性对 `solo:intact` 的技术伪影审计」作为核心结论。

## 4. Paper skeleton

- **Working title**: Age-Stratified Birth-and-Removal Modelling of Transposable Elements Across 250+ Vitaceae Genomes
- **Abstract beats**:
  - **Background**：转座元件（TE）占葡萄科基因组的 40%–70%，但跨属与跨物种基因组大小变异究竟由少数亚家族近期爆发驱动，还是由清除效率差异驱动，仍缺乏控制技术伪影的模型检验。
  - **Gap**：现有研究（含 Wang 2026）对单组装独立运行自动注释并做描述性汇总，存在文库口径不一、CDS 误标、未控 N50 连续性，且直接比较 `solo:intact` 比率易混淆近期爆发与清除速率。
  - **Method**：先在 12 份代表组装上联合 `EDTA`/`panHiTE`/`EarlGrey` 精修去 CDS 污染的统一文库 `Vitaceae_TElib_v1`，再用一致口径注释 250+ 份主组装；结合同基因型重发布技术方差底线，构建按 LTR 年龄分层的 PGLS 出生—清除模型，并严格剔除杂交种后在有 $\pi_S$ 支撑的纯种上检验 $N_e$ 假说。
  - **Main results**：(1) `Vitaceae_TElib_v1` 将 CDS 误标压至 < 1%（BUSCO 核心 0%），消除跨组装注释噪声；(2) 年龄分层模型拆解出少数活跃 *Gypsy* 亚家族爆发与背景 solo-LTR 清除各自对基因组大小方差的贡献，并量化组装 N50 伪影占比；(3) 纳入 *Nekemias* 与 5 种 *Tetrastigma* 大基因组外类群后，刻画跨属大基因组扩张的亚家族机制，并检验纯种 $N_e$ 与栽培/野生清除速率偏移。
  - **Significance**：提供葡萄科首个跨属统一精修 TE 文库，并将植物 TE 比较推进到控制爆发—清除耦合与组装连续性的定量模型。
- **Main figures (F1–F4)**:
  - **F1**：统一文库 `Vitaceae_TElib_v1` 基准与去污效果（课题 `25` 核心）。面板：A) `EDTA` vs `panHiTE` vs `EarlGrey` vs 精修文库在 `P2_pilot_12` 上的完整 LTR 召回率与未知类占比；B) 205 份配对 CDS 与单拷贝 BUSCO 误标率降幅；C) 经典元件（`Gret1`/`VINE1`/`Tvv1`）边界完整性验证。
  - **F2**：250+ 主组装系统发育树、统一 TE 景观与同基因型技术方差底线。面板：A) 单拷贝直系同源物种树 + 并列 TE 组成堆叠图；B) 同基因型重发布对（`29`）上 N50 差异导致的 `solo:intact` 与完整 LTR 技术方差阴性对照；C) *Vitis* / *Muscadinia* / *Nekemias* / *Tetrastigma* 基因组大小与 TE 增量关系。
  - **F3**：年龄分层 LTR 出生—清除动力学。面板：A) 代表物种 *Gypsy* vs *Copia* 的 5'-3' LTR 分化度 $K$ 分布与指数衰减清除率 $\lambda$ 拟合（展示如何解耦近期爆发与清除速率）；B) 驱动基因组大小变异的 Top 10 活跃亚家族热图；C) 不同重组率区间的 solo-LTR 清除效率梯度。
  - **F4**：PGLS 模型检验与基因组大小方差拆解。面板：A) 仅限非杂交纯种、控制 N50 与系统发育后，清除率 $\lambda$ 与长期 $N_e$ 代理（$\pi_S$ / PSMC）的 PGLS 偏回归及留一属交叉验证；B) 基因组大小方差 $R^2$ 拆解（亚家族爆发 vs 清除率 vs 组装 N50）；C) 栽培克隆谱系 vs 野生异交谱系近期插入负荷对比。
- **Supplementary figures / tables**:
  - **Table S1**：现有 18 份 T1 TE 注释的 CDS 假阳性污染审计表（`existing_18_te_audit.tsv`）。
  - **Table S2**：`Vitaceae_TElib_v1.fa` 家族谱系元数据表（超家族、结构域、长度、`clade` 标志、sha256）。
  - **Table S3**：250+ 份组装的完整 LTR 数、solo-LTR 数、年龄分层清除率 $\lambda$、N50 与 $N_e$ 代理（标注是否纯种/杂交）汇总表。
  - **Table S4**：PGLS 全模型与敏感性分析（含/不含 T3 *Tetrastigma*、仅用 $\pi_S$ vs 含纯种 $H$、含/不含 N50 协变量）。
  - **Figure S1**：外类群特异 LTR 家族（*Tetrastigma*/*Nekemias*）增量 `panHiTE` 补全效果。
  - **Figure S2**：纯种 vs 杂交种上 `GenomeScope2` 杂合度 $H$ 与 $\pi_S$ 关系对比（展示为何杂交种必须剔除出 $H$ 代理）。
- **Results section outline**:
  1. *Benchmarking and curation of a CDS-free Vitaceae TE library*：现有自动注释误标了多少真实基因？统一精修文库能把噪声降到多低？
  2. *Assembly continuity floor versus true TE variation across 250+ genomes*：以同基因型重发布对为技术底线，葡萄科跨属 TE 含量与基因组大小的真实格局是什么？
  3. *Decoupling recent LTR bursts from background solo-LTR removal*：用年龄分层衰减模型剥离近期爆发峰后，各属的真实 LTR 清除速率如何？
  4. *Phylogenetic modelling of genome size variance and Ne effects*：在严格剔除杂交种并控制 N50 后，爆发、清除与 $N_e$ 各自解释多大比例的演化变异？
- **Discussion points**:
  1. 泛基因组 TE 比较必须用「统一精修文库 + `RepeatMasker`」替代「各组装独立跑 `EDTA`」。
  2. 方法论纠偏：裸用全局 `solo:intact` 会把近期爆发错当成清除失效，且种间杂交会让单样本杂合度 $H$ 完全丧失 $N_e$ 代理意义。
  3. 与 Wang 2026（描述性 29 份基因组 TE 景观）的本质差异：从含量描述推进到解耦爆发与清除的定量演化模型。
  4. 局限：部分野生种缺重测序群体数据导致纯种 $\pi_S$ 样本量有限；*Tetrastigma* 5 份新组装为 contig 级，仅作基因组大小与敏感性对照。

## 5. AI-executable task list

| Task ID | 输入路径 / 登录号 | 命令级工具 | 产出文件名 | 成功判据 | 失败则停 / 换路 |
|---|---|---|---|---|---|
| `P25-T1` | 规则 D 已有 18 份 T1 TE 注释 + 205 份配对 GFF CDS | `bedtools intersect`, Python 审计脚本（参考 `qa08_te_overlap.py` 逻辑） | `existing_18_te_audit.tsv` | 量化每份现有注释的 CDS 重叠率与单拷贝 BUSCO 误标率 | 若配对 GFF 坐标失配，按 FASTA md5 校验跳过失配对 |
| `P25-T2` | `28` 冻结的 `P2_pilot_12.list`（强制覆盖欧亚栽培、东亚野生、北美野生、*Muscadinia*、*Nekemias* 五大分支） | `EDTA.pl`, `panHiTE`, `earlGrey`, `TEsorter`, `RepeatClassifier`, `cd-hit-est` (80-80-80), 残余未掩膜区 `LTR_retriever` 漏检审计 | `p2_benchmark_report.md`, `Vitaceae_TElib_v1.fa`, `clade_ascertainment_audit.tsv`, `SHA256SUMS` | BUSCO 单拷贝 CDS 重叠 = 0%，总 CDS 假阳性 < 1%，经典元件召回 ≥ 90%，各主要分支残余完整 LTR 漏检率 < 2% | 若某分支漏检率 ≥ 2%，补跑该分支增量 `panHiTE` 并标 `clade` 来源；`Unknown` > 15% 则未知类单列附录 |
| `P27-T1` | `28` 冻结的 `P3_vitis_pure` + `P4_vitaceae_all`（含 `PRJNA1139400`, `PRJNA1274135`, `PRJNA784320`, `PRJNA1255605`）+ `Vitaceae_TElib_v1.fa` | `RepeatMasker -lib`, `OrthoFinder`, `iqtree2`, `vcftools`/`pixy` ($\pi_S$), `GenomeScope2`（仅纯种校验） | `vitaceae_species_tree.nwk`, `ne_proxies_pure_only.tsv`, `rm_out/*.out.gz` | 全量 T1/T2 组装注释完成；物种树核心分支支持率 ≥ 95%；杂交种明确剔除出 $N_e$ 建模表 | 若具备有效 $\pi_S$ 的纯种 < 12 个，降低 $N_e$ 主张权重，聚焦爆发 vs 清除方差拆解 |
| `P27-T2` | `rm_out/*.out.gz` + 完整 LTR 序列 + `29` 同基因型对 | Python（参考 `01_ltr_insertion_age.py`，剔除跨物种共享 $K<0.005$ 基因转换伪影）+ `mafft` + R `phylolm`/`caper`（跨属 PGLS 每种仅取 1 份代表组装；栽培克隆 vs 野生在 *V. vinifera* 种内单独检验） | `ltr_age_and_removal_rate.tsv`, `pgls_model_results.tsv` | 同基因型技术方差量化完成；跨属 PGLS 无同种多品种伪重复；残差诊断与留一属交叉验证通过 | 若加 N50 与 `HMM-Flagger` 协变量后生物学效应归零，停止演化叙事，切换技术警示稿 |

## 6. Data & methods already locked

- **核心组装与外类群（已实核）**：`28` 规则 D v2（250+ 主组装）；*Nekemias* (`PRJNA1139400`, Han 2025, `doi:10.1093/hr/uhaf307`, PMID `41768899`; Yao 2025, `doi:10.3389/fpls.2025.1580779`, PMID `40860744`)；5 种 *Tetrastigma* (`PRJNA1255605`, ENA 实测 5 份组装, Burger 2026, `doi:10.64898/2026.12.09.772619`)；*V. piasezkii* T2T (`PRJNA1274135/1274137`)；*V. zhejiang-adstricta* (`PRJNA784320`)；8 份 *V. amurensis* (`PRJNA1272278-1272285`)。
- **划界与工具参照**：Wang 2026 (`doi:10.1038/s41477-026-02442-1`)；`EDTA` (Ou 2019, `doi:10.1186/s13059-019-1905-y`)；`panHiTE` (Hu 2025/2026, `doi:10.1016/j.xplc.2025.101669` / `doi:10.1186/s13100-026-00405-z`)；Ou 2024 (`doi:10.1101/gr.278131.123`)。

## 7. Handoff to existing Jason repos

- **`TE-Lib`**：`Vitaceae_TElib_v1.fa` 与精修/年龄分层脚本的核心归宿仓（生产锁定上游 `RepeatMasker`/`TEsorter` 版本）。
- **`gene-structure-annotation`**：复用 `qa08_te_overlap.py` 逻辑作 CDS 去污门控，反向提供可信软掩膜文库。
- **`paper-viz`**：复用系统发育树 + 堆叠柱图模板绘制 F2/F4。

## 8. Known risks and open objections

- **葡萄属频繁种间渗入（~14%）对物种树与 $N_e$ 估计的潜在干扰**：即使剔除明确 F1 杂交种，历史渗入仍可能轻微抬高部分野生种的 $\pi_S$；因此 PGLS 必须用物种树主干拓扑与基因树一致性做敏感性检验。
- **LTR 插入年龄定年的突变率不确定性与基因转换年轻化伪影**：葡萄科跨属世代时间差异大，因此主建模全部采用**无量纲分化度 $K$** 而非绝对百万年；同时 5'-3' LTR 间异位基因转换会把古老插入重新同质化为 $K \approx 0$，因此在 `P27-T2` 中对多物种共线性共享却 $K < 0.005$ 的 LTR 位点单列标注并剔除出近期爆发计数。
- **远缘外类群（*Tetrastigma*）为 contig 级组装**：碎片化组装天然截断长完整 LTR，可能导致完整 LTR 低估；因此 5 份 *Tetrastigma* 仅用于基因组大小对照与敏感性分析，不参与主清除率回归。