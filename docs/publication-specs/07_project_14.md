# 课题 14：栽培葡萄图泛基因组 TE 插入多态与等位特异表观后果（可投稿规格）

- **状态**：PARTIAL_OVERLAP_REFRAME（Tier 1 旗舰；与 Cochetel 2025 整体分相甲基化明确划界——本课题以「单个杂合 TE 插入位点」为单位，对比同位点插入等位 vs 非插入等位的甲基化扩散与近端基因 ASE，并拥有 `PRJDB18670/18718/18719` 独立湿实验扩增子真值集）
- **投稿定位**：植物表观与转座子群体基因组学原创研究论文
- **跨物种参照**：Domínguez et al. 2020 (*Nat Commun*, `doi:10.1038/s41467-020-17874-2`, 602 份番茄 TE 插入多态、群体频谱与农艺性状/表达调控)

---

## 1. One-sentence claim

Graph-based TE genotyping (`GraffiTE v1.1`) validated against 72 paired long/short-read genomes and independent `VINE1`/`Gret1`/`Tvv1` amplicon datasets reveals how polymorphic TE insertions—resolved into intact LTRs versus solo-LTRs—drive allele-specific CHG/CHH methylation spreading and cis-regulatory expression shifts in heterozygous cultivated grapevines.

## 2. Paper type

- Original research article, plant epigenomics and evolutionary genomics（原创研究论文，植物表观基因组学与演化基因组学）。

## 3. Expected results

- **若成立（Positive outcome）**：
  1. 复用 `25` 的 `Vitaceae_TElib_v1.fa` 与 20+ 栽培 T1 组装运行 `GraffiTE v1.1` 构建 TE 变异图，在 `PRJNA1021789` 72 对长短读长上达到 F1 ≥ 0.85，且在独立湿实验扩增子集 `PRJDB18670` (`VINE1`) / `PRJDB18718` (`Gret1`) / `PRJDB18719` (`Tvv1`) 上验证一致，同时严格区分完整 LTR 插入与 solo-LTR。
  2. 在杂合携带 TE 插入的个体内，整合 Cochetel 2025（Cabernet Sauvignon 三口之家分相甲基化）、Kong 2025（`GSE279794/279795` 浆果 WGBS+RNA-seq）与 `PRJNA1332388`（马瑟兰 WGBS+RNA-seq），采用双单倍型分相比对排除线性参考比对偏倚后，杂合插入等位侧翼 ±2 kb 的 CHH/CHG 甲基化显著高于同位点非插入等位（配对 Wilcoxon $p < 10^{-4}$），且显著超过等长非 TE Indel 阴性对照。
  3. 不同 TE 超家族与状态（年轻完整 *Gypsy* vs *Copia* vs solo-LTR）展现出清晰的甲基化扩散半径梯度与近端基因等位特异表达（ASE）抑制/激活方向差异。
- **若否定（Negative / fallback outcome）**：
  1. 若 `GraffiTE` 短读长图分型在高杂合区复杂度失控导致 F1 < 0.70，立即止损收窄：放弃千人短读长群体扩展，直接基于 72 份长读长组装 + 3 套配对 WGBS/RNA-seq 发表「长读长分辨的杂合 TE 插入等位特异表观与转录后果」。
  2. 若扩增子验证集样本与 `08` 面板品种重叠不足，则用扩增子集直接验证 `VINE1`/`Gret1`/`Tvv1` 插入位点坐标与家族特异性，不强求逐株同名配对。

## 4. Paper skeleton

- **Working title**: Graph-Genotyped Transposable Element Insertion Polymorphisms Drive Allele-Specific Methylation Spreading and Cis-Regulatory Divergence in Cultivated Grapevine
- **Abstract beats**:
  - **Background**：转座子插入多态（TIP）是植物顺式调控变异的重要来源，经典葡萄果皮色变异正源于 `Gret1` 逆转座子插入，但栽培葡萄全基因组尺度的多态 TE 插入频谱及其等位特异表观后果仍未系统解析。
  - **Gap**：短读长在线性参考上既漏检大片段 TE 插入，也会因比对偏倚制造虚假的甲基化差异；现有葡萄分相表观图（Cochetel 2025）描述了整体单倍型甲基化，但未按单个 TE 插入位点拆解插入 vs 非插入等位的因果效应。
  - **Method**：基于 20+ 栽培 T1 组装与统一 TE 文库构建 `GraffiTE v1.1` TE 变异图，经 72 对长短读长与 `VINE1`/`Gret1`/`Tvv1` 湿实验扩增子双路验证后在 `08` 去克隆群体分型，并利用三套分相 WGBS+RNA-seq 对比杂合位点插入与非插入等位的甲基化扩散和 ASE。
  - **Main results**：(1) 构建经双路真值验证的栽培葡萄 TE 插入多态图谱，精确区分完整 LTR 与 solo-LTR；(2) 在排除等长普通 Indel 比对偏倚后，证明杂合 TE 插入在侧翼 ±2 kb 诱发显著的等位特异 CHG/CHH 甲基化扩散，且年轻完整 *Gypsy* 扩散半径显著大于 solo-LTR；(3) 识别出一批由多态 TE 插入驱动近端基因等位特异表达的顺式调控位点，并在驯化/品种分化群体中量化其频谱约束。
  - **Significance**：把葡萄 TE 研究从单基因经典案例（`Gret1`）拓展至全基因组图分型与单倍型表观因果框架。
- **Main figures (F1–F4)**:
  - **F1**：`GraffiTE v1.1` TE 变异图构建与双路验证基准。面板：A) 20+ 栽培 T1 组装中完整 LTR vs solo-LTR vs TIR/Helitron 多态插入组成；B) 在 `PRJNA1021789` 72 对长短读长上的精确率/召回率/F1（按超家族与长度分层）；C) 在 `PRJDB18670/18718/18719` (`VINE1`/`Gret1`/`Tvv1`) 湿实验扩增子上的独立验证。
  - **F2**：栽培葡萄群体 TE 插入频谱与纯化选择。面板：A) TE 插入位点频率谱（SFS）对比同义/非同义 SNP（区分基因内、启动子 ±2 kb、基因间区）；B) 完整 LTR vs solo-LTR 的等位频率与估算年龄分布；C) 栽培 vs 野生及品种群间高分化 TE 插入位点。
  - **F3**：杂合位点「插入等位 vs 非插入等位」的甲基化扩散图谱。面板：A) 双单倍型分相比对设计示意及等长非 TE Indel 阴性对照（零假性甲基化差）；B) 距 TE 边界 ±2 kb 的 CG/CHG/CHH 甲基化差值曲线（插入等位 − 非插入等位）；C) 年轻完整 *Gypsy*、*Copia*、TIR 与 solo-LTR 的扩散半径与强度梯度对比。
  - **F4**：多态 TE 插入驱动近端基因等位特异表达（ASE）。面板：A) 携带启动子 ±2 kb 杂合 TE 插入的基因 ASE 偏斜比例 vs 无插入匹配基因对照；B) 甲基化扩散距离与近端基因表达下调/上调的相关性；C) 2–3 个浆果发育相关代表性位点（在 `GSE279794/279795` 与马瑟兰 `PRJNA1332388` 中跨品种复现）的基因组轨道图。
- **Supplementary figures / tables**:
  - **Table S1**：`te_genotyping_benchmark.tsv`（72 对长短读长与 3 组扩增子验证明细）。
  - **Table S2**：栽培葡萄群体多态 TE 插入目录（超家族、完整/solo 状态、频率、最近邻基因）。
  - **Table S3**：`te_allele_specific_epigenetics.tsv`（全部杂合 TE 插入位点的 ±2 kb CG/CHG/CHH 差值、配对 Wilcoxon p 值与近端基因 ASE）。
  - **Figure S1**：线性参考比对 vs 双单倍型分相比对在 TE 侧翼甲基化估计上的偏倚对比。
  - **Figure S2**：三套独立 WGBS 数据集（Cochetel 2025 / Kong 2025 / `PRJNA1332388`）间的方向一致性复现图。
- **Results section outline**:
  1. *Graph-based TE insertion discovery and dual validation*：`GraffiTE v1.1` 在高杂合葡萄上的分型有多可靠？扩增子湿实验验证结果如何？
  2. *Population frequency spectra and purifying selection on intact versus solo-LTR insertions*：完整插入和 solo-LTR 在基因周边受到怎样不同强度的纯化选择？
  3. *Allele-specific DNA methylation spreading from heterozygous TE insertions*：控制比对偏倚和等长 Indel 对照后，插入等位究竟把 CHG/CHH 甲基化扩散了多远？
  4. *Cis-regulatory effects on allele-specific gene expression across berry tissues*：哪些 TE 插入通过甲基化扩散改变了近端基因的等位特异表达，并在多个品种中复现？
- **Discussion points**:
  1. 线性参考比对在杂合 TE 表观分析中的系统性陷阱，以及双单倍型/图比对的必要性（吸收 Cochetel 2025 教训并前进一步）。
  2. 完整 LTR 经重组变成 solo-LTR 后甲基化扩散大幅收窄，提示 solo-LTR 化既是基因组瘦身机制也是顺式表观缓冲机制。
  3. 与 `PRJDB18670/18718/18719` 扩增子验证结合，打通「计算图分型—湿实验验证—表观功能」闭环。
  4. 局限：公开配对 WGBS+RNA-seq 仍集中在少数栽培品种与浆果组织，且多数缺少同组织 24-nt sRNA-seq，RdDM 通路机制需在后续补齐 sRNA 数据验证。

## 5. AI-executable task list

| Task ID | 输入路径 / 登录号 | 命令级工具 | 产出文件名 | 成功判据 | 失败则停 / 换路 |
|---|---|---|---|---|---|
| `P14-T1` | `25` 冻结的 `Vitaceae_TElib_v1.fa` + `28` 中 20+ 栽培 T1 组装 + `PN40024.v5` | `GraffiTE v1.1` (Nextflow/Singularity), `vg` / `PanGenie` | `te_variation_graph.vcf.gz`, `te_pav_graph_genotypes.vcf.gz` | 变异图成功构建并明确标注 intact LTR vs solo-LTR；在 `08` 去克隆面板完成分型 | 若全图分型内存超限则按染色体分图构建 |
| `P14-T2` | `te_pav_graph_genotypes.vcf.gz` + `PRJNA1021789` 72 对长短读长 + `PRJDB18670`, `PRJDB18718`, `PRJDB18719` | Python 基准脚本, `minimap2`, `bcftools stats` | `te_genotyping_benchmark.tsv` | 72 对长短读长 F1 ≥ 0.85；`VINE1`/`Gret1`/`Tvv1` 扩增子位点验证一致 | 若 F1 < 0.70，停止短读长群体扩展，收窄为 72 份长读长组装表观分析 |
| `P14-T3` | Cochetel 2025 分相甲基化数据 + `GSE279794` (WGBS) + `PRJNA1332388` (马瑟兰 WGBS) + 对应双单倍型参考 | `bwa-meth` / `Bismark`, `MethylDackel`, `bedtools`, Python 分相甲基化差分脚本 | `te_allele_specific_methylation.tsv`, `indel_negative_control_meth.tsv` | 杂合 TE 插入侧翼 CHH/CHG 显著高于非插入等位（配对 Wilcoxon $p < 10^{-4}$）；等长非 TE Indel 对照无系统偏倚 | 若某数据集缺乏对应品种分相组装，改用 `PN40024.v5` + 样本特异 SNP/TE 掩膜伪双单倍型并在敏感性中标注 |
| `P14-T4` | `GSE279795` (RNA-seq) + `PRJNA1332388` (RNA-seq) + `te_allele_specific_methylation.tsv` | `STAR` (WASP 模式), `samtools`, Python ASE 联合检验脚本 | `te_allele_specific_epigenetics.tsv` | 完成插入状态 × 甲基化扩散距离 × 近端基因 ASE 联合模型及跨品种复现检验 | 若 RNA-seq 杂合 SNP 覆盖基因数偏少，补充 `PRJEB107006` 等高深度分相转录组 |

## 6. Data & methods already locked

- **核心图分型与真值**：`PRJNA1021789` (72 对)；独立湿实验扩增子 `PRJDB18670` (`VINE1`)、`PRJDB18718` (`Gret1`)、`PRJDB18719` (`Tvv1`)（2026-08-06 公开，各 24 runs，ENA 已核）；相关长读长/群体 `PRJEB106155`、`PRJEB100755`、`PRJNA1089859`。
- **表观与转录组数据**：Cochetel 2025 (`doi:10.1186/s13059-025-03858-2`, PMID `41250217`)；Kong 2025 (`GSE279794` n=14 WGBS, `GSE279795` n=11 RNA-seq, `doi:10.1093/hr/uhaf238`, PMID `41362890`)；马瑟兰 `PRJNA1332388` (2026-10-05, ENA 已核)。
- **工具与跨物种参照**：`GraffiTE v1.1` (Goubert 2026, 基线 DOI 见 `SOURCES_CHECKED_20261228.tsv`)；Domínguez 2020 (`doi:10.1038/s41467-020-17874-2`)。

## 7. Handoff to existing Jason repos

- **`TE-Lib`**：直接复用课题 `25` 冻结的 `Vitaceae_TElib_v1.fa` 与完整/solo-LTR 分类口径。
- **`vitis-pangenome`**：复用图构建与分型文档规范（生产步骤直接调用锁定版本的 `GraffiTE v1.1`）。
- **`paper-viz`**：复用基因组甲基化扩散曲线、火山图与多轨道案例图模板绘制 F1–F4。