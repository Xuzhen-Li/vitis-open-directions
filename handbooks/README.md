# Hands-on handbooks · 上手操作手册

English | 中文见下

Each handbook turns one project page into steps a person can start in the first week. The project pages stay the source for scope, gates and status; the handbooks add commands, inputs, outputs, deliverables and failure criteria. No handbook contains results.

Every handbook has the same six parts:

1. Question in one sentence
2. Why it can be done now (public data and existing material)
3. First week, step by step (commands or software, with inputs and outputs)
4. Links to public data, code and reference papers, including the figures those papers used
5. Expected figures and deliverables
6. Common pitfalls and failure criteria

| Order | Handbook | Project page | Depends on |
|---|---|---|---|
| 1 | [28 · Inclusion rules and versioned panels for Vitaceae genomes](28_hq_genome_inclusion_panels.md) | [28](../examples/vitis/projects/28-hq-genome-inclusion-panels/README.md) | — |
| 2 | [08 · Harmonised identity table for public resequencing panels](08_harmonised_sample_panel.md) | [08](../examples/vitis/projects/08-harmonised-sample-panel/README.md) | — |
| 3 | [29 · Concordance of republished assemblies](29_assembly_republish_concordance.md) | [29](../examples/vitis/projects/29-assembly-republish-concordance/README.md) | 28 |
| 4 | [30 · Resistance loci in hybrid rootstock haplotypes](30_rootstock_resistance_haplotypes.md) | [30](../examples/vitis/projects/30-rootstock-resistance-haplotypes/README.md) | 28 |
| 5 | [31 · Genome-wide STR variation](31_vitis_str_variation.md) | [31](../examples/vitis/projects/31-vitis-str-variation/README.md) | 08, 28 |
| 6 | [34 · Sequence-resolved copy-number haplotypes](34_vitis_paralog_resolved_cnv.md) | [34](../examples/vitis/projects/34-vitis-paralog-resolved-cnv/README.md) | 08, 28, 05 |
| 7 | [32 · De novo gene birth and turnover](32_vitis_de_novo_genes.md) | [32](../examples/vitis/projects/32-vitis-de-novo-genes/README.md) | 05, 08, 28 |
| 8 | [33 · Cell-type-resolved evolutionary constraint](33_vitis_celltype_constraint.md) | [33](../examples/vitis/projects/33-vitis-celltype-constraint/README.md) | 08, 28, 24 |
| 9 | [35 · Allelic and ectopic gene conversion](35_vitis_gene_conversion.md) | [35](../examples/vitis/projects/35-vitis-gene-conversion/README.md) | 08, 23, 24, 28 |
| 10 | [36 · Mutation spectra and methylation](36_vitis_mutation_spectra.md) | [36](../examples/vitis/projects/36-vitis-mutation-spectra/README.md) | 08, 13, 28, 35 |
| 11 | [37 · Protein-structure-aware constraint](37_vitis_structural_constraint.md) | [37](../examples/vitis/projects/37-vitis-structural-constraint/README.md) | 08, 28 |
| 12 | [38 · γ-triplication genes and domestication](38_vitaceae_paleologs.md) | [38](../examples/vitis/projects/38-vitaceae-paleologs/README.md) | 08, 24, 28 |

## Shared rules

- Work in a new directory outside this repository. Write each output as a new file.
- Use the three population panels of project 08. Do not merge the MAF-filtered PRJEB123002 call set with re-called WGS data.
- Lock thresholds and analysis choices in the preregistration before looking at pilot results.
- Commands are starting points checked against tool documentation where possible; check the help of the installed version before a full run.
- Reference [GCF_030704535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030704535.1/) (PN_T2T) unless a handbook says otherwise.

## Not yet covered

Projects 01–07 and 09–27 do not have handbooks yet.

---

# 上手操作手册

每份手册把一个课题页写成第一周就能开工的步骤。课题范围、门槛和状态仍以课题页为准；手册补充命令、输入、输出、交付物和失败判据。手册不含任何结果。

每份手册都有相同的六个部分：

1. 一句话科学问题
2. 为什么现在能做（公开数据和已有材料）
3. 第一周逐步操作（命令级或软件级，写明输入和输出）
4. 公开数据、代码和参考论文链接，包括这些论文用过的图
5. 预期图表与交付物
6. 常见坑与失败判据

| 顺序 | 手册 | 课题页 | 依赖 |
|---|---|---|---|
| 1 | [28 · 葡萄科基因组的纳入标准与版本化面板](28_hq_genome_inclusion_panels.md) | [28](../examples/vitis/projects/28-hq-genome-inclusion-panels/README.md) | — |
| 2 | [08 · 公开重测序群体的统一样本身份表](08_harmonised_sample_panel.md) | [08](../examples/vitis/projects/08-harmonised-sample-panel/README.md) | — |
| 3 | [29 · 重复发布组装之间的一致性](29_assembly_republish_concordance.md) | [29](../examples/vitis/projects/29-assembly-republish-concordance/README.md) | 28 |
| 4 | [30 · 杂交砧木单倍型中的抗性位点](30_rootstock_resistance_haplotypes.md) | [30](../examples/vitis/projects/30-rootstock-resistance-haplotypes/README.md) | 28 |
| 5 | [31 · 全基因组 STR 变异](31_vitis_str_variation.md) | [31](../examples/vitis/projects/31-vitis-str-variation/README.md) | 08, 28 |
| 6 | [34 · 序列分辨的拷贝数单倍型](34_vitis_paralog_resolved_cnv.md) | [34](../examples/vitis/projects/34-vitis-paralog-resolved-cnv/README.md) | 08, 28, 05 |
| 7 | [32 · 从头起源基因的产生与周转](32_vitis_de_novo_genes.md) | [32](../examples/vitis/projects/32-vitis-de-novo-genes/README.md) | 05, 08, 28 |
| 8 | [33 · 细胞类型分辨的演化约束](33_vitis_celltype_constraint.md) | [33](../examples/vitis/projects/33-vitis-celltype-constraint/README.md) | 08, 28, 24 |
| 9 | [35 · 等位与异位基因转换](35_vitis_gene_conversion.md) | [35](../examples/vitis/projects/35-vitis-gene-conversion/README.md) | 08, 23, 24, 28 |
| 10 | [36 · 突变谱与甲基化](36_vitis_mutation_spectra.md) | [36](../examples/vitis/projects/36-vitis-mutation-spectra/README.md) | 08, 13, 28, 35 |
| 11 | [37 · 基于蛋白质结构的编码变异约束](37_vitis_structural_constraint.md) | [37](../examples/vitis/projects/37-vitis-structural-constraint/README.md) | 08, 28 |
| 12 | [38 · γ 三倍化基因与驯化](38_vitaceae_paleologs.md) | [38](../examples/vitis/projects/38-vitaceae-paleologs/README.md) | 08, 24, 28 |

## 共用规则

- 在本仓库之外新建工作目录，每个输出都写成新文件。
- 使用课题 08 的三个群体面板。不要把按 MAF 过滤的 PRJEB123002 分型集与重新分型的 WGS 数据合并。
- 看试点结果之前，在预注册中锁定阈值和分析选择。
- 命令是起点，已尽量对照工具文档核对；全量运行前先查看所装版本的帮助。
- 除手册另有说明外，参考基因组用 [GCF_030704535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030704535.1/)（PN_T2T）。

## 尚未覆盖

课题 01–07 和 09–27 还没有手册。
