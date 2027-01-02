# Handbook 09 · Berry colour locus on a graph, kept as a teaching example
# 操作手册 09 · 图上的浆果颜色位点：保留为教学示例

Project page / 课题页: [README.md](../examples/vitis/projects/09-berry-colour-locus-graph/README.md)

**Status / 状态.** Audit class on the project page: `SCOOPED_OR_CROWDED` and says: leave archived and keep as a teaching example for graph genotyping. The colour locus is well studied, most recently Reynard 2025.
课题页上的审查分类是 `SCOOPED_OR_CROWDED`，并写明：保持归档，作为图分型的教学示例。颜色位点已被充分研究，最近的是 Reynard 2025。

**Status decision (2027-01-02).** Closed. The project stays closed and is kept as a teaching example for graph genotyping.
**状态决定（2027-01-02）。** 已关闭。本课题保持关闭，作为图分型的教学示例保留。

## 1. Question in one sentence / 一句话科学问题

**EN.** Can graph genotyping recover colour-locus haplotypes from short reads well enough to predict berry colour?

**中文。** 图分型能否从短读长中足够准确地恢复颜色位点单倍型，从而预测浆果颜色？

## 2. Why it can be done now / 为什么现在能做

- **EN.** Near-complete haplotypes contain the colour locus, including VvMybA1, VvMybA2 and the Gret1 insertion, and public panels can be genotyped through a locus graph.
- **EN.** Because the biology is already well described, the useful product is a worked graph-genotyping example, not a new colour study.
- **中文。** 近完整单倍型包含颜色位点，包括 VvMybA1、VvMybA2 和 Gret1 插入，公开群体可以通过位点图进行分型。
- **中文。** 由于相关生物学已被充分描述，有用的产出是一个完整的图分型示例，而不是新的颜色研究。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Needs PN_T2T and near-complete haplotype FASTA files, and `minimap2`. Day-1 output: one PAF per haplotype, then the locus FASTA set. On a later day, the PGGB line sets `-n` from the number of sequences in `locus_haplotypes.fa`.
- **开始第一天之前。** 需要 PN_T2T、近完整单倍型 FASTA，以及 `minimap2`。第一天的输出：每个单倍型一份 PAF，然后是位点 FASTA 集。后面某一天，PGGB 行根据 `locus_haplotypes.fa` 中的序列数设置 `-n`。

Teaching example only. Do not treat a pilot as a restart of the archived project.
仅作教学示例。不要把试点当作重新启动已归档的课题。

### Day 1 · Extract the locus / 第 1 天：提取位点

```bash
mkdir -p ~/vod_work/p09 && cd ~/vod_work/p09
minimap2 -cx asm5 pn_t2t.fasta hap01.fasta > hap01_vs_pn.paf
# cut the colour locus plus flanks from each near-complete haplotype
```

- Use near-complete haplotypes only for the graph.
- 建图只用近完整单倍型。

### Day 2 · Label haplotypes / 第 2 天：标注单倍型

```bash
miniprot -t 8 --gff locus_hap01.fa myb_proteins.fa > locus_hap01.miniprot.gff
blastn -query gret1.fa -subject locus_hap01.fa -outfmt 6 > locus_hap01.gret1.blast
```

- Annotate VvMybA1, VvMybA2, Gret1 and known deletions on each haplotype.
- 在每个单倍型上标注 VvMybA1、VvMybA2、Gret1 和已知缺失。

### Day 3 · Build the locus graph / 第 3 天：构建位点图

```bash
# replace N_HAPLOTYPES with the number of sequences in locus_haplotypes.fa
N_HAPLOTYPES=$(grep -c "^>" locus_haplotypes.fa)
pggb -i locus_haplotypes.fa -o pggb_colour -t 16 -n "$N_HAPLOTYPES"
```

- Follow the PGGB documentation and AM07 for the parameter set; record the version.
- 参数按 PGGB 文档和 AM07；记录版本。

### Day 4 · Accuracy on assemblies / 第 4 天：在有组装的样本上测准确度

```bash
# Giraffe writes GAM by default. Build the indexes first (vg autoindex or vg minimizer + distance index).
vg giraffe -Z colour.giraffe.gbz -d colour.dist -m colour.min -f reads_1.fq.gz -f reads_2.fq.gz > mapped.gam
vg pack -x colour.giraffe.gbz -g mapped.gam -o mapped.pack
vg call colour.giraffe.gbz -k mapped.pack > colour_calls.vcf
```

- Downsample reads from samples that also have assemblies, and compare graph genotypes with the assembly labels.
- 对同时有组装的样本做读长降采样，把图分型与组装标注对照。

### Day 5 · Public panels and colour records / 第 5 天：公开群体与颜色记录

- Genotype public panels with one sample per identity group from project 08.
- Compare with VIVC colour records. Colour records may be inconsistent; keep the source of each record.
- Colour sports can be periclinal chimeras: a change in one cell layer can appear in leaf DNA as a lower allele fraction rather than an absence. Which layer determines berry colour is [待确认] on the project page.
- 公开群体按课题 08 的每个身份组取一个样本进行分型。与 VIVC 颜色记录比较。颜色记录可能不一致，保留每条记录的来源。颜色芽变可能是周缘嵌合体：某一细胞层的变化在叶片 DNA 中可能表现为较低的等位基因比例，而不是完全缺失。哪一层决定浆果颜色，课题页标为 [待确认]。

## 4. Links / 链接

- Data / 数据: [DS01](../examples/vitis/data/DS01-pn40024-references/README.md), [DS02](../examples/vitis/data/DS02-grapepan-v1/README.md), [DS07](../examples/vitis/data/DS07-cultivated-16-pangenome/README.md), panels from [handbook 08](08_harmonised_sample_panel.md)
- Code / 代码: [PGGB](https://github.com/pangenome/pggb), [vg](https://github.com/vgteam/vg), [AM07](../examples/vitis/analyses/AM07-graph-build-and-genotype/README.md)
- Reference studies and their figures / 参考研究及其图: Zhou et al. 2022, tomato graph pangenome, [doi:10.1038/s41586-022-04808-9](https://doi.org/10.1038/s41586-022-04808-9) (graph pangenome, variant types and heritability, graph versus linear mapping); You et al. 2026, eggplant fruit colour, [doi:10.1038/s41467-026-69764-8](https://doi.org/10.1038/s41467-026-69764-8) (association of a structural haplotype with fruit colour, haplotype structure around the MYB gene). Overlap: Reynard 2025, [doi:10.1093/hr/uhaf069](https://doi.org/10.1093/hr/uhaf069)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: locus graph of all haplotypes used.
- Fig. 2: graph genotype versus recorded berry colour.
- Fig. 3: haplotype frequencies by group (descriptive).
- Deliverables for the teaching example: locus FASTA set, haplotype labels, locus graph, accuracy table.
- 教学示例的交付物：位点序列集、单倍型标注、位点图、准确度表。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Inconsistent colour records / 颜色记录不一致 | Keep sources; do not force one colour per name |
| Periclinal chimeras / 周缘嵌合体 | Do not read a lower allele fraction as absence |
| Graph built from incomplete loci / 用不完整位点建图 | Near-complete haplotypes only |
| Presenting the example as a new colour study / 把示例写成新的颜色研究 | Keep the archived teaching status |

**Failure criteria / 失败判据.** If downsampled reads from assembled samples do not recover the assembly labels, the graph is not ready for panel genotyping. The project stays archived either way.
如果有组装样本的降采样读长不能恢复组装标注，该图还不能用于群体分型。无论结果如何，本课题保持归档。
