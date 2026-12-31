# 课题 17：葡萄大倒位的组装发现、群体分型与重组抑制（可投稿规格）

- **状态**：PARTIAL_OVERLAP_REFRAME（Tier 1 旗舰演化故事；超越 Wang 2026 *Nat Plants* `doi:10.1038/s41477-026-02442-1` 的 24 种组装间 SyRI 计数，补齐去伪、群体断点分型、渗入排除与重组抑制实证）
- **定位**：演化与群体基因组学原创研究论文
- **跨物种参照**：Todesco et al. 2020 (*Nature*, `doi:10.1038/s41586-020-2467-6`, 野生向日葵大倒位单倍型、重组抑制与生态适应超基因)

---

## 1. One-sentence claim

Filtering assembly-flip artifacts with diploid-aware error masks and same-genotype concordance, long-read-validated breakpoint genotyping across harmonised grapevine populations identifies polymorphic large inversions (>=50 kb), distinguishes true inversion-induced recombination suppression from interspecific introgression blocks, and tests whether inversion differentiation exceeds background-selection expectations.

## 2. Scientific domain & positioning

- **Evolutionary genomics / Plant population genomics**（演化与群体基因组学原创研究）。

## 3. Expected results

- **若成立（Positive outcome）**：
  1. 在 ~130 份高质量分相 $2n=38$ 组装上经 `SyRI` + `minigraph-cactus` 双路调用 ≥ 50 kb 倒位，严格过滤 `28` 的双单倍型 `HMM-Flagger` 错误区与 `29` 同基因型假翻转底线，并用配对长读长直接跨越断点验证；在 `PRJNA1021789` 实测 72 对配对长短读长上验证出多态大倒位（MAF ≥ 0.05，断点分型一致性 ≥ 90%，对标图分型准确度工程门槛并同步报告各倒位精确率/召回率）。
  2. **排除野生种间渗入块混杂**：对每个呈现局部 PCA 三簇（AA/AB/BB）与高 LD 的候选倒位，额外运行局部祖先/ABBA-BABA（$f_d$）检验，把「真实倒位抑制重组」与「大块野生种间渗入尚未被重组打碎导致的假三簇」彻底拆开；在通过验证的真倒位内部，LD $r^2$ 升高且对接 `24` 的重组率显著低于同染色体、同 GC、同重复密度随机等长窗口（1,000 次置换经验 $p < 0.01$）。
  3. 在栽培 vs 野生及东亚/北美/欧洲群体间检验倒位 $F_{ST}$ 分化时，与低重组区的**背景选择（BGS）和遗传漂变零分布**对比（不把低重组导致的 $F_{ST}$ 尖峰草率等同于适应性超基因），结合 `SINGER` 相对年龄与 Peng 2026 3D TAD 边界评估调控约束。
- **若否定（Negative / fallback outcome）**：
  1. 若 ≥ 80% 候选大倒位在 `29` 同基因型对比或长读长断点跨越中被证伪为组装翻转伪影，或短读长断点分型一致性普遍 < 75%（大倒位断点常落入超长重复序列导致短读长无法唯一比对），立即停止群体短读长分型，**双轨止损**：(a) 合并入 `29` 发表高影响力组装倒位伪影审计，或 (b) 仅基于 72+ 份长读长分相组装发表「长读长验证的葡萄大倒位断点重复机制与 3D 染色质 TAD 约束」。

## 4. Paper skeleton

- **Working title**: Long-Read-Validated Large Inversions, Recombination Suppression, and Chromatin Constraints Across Cultivated and Wild Grapevines
- **Abstract beats**:
  - **Background**：大片段染色体倒位（≥ 50 kb）可通过抑制杂合子重组塑造局部连锁不平衡，但高杂合木本作物葡萄中，多态大倒位的真实数量、群体频率与重组后果仍缺乏严格验证。
  - **Gap**：现有比较分析（Wang 2026）仅计数少量组装间的 SyRI 倒位，既未剔除组装翻转错误，也未在群体尺度区分「倒位抑制重组」与「野生种间渗入块」或「低重组区背景选择」。
  - **Method**：在 130+ 份 $2n=38$ 组装上用 `SyRI` 与 `minigraph-cactus` 双路发现 ≥ 50 kb 倒位，经 `28` 错误掩膜、`29` 假翻转底线与长读长跨越验证去伪；在 72 对配对长短读长上校准 `PanGenie`/局部断点分型器并扩展至 `08` 无亲缘群体，结合 $f_d$ 渗入排查、`24` 重组图谱与 Peng 2026 3D TAD 数据综合检验。
  - **Main results**：(1) 清除高比例组装翻转伪影，确定一组经长读长跨越验证的真实大倒位及其短读长可分型边界；(2) 在排除种间渗入块混杂后，证明多态大倒位显著抑制局部重组并产生经典局部 PCA 三簇结构；(3) 在扣除低重组背景选择零期望后，识别出显著群体分化的候选倒位及其相对年龄与断点 TAD 避让特征。
  - **Significance**：首次在群体尺度建立防组装翻转、防渗入混杂的葡萄大倒位演化基准。
- **Main figures (F1–F4)**:
  - **F1**：双路倒位发现、伪影清除与 72 对长短读长断点分型基准。面板：A) 候选倒位过滤漏斗（原始 SyRI → `minigraph-cactus` 一致 → 剔除 `28` 掩膜与 `29` 假翻转 → 长读长跨越验证）；B) 72 对配对样本断点分型一致性 vs 断点重复长度关系（清晰标出可分型与不可分型边界）；C) 全基因组真倒位分布。
  - **F2**：局部 PCA、渗入排查与重组抑制实证。面板：A) 真倒位 vs 野生渗入块阴性对照的局部 PCA 与 ABBA-BABA ($f_d$) 鉴别对比；B) 倒位内部 vs 侧翼等长窗口 LD ($r^2$) 热图与 `24` 重组率对比；C) 1,000 次同 GC/同重复密度置换检验。
  - **F3**：扣除背景选择后的群体分化、相对年龄与基因内容。面板：A) 跨洲际与栽培/野生群体的倒位等位频率与 $F_{ST}$（叠加同重组率背景选择/漂变经验零分布）；B) `SINGER` 相对年龄与谱系分化关系；C) 倒位区基因功能富集。
  - **F4**：倒位断点重复架构与 3D 染色质 TAD 边界约束。面板：A) 断点 ±5 kb 反向重复（LTR/串联重复）NAHR 富集检验；B) 映射至 `PN40024.v5` 的 Peng 2026 TAD 边界距离置换检验；C) 代表性倒位共线性与基因表达效应案例。
- **Supplementary figures / tables**:
  - **Table S1**：`candidate_inversions_clean.bed`（全部长读长跨越验证 ≥ 50 kb 倒位坐标、长度、断点重复长度与短读长可分型标志）。
  - **Table S2**：被 `28` 掩膜或 `29` 同基因型对比证伪的假倒位审计表。
  - **Table S3**：72 对长短读长逐位点断点分型精确率/召回率/一致性表。
  - **Table S4**：`inversion_recomb_selection_summary.tsv`（频率、$F_{ST}$、$f_d$ 渗入检验、LD 置换 p 值、BGS 零分布分位数、TAD 距离与相对年龄）。
  - **Figure S1**：全部多态大倒位的局部 PCA 三簇检查与杂合度剖面。
  - **Figure S2**：欧洲野生葡萄（*sylvestris*）仅靠短读长断点分型的缺失率与敏感性评估。
- **Results section outline**:
  1. *High-confidence inversion discovery after removing assembly-flip artifacts*：公开组装报出的大倒位有多少是假翻转？长读长跨越验证后留下多少真倒位？
  2. *Breakpoint genotyping bounds, introgression exclusion, and recombination suppression*：哪些倒位能被短读长准确分型？排除野生渗入块后，真倒位是否显著抑制重组？
  3. *Population differentiation relative to background-selection expectations*：在控制低重组区漂变与背景选择后，哪些倒位展现超出零模型的群体分化？
  4. *Breakpoint repeat architecture and 3D chromatin constraints*：倒位断点由何种重复介导？它们是否避开 TAD 边界？
- **Discussion points**:
  1. 不做 `29` 同基因型审计与长读长断点跨越验证就直接数 SyRI 倒位，会严重虚高植物大倒位数量。
  2. 群体尺度必须把「真实倒位」与「尚未打碎的大块野生渗入」以及「低重组区背景选择 $F_{ST}$ 尖峰」严格区分，避免过度宣称适应性超基因。
  3. 断点若落入 > 10 kb 反向 LTR 重复，短读长天然无法跨越，这是技术边界而非生物学缺失。
  4. 局限：规则 D 中欧洲野生葡萄仍缺染色体级组装，欧洲野生仅通过短读长断点分型估计频率。

## 5. AI-executable task list

| Task ID | 输入路径 / 登录号 | 命令级工具 | 产出文件名 | 成功判据 | 失败则停 / 换路 |
|---|---|---|---|---|---|
| `P17-T1` | `28` 的 `P3_vitis_pure` 中仅染色体级（完整 19 chr）分相 $2n=38$ 组装 + `PN40024.v5` + `28` 错误掩膜 + `29` 假倒位表 + 配对长读长 | `minimap2 -x asm5`, `syri`（仅 19 chr 级别输入，防 scaffold 级失效）, `cactus-pangenome`, `bedtools`, 长读长断点跨越脚本 | `candidate_inversions_raw.bed`, `candidate_inversions_clean.bed` | 双路一致、通过 `28`/`29` 过滤且经单条长读长跨越两侧断点的 ≥ 50 kb 倒位输出干净 BED | 若 ≥ 80% 候选被 `29` 或长读长证伪，停止群体分型，并入 `29` 做组装倒位伪影审计 |
| `P17-T2` | `candidate_inversions_clean.bed` + `PRJNA1021789` 实测 72 对长短读长 + `08` 面板 CRAM | 双路分型：倒位内部 tag-SNP 局部 PCA 聚类 (`invClust`/`lostruct`) + 局部断点图分型 (`PanGenie` 仅用于干净 bubble 倒位) + `samtools` 异常配对读长 | `inv_benchmark_72.tsv`, `inversion_genotypes_pop.vcf.gz` | 在 72 对样本中至少一路达到一致性 ≥ 90% 的多态倒位（MAF ≥ 0.05）进入千人分型，并标注各倒位采用的分型策略 | 若大倒位图 bubble 碎裂且内部 tag-SNP 无分化导致一致性普遍 < 75%，立刻降级为 72+ 份长读长组装级倒位论文 |
| `P17-T3` | `inversion_genotypes_pop.vcf.gz` + `08` `panel_unrelated_2nd` 中性 SNP + `24` 重组图谱 | `plink2` (局部 PCA / $r^2$), `Dsuite` ($f_d$ 渗入排查), `vcftools` ($F_{ST}$), `SINGER`（倒位内部按低重组率敏感性网格 $r \in \{0.01, 0.1, 1\}\times r_{\text{bg}}$ 运行）, Python 1,000 次置换与 BGS 零分布脚本 | `inversion_recomb_selection_summary.tsv` | 剔除整块野生渗入假象；LD 置换 $p < 0.01$；`SINGER` 相对年龄排序在重组率网格下稳健 | 若无超出 BGS 零模型的超基因信号，如实报告中性/弱分化倒位重组抑制；若年龄排序对重组率极敏感则改用 $d_{XY}$ 相对分化度 |
| `P17-T4` | `candidate_inversions_clean.bed` + `25` TE 注释 + Peng 2026 3D TAD 边界 (`doi:10.1002/advs.202521838`) | `bedtools closest/fisher`, `halLiftover`/`Liftoff`, Python 置换脚本 | `inversion_breakpoint_3d_audit.tsv` | 完成断点 NAHR 反向重复富集与 TAD 边界距离置换检验 | 跨参考映射 TAD 坐标前必须验证 > 90% TAD 区间单调保序 |

## 6. Data & methods already locked

- **核心参考与已实核队列**：`PN40024.v5` (`GCF_030704535.1`)；`PRJNA1021789` (实测 72 对)；`PRJNA393611` (476)、`PRJNA994294` (324)、`PRJEB95058` (205)、`PRJNA388292`、`PRJNA1524368`；严禁混并 `PRJEB123002`。
- **核心文献**：Wang 2026 (`doi:10.1038/s41477-026-02442-1`)；Peng 2026 (`doi:10.1002/advs.202521838`, PMID `41984514`)；`SynFlow` (Summo 2026, `doi:10.1093/bioinformatics/btag567`)；Todesco 2020 (`doi:10.1038/s41586-020-2467-6`)。

## 7. Handoff to existing Jason repos

- **`vitis-pangenome`**：参考 `12_minigraph_cactus.sh`（`cactus-pangenome`）与 `15_pangenie_genotype.sh` 思路，生产在项目目录锁定工具版本。
- **`vitis-popgen` & `qbar`**：复用 `08` 面板，用 `qbar` 展示倒位单倍型在不同祖先成分中的频率。
- **`paper-viz`**：复用局部 PCA、LD 热图与共线性模板。

## 8. Known risks and open objections

- **大倒位断点常嵌于 > 10 kb 反向重复（NAHR），短读长物理上无法直接跨越**：这是本课题最大方法学风险——即使图分型（`PanGenie`）依赖倒位内部连锁 k-mer 而非单一断点读长，在年轻低分化倒位上仍可能失效。本规格已通过 `P17-T2` 的 72 对真值校准与「72+ 长读长降级路径」锁定止损。
- **高杂合营养繁殖作物的局部 PCA 三簇未必来自倒位**：大块野生种间渗入或近期杂交后代也能制造局部三簇，因此 `P17-T3` 强制加入 $f_d$ 渗入排查与长读长断点验证双保险。
- **依赖课题 `24` 重组图谱与 `28`/`29` 掩膜**：开工顺位必须在 `28`/`29`/`08` 冻结之后。