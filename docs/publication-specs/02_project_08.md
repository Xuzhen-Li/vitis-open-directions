# 课题 08：公开重测序群体的统一样本身份表（可投稿规格）

- **状态**：OPEN（Tier 0 底座，全部群体遗传与分型课题的硬前提）
- **定位**：群体遗传数据资源与样本身份清洗基准论文
- **跨物种参照**：Urrestarazu et al. 2016 (*BMC Plant Biology*, `doi:10.1186/s12870-016-0818-0`, 欧洲苹果种质库跨集合克隆与同物异名清洗)；葡萄种质元数据数字化对照 Vezzulli et al. 2026 (*Sci Data*, `doi:10.1038/s41597-026-08482-8`)

---

## 1. One-sentence claim

Uniform read-level joint calling and ancestry-stratified kinship deduplication across ~1,000+ public grapevine whole-genome resequencing runs resolve cross-study clonal synonyms, cryptic second-degree pedigree networks, and BioProject batch artifacts into three versioned sample panels (`panel_dedup_clone`, `panel_unrelated_2nd`, and `panel_single_callset`).

## 2. Scientific domain & positioning

- **Plant genomics / Population genetics data resources & methodology**（群体数据资源与方法基准论文）。

## 3. Expected results

- **若成立（Positive outcome）**：
  1. 跨 DS10 (`PRJNA393611`, 实测 476 runs)、DS12 (`PRJNA994294`, 实测 324 runs)、DS02 (`PRJEB95058`, 实测 205 samples / 206 runs) 及增量 `PRJNA1224223` (实测 47 runs) 合计约 1,052 份公开 WGS 统一比对 `PN40024.v5` (`GCF_030704535.1`) 并联合分型，先按物种/大洲亚群分层（解决跨种混跑 `KING` 因群体结构导致 kinship 虚高的统计偏倚），再结合 `PC-Relate` 与 `KING` 完成克隆与亲缘识别；跨数据集已知同名克隆召回率 ≥ 98%（参照 Urrestarazu 2016 苹果跨库重复清洗精度）。
  2. `panel_unrelated_2nd` 在各亚群内部及全样本 `PC-Relate` 校正后任意两样本 kinship 严格 < 0.0884（二级亲缘理论下界 $2^{-3.5}$）；中性位点 PCA 前两主成分由地理与驯化结构主导，BioProject 批次解释方差（PERMANOVA $R^2$）< 5%。
  3. 定量展示把 MAF 预过滤现成变异集 `PRJEB123002` 与自 call WGS 硬拼对折叠频谱（folded SFS）、Tajima's D 与 $F_{ST}$ 造成的系统偏差，并说明为何严禁混并。
- **若否定（Negative / fallback outcome）**：
  1. 若 `PRJNA1224223` 等新批次因测序平台或文库构建导致 PERMANOVA 批次方差 > 15% 或映射率系统偏低，将其隔离为独立验证队列，不并入主面板。
  2. 受限队列 DS11（Dong 2023, 3,525 份）与零公开读长占位号 `PRJNA1557274` 均不阻塞 v1；先以实测可下载的 ~1,005–1,052 份干净公开 WGS 冻结 v1。

## 4. Paper skeleton

- **Working title**: A Harmonised Identity Table and Ancestry-Stratified Kinship Panels for Public Grapevine Whole-Genome Resequencing
- **Abstract beats**:
  - **Background**：公开库已积累逾千份葡萄全基因组重测序数据，横跨栽培品种、欧洲与东亚/北美野生种及砧木，但分散在多个 BioProject，命名混乱且营养繁殖克隆重复严重。
  - **Gap**：现有研究各自使用不同参考基因组和过滤口径，既缺乏跨项目克隆去重与亲缘清洗表，也常忽视跨种结构对 `KING` 亲缘估计的膨胀，或把 MAF 预过滤的 `PRJEB123002` 与原始 WGS 混拼。
  - **Method**：统一从原始 FASTQ/CRAM 比对至 `PN40024.v5` 并单一口径联合分型，采用「先亚群分层 + `PC-Relate` / `KING` 双核验」构建亲缘网，对接 `VIVC` 与 Vezzulli 2026 种质元数据核对同物异名，冻结三套版本化面板。
  - **Main results**：(1) 在 1,000+ 份实测可下载 WGS 中识别跨项目克隆簇、同物异名与错标样本，为每簇选出高深度低污染代表株；(2) 展示全局未校正 `KING` 在跨种葡萄样本上的 kinship 虚高，并给出经 `PC-Relate` 校正的严格无二级亲缘面板；(3) 定量证明混并 `PRJEB123002` 与自 call WGS 会严重扭曲 SFS 与 Tajima's D。
  - **Significance**：为下游 STR、大倒位、TE 多态、重组图谱与古 DNA 现代参考提供干净、可复现的样本底座。
- **Main figures (F1–F4)**:
  - **F1**：1,000+ 份公开葡萄 WGS 质量与元数据审计。面板：A) 各 BioProject 实测样本量、测序深度、比对率与污染率分布；B) 地理来源与分类群覆盖；C) 对照 `VIVC` 与 Vezzulli 2026 检出的同物异名与同名异物统计。
  - **F2**：亚群分层 + `PC-Relate`/`KING` 亲缘网络与克隆去重。面板：A) 未校正全局 `KING` vs `PC-Relate` 校正后的 Kinship–IBS0 对比（标注 `PRJNA1244791` 三口之家阳性对照及跨种虚高纠偏）；B) 核心栽培品种亲缘网络与最大克隆簇；C) 跨数据集已知克隆召回率验证。
  - **F3**：批次效应审计与混并 `PRJEB123002` 陷阱量化。面板：A) 清洗前后中性位点 PCA（按 BioProject 着色，附 PERMANOVA $R^2$）；B) 混并 `PRJEB123002` 与自 call WGS 的 SFS 和 Tajima's D 偏移；C) 去克隆与去二级亲缘前后选择扫描假阳性峰对比。
  - **F4**：三套版本化面板规格与下游课题路由。面板：A) 三套面板样本量、深度分布与分类群构成；B) 下游 7 个课题（`14, 17, 23, 24, 31, 34, 35`）面板调用与最低深度决策树。
- **Supplementary figures / tables**:
  - **Table S1**：全量实测 WGS runinfo、深度、比对率、倍性/污染异常与质控标志。
  - **Table S2**：克隆簇归并表（成员、跨项目同物异名、`VIVC` 编号对照、选定代表株）。
  - **Table S3**：疑似错标/同名异物样本警示清单。
  - **Table S4**：三套冻结面板文件清单与 `SHA256SUMS`。
  - **Figure S1**：按测序深度分层的杂合度、缺失率与单倍型基因型质量敏感性曲线。
  - **Figure S2**：北美野生 vs 欧洲栽培阴性对照对的 `PC-Relate` 与 `KING` 分布对比。
- **Results section outline**:
  1. *Uniform read-level processing and sample QC across 1,000+ public WGS runs*：实测可下载的公开队列里有多少低深度、高污染或元数据缺失样本？
  2. *Clonal redundancy, synonyms, and homonyms across collections*：不同项目重复测了多少同一品种？哪些样本贴错标签？
  3. *Ancestry-stratified kinship estimation and batch-effect control*：跨种混跑 `KING` 会造成多少假亲缘？`PC-Relate` 与去批次后如何纠偏？混用 `PRJEB123002` 的代价是什么？
  4. *Three versioned panels and depth-tiered subsets for downstream studies*：三套冻结面板的组成、校验和与使用边界是什么？
- **Discussion points**:
  1. 营养繁殖作物的群体遗传学必须先做克隆与二级亲缘清洗，否则有效样本量与选择信号都会失真。
  2. 跨亚种/跨种混合队列中必须使用结构稳健的 `PC-Relate` 或亚群内 `KING`，不能盲用全局 `KING`。
  3. 为什么「只下 VCF 拼接」在葡萄中不可行，必须坚持单一口径从原始读长起跑。
  4. 局限：受限队列 DS11 与零公开读长占位号 `PRJNA1557274` 暂未纳入 v1；部分野生样本深度 < 10×，下游课题须按需截取 ≥ 15× 子集。

## 5. AI-executable task list

| Task ID | 输入路径 / 登录号 | 命令级工具 | 产出文件名 | 成功判据 | 失败则停 / 换路 |
|---|---|---|---|---|---|
| `P08-T1` | 实测可下载队列：`PRJNA393611` (476), `PRJNA994294` (324), `PRJEB95058` (205), `PRJNA1244791` (57, trio), `PRJNA1224223` (47)；排除 `PRJEB123002` 与零读长 `PRJNA1557274` | `curl` (ENA filereport API) + Python 清洗脚本 | `wgs_runinfo_raw.tsv`, `wgs_runinfo_qc_candidates.tsv` | 拉齐 ≥ 1,000 份实测可下载 Illumina WGS，去重 SRR/ERR，标清预估深度 | 若 `PRJNA1224223` 预估深度 < 5× 或非 WGS，移出主队列 |
| `P08-T2` | `wgs_runinfo_qc_candidates.tsv` + `PN40024.v5` (`GCF_030704535.1`) | `fastp`, `bwa-mem2 mem`, `samtools sort/markdup`, `mosdepth`, `GATK HaplotypeCaller` / `DeepVariant` (GVCF) + 按 5 Mb 窗口并行 `GLnexus` 联合分型 + Python 等位深度比多倍体筛查 | `cram/*.cram`, `gvcf/*.g.vcf.gz`, `mapping_qc.tsv`, `polyploid_excluded.tsv` | chr18 试点通过；深度 ≥ 8×；**按分类群分层比对率门槛**（*V. vinifera* ≥ 85%，北美/东亚野生 *Vitis* ≥ 75%，*Muscadinia* 单独标注不按 *Euvitis* 误删）；疑似多倍体单列 `polyploid_excluded.tsv` | 远低于同分类群下限或污染异常剔除；`GLnexus` 内存吃紧缩小窗口至 2 Mb |
| `P08-T3` | 联合分型双等位中性 SNP VCF（LD 剪枝后） | `plink2 --indep-pairwise`, `plink2 --pca`, R `GENESIS` (`pcair` + `pcrelate`), 分亚群 `king -b --related --degree 3`, R `vegan::adonis2` (PERMANOVA) | `pcrelate_kinship.tsv`, `king_within_clade.kin0`, `clone_clusters.tsv`, `batch_permanova.tsv` | `PRJNA1244791` PO kinship ≈ 0.25、IBS0 ≈ 0；跨项目已知克隆召回 ≥ 98%；主面板 BioProject PERMANOVA $R^2 < 5\%$ | 若某新批次 PERMANOVA $R^2 > 15\%$，将该 BioProject 隔离为独立验证队列 |
| `P08-T4` | `clone_clusters.tsv` + `pcrelate_kinship.tsv` + `mapping_qc.tsv` | Python 最大独立集脚本（优先留深度最高、污染最低，同步产出 `>=15x` 高深度子集标志）+ `sha256sum` | `panel_dedup_clone.tsv`, `panel_unrelated_2nd.tsv`, `panel_single_callset.tsv`, `SHA256SUMS` | `panel_unrelated_2nd` 两两 `PC-Relate` kinship 严格 < 0.0884；三表无交叉 ID 冲突 | 若无亲缘子集样本数 < 200，输出 1st vs 2nd degree 敏感性表供复核 |

## 6. Data & methods already locked

- **实测可下载核心 WGS（2026-12-31 ENA Portal API 实核）**：`PRJNA393611` (476 runs/samples)、`PRJNA994294` (324 runs/samples)、`PRJEB95058` (206 runs / 205 samples)、`PRJNA1244791` (182 runs / 57 samples，含三口之家 WGS+WGBS+RNA-seq)、`PRJNA1224223` (47 runs/samples，具体品种清单待 `P08-T1` 展开 `[待确认]`)。
- **禁混并集与零数据占位号**：`PRJEB123002` / `PRJEB123033`（已 MAF 过滤，严禁并入主 callset，仅作批次陷阱实验）；`PRJNA1557274`（2026-12-31 实测 ENA 与 NCBI 均为 0 runs `[待确认]`，已移出主队列）。
- **外部系谱与文献**：`VIVC` (`https://www.vivc.de/`, HTTP 200)；Vezzulli et al. 2026 (*Sci Data*, `doi:10.1038/s41597-026-08482-8`)；de Miguel et al. 2026 (`doi:10.64898/2026.07.31.742002`)；Urrestarazu et al. 2016 (`doi:10.1186/s12870-016-0818-0`)。

## 7. Handoff to existing Jason repos

- **`vitis-popgen`**：三套冻结面板直接作为上游样本元数据表。**生产边界**（按 `CROSS_REPO_INTEGRATION.md`）：`01b_clone_dedup.py` 是教学 toy script，生产步骤直接调用上游 `GENESIS` (`PC-Relate`)、`KING` 与 `PLINK2`。
- **`qbar`**：用 `panel_unrelated_2nd` 跑 `ADMIXTURE` 并用 `qbar` 出群体结构条图。
- **`grapevine-adna`**：复用 `panel_dedup_clone` 作为现代参考面板。
- **`grapevine-chip`**：仅统计目标位点重叠度作参考，不作全基因组过滤。

## 8. Known risks and open objections

- **跨项目真实测序深度不均（8×–30×）**：即使统一比对和联合分型，低深度样本（8×–12×）在高杂合葡萄上仍存在轻微杂合等位丢失（allelic dropout）。因此所有面板必须附带 `depth_ge15x` 标志，供对基因型精度敏感的课题（`31`, `34`）直接切高深度子集。
- **公共元数据与 `VIVC` 命名脱节**：部分 SRA 样本仅标品种俗名或编号，无 `VIVC` ID；只能靠基因型聚类与已知参照株反推，无法核实的部分保留为 `unmatched_accession` 而不强行贴标。
- **约 10^4 CPU-h 联合分型算力与内存瓶颈**：千人级单窗口 `GATK GenomicsDBImport` 易内存溢出，已改为按 5 Mb 窗口并行 `GLnexus`（或分块联合分型）并强制 chr18 试点先行。
- **少数栽培无核/巨峰系多倍体品种**：通过杂合等位深度比（0.33/0.67 或 0.25/0.75 峰）提前检出并单列 `polyploid_excluded.tsv`，防止破坏二倍体 `PC-Relate`/`KING` 假设。