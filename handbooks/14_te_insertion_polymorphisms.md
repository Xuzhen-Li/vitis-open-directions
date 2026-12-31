# Handbook 14 · TE insertion polymorphisms in cultivated grape from graph genotyping
# 操作手册 14 · 栽培葡萄的图泛基因组 TE 插入多态（含 solo-LTR）

Project page / 课题页: [README.md](../examples/vitis/projects/14-te-insertion-polymorphisms-cultivated/README.md) · Depends on / 依赖: [handbook 08](08_harmonised_sample_panel.md), [handbook 28](28_hq_genome_inclusion_panels.md), project 25

## 1. Question in one sentence / 一句话科学问题

**EN.** How common are polymorphic TE insertions in cultivated grape, which families are young, and do solo-LTR ratios differ between pangenome compartments?

**中文。** 栽培葡萄中多态性 TE 插入有多常见，哪些家族是年轻的，solo-LTR 比例在泛基因组不同区室之间是否不同？

## 2. Why it can be done now / 为什么现在能做

- **EN.** Haplotype-resolved assemblies for insertion discovery are public (DS02, DS03, DS07), and short-read panels for genotyping are public (DS10, DS12).
- **EN.** PN_T2T has a published TE annotation (Zenodo 7751391), and a curated grape TE library is available from the TE-Lib catalogue.
- **EN.** Ma 2026 studied TE variants and climatic adaptation with population genomics; the project page describes it as graph-based TE variation in *V. amurensis*. The cultivated compartment and solo-LTR ratios remain the open part.
- **中文。** 用于发现插入的分相组装已公开（DS02、DS03、DS07），用于分型的短读长群体也已公开（DS10、DS12）。PN_T2T 有已发表的 TE 注释（Zenodo 7751391），TE-Lib 目录中有整理好的葡萄 TE 文库。Ma 2026 用群体基因组学研究了 TE 变异与气候适应的关系，课题页将其描述为山葡萄的图 TE 变异。栽培区室和 solo-LTR 比例仍是待解决的部分。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Day-1 output: the Zenodo file list, then the collected inputs (PN_T2T, its TE annotation, the curated TE library, and 3–5 pilot haplotypes). If the Zenodo API returns HTTP 403, open doi:10.5281/zenodo.7751391 in a browser and copy the file names.
- **开始第一天之前。** 第一天的输出：Zenodo 文件列表，然后是收集到的输入（PN_T2T、其 TE 注释、整理好的 TE 文库，以及 3–5 个试点单倍型）。如果 Zenodo API 返回 HTTP 403，在浏览器中打开 doi:10.5281/zenodo.7751391 并抄下文件名。

### Day 1 · Inputs / 第 1 天：输入

```bash
mkdir -p ~/vod_work/p14 && cd ~/vod_work/p14
curl -s https://zenodo.org/api/records/7751391 | python3 -c 'import json,sys; [print(f["key"], f["size"]) for f in json.load(sys.stdin)["files"]]'
```

- Collect PN_T2T, its TE annotation, the curated TE library (record sha256), and 3–5 haplotype assemblies for the pilot.
- 收集 PN_T2T、其 TE 注释、整理好的 TE 文库（记录 sha256），以及试点用的 3–5 个单倍型组装。

### Day 2 · Annotate pilot haplotypes / 第 2 天：注释试点单倍型

```bash
RepeatMasker -pa 8 -lib grape_te_library.fa -xsmall -gff -dir rm_hap01 hap01.fasta
# structural LTR detection for intact and solo LTRs
LTR_retriever -genome hap01.fasta -inharvest hap01.harvest.scn -threads 8
```

### Day 3–4 · Call insertions between haplotypes / 第 3–4 天：在单倍型之间判断插入

```bash
minimap2 -ax asm5 --eqx pn_t2t.fasta hap01.fasta > hap01_vs_pn.sam
syri -c hap01_vs_pn.sam -r pn_t2t.fasta -q hap01.fasta -k -F S
```

- Intersect insertions and deletions from SyRI with TE annotations on both sides; keep events whose inserted or deleted sequence is a TE.
- Record coordinates on PN_T2T, TE family, length, and which haplotype carries the insertion.
- 把 SyRI 的插入和缺失与两侧的 TE 注释交叉；保留插入或缺失序列为 TE 的事件。记录 PN_T2T 坐标、TE 家族、长度，以及哪个单倍型携带插入。

### Day 4–5 · Graph genotyping pilot / 第 4–5 天：图分型试点

- Add the pilot insertions to a graph and genotype short reads of samples that also have assemblies, so assembly state is the truth.
- Downsample reads to the depth of the population panels and measure genotyping accuracy per TE family.
- 把试点插入加入图，对同时有组装的样本的短读长分型，以组装状态为真值。把读长降采样到群体面板的深度，按 TE 家族测量分型准确率。

## 4. Links / 链接

- Data / 数据: [DS02](../examples/vitis/data/DS02-grapepan-v1/README.md), [DS03](../examples/vitis/data/DS03-vitis-super-pangenome-72/README.md), [DS07](../examples/vitis/data/DS07-cultivated-16-pangenome/README.md), [DS10](../examples/vitis/data/DS10-reseq-472-vitis/README.md), [DS12](../examples/vitis/data/DS12-reseq-204-magris2021/README.md), [Zenodo 7751391](https://doi.org/10.5281/zenodo.7751391)
- Code / 代码: [SyRI](https://github.com/schneebergerlab/syri), [RepeatMasker](https://github.com/Dfam-consortium/RepeatMasker), [EDTA](https://github.com/oushujun/EDTA), [LTR_retriever](https://github.com/oushujun/LTR_retriever), [PanGenie](https://github.com/eblerjana/pangenie), [GraffiTE](https://github.com/cgroza/GraffiTE), [TE-Lib workflow](https://github.com/Xuzhen-Li/TE-Lib/blob/main/docs/WORKFLOW.md)
- Reference studies / 参考研究: Ma 2026, *V. amurensis* graph TE variation, [doi:10.1038/s41467-026-70026-w](https://doi.org/10.1038/s41467-026-70026-w); Ou et al. 2019, EDTA, [doi:10.1186/s13059-019-1905-y](https://doi.org/10.1186/s13059-019-1905-y); Ebler et al. 2022, PanGenie, [doi:10.1038/s41588-022-01043-w](https://doi.org/10.1038/s41588-022-01043-w)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: TIP frequency spectrum against SNPs, after clone collapse.
- Fig. 2: genotyping accuracy by TE family and depth.
- Fig. 3: solo versus intact LTRs and LTR ages by pangenome compartment.
- Deliverables: TE annotations per haplotype, TIP catalogue, TIP genotypes, accuracy table, solo/intact table.
- 交付物：各单倍型 TE 注释、TIP 目录、TIP 基因型、准确率表、solo/完整 LTR 表。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Assembly gaps or collapses read as insertions / 把组装缺口或塌缩当作插入 | Check flanking alignment and long-read support where available |
| Clones counted as independent samples / 把克隆当作独立样本 | One sample per identity group (project 08) |
| Different TE libraries per haplotype / 各单倍型用不同 TE 文库 | One curated library for all haplotypes |
| Short-read genotyping of nested or young insertions / 短读长分型嵌套或年轻插入 | Report accuracy per family; drop families below the accuracy floor |
| Methylation arm without MM/ML tags / 没有 MM/ML 标签却做甲基化部分 | Check submitted BAMs of PRJEB106155 and PRJEB100755 first [to confirm]; ENA FASTQ cannot carry tags |

**Failure criteria / 失败判据.** If genotyping accuracy on assembly-truth samples is below the preregistered floor for most families, restrict population results to families that pass and report the rest from assemblies only.
如果在以组装为真值的样本上，大多数家族的分型准确率低于预注册下限，群体结果只保留通过的家族，其余只根据组装报告。
