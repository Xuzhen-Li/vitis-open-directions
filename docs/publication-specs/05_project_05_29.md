# 课题 05 + 29：统一流程下基因 PAV 误差来源审计与同基因型重发布一致性（可投稿规格）

- **状态**：PARTIAL_OVERLAP_REFRAME (05) + OPEN (29)（合并旗舰方法与资源论文；直接回应 Pierre 2026 `doi:10.1093/g3journal/jkag168` 暴露的跨研究 12.6% PAV 冲突，并与 Callipo 2026 *Genome Biol* `doi:10.1186/s13059-026-04184-x` 的克隆体细胞变异图谱明确区分）
- **定位**：植物泛基因组方法审计与洁净注释资源论文
- **跨物种参照**：Hufford et al. 2021 (*Science*, `doi:10.1126/science.abg5289`, 26 份玉米 NAM 奠基系统一注释与基因 PAV 基准)

---

## 1. One-sentence claim

Stratifying republished assemblies of the same grapevine cultivars into same-accession technical replicates and inter-clone pairs, cross-pipeline re-annotation (`TOGA2`, `Liftoff`/`miniprot`, and `GeneCAD`) paired with diploid-aware `HMM-Flagger` masking decomposes reported pangenome gene presence-absence variation into assembly collapse, annotation divergence, TE misannotation, somatic clone divergence, and true biological gene loss.

## 2. Scientific domain & positioning

- **Plant genomics / Bioinformatics methods & pangenome benchmarks**（泛基因组误差审计方法与洁净注释资源）。

## 3. Expected results

- **若成立（Positive outcome）**：
  1. 在实测可下载的同品种重发布配对集上（严格拆分为两层：**层 A 同株系/同 DNA 技术重复对**如 PN40024 v4 vs v5 T2T；**层 B 同品种不同克隆系重发布对**如 Chardonnay 既有组装 vs CAAS 2026 T2T `GCA_062042557`、Chasselas 芽变对 `PRJEB102557`、Sanger `drVitVini1` vs 既有参考、Pinot Noir 既有公开组装对等，共 ≥ 5 对），量化原始发布 GFF 的假性基因 PAV 底线与 SyRI 假断点底线；统一流程在层 A 同株系对上使假性 PAV 下降 ≥ 50%（以 1,614 个单拷贝 BUSCO 核心基因假 PAV < 0.5% 为底线参照），并在层 B 克隆对上用配对长读长剥离真实体细胞 SV（呼应 Callipo 2026）。
  2. 将跨研究 ~12.6% PAV 分类冲突（Pierre 2026）定量拆解为五项归因：(i) 组装缺失/塌缩（`HMM-Flagger` 命中）、(ii) 注释器口径差异（`Liftoff`/`miniprot` DNA 存在但 GFF 漏报）、(iii) TE 误标为蛋白编码基因（`qa08_te_overlap.py` 命中）、(iv) 同品种不同克隆系真实体细胞 SV、(v) 有读长跨越支持的真实品种间生物学 PAV（在已知半合子缺失与 `VvMYBA1`/`Gret1` 阳性对照上准确召回）。
  3. 发布可复用的 Gold / Silver / Artifact PAV 真实性分级标准与洁净统一注释 `clean_pangenome_annotation_v1.gff3`（直接交付课题 `32`）。
- **若否定（Negative / fallback outcome）**：
  1. 因 2026-12-31 实测 `PRJNA1286075`（CabSauv T2T）与 `PRJNA1453060`（Riesling FPS24）均为 0 runs / 0 assemblies，若在现有可下载库中层 A 同株系配对仅剩 1–2 对，则以 PN40024 多版本为金标准层 A，辅以层 B 克隆配对（经长读长过滤真实体细胞 SV 后作为误差上界），绝不把克隆体细胞差异混充为纯技术误差。
  2. 若 `GeneCAD` 深度学习预测器在葡萄高杂合单倍型上外显子边界漂移大于 `TOGA2` 或 GPU 不可用，以 `TOGA2` + `Liftoff` + `miniprot` 三路为主基准，`GeneCAD` 作独立对比臂。

## 4. Paper skeleton

- **Working title**: Dissecting Technical Artifacts, Somatic Clone Divergence, and True Gene Presence-Absence Variation in Grapevine Pangenomes
- **Abstract beats**:
  - **Background**：植物泛基因组研究普遍将核心/可变/私有基因比例作为核心结论，但跨研究比较（Pierre 2026）暴露同一批葡萄基因组的 PAV 分类冲突高达 12.6%。
  - **Gap**：现有研究既缺乏「同株系重发布」的技术误差底线，也未把百年克隆品种的真实体细胞 SV 从组装塌缩、注释软件差异和 TE 误标中定量拆开。
  - **Method**：将实测可下载的同品种重发布组装按同株系与同品种不同克隆系分层，在配对集与代表泛基因组上并行运行原始 GFF、`TOGA2`、`Liftoff`/`miniprot` 与 `GeneCAD`，叠加双单倍型感知 `HMM-Flagger` 掩膜与统一 TE 文库去污。
  - **Main results**：(1) 建立同株系技术底线与克隆体细胞上界，揭示原始 GFF 中高比例假性 PAV 与 SyRI 假断点；(2) 统一投影注释与掩膜将技术性假 PAV 压低 ≥ 50%，并定量拆解 12.6% 冲突的五类来源；(3) 提出 Gold/Silver/Artifact 分级标准，重估葡萄泛基因组真实核心/可变基因比例并产出洁净注释集。
  - **Significance**：为植物泛基因组提供可复现的误差审计协议，并直接为从头起源基因等对注释噪声高度敏感的下游课题扫清障碍。
- **Main figures (F1–F4)**:
  - **F1**：分层同品种重发布配对集与误差底线（课题 `29` 核心）。面板：A) 层 A（同株系）与层 B（不同克隆系）配对组装概况与 ANI/kinship 校验；B) 原始 GFF 假性 PAV 率与单拷贝 BUSCO 假缺失率；C) SyRI 假结构断点底线（区分技术翻转 vs 长读长证实的克隆体细胞 SV）。
  - **F2**：多注释流程交叉拆解五类 PAV 误差来源（课题 `05` 核心）。面板：A) 原始 GFF vs `TOGA2` vs `Liftoff`/`miniprot` vs `GeneCAD` 的假性 PAV 降幅；B) 桑基图/堆叠柱图展示 12.6% 冲突的五项归因占比；C) 已知真实基因缺失阳性对照在 Gold 层的召回率。
  - **F3**：高危假性 PAV 基因家族与染色体特征。面板：A) 假性 PAV 在着丝粒周边、串联阵列（NLR/TPS）与短单外显子基因中的富集倍数；B) 叠加 `25` 统一 TE 文库去污前后的「私有基因」缩水幅度；C) 典型假 PAV vs 真实体细胞缺失 vs 真实品种间 PAV 的读长覆盖轨道案例。
  - **F4**：Gold/Silver/Artifact 分级标准与重算后的葡萄泛基因组 PAV 曲线。面板：A) 三级判据决策流程图；B) 过滤伪影前后核心/软核心/壳层/私有基因比例重估（附重抽样置信区间，拆分为 `read-masked` 与 `unmasked` 两组）；C) 对下游课题 `32` 候选从头基因的净化预览。
- **Supplementary figures / tables**:
  - **Table S1**：`republished_pairs_manifest.tsv`（分层标签 Layer A/B、实测可下载 GCA、ANI/kinship、GFF 来源、N50）。
  - **Table S2**：`pav_error_decomposition.tsv`（全量基因五项归因明细）。
  - **Table S3**：Gold/Silver/Artifact 分级表与阳性对照验证明细。
  - **Table S4**：`clean_pangenome_annotation_v1.gff3` 汇总统计与 `SHA256SUMS`。
  - **Figure S1**：层 B 克隆配对中长读长证实的真实体细胞 SV 剔除前后的误差底线敏感性。
  - **Figure S2**：`TOGA2`、`Liftoff`、`miniprot` 与 `GeneCAD` 外显子边界一致性与算力耗时对比。
- **Results section outline**:
  1. *Stratified same-genotype assemblies separate technical error floors from somatic clone divergence*：同株系重发布与不同克隆系重发布各自报出多少假 PAV 与假 SyRI 断点？
  2. *Cross-pipeline re-annotation decomposes reported PAV into five sources*：组装塌缩、注释口径、TE 误标、体细胞 SV 和真实品种间 PAV 各占多大比例？
  3. *Genomic features and gene families prone to artifactual PAV*：哪些区间和基因家族最容易被误归入 dispensable/private？
  4. *A tiered PAV standard and clean pangenome annotation for grapevine*：按 Gold/Silver/Artifact 重算后，葡萄泛基因组的真实核心/可变基因比例是多少？
- **Discussion points**:
  1. 直接把各家原始 GFF 放进 `OrthoFinder` 测到的大多是软件历史而非演化历史。
  2. 百年无性繁殖品种的不同克隆株已存在真实体细胞 SV（Callipo 2026），审计时必须把「同株系技术重复」与「跨克隆重发布」严格分层。
  3. Gold/Silver/Artifact 分级如何无缝接入下游从头基因（`32`）和拷贝数单倍型（`34`）。
  4. 局限：纯 DNA 同源投影（`Liftoff`/`TOGA2`）无法直接证明某预测基因是否在靶组装中保留转录与翻译活性，仅能排除「DNA 明明在却被 GFF 漏报」的假缺失。

## 5. AI-executable task list

| Task ID | 输入路径 / 登录号 | 命令级工具 | 产出文件名 | 成功判据 | 失败则停 / 换路 |
|---|---|---|---|---|---|
| `P0529-T1` | 实测可下载同品种配对组装：`GCF_030704535.1` PN40024 v5 vs v4 (层 A)、Chardonnay 既有组装 vs `GCA_062042557` (`PRJNA1274132`)、Chasselas 芽变对 `PRJEB102557` (`GCA_978850055/978846395`)、Sanger `drVitVini1` (`PRJEB114684/114685`)、Pinot Noir 等（排除零公开数据的 `PRJNA1286075`/`PRJNA1453060`） | `minimap2 -x asm5`（双单倍型先做 `hap1/hap2` 4 组全交叉按最高同源性自动配对同源单倍型，防单倍型编号互换伪影）, `syri`, `fastANI`, Python 分层审计脚本 | `republished_pairs_manifest.tsv`, `same_slot_syri_floor.tsv` | ≥ 5 对实测可下载配对完成同源单倍型对齐与 ANI ≥ 99.5% 校验并标 Layer A/B；输出 SyRI 假断点与体细胞 SV 拆解表 | 任何配对 ANI < 98% 剔除并记为错标警示；若两组装间存在单倍型切换（switch error）单列统计 |
| `P0529-T2` | 同品种配对 + `28` 的 `P2_pilot_12` FASTA 与原始 GFF + `PN40024.v5` 参考 GFF | 双向互投影 `Liftoff`, `miniprot`, `TOGA2`, `GeneCAD` (可选单 GPU), ORF 完整性检查, `compleasm`/`busco` | `reannotation_matrix.tsv`, `clean_pangenome_annotation_v1.gff3` | 双向互投影覆盖非参考基因并标注完整 ORF vs 假基因化；单拷贝 BUSCO 假 PAV < 0.5%；层 A 同株系假 PAV 较原始 GFF 下降 ≥ 50% | 若 GPU 不可用，以 `TOGA2` + `Liftoff` + `miniprot` 三路双向投影完成核心拆解 |
| `P0529-T3` | `reannotation_matrix.tsv` + `28` 错误掩膜 + `25` `Vitaceae_TElib_v1.fa` + 层 B 配对长读长 | `bedtools intersect`, Python 五项归因脚本（参考 `qa08_te_overlap.py`） | `pav_error_decomposition.tsv`, `pav_gold_silver_artifact.tsv` | 100% 原始冲突归入五类之一；已知真实基因缺失阳性对照在 Gold 层召回 ≥ 90% | 若层 B 某对缺配对长读长无法验证体细胞 SV，将其体细胞/技术项合并标为 `upper_bound` |
| `P0529-T4` | `pav_gold_silver_artifact.tsv` + 20–50 份栽培/野生代表组装 | Python 分类群分层平衡重抽样脚本（分别输出「仅栽培 *V. vinifera*」与「跨物种 *Vitis*」曲线）+ `sha256sum` | `pangenome_pav_curves_clean.tsv`, `SHA256SUMS` | 输出分层平衡后的核心/软核心/壳层/私有比例与 95% CI，避免栽培样本过密扭曲属级曲线 | 显式拆分为 `read-masked` vs `unmasked` 以及 `vinifera-only` vs `genus-wide` |

## 6. Data & methods already locked

- **实测可下载重发布配对**：`PN40024.v5` (`GCF_030704535.1`, Shi 2023, `doi:10.1093/hr/uhad061`) vs v4；Chardonnay T2T (`PRJNA1274132/1274134`, `GCA_062042557/062042554`)；Chasselas 芽变对 (`PRJEB102557`, `GCA_978850055/978846395`, 54 runs 实测可下)；Sanger `drVitVini1` (`PRJEB114684/114685`, `GCA_984886605/984886625`)；Pinot Noir 既有公开组装对。
- **已降级 `[待确认]` 占位号**：`PRJNA1286075`（CabSauv T2T, Khan 2025）与 `PRJNA1453060/1453061`（Riesling FPS24）于 2026-12-31 实测 ENA/NCBI 均为 0 runs / 0 assemblies。
- **核心文献**：Pierre 2026 (`doi:10.1093/g3journal/jkag168`)；Callipo 2026 (*Genome Biol*, `doi:10.1186/s13059-026-04184-x`)；`HapSolo2` (Yin 2026, `doi:10.64898/2026.10.02.756147`)；Gramene 2026 (Olson 2026, `doi:10.1093/nar/gkaf1260`)；Hufford 2021 (`doi:10.1126/science.abg5289`)。

## 7. Handoff to existing Jason repos

- **`gene-structure-annotation`**：参考 `qa08_te_overlap.py` 逻辑做去污门控（注意该仓示例 BUSCO/OMArk 值为模拟值，生产一律用真实运行结果）。
- **`vitis-pangenome`**：`06_panacus_pav.sh` 为序列级增长曲线，本课题洁净基因 PAV 矩阵直接补齐其基因级 PAV 缺口。
- **`paper-viz`**：复用 `figures/schematic/assembly-compare` 模板绘制同基因型配对对比图。

## 8. Known risks and open objections

- **参考基因组依赖偏倚（reference projection bias）**：以 `PN40024.v5` 为投影起点调用 `Liftoff`/`TOGA2` 只能审计参考中存在的基因，会天然漏掉「仅存在于野生葡萄或非 PN40024 品种的新增基因（non-reference dispensable genes）」。必须在正文明确采用双向互投影（reciprocal projection）并仅对可互投影基因做误差归因。
- **DNA 存在 ≠ 功能基因存在**：`Liftoff`/`miniprot` 证明某基因序列在靶组装中未丢失，但若存在移码/提前终止密码子（假基因化），在功能层面仍可能是「表达缺失」。因此 Gold/Silver 分级中必须显式增加 ORF 完整性（无内部终止/移码）子标签。