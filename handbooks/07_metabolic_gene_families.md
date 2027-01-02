# Handbook 07 · STS, TPS, CCD and LOX copy number across grape haplotypes
# 操作手册 07 · 葡萄单倍型中 STS、TPS、CCD 和 LOX 的拷贝数

Project page / 课题页: [README.md](../examples/vitis/projects/07-metabolic-gene-families/README.md) · Example loci reused in / 作为示例位点用于: [handbook 34](34_vitis_paralog_resolved_cnv.md), [handbook 35](35_vitis_gene_conversion.md)

**Status / 状态.** Audit class on the project page: `SCOOPED_OR_CROWDED` and says: leave archived. STS and TPS arrays serve as example loci in projects 34 and 35. Petersen 2026 finds that TPS expression rather than copy number explains aroma differences, and Lin 2026 resolves haplotype-specific TPS expression in Riesling.
课题页上的审查分类是 `SCOOPED_OR_CROWDED`，并写明保持归档。STS 和 TPS 阵列作为课题 34 和 35 的示例位点。Petersen 2026 发现解释香气差异的是 TPS 表达而不是拷贝数，Lin 2026 解析了雷司令中单倍型特异的 TPS 表达。

**Status decision (2027-01-02).** Closed. The project stays closed. The steps below are kept as a record.
**状态决定（2027-01-02）。** 已关闭。本课题保持关闭。下面的步骤作为记录保留。

## 1. Question in one sentence / 一句话科学问题

**EN.** How variable are STS, TPS, CCD and LOX copy numbers among grape haplotypes, and do tandem families turn over faster than single-copy controls?

**中文。** 葡萄单倍型之间 STS、TPS、CCD 和 LOX 的拷贝数差异有多大？串联基因家族是否比单拷贝对照周转得更快？

## 2. Why it can be done now / 为什么现在能做

- **EN.** Near-complete haplotypes make tandem arrays countable, and short-read panels can give depth-based copy number for one sample per clone group.
- **EN.** The project is archived because later work shifted the aroma question toward expression. The arrays remain useful examples for copy-number haplotypes and gene conversion.
- **中文。** 近完整单倍型使串联阵列可以计数，短读长群体可以对每个克隆组取一个样本，用深度估计拷贝数。
- **中文。** 该课题归档，是因为后续工作把香气问题转向了表达。这些阵列仍可作为拷贝数单倍型和基因转换的示例。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Inputs: haplotypes with QC (AM01, AM05), and reference proteins or family HMMs for STS, TPS, CCD and LOX. Day-1 output: `haplotype_qc.tsv` and `gene_name_map.tsv`. Keep the name map, because studies do not use the same gene names.
- **开始第一天之前。** 输入：经过质控的单倍型（AM01、AM05），以及 STS、TPS、CCD、LOX 的参考蛋白或家族 HMM。第一天的输出：`haplotype_qc.tsv` 和 `gene_name_map.tsv`。保留名称对照，因为不同研究的基因名并不相同。

Run only if the archived plan is reused as an example for projects 34 or 35.
只有把归档计划作为课题 34 或 35 的示例复用时才运行。

### Day 1 · Haplotypes and family seeds / 第 1 天：单倍型和家族种子

```bash
mkdir -p ~/vod_work/p07 && cd ~/vod_work/p07
# write the day-1 table as a new file; set -C refuses to replace an existing file
set -C
printf 'haplotype\taccession\tqc\n' > haplotype_qc.tsv
set +C
```

- Collect haplotypes and QC them (AM01, AM05).
- Collect reference proteins and family HMMs for STS, TPS, CCD, LOX, and matched single-copy controls. Keep a mapping table of gene names, because naming differs between studies.
- 收集单倍型并做质控（AM01、AM05）。收集 STS、TPS、CCD、LOX 以及匹配的单拷贝对照的参考蛋白和家族 HMM。不同研究的命名不同，要保留基因名对照表。

### Day 2 · Annotate families / 第 2 天：注释基因家族

```bash
miniprot -t 16 --gff haplotype.fasta family_proteins.fa > haplotype_families.gff
hmmsearch --tblout family.tbl family.hmm haplotype_proteins.fa
```

- **Output / 输出:** family tables per haplotype.

### Day 3 · Collapse check / 第 3 天：塌缩检查

```bash
minimap2 -ax map-hifi haplotype.fasta reads.fq.gz | samtools sort -o reads.bam
mosdepth --by tandem_arrays.bed -t 4 depth reads.bam
```

- Correct tandem-array counts only where read depth supports the correction; otherwise flag the array.
- 只有读长深度支持时才校正串联阵列计数，否则标记该阵列。

### Day 4 · Trees / 第 4 天：基因树

```bash
mafft --auto family.fa > family.aln.fa
iqtree2 -s family.aln.fa -m MFP -B 1000 -T AUTO
```

- Build gene trees and orthogroups (OrthoFinder) before any birth-death model.
- 在任何出生-死亡模型之前，先构建基因树和直系同源群（OrthoFinder）。

### Day 5 · Birth-death and depth-based copy number / 第 5 天：出生-死亡与基于深度的拷贝数

- Fit CAFE 5 with a background model on the species tree, following its documentation.
- In the short-read panel, use one sample per clone group (AM04 filters) and estimate copy number with mosdepth.
- 按 CAFE 5 文档，在物种树上用背景模型拟合。短读长群体中每个克隆组用一个样本（AM04 过滤），用 mosdepth 估计拷贝数。

## 4. Links / 链接

- Data / 数据: haplotype assemblies listed on the project page, starting from [DS01](../examples/vitis/data/DS01-pn40024-references/README.md), [DS02](../examples/vitis/data/DS02-grapepan-v1/README.md), [DS03](../examples/vitis/data/DS03-vitis-super-pangenome-72/README.md)
- Code / 代码: [miniprot](https://github.com/lh3/miniprot), [CAFE 5](https://github.com/hahnlab/CAFE5), [OrthoFinder](https://github.com/davidemms/OrthoFinder), [mosdepth](https://github.com/brentp/mosdepth), [AM08](../examples/vitis/analyses/AM08-gene-family-annotation/README.md)
- Reference studies and their figures / 参考研究及其图: Külheim et al. 2015, [doi:10.1186/s12864-015-1598-x](https://doi.org/10.1186/s12864-015-1598-x) (TPS phylogeny, a multi-gene cluster, gene structure, tissue expression); Tong et al. 2025, barley bHLH, [doi:10.1016/j.xplc.2024.101190](https://doi.org/10.1016/j.xplc.2024.101190) (genes per assembly and core/dispensable split, copy-number heatmap, duplication types); Lynch et al. 2025, [doi:10.1038/s41586-025-09065-0](https://doi.org/10.1038/s41586-025-09065-0) (pangenome architecture, SV frequencies, pathway copy number). Overlap: Petersen 2026, [doi:10.64898/2026.08.03.742548](https://doi.org/10.64898/2026.08.03.742548); Lin 2026, [doi:10.1093/jxb/erag448](https://doi.org/10.1093/jxb/erag448)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: copy number per haplotype; tandem families compared with single-copy controls.
- Fig. 2: birth-death rates on the species tree.
- Fig. 3: within-species copy-number polymorphism, wild versus cultivated.
- Deliverables if reused: family tables, collapse flags, name-mapping table, orthogroups.
- 若复用，交付物为：家族表、塌缩标记、命名对照表、直系同源群。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Tandem arrays collapse / 串联阵列塌缩 | Read-depth checks before counting |
| Gene names differ between studies / 不同研究基因名不同 | Keep a mapping table |
| Copy number treated as the aroma cause / 把拷贝数当作香气原因 | Later work points to expression; do not restart that claim here |
| Pseudogenes counted as intact copies / 把假基因计为完整拷贝 | Separate intact coding copies, as in project 34 |

**Failure criteria / 失败判据.** The project stays archived. If reused as an example, arrays without read support are not used for copy-number claims, and a missing name map stops comparisons across studies.
本课题保持归档。若作为示例复用，没有读长支持的阵列不用于拷贝数结论；缺少命名对照表时，停止跨研究比较。
