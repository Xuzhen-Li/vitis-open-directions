# 课题 14：栽培葡萄图泛基因组 TE 插入多态与等位特异表观后果（可投稿规格）

- **状态**：PARTIAL_OVERLAP_REFRAME（Tier 1 旗舰；与 Cochetel 2025 *Genome Biol* `doi:10.1186/s13059-025-03858-2` 及 Callipo 2026 *Genome Biol* `doi:10.1186/s13059-026-04184-x` 明确划界——Cochetel 2025 刻画三口之家整体分相甲基化、Callipo 2026 刻画克隆体细胞甲基化演化，本课题以「单个杂合多态 TE 插入位点」为单位，对比同坐标插入等位 vs 空位等位的甲基化扩散与近端基因 ASE，并拥有 `PRJDB18670/18718/18719` 独立湿实验扩增子真值集）
- **定位**：植物表观与转座子群体基因组学原创研究论文
- **跨物种参照**：Domínguez et al. 2020 (*Nat Commun*, `doi:10.1038/s41467-020-17874-2`, 602 份番茄 TE 插入多态、群体频谱与表达调控)

---

## 1. One-sentence claim

Graph-based TE genotyping (`GraffiTE v1.1`) validated against 72 paired long/short-read genomes and independent `VINE1`/`Gret1`/`Tvv1` amplicon datasets resolves polymorphic intact LTRs versus solo-LTRs and tests within-individual, same-locus allele-specific CHG/CHH methylation spreading and cis-regulatory expression shifts in heterozygous cultivated grapevines.

## 2. Scientific domain & positioning

- **Plant genomics / Epigenomics & evolutionary genomics**（植物表观与转座子群体基因组学原创研究）。

## 3. Expected results

- **若成立（Positive outcome）**：
  1. 复用 `25` 的 `Vitaceae_TElib_v1.fa` 与 20+ 栽培分相 T1 组装运行 `GraffiTE v1.1` 构建 TE 变异图，在 `PRJNA1021789` 实测 72 对配对长短读长上达到 F1 ≥ 0.85（对标 Goubert 2026 `GraffiTE` 基准表现，按超家族与 intact vs solo-LTR 分层报告），并在实测可下载的独立湿实验扩增子集 `PRJDB18670` (`VINE1`, 24 runs) / `PRJDB18718` (`Gret1`, 24 runs) / `PRJDB18719` (`Tvv1`, 24 runs) 上完成家族与位点验证。
  2. **区分「插入后甲基化扩散」与「插入位点背景偏好」**：使用两套已实测可下载的主力配对 WGBS+RNA-seq 数据集——**`PRJNA1244791`**（实测 182 runs / 57 samples，含 Cabernet Sauvignon 三口之家 `Bisulfite-Seq + RNA-Seq + PacBio WGS`，对应 Cochetel 2025）与 **`GSE279794/GSE279795`**（Kong 2025, 14 份 WGBS + 11 份 RNA-seq）——采用双单倍型分相比对，**在同一杂合个体的同一基因组坐标**上比较插入等位 vs 空位等位在侧翼 ±2 kb 的 CG/CHG/CHH 甲基化差值，并以同单倍型邻近无 TE 位点基底差值及等长非 TE Indel 作为双重阴性对照，预期插入等位 CHH/CHG 显著高于空位等位（配对 Wilcoxon $p < 10^{-4}$ 且效应量显著高于 Indel 对照）。
  3. 不同 TE 状态（年轻完整 *Gypsy* vs *Copia* vs solo-LTR）展现出清晰的甲基化扩散半径梯度（完整 LTR > solo-LTR），并在启动子 ±2 kb 杂合插入处关联近端基因等位特异表达（ASE）偏移。
- **若否定（Negative / fallback outcome）**：
  1. 若 `GraffiTE` 短读长图分型在高杂合区 F1 < 0.70，立即止损收窄：放弃千人短读长群体扩展，直接基于 72 份长读长组装 + `PRJNA1244791` & `GSE279794/279795` 发表「长读长分辨的杂合 TE 插入等位特异表观与转录后果」。
  2. 注意：原列 `PRJNA1332388`（马瑟兰）于 2026-12-31 实测 ENA/NCBI 均为 0 runs，已移出主力队列，本课题完全不依赖 `PRJNA1332388`。

## 4. Paper skeleton

- **Working title**: Graph-Genotyped Transposable Element Insertion Polymorphisms and Within-Locus Allele-Specific Methylation Spreading in Cultivated Grapevine
- **Abstract beats**:
  - **Background**：转座子插入多态（TIP）是植物顺式调控变异的关键来源（如经典的 `Gret1` 果皮色突变），但栽培葡萄全基因组尺度的多态 TE 插入及其在单个位点上的表观扩散效应尚未系统量化。
  - **Gap**：线性参考比对既漏检多态 TE 插入，也制造虚假侧翼甲基化差；而现有葡萄分相表观图（Cochetel 2025）与克隆甲基化图（Callipo 2026）均未以单个杂合 TE 插入位点为单位拆解插入 vs 空位等位的因果扩散效应。
  - **Method**：用 20+ 栽培 T1 组装与统一 TE 文库构建 `GraffiTE v1.1` 变异图，经 72 对长短读长与 72 runs `VINE1`/`Gret1`/`Tvv1` 湿实验扩增子双路验证后在 `08` 去克隆群体分型；在 `PRJNA1244791` 与 `GSE279794/279795` 上以双单倍型分相比对检验同坐标插入 vs 空位等位的甲基化扩散与 ASE。
  - **Main results**：(1) 产出双路真值验证的栽培葡萄多态 TE 插入图谱，精确区分完整 LTR 与 solo-LTR；(2) 以等长非 TE Indel 和单倍型基底差值为双阴性对照，证明杂合 TE 插入诱发局部 CHG/CHH 甲基化向侧翼扩散，且完整 *Gypsy* 扩散半径显著大于 solo-LTR；(3) 识别启动子 ±2 kb 杂合 TE 插入关联的近端基因 ASE 偏移并检验其群体频谱纯化选择。
  - **Significance**：把葡萄 TE 功能研究从单个经典位点推进到全基因组图分型与单倍型位点级表观框架。
- **Main figures (F1–F4)**:
  - **F1**：`GraffiTE v1.1` TE 变异图与双路真值验证。面板：A) 20+ 栽培 T1 组装中完整 LTR vs solo-LTR vs TIR/Helitron 多态插入构成；B) `PRJNA1021789` 72 对长短读长精确率/召回率/F1（按超家族与状态分层）；C) `PRJDB18670/18718/18719` (`VINE1`/`Gret1`/`Tvv1`) 湿实验扩增子验证。
  - **F2**：栽培葡萄群体 TE 插入频谱与纯化选择。面板：A) 基因内、启动子 ±2 kb 与基因间区 TE 插入 SFS 对比同义/非同义 SNP；B) 完整 LTR vs solo-LTR 频率与年龄分布；C) 品种群间高分化 TE 插入位点。
  - **F3**：同坐标杂合「插入等位 vs 空位等位」的甲基化扩散图谱。面板：A) 双单倍型分相比对示意及双重阴性对照（等长非 TE Indel + 同单倍型邻近无 TE 基底差值）；B) 距 TE 边界 ±2 kb 的 CG/CHG/CHH 甲基化差值曲线；C) 年轻完整 *Gypsy*、*Copia*、TIR 与 solo-LTR 的扩散半径梯度。
  - **F4**：杂合 TE 插入关联的近端基因等位特异表达（ASE）。面板：A) 启动子 ±2 kb 杂合 TE 插入基因的 ASE 偏斜比例 vs 无插入匹配基因对照；B) 甲基化扩散距离与近端基因表达方向的相关性；C) 2–3 个在 `PRJNA1244791` 与 `GSE279794/279795` 复现的代表性位点轨道图。
- **Supplementary figures / tables**:
  - **Table S1**：`te_genotyping_benchmark.tsv`（72 对长短读长 + 3 组扩增子验证明细）。
  - **Table S2**：栽培葡萄多态 TE 插入目录（超家族、intact/solo 状态、频率、最近邻基因）。
  - **Table S3**：`te_allele_specific_epigenetics.tsv`（全部杂合位点 ±2 kb 甲基化差值、双阴性对照校正值、配对 Wilcoxon p 值与近端基因 ASE）。
  - **Figure S1**：线性参考比对 vs 双单倍型分相比对在 TE 侧翼甲基化估计上的偏倚对比。
  - **Figure S2**：`PRJNA1244791`（三口之家）与 `GSE279794/279795`（浆果发育）两套独立数据集间的方向一致性复现。
- **Results section outline**:
  1. *Graph-based TE insertion discovery and dual validation*：`GraffiTE v1.1` 在高杂合葡萄上的分型精度如何？湿实验扩增子验证结果如何？
  2. *Population frequency spectra and purifying selection on intact versus solo-LTR insertions*：完整 LTR 与 solo-LTR 在基因周边受到怎样不同强度的纯化选择？
  3. *Within-locus allele-specific DNA methylation spreading from heterozygous TE insertions*：控制插入位点背景偏好、单倍型基底差与等长 Indel 比对偏倚后，插入等位究竟把 CHG/CHH 甲基化扩散了多远？
  4. *Cis-regulatory expression shifts associated with polymorphic TE insertions*：哪些多态 TE 插入伴随甲基化扩散显著改变近端基因的等位特异表达？
- **Discussion points**:
  1. 双单倍型分相比对与双重阴性对照（等长非 TE Indel + 同单倍型邻近基底差）是排除「比对偏倚」与「插入位点偏好」的关键。
  2. 完整 LTR 经重组转为 solo-LTR 后甲基化扩散大幅收窄，提示 solo-LTR 化同时起到顺式表观缓冲作用。
  3. 与 Cochetel 2025（整体分相甲基化）和 Callipo 2026（克隆体细胞甲基化）的互补关系。
  4. 局限：两套实测可下载主力 WGBS+RNA-seq 仍集中于少数栽培品种，且缺少同组织 24-nt sRNA-seq 无法直接验证 RdDM 因果通路。

## 5. AI-executable task list

| Task ID | 输入路径 / 登录号 | 命令级工具 | 产出文件名 | 成功判据 | 失败则停 / 换路 |
|---|---|---|---|---|---|
| `P14-T1` | `25` 冻结的 `Vitaceae_TElib_v1.fa` + `28` 中经克隆去重（每品种最多 1 份代表双单倍型）的 20+ 栽培分相 T1 组装 + `PN40024.v5` | `GraffiTE v1.1` (Nextflow/Singularity), `vg` / `PanGenie` | `te_variation_graph.vcf.gz`, `te_pav_graph_genotypes.vcf.gz` | 建图输入无克隆冗余；变异图明确区分 intact LTR vs solo-LTR；完成 `08` 去克隆面板分型 | 全图内存超限则按染色体分图构建 |
| `P14-T2` | `te_pav_graph_genotypes.vcf.gz` + `PRJNA1021789` 实测 72 对 + `PRJDB18670/18718/18719` (各 24 runs) | `minimap2`, `bcftools stats`, Python 基准脚本 | `te_genotyping_benchmark.tsv` | 72 对个体配对 F1 ≥ 0.85；扩增子集用于独立位点坐标与家族召回率验证（不强求与 WGS 逐株同名配对） | 若 F1 < 0.70，停止短读长群体扩展，收窄为 72 份长读长组装表观分析 |
| `P14-T3` | 实测可下载主力 WGBS：`PRJNA1244791` (Bisulfite-Seq + PacBio 分相) 与 `GSE279794` (n=14 WGBS)（排除零读长 `PRJNA1332388`） | `bwa-meth` / `Bismark`, `MethylDackel`, `bedtools`, Python 基因型内组织聚合 + 按染色体分块 block-bootstrap 双阴性对照脚本 | `te_allele_specific_methylation.tsv`, `indel_and_baseline_neg_ctrl.tsv` | 主检验单位严格为单个杂合 TE 位点（每个基因型先聚合重复组织，不跨组织虚增 n）；插入等位 CHH/CHG 显著高于空位等位（block-bootstrap $p < 10^{-4}$）且超双阴性对照 | 若 'Wink' 缺自身分相组装，用样本特异 SNP/TE 掩膜建伪双单倍型并单独标敏感性 |
| `P14-T4` | 实测可下载配对 RNA-seq：`PRJNA1244791` (RNA-Seq) + `GSE279795` (n=11) + `te_allele_specific_methylation.tsv` | `STAR` (WASP 模式), `samtools`, Python ASE 联合模型脚本 | `te_allele_specific_epigenetics.tsv` | 完成插入状态 × 甲基化扩散距离 × 近端基因 ASE 联合检验及两套数据集方向复现 | 若杂合 SNP 覆盖基因数偏少，补充实测 72 份 `PRJEB107006` RNA-seq |

## 6. Data & methods already locked

- **核心图分型与双路真值（均已 2026-12-31 ENA 实核）**：`PRJNA1021789` (实测 72 对)；湿实验扩增子 `PRJDB18670` (24 runs, `VINE1`)、`PRJDB18718` (24 runs, `Gret1`)、`PRJDB18719` (24 runs, `Tvv1`)；辅助 `PRJEB106155`、`PRJEB100755`、`PRJNA1089859`。
- **实测可下载表观与转录组主力**：`PRJNA1244791`（实测 182 runs / 57 samples，含 `Bisulfite-Seq + RNA-Seq + PacBio WGS`，对应 Cochetel 2025 `doi:10.1186/s13059-025-03858-2`, PMID `41250217`）；`GSE279794` (gds=16, 14 WGBS) & `GSE279795` (gds=13, 11 RNA-seq, Kong 2025 `doi:10.1093/hr/uhaf238`, PMID `41362890`)；`PRJEB107006` (72 RNA-seq)。
- **已降级 `[待确认]`**：`PRJNA1332388`（马瑟兰）2026-12-31 实测 ENA/NCBI 均为 0 runs，不计入必选输入。
- **划界与参照文献**：Callipo 2026 (*Genome Biol*, `doi:10.1186/s13059-026-04184-x`)；Domínguez 2020 (`doi:10.1038/s41467-020-17874-2`)；`GraffiTE v1.1` 基线见 `docs/SOURCES_CHECKED_20261228.tsv`。

## 7. Handoff to existing Jason repos

- **`TE-Lib`**：直接复用 `25` 冻结的 `Vitaceae_TElib_v1.fa` 与 intact/solo-LTR 口径。
- **`vitis-pangenome`**：遵循图构建文档规范，生产直接锁定上游 `GraffiTE v1.1` 版本。
- **`paper-viz`**：复用甲基化扩散曲线、火山图与多轨道案例图模板。

## 8. Known risks and open objections

- **两单倍型间固有顺式背景差异无法 100% 消除**：即使在同一杂合个体的同一位点做插入 vs 空位配对比较，葡萄两单倍型分化度高达 1%–2%，邻近 SNP/SV 也可能影响局部甲基化；本规格用「同单倍型邻近无 TE 基底差值」和「等长非 TE Indel 对照」做双重扣除，但仍须在讨论中明确其为观察性自然实验而非转基因插入实验。
- **扩增子真值集仅覆盖 3 个经典逆转座子家族（`VINE1`/`Gret1`/`Tvv1`）**：对 DNA 转座子（TIR/Helitron）的验证仍主要依赖 72 对配对长短读长。
- **缺少同组织 24-nt sRNA-seq**：无法直接证明甲基化扩散由 RdDM 介导，讨论中仅作机制假说而不作直接结论。