# 课题 31：葡萄全基因组 STR 变异：突变谱、克隆 vs 有性演化与等位特异表达（可投稿规格）

- **状态**：NEW · OPEN（经 2026-12-31 Europe PMC 定向检索未见葡萄全基因组 STR/eSTR 直接撞车研究；需与 Callipo 2026 *Genome Biol* `doi:10.1186/s13059-026-04184-x` 的克隆 SNV/甲基化演化图谱明确划界）
- **定位**：植物群体与演化基因组学原创研究论文（72 对实测配对长短读长真值校准 + 克隆体细胞 vs 家系/野生有性对比）
- **跨物种参照**：
  - Zhang et al. 2025 (*Genome Biol*, `doi:10.1186/s13059-025-03720-5`, 拟南芥 STR 突变积累、物种内外图谱与表达/剪接效应)
  - Xia et al. 2026 (*bioRxiv*, `doi:10.64898/2026.10.21.760403`, 212 份油橄榄 117,119 个多态 STR)
  - Tan et al. 2025 (*J Genet Genomics*, `doi:10.1016/j.jgg.2025.03.005`)

---

## 1. One-sentence claim

Calibrated against 72 paired long- and short-read grapevine genomes, a genome-wide short tandem repeat (STR) catalogue separates clonal somatic slippage from sexual population stepwise-mutation dynamics and identifies candidate allele-specific expression-associated STRs (eSTRs) conditional on flanking SNPs in heterozygous grapevine tissues.

## 2. Scientific domain & positioning

- **Plant genomics / Evolutionary & population genomics**（植物群体与演化基因组学原创研究）。

## 3. Expected results

- **若成立（Positive outcome）**：
  1. 在 `PN40024.v5` 与 `PRJNA1021789` 实测 **72 对配对长短读长 WGS**上构建 1–6 bp STR 目录并按基序长度与阵列总长分层校准 `HipSTR` / `ExpansionHunter`，在 `< 80 bp` 截断层实现至少一工具基因型一致性 ≥ 90%（对标植物/人类短读长 STR 校准通行的 90% 可信门槛，并同步报告精确率、召回率与杂合子漏检率），且准确复现 VIVC 9 个经典 SSR 阳性对照（`VVMD5/7/27` 等）。
  2. **去混杂的克隆 vs 有性突变谱对比**：(a) 在同品种高深度（≥ 20×）多克隆株内，仅保留 `HipSTR` 与 `ExpansionHunter` 双工具一致且通过 PCR stutter 过滤的体细胞 STR 差异，量化体细胞步长（±1 步 vs 多步）与扩缩偏向；(b) 在 `PRJNA1244791` 三口之家核验减数分裂孟德尔传递与新生突变；(c) 在 `08` 无亲缘野生群体（`panel_unrelated_2nd`, `>=15x`）中拟合稳态 SMM 偏离度，避免把「栽培驯化瓶颈」与「无性克隆机制」混为一谈。
  3. 在高杂合品种配对 RNA-seq（`PRJNA1244791` + `PRJEB107006` + `GSE279795`）中，**严禁把同品种多组织/多生物学重复当作独立样本**，改用按基因型聚类的混合效应 β-二项模型（或基因型内聚合 + 跨组织 meta-analysis）结合 **1,000 次基因型块（genotype-block）置换**，检出在 BH-FDR < 0.05、经验置换 FDR < 0.05 且条件于 ±50 kb 最高 LD 侧翼 SNP 后仍显著的**候选 eSTR**（附有效独立基因型数与功效曲线）。
- **若否定（Negative / fallback outcome）**：
  1. 若短读长校准通过位点比例 < 30%（或杂合子等位脱落 > 15%），立即止损降级：放弃短读长千人扩展，直接基于 72 份长读长组装发表无长度截断的「全长度长读长 STR 图谱与进化动力学」。
  2. 若同品种高深度克隆株数量不足以在排除 PCR stutter 后检出足够体细胞 STR 事件，或条件于侧翼 SNP 后显著候选 eSTR 极少（如 < 10 个），将论文主线收束为「长短读长校准基准 + 野生/栽培全基因组 STR 多态与编码区纯化选择」，并将克隆体细胞与 eSTR 诚实报告为低功效探索结果。

## 4. Paper skeleton

- **Working title**: Genome-Wide Short Tandem Repeat Variation, Somatic Versus Sexual Mutation Dynamics, and Candidate Allele-Specific Expression Effects in Grapevine
- **Abstract beats**:
  - **Background**：短串联重复（STR，1–6 bp）在葡萄中长期只被当作 9 个 VIVC 身份指纹标记，全基因组尺度的 STR 多态与顺式表达关联在木本营养繁殖作物中仍缺乏系统刻画。
  - **Gap**：高杂合植物中短读长 STR 分型的误差与等位脱落边界未量化，且克隆体细胞滑移与有性群体稳态演化常因品种驯化背景混杂而难以拆分。
  - **Method**：基于 72 份长读长组装建立葡萄 STR 目录，在 `PRJNA1021789` 72 对配对长短读长上分层校准 `HipSTR`/`ExpansionHunter`；在 ≥ 20× 同品种克隆簇、三口之家与 ≥ 15× 无亲缘野生群体中分离体细胞与有性突变谱，并在三套分相 RNA-seq 中用条件 β-二项模型识别候选 eSTR。
  - **Main results**：(1) 产出首个经 72 对长短读长校准的葡萄全基因组 STR 变异集，划定短读长可信基序与长度边界（`< 80 bp`）及杂合脱落率；(2) 在控制驯化背景与 PCR stutter 后，对比克隆体细胞滑移、三口之家传递与野生群体 SMM 演化，并量化编码区 3n STR 的纯化选择；(3) 识别出独立于 ±50 kb 最高 LD 侧翼 SNP 的候选 eSTR 集合及其启动子/UTR 富集特征。
  - **Significance**：把葡萄 SSR 从指纹工具升级为全基因组定量演化资源，并为高杂合木本作物建立可迁移的 STR 校准与去混杂分析框架。
- **Main figures (F1–F4)**:
  - **F1**：葡萄全基因组 STR 目录与 72 对配对长短读长校准基准。面板：A) 1–6 bp 基序在功能区（CDS/UTR/内含子/启动子/基因间区）的分布；B) `HipSTR` vs `ExpansionHunter` 按基序、长度与杂合状态分层的一致性与等位脱落曲线；C) VIVC 9 个经典 SSR 阳性对照与 `PRJNA1244791` 三口之家孟德尔一致率验证。
  - **F2**：群体尺度 STR 多态景观、近缘分辨力与编码区纯化选择。面板：A) 栽培、欧洲野生、东亚/北美野生群体的 STR 多态与期望杂合度；B) STR vs SNP 的 PCA 与近缘品种分辨力对比；C) CDS 内 3n vs 非 3n 长度多态的纯化选择信号。
  - **F3**：去混杂的体细胞克隆滑移 vs 有性群体 SMM 演化。面板：A) ≥ 20× 同品种多克隆株（双工具一致）的体细胞步长分布 vs 野生有性群体稳态步长分布；B) 扩展 vs 收缩偏向随基序与长度的变化；C) STR 多态与局部重组率（对接课题 `24`）的相关性。
  - **F4**：条件于侧翼 SNP 的候选等位特异表达 STR（eSTR）。面板：A) β-二项模型火山图、QQ 图与 1,000 次标签置换阴性对照（附统计功效曲线）；B) 条件于 ±50 kb 最高 LD SNP 前后的显著性留存与 TSS 距离分布；C) 2–3 个高置信候选 eSTR 位点的单倍型长度与等位表达轨道图。
- **Supplementary figures / tables**:
  - **Table S1**：葡萄全基因组 STR 参考目录（`vitis_str_catalog_v1.bed`）统计与筛选参数。
  - **Table S2**：72 对配对长短读长按基序 × 长度 × 纯合/杂合分层的精确率、召回率、一致性与等位脱落表。
  - **Table S3**：VIVC 9 个经典 SSR 与三口之家孟德尔检验对照表。
  - **Table S4**：候选 eSTR 完整清单（坐标、基序、最近邻基因、β-二项效应量、BH-FDR、置换 FDR、条件于 ±50 kb 最高 LD SNP 的 p 值）。
  - **Figure S1**：测序深度下采样（10×/15×/20×/30×）对短读长 STR 分型与 PCR stutter 假阳性的影响。
  - **Figure S2**：过滤与不过滤 `28` 错误掩膜区对 STR 多态估计的影响。
- **Results section outline**:
  1. *A long-read-anchored STR catalogue and short-read calibration bounds*：葡萄 STR 如何分布？短读长在什么基序、长度和深度下才可信？
  2. *Population diversity, fine-scale structure, and purifying selection on coding STRs*：STR 揭示了哪些 SNP 看不清的近缘结构？编码区 3n STR 受到怎样的选择约束？
  3. *Somatic clonal slippage versus sexual population stepwise-mutation dynamics*：在排除测序 stutter 与驯化瓶颈混杂后，体细胞克隆滑移与野生有性演化的步长与扩缩偏向有何差异？
  4. *Candidate allele-specific expression-associated STRs conditional on flanking SNPs*：哪些多态 STR 在控制高 LD 侧翼 SNP 后仍与近端基因等位特异表达显著相关？
- **Discussion points**:
  1. 严格区分「克隆体细胞积累」与「栽培驯化历史」：为何必须用高深度同品种克隆株 + 三口之家来做机制锚点，而不能把栽培总体直接当克隆突变代理（并与 Callipo 2026 的克隆 SNV/甲基化图谱互参）。
  2. 高杂合植物短读长 STR 分型的硬边界（长度 `< 80 bp`、深度 `>= 15x`、杂合脱落校准）。
  3. 关联 ≠ 因果：在高 LD 葡萄品种中，条件于侧翼 SNP 仍无法完全排除未测连锁结构变异，候选 eSTR 需在杂交群体或扰动实验中进一步因果验证。
  4. 局限：短读长无法解析 `> 80 bp` 超长微卫星；公共 RNA-seq 组织异质性限制了对组织特异 eSTR 的检出功效。

## 5. AI-executable task list

| Task ID | 输入路径 / 登录号 | 命令级工具 | 产出文件名 | 成功判据 | 失败则停 / 换路 |
|---|---|---|---|---|---|
| `P31-T1` | `PN40024.v5` (`GCF_030704535.1`) + `PRJNA1021789` 实测 72 份长读长组装与配对长读长 BAM + `28` 错误掩膜 | `trf` (`TandemRepeatFinder`), `minimap2` 局部锚定（从组装提真值）, `trgt`（在长读长 BAM 上双路校验）, `bedtools subtract` | `vitis_str_catalog_v1.bed`, `longread_str_truth_72.vcf.gz` | 覆盖 1–6 bp 基序；组装提取与 `trgt` BAM 双路一致率 ≥ 95%；剔除 `28` 错误掩膜区；VIVC 9 个 SSR 全部命中 | 若部分样本仅 ONT 读长不适用 `trgt`，以分相组装锚定为主并标注平台 |
| `P31-T2` | `PRJNA1021789` 实测 72 对配对短读长 CRAM + `PRJNA1244791` 三口之家 + `longread_str_truth_72.vcf.gz` | `HipSTR`, `ExpansionHunter`, Python 分层校准与下采样脚本 | `str_calibration_by_motif_len.tsv`, `vitis_str_calibrated_pass.bed` | `< 80 bp` 层至少一工具一致性 ≥ 90%、杂合等位脱落 < 10%、三口之家孟德尔一致率 ≥ 95% | 若通过位点 < 30% 或杂合脱落 > 15%，停止短读长扩展，改发表 72 份长读长 STR 图谱论文 |
| `P31-T3` | `08` 的 `>=15x` 无亲缘野生子集与 `>=20x` 同品种多克隆簇 CRAM + `vitis_str_calibrated_pass.bed` | `HipSTR` + `ExpansionHunter`（克隆体细胞硬限定 2–6 bp 基序、主分析 3–6 bp、剔除 1 bp 均聚物且双工具一致）, `bcftools`, R/Python SMM 脚本 | `pop_str_genotypes.vcf.gz`, `clonal_vs_sexual_smm.tsv` | 样本缺失率 < 10%；完成排除 1 bp stutter 后的体细胞双工具一致差异、三口之家与野生群体 SMM 对比 | 若 `>=20x` 同品种克隆簇有效事件 < 30 个，降级克隆体细胞节为描述性补充 |
| `P31-T4` | 实测可下载分相 RNA-seq（`PRJNA1244791`, `PRJEB107006`, `GSE279795`）+ 分相 STR/SNP VCF | `STAR` (WASP 模式), `samtools`, R/Python 基因型聚类混合效应 β-二项 eSTR + 1,000 次基因型块置换 + 功效模拟 | `estr_beta_binomial_results.tsv`, `estr_permutation_and_power.tsv` | 基因型块置换阴性对照 p 值均匀（λ ≈ 1.0）；按独立基因型数输出功效曲线与条件显著候选 eSTR | 若独立基因型数偏少导致条件显著候选 eSTR < 10 个，收窄为长读长+群体 STR 演化论文，诚实报告 eSTR 低功效 |

## 6. Data & methods already locked

- **核心真值集（2026-12-31 ENA 实核）**：`PRJNA1021789`（实测 945 runs / 117 samples，精确 **72 份配对长短读长 WGS** + 45 份额外短读长 WGS）；参考 `GCF_030704535.1` (`PN40024.v5`)。
- **群体、家系与表达（均已 ENA/GEO 实核）**：`PRJNA393611` (476)、`PRJNA994294` (324)、`PRJEB95058` (205)、`PRJNA1244791` (57 样本，含三口之家 WGS+RNA-seq+WGBS)、`PRJEB107006` (72 份 RNA-seq)、`GSE279795` (11 份浆果 RNA-seq, Kong 2025, `doi:10.1093/hr/uhaf238`, PMID `41362890`)；严禁混入 `PRJEB123002`。
- **参照与划界文献**：Zhang 2025 (`doi:10.1186/s13059-025-03720-5`)；Xia 2026 (`doi:10.64898/2026.10.21.760403`)；Tan 2025 (`doi:10.1016/j.jgg.2025.03.005`)；VIVC SSR (`doi:10.1186/1471-2229-8-127`)；Callipo 2026 (*Genome Biol*, `doi:10.1186/s13059-026-04184-x`)；Peng 2026 (`doi:10.1002/advs.202521838`, PMID `41984514`)。

## 7. Handoff to existing Jason repos

- **`TE-Lib`**：将 `vitis_str_catalog_v1.bed` 作为非 TE 串联重复模块挂接，避免 STR 与低复杂度 TE 混淆。
- **`vitis-popgen`**：复用 `08` 冻结面板与 `>=15x` 子集（生产调用上游 `HipSTR`/`ExpansionHunter`/`PLINK2`）。
- **`paper-viz`**：复用只读分布图、火山图与群体结构图模板绘制 F1–F4。

## 8. Known risks and open objections

- **体细胞 STR 信号与 PCR stutter 噪声的极限博弈**：公开短读长 WGS 多数为 PCR-amplified Illumina 文库（10–20×），在单碱基（1 bp）和二碱基（2 bp）STR 上 PCR stutter 极易伪装为体细胞突变。即使要求 ≥ 20× 且双工具一致，1 bp 均聚物仍必须剔除出体细胞比较，仅在 2–6 bp 基序（优先 3–6 bp）上做体细胞推断。
- **候选 eSTR 在高 LD 品种中无法仅靠统计证明因果**：条件于 ±50 kb 最高 LD SNP 只能排除单 SNP 混杂，无法完全排除未分型的局部 SV/TE 连锁；因此全文措辞严格限定为「candidate eSTRs associated with ASE」。
- **短读长 `< 80 bp` 截断的系统盲区**：长微卫星（尤其是多态性最高的二碱基长阵列）只能由 72 份长读长组装覆盖，无法在千人短读长群体中完整追踪。

## Decision on the short-read caller (2027-01-02) · 短读长分型工具的决定（2027-01-02）

The short-read step compares HipSTR and ConSTRain on the paired long-read and short-read samples, and does not commit to one tool. The HipSTR and ExpansionHunter text above is kept unchanged; ExpansionHunter can be reported alongside as a third caller.

短读长步骤在配对的长读长和短读长样本上比较 HipSTR 和 ConSTRain，不预先选定一个工具。上面关于 HipSTR 和 ExpansionHunter 的文字保持不变；ExpansionHunter 可以作为第三个分型工具一并报告。
