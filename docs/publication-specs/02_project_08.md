# 课题 08：公开重测序群体的统一样本身份表（可投稿规格）

- **状态**：OPEN（Tier 0 底座，全部群体遗传与分型课题的硬前提）
- **投稿定位**：数据资源与群体清洗基准论文（亦可作为大型群体研究的核心资源底座先行发布）
- **跨物种参照**：Urrestarazu et al. 2016 (*BMC Plant Biology*, `doi:10.1186/s12870-016-0818-0`, 欧洲苹果种质库跨集合克隆与同物异名清洗)

---

## 1. One-sentence claim

Joint calling and kinship-based deduplication across ~1,000–1,200 public grapevine whole-genome resequencing runs resolve pervasive cross-study clonal synonyms, cryptic second-degree pedigree networks, and BioProject batch artifacts into three versioned sample panels (`panel_dedup_clone`, `panel_unrelated_2nd`, and `panel_single_callset`).

## 2. Paper type

- Data resource and benchmark paper, plant population genetics: population genetics data resources（数据资源与基准论文，植物群体遗传学：群体遗传数据资源）。

## 3. Expected results

- **若成立（Positive outcome）**：
  1. 跨 DS10 (`PRJNA393611`)、DS12 (`PRJNA994294`)、DS02 (`PRJEB95058`) 等公开 WGS 队列统一比对 `PN40024.v5` (`GCF_030704535.1`) 并联合分型后，跨数据集已知同名克隆（如 Pinot Noir、Cabernet Sauvignon、Chardonnay）的 `KING` 克隆簇召回率 ≥ 98%，同时识别出未标注的同物异名（synonyms）与同名异物（homonyms）。
  2. `panel_unrelated_2nd` 中任意两样本 `KING` kinship 严格 < 0.0884；在中性位点 PCA 中，前两个主成分由地理与驯化结构主导，BioProject 批次解释方差 < 5%。
  3. 定量展示「把经 MAF 过滤的现成变异集 `PRJEB123002` 与自 call WGS 硬拼」对稀有等位频谱（SFS）、$F_{ST}$ 和 `ADMIXTURE` 造成的系统偏差，证明严禁混并的必要性。
- **若否定（Negative / fallback outcome）**：
  1. 若 2026 年底新公开批次（如 `PRJNA1224223`、`PRJNA1557274`）因捕获或平台偏倚导致批次解释方差 > 15%，直接将其隔离为独立验证队列，不并入主面板。
  2. 若受限队列 DS11（Dong 2023, 3,525 份）继续无法获取，完全不等待 DS11，先以约 1,000 份干净公开 WGS 冻结 v1 面板并投稿，未来解锁再发 v2。

## 4. Paper skeleton

- **Working title**: A Harmonised Identity Table and Kinship-Filtered Sample Panels for Public Grapevine Whole-Genome Resequencing
- **Abstract beats**:
  - **Background**：过去十年积累了上千份公开葡萄重测序数据，涵盖栽培品种、欧洲与东亚/北美野生种及砧木，但分散在十余个 BioProject，命名混乱且存在大量营养繁殖克隆重复。
  - **Gap**：不同研究各自使用不同参考基因组和过滤口径，缺少跨项目统一的克隆去重与亲缘网络表，且常把经 MAF 预过滤的现成 VCF 与原始 WGS 混用，扭曲频谱与选择信号。
  - **Method**：将公开原始 WGS 统一比对至 `PN40024.v5` 并做单一口径联合分型，结合 `KING` 亲缘矩阵、`VIVC` 系谱核对与批次方差分解，冻结三套版本化面板。
  - **Main results**：(1) 识别并归并跨项目克隆簇与错标样本，为每簇选出高深度低污染代表株；(2) 构建严格去除二级亲缘（`KING < 0.0884`）的无亲缘子集，消除 PCA 与选择扫描中的家系伪峰；(3) 定量证明混并 `PRJEB123002` 与自 call WGS 会严重扭曲 SFS 与 Tajima's D。
  - **Significance**：为 STR、大倒位、TE 多态、重组图谱与古 DNA 现代参考面板提供干净、可复现的样本身份底座。
- **Main figures (F1–F4)**:
  - **F1**：公开葡萄重测序数据全景与测序质量审计。面板：A) 各 BioProject 样本量、深度、比对率与污染率分布；B) 地理来源与分类群覆盖图；C) 跨项目同名异物与同物异名检出统计。
  - **F2**：全样本 `KING` 亲缘网络与克隆去重结构。面板：A) Kinship vs IBS0 散点图（标注 `PRJNA1244791` 三口之家阳性对照）；B) 核心栽培品种亲缘网络与最大克隆簇；C) 跨数据集已知克隆召回率验证。
  - **F3**：批次效应审计与「混并预过滤 VCF」陷阱量化。面板：A) 清洗前 vs 清洗后中性位点 PCA（按 BioProject 着色，批次方差 < 5%）；B) 合并 `PRJEB123002` 与自 call WGS 导致的 SFS 与 Tajima's D 偏移对照；C) 去克隆与去二级亲缘前后全基因组选择扫描假阳性峰对比。
  - **F4**：三套版本化面板规格与下游课题路由图。面板：A) `panel_dedup_clone`、`panel_unrelated_2nd`、`panel_single_callset` 样本量与分类群构成；B) 下游 7 个课题（`14, 17, 23, 24, 31, 34, 35`）面板调用决策树。
- **Supplementary figures / tables**:
  - **Table S1**：全量公开 WGS runinfo、测序深度、比对率、倍性/污染异常与质控通过标志。
  - **Table S2**：克隆簇归并表（每簇成员、跨项目同物异名、`VIVC` 编号对照、选定代表株）。
  - **Table S3**：疑似错标/同名异物样本警示清单。
  - **Table S4**：三套冻结面板文件清单与 `SHA256SUMS`。
  - **Figure S1**：按测序深度分层的杂合度与缺失率敏感性曲线。
  - **Figure S2**：北美野生 vs 欧洲栽培阴性对照对的 `KING` 分布（零假阳性合并验证）。
- **Results section outline**:
  1. *Uniform read-level processing and sample QC across public BioProjects*：原始公开数据里有多少低深度、高污染或元数据缺失样本？
  2. *Clonal redundancy, synonyms, and homonyms across collections*：不同项目之间重复测了多少同一品种？哪些样本贴错了标签？
  3. *Pedigree structure and batch-effect control*：二级亲缘网和 BioProject 批次如何影响 PCA 与选择扫描？混用 `PRJEB123002` 的具体代价是什么？
  4. *Three versioned panels ready for downstream analyses*：三套冻结面板的组成、校验和与使用边界是什么？
- **Discussion points**:
  1. 营养繁殖作物的群体遗传学必须先做克隆与二级亲缘清洗，否则有效样本量被严重高估。
  2. 为什么「只下 VCF 拼接」在葡萄中行不通，必须坚持单一口径从 FASTQ/CRAM 起跑。
  3. 公共库样本元数据（尤其 `VIVC` 编号与地理坐标）的系统性缺口及核对协议。
  4. 局限：受限队列 DS11 未纳入 v1；部分东亚与中亚野生样本深度 < 10×，下游课题须按需再设深度门槛。

## 5. AI-executable task list

| Task ID | 输入路径 / 登录号 | 命令级工具 | 产出文件名 | 成功判据 | 失败则停 / 换路 |
|---|---|---|---|---|---|
| `P08-T1` | `PRJNA393611` (DS10), `PRJNA994294` (DS12), `PRJEB95058` (DS02), `PRJNA1244791` (trio), 增量 `PRJNA1224223` & `PRJNA1557274` `[待确认]` | `curl` (ENA filereport API) + Python 清洗脚本 | `wgs_runinfo_raw.tsv`, `wgs_runinfo_qc_candidates.tsv` | 所有 BioProject runinfo 拉取完整，去重 SRR/ERR，标清平台与预估深度 | 若 `PRJNA1224223`/`1557274` 深度 < 5× 或非 WGS，自动移出主队列 |
| `P08-T2` | `wgs_runinfo_qc_candidates.tsv` + `PN40024.v5` (`GCF_030704535.1`) | `fastp`, `bwa-mem2 mem`, `samtools sort/markdup`, `mosdepth`, `GATK HaplotypeCaller` (GVCF) | `cram/*.cram`, `gvcf/*.g.vcf.gz`, `mapping_qc.tsv` | 先跑 chr18 试点通过；主队列覆盖度 ≥ 8× 且比对率 ≥ 85%；仅留 CRAM+gVCF 控制存储在 1–3 TB | 比对率 < 70% 或污染异常直接标记剔除；存储预警则按批次流式处理 |
| `P08-T3` | 联合分型双等位中性 SNP VCF（LD 剪枝后） | `plink2 --indep-pairwise`, `king -b --related --degree 3`, `plink2 --pca` | `king_kinship.kin0`, `clone_clusters.tsv`, `batch_pca_variance.tsv` | `PRJNA1244791` PO kinship ≈ 0.25、IBS0 ≈ 0；已知克隆召回 ≥ 98%；北美 vs 欧洲阴性对照零误合并 | 若某新批次在 PCA 前 2 主成分方差 > 15%，将该 BioProject 隔离为独立验证队列 |
| `P08-T4` | `clone_clusters.tsv` + `king_kinship.kin0` + `mapping_qc.tsv` | Python 最大独立集脚本（优先留深度最高、污染最低）+ `sha256sum` | `panel_dedup_clone.tsv`, `panel_unrelated_2nd.tsv`, `panel_single_callset.tsv`, `SHA256SUMS` | `panel_unrelated_2nd` 两两 kinship 严格 < 0.0884；三表无交叉 ID 冲突 | 若无亲缘子集样本数 < 200，输出 1st vs 2nd degree 敏感性表供复核 |

## 6. Data & methods already locked

- **核心公共 WGS**：`PRJNA393611` (DS10, 472 份)、`PRJNA994294` (DS12)、`PRJEB95058` (DS02)、`PRJNA1244791` (三口之家阳性对照)。
- **明确禁混并数据集**：`PRJEB123002` / `PRJEB123033`（已 MAF 过滤，严禁与自 call WGS 合并用于 SFS/中性检验，仅作批次陷阱对比）。
- **2026 增量待核验 WGS**：`PRJNA1224223`（47 runs, 2026-12-07）与 `PRJNA1557274`（中亚 WGS, 2026-11-17），品种清单与深度 `[待确认]`。
- **外部系谱与文献**：`VIVC` (`https://www.vivc.de/`, HTTP 200 已核)；de Miguel et al. 2026 (`doi:10.64898/2026.07.31.742002`)；Urrestarazu et al. 2016 (`doi:10.1186/s12870-016-0818-0`)。

## 7. Handoff to existing Jason repos

- **`vitis-popgen`**：三套冻结面板直接作为上游样本元数据表。**注意**（按 `CROSS_REPO_INTEGRATION.md`）：`vitis-popgen` 中的 `01b_clone_dedup.py` 是教学 toy script（并非 `KING`），生产步骤必须直接调用上游 `KING` 与 `PLINK2`。
- **`qbar`**：用 `panel_unrelated_2nd` 跑 `ADMIXTURE` 并用 `qbar` 绘制群体结构条图。
- **`grapevine-adna`**：直接复用 `panel_dedup_clone` 作为现代葡萄参考面板。
- **`grapevine-chip`**：仅统计目标芯片位点与本面板的重叠度作参考，不作全基因组过滤条件。