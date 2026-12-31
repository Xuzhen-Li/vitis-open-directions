# 课题 17：葡萄大倒位的组装发现、群体分型与重组抑制（可投稿规格）

- **状态**：PARTIAL_OVERLAP_REFRAME（Tier 1 旗舰演化故事；明确超越 Wang 2026 的 24 种组装间 SyRI 计数，补齐群体分型、重组抑制与相对年龄）
- **投稿定位**：演化与群体基因组学原创研究论文（检验大倒位是否作为适应性/抗性超基因在葡萄属内维持）
- **跨物种参照**：Todesco et al. 2020 (*Nature*, `doi:10.1038/s41586-020-2467-6`, 野生向日葵大倒位单倍型、重组抑制与生态适应超基因)

---

## 1. One-sentence claim

Filtering assembly-flip artifacts with read-backed error masks and same-genotype concordance, graph-based breakpoint genotyping across ~1,000 harmonised grapevine genomes identifies polymorphic megabase-scale inversions that suppress local recombination and show population differentiation across cultivated and wild lineages.

## 2. Paper type

- Original research article, evolutionary genomics and plant population genomics（原创研究论文，演化基因组学与植物群体基因组学）。

## 3. Expected results

- **若成立（Positive outcome）**：
  1. 在 ~130 份高质量组装上经 `SyRI` + `minigraph-cactus` 双路调用 ≥ 50 kb 倒位，并严格过滤 `28` 的 `HMM-Flagger` 错误区与 `29` 同基因型不一致假倒位后，在 `PRJNA1021789` 72 对配对长短读长上验证出 ≥ 5 个长短读长断点分型一致性 ≥ 90% 的多态大倒位（MAF ≥ 0.05）。
  2. 在 `08` 的 `panel_unrelated_2nd` 上，至少 2 个多态大倒位在倒位内部表现出显著重组抑制（LD $r^2$ 升高、对接 `24` 的 LD 重组率显著低于同染色体侧翼等长置换窗口，经验置换 $p < 0.01$）。
  3. 至少 2 个倒位在栽培 vs 野生或东亚 vs 北美 vs 欧洲群体间呈现 $F_{ST}$ 极值分化或富集适应性/抗性基因，并结合 Peng 2026 3D 基因组检验断点是否避开 TAD 边界、用 `SINGER` 估计相对年龄。
- **若否定（Negative / fallback outcome）**：
  1. 若 ≥ 80% 的候选大倒位在 `29` 同基因型对比中被证伪为组装翻转伪影，或短读长断点分型一致性普遍 < 75%，立即停止群体分型叙事，并入 `29` 发表高影响力的「组装倒位伪影审计」。
  2. 若所有真倒位均呈低频私有（MAF < 0.05）且无群体分化，则转向「组装级大倒位断点机制与 3D 染色质 TAD 边界约束」短文。

## 4. Paper skeleton

- **Working title**: Polymorphic Large Inversions Suppress Recombination and Shape Population Differentiation Across Cultivated and Wild Grapevines
- **Abstract beats**:
  - **Background**：大片段染色体倒位（≥ 50 kb）在野生植物和动物中常通过抑制杂合子重组将共适应等位基因锁定为超基因，但在高杂合木本作物葡萄中，多态大倒位的群体频率与演化作用几乎未知。
  - **Gap**：已有比较分析（如 Wang 2026）仅统计少量组装间的 SyRI 倒位数量，既未排除组装翻转错误，也未在群体短读长中完成断点分型或检验重组抑制。
  - **Method**：用 `SyRI` 与 `minigraph-cactus` 在 130+ 份组装中双路发现 ≥ 50 kb 倒位，以 `28` 错误掩膜和 `29` 同基因型底线去伪，在 72 对配对长短读长上校准 `PanGenie`/断点图分型器后扩展至 `08` 去克隆群体，并整合 `24` 重组图谱与 3D 染色质数据。
  - **Main results**：(1) 清除大量组装翻转伪影，确认一组经长读长验证且短读长可精准分型（一致性 ≥ 90%）的多态大倒位；(2) 证明多态大倒位在杂合携带者与群体 LD 中显著抑制局部重组，并揭示其断点在重复序列与 TAD 边界上的分布规律；(3) 识别出在栽培/野生及洲际谱系间高度分化的候选超基因倒位及其相对年龄。
  - **Significance**：首次在群体尺度上把葡萄大倒位从「组装清单」推进到「重组抑制与适应演化」实证，并给出严格防组装翻转伪影的通用基准。
- **Main figures (F1–F4)**:
  - **F1**：双路倒位发现、伪影过滤与 72 对长短读长断点分型验证。面板：A) 候选倒位过滤漏斗（原始 SyRI → `minigraph-cactus` 一致 → 剔除 `28` 错误掩膜与 `29` 同基因型假翻转 → 长读长跨越验证）；B) 72 对配对长短读长断点分型一致性与 MAF 分布；C) 染色体尺度真倒位基因组分布图。
  - **F2**：多态大倒位内部局部 PCA 与重组抑制实证。面板：A) 代表性大倒位的局部 PCA（经典三簇 AA/AB/BB 单倍型结构）与倒位内杂合度分布；B) 倒位内部 vs 同染色体侧翼等长窗口的 LD ($r^2$) 热图与 `24` 重组率对比；C) 1,000 次同 GC/同重复密度随机窗口置换检验 p 值分布。
  - **F3**：群体频率分化、相对年龄与候选适应性基因。面板：A) 东亚野生、北美野生、欧洲野生与栽培品种间的倒位等位频率地图与 $F_{ST}$ 极值；B) `SINGER` 估计的倒位单倍型相对年龄与驯化/谱系分化对比；C) 倒位区富集的抗性/发育/代谢候选基因与驯化扫描重叠。
  - **F4**：倒位断点形成机制与 3D 染色质结构约束。面板：A) 断点 ±5 kb 内反向重复（LTR/串联重复）富集（NAHR 机制检验）；B) 对接 Peng 2026 3D 基因组，检验真倒位断点相对 TAD 边界的避让或重合模式；C) `SynFlow` 风格代表性倒位共线性与基因表达影响案例。
- **Supplementary figures / tables**:
  - **Table S1**：`candidate_inversions_clean.bed`（全部通过过滤与长读长验证的 ≥ 50 kb 倒位坐标、长度、断点重复特征与验证状态）。
  - **Table S2**：被 `28` 错误掩膜或 `29` 同基因型对比剔除的假倒位审计表。
  - **Table S3**：72 对长短读长断点分型逐位点精确率/召回率/一致性表。
  - **Table S4**：`inversion_recomb_selection_summary.tsv`（群体频率、$F_{ST}$、LD 置换 p 值、TAD 距离、相对年龄与内部基因清单）。
  - **Figure S1**：所有通过验证的多态大倒位的局部 PCA（三簇检查）汇总图。
  - **Figure S2**：欧洲野生葡萄（*sylvestris*）仅靠短读长断点分型的敏感性与缺失率评估。
- **Results section outline**:
  1. *High-confidence inversion discovery after removing assembly-flip artifacts*：公开葡萄组装报出的大倒位里有多少是假翻转？过滤后留下多少真多态倒位？
  2. *Accurate population genotyping and suppressed recombination inside polymorphic inversions*：短读长断点分型有多准？多态倒位是否真实抑制了葡萄染色体局部重组？
  3. *Population differentiation, relative age, and candidate supergenes*：哪些倒位在野生与栽培或不同大洲谱系间高度分化？它们有多古老，锁住了什么基因？
  4. *Breakpoint repeat architecture and 3D chromatin constraints*：大倒位断点是如何产生的？它们是否避开 TAD 边界以维持顺式调控完整？
- **Discussion points**:
  1. 不做 `29` 同基因型审计和 `28` 错误掩膜就直接数 SyRI 倒位，会严重高估植物大倒位数量。
  2. 营养繁殖作物中倒位杂合子如何被长期固定和保留（结合葡萄高度杂合的栽培史）。
  3. 断点与 3D TAD 边界的关系提示结构变异演化受三维染色质拓扑约束。
  4. 局限：规则 D 中欧洲野生葡萄（*V. vinifera* ssp. *sylvestris*）仍缺染色体级组装，本课题的组装发现以栽培 T1 与东亚野生 T1/T2 为主，欧洲野生仅通过短读长断点分型估计频率，需在局限中透明声明。

## 5. AI-executable task list

| Task ID | 输入路径 / 登录号 | 命令级工具 | 产出文件名 | 成功判据 | 失败则停 / 换路 |
|---|---|---|---|---|---|
| `P17-T1` | `28` 的 `P3_vitis_pure` (~130 份 $2n=38$ 组装) + `PN40024.v5` + `28` 错误掩膜 + `29` 假倒位表 | `minimap2 -x asm5`, `syri`, `cactus-pangenome` (`minigraph-cactus`), `bedtools` | `candidate_inversions_raw.bed`, `candidate_inversions_clean.bed` | 双路一致且长读长跨越验证的 ≥ 50 kb 候选倒位输出干净 BED；假倒位表完全剔除 | 若 ≥ 80% 候选在 `29` 中证伪，停止群体分型，并入 `29` 做组装倒位伪影审计 |
| `P17-T2` | `candidate_inversions_clean.bed` + `PRJNA1021789` 72 对长短读长 + `08` 面板 CRAM | `PanGenie`, 局部断点图分型 + `samtools` 异常配对读长脚本 | `inv_benchmark_72.tsv`, `inversion_genotypes_pop.vcf.gz` | ≥ 5 个 MAF ≥ 0.05 倒位在 72 对样本中一致性 ≥ 90% | 若短读长一致性普遍 < 75%，仅保留长读长 72+ 份样本做组装级分析 |
| `P17-T3` | `inversion_genotypes_pop.vcf.gz` + `08` 的 `panel_unrelated_2nd` 中性 SNP + `24` 重组图谱 | `plink2` (局部 PCA 与 $r^2$), `vcftools` ($F_{ST}$), `SINGER`, Python 1,000 次置换脚本 | `inversion_recomb_selection_summary.tsv` | ≥ 2 个倒位在同 GC/同重复密度置换下 $p < 0.01$ 且呈现局部 PCA 三簇结构 | 若无显著重组抑制，转为低频结构重排与断点机制分析 |
| `P17-T4` | `candidate_inversions_clean.bed` + `25` TE 注释 + Peng 2026 3D TAD 边界 (`doi:10.1002/advs.202521838`) | `bedtools closest/fisher`, Python 断点富集与 TAD 距离检验 | `inversion_breakpoint_3d_audit.tsv` | 完成断点反向重复富集检验与 TAD 边界距离置换检验 | 若 Peng 2026 TAD 坐标需跨参考转换，先用 `Liftoff`/`halLiftover` 映射并校验坐标完整性 |

## 6. Data & methods already locked

- **核心参考与长短读长集**：`PN40024.v5` (`GCF_030704535.1`)；`PRJNA1021789` (72 对)；群体 `PRJNA393611`、`PRJNA994294`、`PRJEB95058`、`PRJNA388292`、`PRJNA1524368`；严禁混并 `PRJEB123002`。
- **2026 关键增量与划界**：Wang 2026 (`doi:10.1038/s41477-026-02442-1`)；Peng 2026 3D 基因组 (`doi:10.1002/advs.202521838`, PMID `41984514`)；`SynFlow` (Summo 2026, `doi:10.1093/bioinformatics/btag567`)；跨物种参照 Todesco 2020 (`doi:10.1038/s41586-020-2467-6`)。

## 7. Handoff to existing Jason repos

- **`vitis-pangenome`**：参考 `12_minigraph_cactus.sh`（注意是 `cactus-pangenome`）与 `15_pangenie_genotype.sh` 的思路，但生产必须在项目工作目录锁定工具版本，不裸路径调用。
- **`vitis-popgen` & `qbar`**：复用 `08` 面板与群体结构元数据，用 `qbar` 可视化倒位单倍型在不同祖先成分中的分布。
- **`paper-viz`**：复用局部 PCA、LD 热图与基因组共线性模板绘制 F1–F4。