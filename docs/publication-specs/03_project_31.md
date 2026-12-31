# 课题 31：葡萄全基因组 STR 变异：突变谱、克隆 vs 有性演化与等位特异表达（可投稿规格）

- **状态**：NEW · OPEN（2026-12-31 零撞车，新方向第一顺位）
- **投稿定位**：植物群体与演化基因组学原创研究论文（72 对配对长短读长真值校准 + 葡萄独有的克隆 vs 有性对比）
- **跨物种参照**：
  - Zhang et al. 2025 (*Genome Biol*, `doi:10.1186/s13059-025-03720-5`, 拟南芥 STR 突变积累、物种内外图谱与表达/剪接效应)
  - Xia et al. 2026 (*bioRxiv*, `doi:10.64898/2026.10.21.760403`, 212 份油橄榄 117,119 个多态 STR)
  - Tan et al. 2025 (*J Genet Genomics*, `doi:10.1016/j.jgg.2025.03.005`)

---

## 1. One-sentence claim

Calibrated against 72 paired long- and short-read grapevine genomes, a genome-wide short tandem repeat (STR) catalogue reveals distinct stepwise-mutation dynamics between clonal cultivars and sexual wild populations and identifies allele-specific expression STR (eSTR) loci in highly heterozygous grapevine tissues.

## 2. Target venue tier

- **Q1 — Plant genomics / Evolutionary & population genomics**（植物演化与群体基因组学 Q1，不点名具体期刊）。

## 3. Expected results

- **若成立（Positive outcome）**：
  1. 在 `PN40024.v5` 与 `PRJNA1021789` 72 份长读长组装上构建葡萄全基因组 STR 目录（1–6 bp 基序），在 72 对配对长短读长上按基序与阵列长度（< 80 bp 截断）分层校准 `HipSTR` / `ExpansionHunter`，通过层一致性 ≥ 90%，且在 VIVC 经典 9 个 SSR 身份标记（`VVMD5/7/27` 等）上准确复现。
  2. 在 `08` 面板上，克隆栽培谱系内部与野生有性群体在 STR 步进突变模型（SMM）偏离度、基序依赖突变率及扩缩偏向（expansion vs contraction）上呈现显著差异。
  3. 在高杂合品种配对 RNA-seq 中，β-二项模型识别出 ≥ 50 个经多重检验校正（FDR < 0.05）且独立于连锁侧翼 SNP 的等位特异表达 STR（eSTR），显著富集于启动子与 5' UTR。
- **若否定（Negative / fallback outcome）**：
  1. 若短读长校准通过位点比例 < 30%，立即止损降级：放弃短读长千人扩展，直接基于 72+ 份长读长组装发表无长度截断的长读长 STR 图谱与突变谱。
  2. 若现有公共 RNA-seq 仅检出 < 20 个显著 eSTR，将论文重心收束为「长短读长校准基准 + 克隆 vs 有性 STR 演化模型」，eSTR 放入补充探索节。

## 4. Paper skeleton

- **Working title**: Genome-Wide Short Tandem Repeat Variation, Clonal Versus Sexual Mutation Dynamics, and Allele-Specific Expression in Grapevine
- **Abstract beats**:
  - **Background**：短串联重复（STR，1–6 bp）在葡萄遗传学中长期只用作 9 个 VIVC 身份鉴定 SSR，全基因组尺度的 STR 多态与功能效应在木本营养繁殖作物中几乎空白。
  - **Gap**：短读长在高杂合植物基因组上的 STR 分型误差边界不明，且缺少把长期无性克隆积累与有性野生演化放在同一套目录中直接比较的实证。
  - **Method**：用 72 份长读长组装构建葡萄 STR 目录，在 `PRJNA1021789` 72 对配对长短读长上分层校准短读长分型器，在 `08` 面板建模克隆 vs 有性突变谱，并用 β-二项模型检测杂合个体 eSTR。
  - **Main results**：(1) 产出首个经长读长真值校准的葡萄全基因组 STR 变异集，划定短读长可信长度边界（< 80 bp）；(2) 量化栽培克隆簇体细胞滑移谱与野生有性群体 SMM 演化谱的显著差异，展现 STR 对近缘克隆分化的高分辨力；(3) 检出一批调控近端基因等位特异表达的 eSTR 并排除侧翼 SNP 混杂。
  - **Significance**：把葡萄 SSR 从几个指纹位点推进到全基因组定量遗传与演化框架，为木本多年生作物提供可迁移的 STR 校准范式。
- **Main figures (F1–F4)**:
  - **F1**：葡萄全基因组 STR 目录与 72 对长短读长校准基准。面板：A) 1–6 bp 基序在基因组与功能区（CDS/UTR/内含子/启动子/基因间区）的分布；B) `HipSTR` vs `ExpansionHunter` 按基序和长度分层的一致性曲线（标出 ≥ 90% 截断线）；C) VIVC 9 个经典 SSR 阳性对照验证。
  - **F2**：群体尺度 STR 多态景观与编码区纯化选择。面板：A) 栽培、欧洲野生、东亚/北美野生群体的 STR 等位基因数与杂合度；B) STR vs SNP 的 PCA 与近缘克隆分辨力对比；C) CDS 内 3n vs 非 3n 长度多态的纯化选择信号。
  - **F3**：克隆繁殖 vs 有性繁殖的 STR 突变谱差异。面板：A) 克隆簇内部与有性群体的等位长度步长分布（±1 步 vs 多步跳跃，SMM 偏离度）；B) 扩展 vs 收缩偏向随基序与长度变化；C) STR 突变负荷与局部重组率（对接课题 `24`）的相关性。
  - **F4**：杂合葡萄个体的等位特异表达 STR（eSTR）。面板：A) β-二项模型识别 eSTR 的火山图与 QQ 图（对比等位标签置换阴性对照）；B) 显著 eSTR 相对 TSS 的距离分布；C) 2–3 个代表性 eSTR 位点的单倍型长度与等位表达量可视化。
- **Supplementary figures / tables**:
  - **Table S1**：葡萄全基因组 STR 参考目录（`vitis_str_catalog_v1.bed`）统计与筛选参数。
  - **Table S2**：72 对配对长短读长按基序 × 长度分箱的精确率、召回率与一致性表。
  - **Table S3**：VIVC 9 个经典 SSR 标记分型对照表。
  - **Table S4**：显著 eSTR 完整清单（坐标、基序、最近邻基因、β-二项效应值、FDR、侧翼 SNP 条件检验 p 值）。
  - **Figure S1**：测序深度下采样（10×/15×/20×/30×）对短读长 STR 分型准确率的影响。
  - **Figure S2**：过滤与不过滤 `28` 错误掩膜区对 STR 多态估计的影响。
- **Results section outline**:
  1. *A long-read-anchored STR catalogue and short-read calibration bounds*：葡萄基因组里 STR 如何分布？短读长在什么基序和长度以内才可信？
  2. *Population diversity and purifying selection on coding STRs*：STR 揭示了哪些 SNP 看不清的近缘结构？编码区 STR 受到怎样的约束？
  3. *Divergent STR mutation spectra under clonal propagation versus sexual reproduction*：长期无性克隆积累的 STR 步长与扩缩偏向，和野生有性群体有什么系统差异？
  4. *Allele-specific expression effects of polymorphic STRs*：杂合 STR 长度差异能否在排除连锁 SNP 后独立解释近端基因的等位特异表达？
- **Discussion points**:
  1. 葡萄同时拥有百年无性克隆系与高杂合有性野生种，是检验「体细胞复制滑移 vs 减数分裂突变」的天然系统。
  2. 为什么必须先用配对长短读长定死长度截断线，而不能盲目用短读长分型全部串联重复。
  3. eSTR 与侧翼 SNP 连锁的因果辨析局限，以及在三口之家（`PRJNA1244791`）和扰动实验中的验证方向。
  4. 局限：短读长无法跨越 > 80 bp 超长微卫星；公共 RNA-seq 组织异质性可能低估组织特异 eSTR。

## 5. AI-executable task list

| Task ID | 输入路径 / 登录号 | 命令级工具 | 产出文件名 | 成功判据 | 失败则停 / 换路 |
|---|---|---|---|---|---|
| `P31-T1` | `PN40024.v5` (`GCF_030704535.1`) + `PRJNA1021789` 72 份长读长组装 + `28` 错误掩膜 | `trf` (`TandemRepeatFinder`), `trgt`, `bedtools subtract` | `vitis_str_catalog_v1.bed`, `longread_str_truth_72.vcf.gz` | 覆盖 1–6 bp 基序；剔除 `28` 错误掩膜区；VIVC 9 个 SSR 全部命中 | 若 `trgt` 内存超限则按染色体并行运行 |
| `P31-T2` | `PRJNA1021789` 72 对配对短读长 CRAM + `vitis_str_catalog_v1.bed` + `longread_str_truth_72.vcf.gz` | `HipSTR`, `ExpansionHunter`, Python 校准脚本 | `str_calibration_by_motif_len.tsv`, `vitis_str_calibrated_pass.bed` | 在 < 80 bp 校准层中至少一个工具长短读长一致性 ≥ 90% | 若通过位点 < 30%，停止短读长扩展，直接转向仅基于 72 份长读长的 STR 图谱与突变谱 |
| `P31-T3` | `08` 的 `panel_dedup_clone.tsv`、克隆簇子集与 `panel_unrelated_2nd.tsv` CRAM + `vitis_str_calibrated_pass.bed` | `HipSTR` / `ExpansionHunter`, `bcftools`, R/Python SMM 脚本 | `pop_str_genotypes.vcf.gz`, `clonal_vs_sexual_smm.tsv` | 样本缺失率 < 10%；完成克隆簇内 vs 野生有性群体 SMM 步长与扩缩偏向检验 | 若低深度样本（< 12×）缺失率 > 20%，将群体面板收紧至 ≥ 15× 子集 |
| `P31-T4` | 高杂合品种配对 RNA-seq（`PRJEB107006`, `GSE279795` 等）+ 分相 STR/SNP VCF | `STAR` (WASP 模式), `samtools`, Python β-二项 eSTR 检验 + 1,000 次标签置换 | `estr_beta_binomial_results.tsv`, `estr_permutation_qc.tsv` | 置换阴性对照 p 值均匀无膨胀；检出 ≥ 50 个 FDR < 0.05 且条件于侧翼 SNP 仍显著的 eSTR | 若显著 eSTR < 20 个，收窄为长读长+克隆/有性突变谱论文，eSTR 入补充节 |

## 6. Data & methods already locked

- **核心长短读长真值集**：`PRJNA1021789`（72 对配对长短读长）；参考 `GCF_030704535.1` (`PN40024.v5`)。
- **群体与家系数据**：`PRJNA393611` (DS10)、`PRJNA994294` (DS12)、`PRJEB95058` (DS02)、`PRJNA1244791` (三口之家)、`PRJNA1219332`、`PRJEB100755`、`PRJEB106155`、`PRJEB107006`；严禁混入 `PRJEB123002`。
- **表达与 3D 辅助**：`GSE279795` (Kong 2025, `doi:10.1093/hr/uhaf238`, PMID `41362890`)；Peng 2026 (`doi:10.1002/advs.202521838`, PMID `41984514`)。
- **已核验参照文献**：Zhang 2025 (`doi:10.1186/s13059-025-03720-5`)；Xia 2026 (`doi:10.64898/2026.10.21.760403`)；Tan 2025 (`doi:10.1016/j.jgg.2025.03.005`)；VIVC 经典 SSR 标记引用 (`doi:10.1186/1471-2229-8-127`)。

## 7. Handoff to existing Jason repos

- **`TE-Lib`**：将 `vitis_str_catalog_v1.bed` 作为非 TE 串联重复模块挂接，避免 STR 与低复杂度 TE 混淆。
- **`vitis-popgen`**：复用 `08` 冻结面板与群体结构元数据（生产调用上游 `HipSTR`/`PLINK2`，不用仓内 toy script）。
- **`paper-viz`**：复用只读分布图、火山图与群体结构图模板绘制 F1–F4。