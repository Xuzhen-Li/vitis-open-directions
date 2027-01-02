# Handbook 33 · Cell-type-resolved evolutionary constraint in grapevine
# 操作手册 33 · 葡萄细胞类型分辨的演化约束

Project page / 课题页: [README.md](../examples/vitis/projects/33-vitis-celltype-constraint/README.md) · Depends on / 依赖: [handbook 08](08_harmonised_sample_panel.md), [handbook 28](28_hq_genome_inclusion_panels.md), project 24

**Novelty audit (2027-01-02).** Open. Grapevine single-cell and single-nucleus studies from 2023 to 2027 describe development and disease, including the multi-organ atlas of Bonarota 2026 (Plant Journal, [10.1111/tpj.71277](https://doi.org/10.1111/tpj.71277)), whose abstract covers cell identity across organs and does not report evolutionary constraint. A search combining grapevine, cell type and evolution, selection or constraint returned no grapevine cell-type constraint study. Details: [novelty audit](../examples/vitis/NOVELTY_AUDIT_31_38_20270102.md).
**新颖性审查（2027-01-02）。** 开放。2023 年至 2027 年的葡萄单细胞和单核研究描述发育和病害，包括 Bonarota 2026（Plant Journal，[10.1111/tpj.71277](https://doi.org/10.1111/tpj.71277)）的多器官图谱；其摘要讨论跨器官的细胞身份，没有报告演化约束。把葡萄、细胞类型与进化、选择或约束组合检索，没有找到葡萄细胞类型层面的约束研究。

## 1. Question in one sentence / 一句话科学问题

**EN.** After controlling for expression, gene length, GC, recombination, duplication class and gene age, do genes specific to particular cell types show different evolutionary constraint, and is domestication selection enriched in particular cell types?

**中文。** 在控制表达量、基因长度、GC、重组率、重复类型和基因年龄之后，特定细胞类型特异的基因是否表现出不同的演化约束？驯化选择是否富集在特定细胞类型中？

## 2. Why it can be done now / 为什么现在能做

- **EN.** The multi-organ single-nucleus atlas of Bonarota 2026 covers 9 organs and 46 cell types ([PRJNA1457451](https://www.ebi.ac.uk/ena/browser/view/PRJNA1457451), 18 samples, all from Pixie), and the authors released the workflow ([Pixie_snRNAseq_atlas](https://github.com/mariasoleb/Pixie_snRNAseq_atlas)). The atlas paper did not analyse evolution.
- **EN.** A second leaf single-nucleus dataset ([PRJNA1295527](https://www.ebi.ac.uk/ena/browser/view/PRJNA1295527)) has uninoculated controls for replication, and bulk RNA-seq across genotypes ([PRJNA565689](https://www.ebi.ac.uk/ena/browser/view/PRJNA565689)) allows a marker conservation check.
- **EN.** Population variation comes from the public resequencing panels through project 08.
- **中文。** Bonarota 2026 的多器官单核图谱覆盖 9 个器官、46 种细胞类型（PRJNA1457451，18 个样本，全部来自 Pixie），作者公开了分析流程（Pixie_snRNAseq_atlas）。图谱论文没有做演化分析。
- **中文。** 第二个叶片单核数据集（PRJNA1295527）有未接种对照可用于复现；跨基因型的 bulk RNA-seq（PRJNA565689）可用于检查标记基因的保守性。群体变异通过课题 08 从公开重测序群体获得。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Day-1 output: the control-sample lines, then `gai_della_targets.tsv`. A matched control title with `base_count` 0 is not a usable control. On 2027-01-01, SRR34726563 was such a control run.
- **开始第一天之前。** 第一天的输出：对照样本行，然后是 `gai_della_targets.tsv`。标题匹配对照但 `base_count` 为 0 的 run 不能算可用对照。2027-01-01 时，SRR34726563 就是这样一条对照 run。

### Day 1 · Lock the GA/DELLA gene set and find control samples / 第 1 天：锁定 GA/DELLA 基因集并找出对照样本

Pixie is a dwarf line derived from Pinot Meunier with the dominant gibberellin-insensitive VvGAI1 (DELLA) mutation, so cell-type gene sets are defined in that genotype.
Pixie 是源自黑皮诺莫尼耶的矮化品系，携带显性的赤霉素不敏感 VvGAI1（DELLA）突变，因此细胞类型基因集是在这个基因型中定义的。

```bash
mkdir -p ~/vod_work/p33 && cd ~/vod_work/p33
curl -s "https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJNA1295527&result=read_run&fields=run_accession,sample_accession,sample_title,library_source,base_count&format=tsv" -o PRJNA1295527.filereport.tsv
grep -i 'control\|mock\|uninoc' PRJNA1295527.filereport.tsv
```

- Write `gai_della_targets.tsv` from published grapevine GA/DELLA studies, with the DOI for each gene. Lock it before analysis.
- **Gate G4:** at least 2 uninoculated control leaf samples; otherwise drop replication.
- 根据已发表的葡萄 GA/DELLA 研究写出 `gai_della_targets.tsv`，每个基因附 DOI，分析前锁定。门槛 G4：至少 2 个未接种对照叶片样本，否则去掉复现部分。

### Day 2 · Download the atlas data and the authors' workflow / 第 2 天：下载图谱数据和作者流程

```bash
curl -s "https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJNA1457451&result=read_run&fields=run_accession,sample_accession,sample_title,fastq_ftp,fastq_md5&format=tsv" -o PRJNA1457451.filereport.tsv
git clone https://github.com/mariasoleb/Pixie_snRNAseq_atlas.git
```

If the authors deposited a processed count matrix, start from it and keep the raw-read route as a check.
如果作者存放了处理好的计数矩阵，从矩阵开始，把原始读长路线留作核对。

### Day 3–4 · Rebuild the atlas on one organ / 第 3–4 天：在一个器官上重建图谱

```python
import scanpy as sc
ad = sc.read_10x_h5("organ1_filtered_feature_bc_matrix.h5")
sc.pp.filter_cells(ad, min_genes=200)
sc.pp.filter_genes(ad, min_cells=3)
sc.pp.normalize_total(ad, target_sum=1e4); sc.pp.log1p(ad)
sc.pp.highly_variable_genes(ad); sc.pp.pca(ad)
sc.pp.neighbors(ad); sc.tl.leiden(ad); sc.tl.umap(ad)
ad.write("organ1_pilot.h5ad")
```

- Compare rebuilt labels with the published labels. **Gate G1:** label agreement >= 0.9.
- 将重建的标签与发表的标签比较。门槛 G1：标签一致率 >= 0.9。

### Day 4–5 · Pseudobulk and specificity / 第 4–5 天：伪批量与特异性

- Aggregate counts to organ × sample pseudobulk. Nuclei are never the unit of inference.
- Compute continuous cell-type specificity per gene (Yanai τ) from pseudobulk means.
- 把计数汇总为器官 × 样本的伪批量，细胞核从不作为推断单位。用伪批量均值计算每个基因的连续细胞类型特异性（Yanai τ）。

```python
import numpy as np
def tau(x):
    x = np.asarray(x, float); x = x / x.max()
    return ((1 - x).sum()) / (len(x) - 1)
```

## 4. Links / 链接

- Data / 数据: [PRJNA1457451](https://www.ebi.ac.uk/ena/browser/view/PRJNA1457451), [PRJNA1295527](https://www.ebi.ac.uk/ena/browser/view/PRJNA1295527), [PRJNA565689](https://www.ebi.ac.uk/ena/browser/view/PRJNA565689), [PRJNA393611](https://www.ebi.ac.uk/ena/browser/view/PRJNA393611), [PRJNA994294](https://www.ebi.ac.uk/ena/browser/view/PRJNA994294), [PRJEB95058](https://www.ebi.ac.uk/ena/browser/view/PRJEB95058)
- Code / 代码: [Pixie_snRNAseq_atlas](https://github.com/mariasoleb/Pixie_snRNAseq_atlas), [Scanpy](https://github.com/scverse/scanpy), [scvi-tools](https://github.com/scverse/scvi-tools), [SAMap](https://github.com/atarashansky/SAMap), [HyPhy](https://github.com/veg/hyphy), [OrthoFinder](https://github.com/davidemms/OrthoFinder)
- Reference studies and their figures / 参考研究及其图: Bonarota 2026, [doi:10.1111/tpj.71277](https://doi.org/10.1111/tpj.71277); Yan 2025, rice single-cell chromatin atlas, [doi:10.1038/s41477-025-02106-6](https://doi.org/10.1038/s41477-025-02106-6); Wang 2026, Brassicaceae root cell types, [doi:10.1038/s41467-026-73270-2](https://doi.org/10.1038/s41467-026-73270-2); Marand 2025, maize, [doi:10.1126/science.ads6601](https://doi.org/10.1126/science.ads6601)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: atlas UMAP and distribution of cell-type specificity.
- Fig. 2: evolutionary constraint by cell type after covariate control (effect estimates with block-clustered CIs).
- Fig. 3: cross-organ stability and constraint, with the GA/DELLA exclusion sensitivity test.
- Fig. 4: cell-type distribution of domestication signal (circular block-shift permutation).
- Fig. 5: replication in uninoculated control leaves.
- Deliverables: label agreement table, pseudobulk matrices, per-gene specificity table, model table with VIF.
- 交付物：标签一致率表、伪批量矩阵、每个基因的特异性表、带 VIF 的模型表。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Treating nuclei as replicates / 把细胞核当重复 | Pseudobulk by organ × sample |
| Pixie DELLA mutation changing cell-type expression / Pixie 的 DELLA 突变改变细胞类型表达 | Sensitivity test excluding GA/DELLA targets and inflorescence genes |
| Expression level confounding constraint / 表达量混杂约束 | Include spline of log mean expression and other covariates |
| Gene-level Fisher tests for sweep enrichment / 用基因水平 Fisher 检验做清除富集 | Circular block-shift permutation, >= 5,000 shifts, BH-FDR across 46 cell types |
| Using infected leaves for replication / 用感染叶片做复现 | Uninoculated controls only |

**Failure criteria / 失败判据.** G1 < 0.9: stop and resolve labels. VIF > 5: residualise or use matched strata. Fewer than 2 control leaf samples: drop replication. GA/DELLA exclusion changes the sign of the effect: downgrade to exploratory.
G1 < 0.9：停止并解决标签问题。VIF > 5：残差化或用匹配分层。对照叶片样本少于 2 个：去掉复现。排除 GA/DELLA 基因后效应符号改变：降为探索性结果。
