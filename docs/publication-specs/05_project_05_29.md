# 课题 05 + 29：统一流程下基因 PAV 误差来源审计与同基因型重发布一致性（可投稿规格）

- **状态**：PARTIAL_OVERLAP_REFRAME (05) + OPEN (29)（合并旗舰方法与资源论文）
- **投稿定位**：植物泛基因组方法审计与洁净注释资源论文（直接回应 Pierre 2026 暴露的跨研究 12.6% PAV 冲突，并为课题 `32` 提供洁净注释底座）
- **跨物种参照**：Hufford et al. 2021 (*Science*, `doi:10.1126/science.abg5289`, 26 份玉米 NAM 奠基系统一注释与基因 PAV 基准)

---

## 1. One-sentence claim

Using republished genome assemblies of the same grapevine cultivars as a near-zero biological truth floor, cross-pipeline re-annotation (`TOGA2`, `GeneCAD`, and `Liftoff`/`miniprot`) paired with `HMM-Flagger` masking decomposes reported pangenome gene presence-absence variation into assembly collapse, annotation-pipeline divergence, TE misannotation, and true biological gene loss.

## 2. Paper type

- Methods and resource paper, plant pangenomics: bioinformatics methods and pangenome benchmarks（方法与资源论文，植物泛基因组学：生物信息方法与泛基因组基准）。

## 3. Expected results

- **若成立（Positive outcome）**：
  1. 在 6–8 对同基因型重发布组装（PN40024 v4 vs v5 T2T、Cabernet Sauvignon 旧版 vs Khan 2025 T2T `PRJNA1286075`、Chardonnay 旧版 vs CAAS 2026 T2T `PRJNA1274132`、Riesling 旧版 vs FPS24 `PRJNA1453060/1453061`、Pinot Noir、Chasselas 芽变对 `PRJEB102557`）上，原始发布 GFF 的假性基因 PAV 率显著高于统一流程（预期下降 ≥ 50%），1,614 个单拷贝 BUSCO 核心基因假 PAV 率趋近于 0%。
  2. 将跨研究 ~12.6% PAV 分类冲突（Pierre 2026）定量拆解为四项贡献：(i) 组装缺失/塌缩（`HMM-Flagger` 命中）、(ii) 注释器口径差异（DNA 序列 `Liftoff`/`miniprot` 存在但 GFF 漏报）、(iii) TE 误注释为蛋白编码基因（`qa08_te_overlap.py` 命中）、(iv) 有读长跨越支持的真实生物学 PAV（在已知经典半合子缺失与 `VvMYBA1`/`Gret1` 阳性对照上准确召回）。
  3. 发布可复用的葡萄泛基因组 PAV 真实性分级标准（Gold / Silver / Artifact）与洁净统一注释 `clean_pangenome_annotation_v1.gff3`（直接交付课题 `32`）。
- **若否定（Negative / fallback outcome）**：
  1. 若部分重发布组装因源自不同克隆系而携带 > 5% 真实体细胞 SV 差异，先用课题 `08` 的 SNP/k-mer 核验 kinship ≥ 0.45 并用配对长读长剔除真实体细胞 SV 区，确保误差底线纯净。
  2. 若 `GeneCAD` 深度学习预测器在葡萄高杂合单倍型上外显子边界漂移大于 `TOGA2`，则以 `TOGA2` + `miniprot` 为主基准，`GeneCAD` 仅作独立对比臂。

## 4. Paper skeleton

- **Working title**: Dissecting Artifactual Versus True Gene Presence-Absence Variation in Grapevine Pangenomes Using Republished Same-Genotype Assemblies
- **Abstract beats**:
  - **Background**：植物泛基因组研究普遍将核心/可dispensable/私有基因比例作为核心结论，但近期跨研究比较（Pierre 2026）显示，同一批葡萄基因组的 PAV 分类冲突高达 12.6%。
  - **Gap**：现有研究缺乏「理论上应接近零生物学 PAV」的天然真值底线，无法把组装塌缩、注释软件差异和 TE 误标从真实基因丢失中定量拆开。
  - **Method**：汇集 6–8 个有独立重发布高质量组装的同一葡萄品种作为零差异真值对，在同批组装与代表性泛基因组面板上并行运行原始 GFF、`TOGA2`、`GeneCAD` 与 `Liftoff`/`miniprot`，叠加 `HMM-Flagger` 错误掩膜与 TE 重叠审计。
  - **Main results**：(1) 同基因型重发布对暴露出原始 GFF 中高比例的假性 PAV 与 SyRI 假断点底线；(2) 统一投影注释与错误掩膜将假性 PAV 压低 ≥ 50%，并定量拆解出四类误差贡献占比；(3) 建立 Gold/Silver/Artifact 三级 PAV 判据，在重算葡萄泛基因组核心/可dispensable 比例后给出大幅收紧的真实 PAV 估计与洁净注释集。
  - **Significance**：为植物泛基因组 PAV 研究提供可复制的误差审计协议，并直接为从头起源基因等对注释噪声极度敏感的下游课题扫清障碍。
- **Main figures (F1–F4)**:
  - **F1**：同基因型重发布配对集与「零生物学 PAV」误差底线（课题 `29` 核心）。面板：A) 6–8 对同品种重发布组装的连续性、分相与配对 GFF 概况；B) 原始 GFF 互映射假性 PAV 率与单拷贝 BUSCO 假缺失率；C) 同基因型对间的 SyRI 假结构断点底线。
  - **F2**：多注释流程交叉拆解四类 PAV 误差来源（课题 `05` 核心）。面板：A) 原始 GFF vs `TOGA2` vs `GeneCAD` vs `Liftoff`/`miniprot` 在同基因型对和 `P2_pilot_12` 上的假性 PAV 下降幅度；B) 桑基图/堆叠柱图展示 12.6% 冲突拆解为「组装塌缩 / 注释漏报 / TE 误标 / 真实 PAV」的定量占比；C) 阳性对照（已知真实基因缺失）召回率验证。
  - **F3**：哪些基因家族最容易被误判为可dispensable PAV？面板：A) 假性 PAV 在高重复区、着丝粒周边、串联阵列（NLR/TPS）与短单外显子基因中的富集倍数；B) 叠加 `25` 统一 TE 文库去污前后的「私有基因」缩水比例；C) 典型假 PAV vs 真 PAV 位点的读长覆盖与共线性浏览器案例。
  - **F4**：Gold/Silver/Artifact 分级标准与重算后的葡萄泛基因组 PAV 曲线。面板：A) 三级判据决策流程图；B) 过滤伪影前后泛基因组核心/软核心/壳层/私有基因比例重估；C) 对下游课题 `32`（从头基因候选过滤）的净化效果预览。
- **Supplementary figures / tables**:
  - **Table S1**：`republished_pairs_manifest.tsv`（同基因型配对列表、kinship 核验值、组装版本、GFF 来源与 N50）。
  - **Table S2**：`pav_error_decomposition.tsv`（全量基因在各注释器、DNA 投影、错误掩膜与 TE 重叠下的四类归因表）。
  - **Table S3**：Gold/Silver/Artifact 基因 PAV 分级清单及阳性对照验证表。
  - **Table S4**：`clean_pangenome_annotation_v1.gff3` 汇总统计与 `SHA256SUMS`。
  - **Figure S1**：同品种不同克隆系间真实体细胞 SV 剔除前后的敏感性对照。
  - **Figure S2**：`TOGA2`、`GeneCAD` 与 `Liftoff` 的外显子边界一致性与运行耗时对比。
- **Results section outline**:
  1. *Republished same-genotype assemblies define an empirical error floor for PAV and SV breakpoints*：同一品种两份高质量组装之间，原始 GFF 和 SyRI 到底报出多少假差异？
  2. *Cross-pipeline re-annotation decomposes reported PAV into four distinct sources*：组装塌缩、注释口径差异、TE 误标和真实生物学 PAV 各自占多大比例？
  3. *Genomic features and gene families prone to artifactual PAV*：哪些染色体区间和基因家族最容易被错误归入 dispensable/private？
  4. *A tiered PAV standard and clean pangenome annotation for grapevine*：按 Gold/Silver/Artifact 重算后，葡萄泛基因组的真实核心/可变基因比例是多少？
- **Discussion points**:
  1. 泛基因组研究若只把各家原始 GFF 放进 `OrthoFinder`，测到的很大一部分是「软件历史」而不是「演化历史」。
  2. 2026 年新发多份同品种 T2T 重测组装（Chardonnay、Cabernet Sauvignon、Riesling、Chasselas）提供了前所未有的天然质控标尺。
  3. Gold/Silver/Artifact 分级如何无缝接入下游从头基因（`32`）和拷贝数单倍型（`34`）。
  4. 局限：部分重发布对仍属不同克隆株，需要借助长读长排除真实体细胞 SV；深度注释器（`GeneCAD`）需 GPU 资源且依赖训练集物种距离。

## 5. AI-executable task list

| Task ID | 输入路径 / 登录号 | 命令级工具 | 产出文件名 | 成功判据 | 失败则停 / 换路 |
|---|---|---|---|---|---|
| `P0529-T1` | 同基因型配对组装（`GCF_030704535.1` PN40024 v5 vs v4, `PRJNA1286075` CabSauv T2T vs 旧版, `PRJNA1274132` Chardonnay T2T vs 旧版, `PRJNA1453060/1453061` Riesling, `PRJEB102557` Chasselas 等） | `minimap2 -x asm5`, `syri`, `mash` / `fastANI`, Python 配对审计脚本 | `republished_pairs_manifest.tsv`, `same_slot_syri_floor.tsv` | ≥ 6 对同基因型配对确认亲缘一致（ANI ≥ 99.5% 或 kinship ≥ 0.45）；输出 SyRI 假断点底线 | 若某对疑似不同品种（ANI < 98%），剔除并记录为错标警示 |
| `P0529-T2` | 同基因型对 + `28` 的 `P2_pilot_12` FASTA 与原始 GFF + `PN40024.v5` 参考注释 | `Liftoff`, `miniprot`, `TOGA2`, `GeneCAD` (单 GPU), `busco` | `reannotation_matrix.tsv`, `clean_pangenome_annotation_v1.gff3` | 单拷贝 BUSCO 假 PAV < 0.5%；同基因型对统一流程假 PAV 较原始 GFF 下降 ≥ 50% | 若 `GeneCAD` GPU 环境不可用，先以 `TOGA2` + `Liftoff` + `miniprot` 三路完成核心拆解 |
| `P0529-T3` | `reannotation_matrix.tsv` + `28` 错误掩膜 (`*.error_mask.bed`) + `25` 统一 TE 文库 (`Vitaceae_TElib_v1.fa`) | `bedtools intersect`, Python 四项归因脚本（参考 `qa08_te_overlap.py`） | `pav_error_decomposition.tsv`, `pav_gold_silver_artifact.tsv` | 100% 原始冲突位点归入四类之一；已知真实基因缺失阳性对照在 Gold 层召回 ≥ 90% | 若真实体细胞 SV 导致某对差异 > 5%，用配对长读长剔除真实体细胞 SV 区后重跑归因 |
| `P0529-T4` | `pav_gold_silver_artifact.tsv` + 20–50 份栽培/野生代表组装 | Python 泛基因组增长曲线与重抽样脚本 + `sha256sum` | `pangenome_pav_curves_clean.tsv`, `SHA256SUMS` | 输出过滤伪影前后的核心/软核心/壳层/私有基因比例与置信区间 | 若部分野生组装无配对长读长，在表中显式拆分为 `read-masked` 与 `unmasked` 两组曲线 |

## 6. Data & methods already locked

- **核心重发布对与基准**：`PN40024.v5` (`GCF_030704535.1`, Shi 2023, `doi:10.1093/hr/uhad061`)；Cabernet Sauvignon T2T (`PRJNA1286075`, Khan 2025, `doi:10.1101/2025.07.26.666927`)；Chardonnay T2T (`PRJNA1274132/1274134`, `GCA_062042557/062042554`)；Riesling FPS24 (`PRJNA1453060/1453061`)；Chasselas 芽变对 (`PRJEB102557`, `GCA_978850055/978846395`)；Sanger `drVitVini1` (`PRJEB114684/114685`)。
- **直接回应与工具引用**：Pierre 2026 (`doi:10.1093/g3journal/jkag168`)；`HapSolo2` (Yin 2026, `doi:10.64898/2026.10.02.756147`)；Gramene 2026 (Olson 2026, `doi:10.1093/nar/gkaf1260`)；跨物种参照 Hufford 2021 (`doi:10.1126/science.abg5289`)；`TOGA2`/`GeneCAD` 基线 DOI 见 `docs/SOURCES_CHECKED_20261228.tsv`。

## 7. Handoff to existing Jason repos

- **`gene-structure-annotation`**：参考 `qa08_te_overlap.py` 的 TE-CDS 重叠逻辑做去污门控（注意 `CROSS_REPO_INTEGRATION.md` 提示该仓示例 BUSCO/OMArk 值为模拟值，生产必须用真实运行结果）。
- **`vitis-pangenome`**：注意 `06_panacus_pav.sh` 画的是序列级增长曲线而非基因 PAV；本课题产出的洁净基因 PAV 矩阵直接补齐该仓基因级 PAV 缺口。
- **`paper-viz`**：复用 `figures/schematic/assembly-compare` 模板绘制同基因型配对对比与误差拆解图。