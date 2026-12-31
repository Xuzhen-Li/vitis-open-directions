# Handbook 27 · Model-based analysis of TEs and tandem repeats across Vitaceae reference genomes
# 操作手册 27 · 基于模型的葡萄科参考基因组转座元件与串联重复序列分析

Project page / 课题页: [README.md](../examples/vitis/projects/27-model-based-te-and-tandem-repeats/README.md) · Depends on / 依赖: [handbook 28](28_hq_genome_inclusion_panels.md), [handbook 25](25_te_annotation_methods.md)

## 1. Question in one sentence / 一句话科学问题

**EN.** How have TEs and tandem repeats jointly shaped genome size, centromere and repeat-array turnover across Vitaceae, and what can leakage-controlled sequence models add beyond homology- and structure-based annotation?

**中文。** TE 和串联重复如何共同塑造葡萄科的基因组大小、着丝粒和重复阵列的更替？在同源和结构注释之外，控制了泄漏的序列模型还能提供什么？

## 2. Why it can be done now / 为什么现在能做

- **EN.** The project folder already holds a genome catalogue: [genome_set_ok_compact.tsv](../examples/vitis/projects/27-model-based-te-and-tandem-repeats/data/genomes/genome_set_ok_compact.tsv) and [catalogue_dropped_512_reasons.tsv](../examples/vitis/projects/27-model-based-te-and-tandem-repeats/data/genomes/catalogue_dropped_512_reasons.tsv).
- **EN.** Across the core set, assembly size spans an 11-fold range, from 281.70 Mb to 3,111.49 Mb, which gives a strong genome-size contrast.
- **EN.** Plant sequence models (PlantCaduceus, PlantCAD2, AgroNT, GPN) are public, so model scores can be compared with k-mer and GC baselines.
- **中文。** 课题文件夹里已有基因组目录：[genome_set_ok_compact.tsv](../examples/vitis/projects/27-model-based-te-and-tandem-repeats/data/genomes/genome_set_ok_compact.tsv) 和 [catalogue_dropped_512_reasons.tsv](../examples/vitis/projects/27-model-based-te-and-tandem-repeats/data/genomes/catalogue_dropped_512_reasons.tsv)。核心集合中组装大小相差 11 倍（281.70 Mb 到 3,111.49 Mb），基因组大小的对比很强。植物序列模型（PlantCaduceus、PlantCAD2、AgroNT、GPN）已公开，可以把模型评分与 k-mer 和 GC 基线比较。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Set `REPO`. In the catalogue, column 3 is genus and column 5 is level. Day-1 output: the printed counts, then a reconciliation table against the 249 primaries of handbook 28.
- **开始第一天之前。** 设置 `REPO`。目录中第 3 列是属，第 5 列是等级。第一天的输出：打印出的计数，然后是与手册 28 的 249 个主版本对照的表。

### Day 1 · Read the catalogue / 第 1 天：阅读目录

```bash
mkdir -p ~/vod_work/p27 && cd ~/vod_work/p27
# set REPO to the local clone of this repository
: "${REPO:?set REPO to the local clone}"
C="$REPO/examples/vitis/projects/27-model-based-te-and-tandem-repeats/data/genomes/genome_set_ok_compact.tsv"
head -1 "$C"
awk -F'\t' 'NR>1{print $3}' "$C" | sort | uniq -c
awk -F'\t' 'NR>1{print $5}' "$C" | sort | uniq -c
```

- Reconcile the catalogue with the 249 primaries of handbook 28; record differences.
- 把目录与手册 28 的 249 个主版本对照，记录差异。

### Day 2 · Download a pilot set / 第 2 天：下载试点集合

- Choose one assembly per genus in the core set (Vitis, Muscadinia, Ampelopsis, Parthenocissus, Cissus, Tetrastigma), preferring chromosome-level assemblies.
- 核心集合中每个属选一个组装（Vitis、Muscadinia、Ampelopsis、Parthenocissus、Cissus、Tetrastigma），优先选染色体级组装。

```bash
while read acc; do datasets download genome accession "$acc" --include genome --filename "$acc.zip"; unzip -n "$acc.zip" -d "$acc"; done < pilot_accessions.txt
```

### Day 3–4 · Baseline repeat annotation / 第 3–4 天：基线重复注释

```bash
RepeatMasker -pa 8 -lib grape_te_library.fa -xsmall -gff -dir rm_pilot pilot.fasta
trf pilot.fasta 2 7 7 80 10 50 500 -d -h
```

- Use the pipeline recommended by handbook 25 once it is chosen; until then use one fixed baseline for all pilot assemblies.
- Summarise TE fraction per superfamily, tandem-repeat fraction, and assembly size.
- 手册 25 选出推荐流程后使用该流程；在此之前，所有试点组装使用同一个固定基线。汇总各超家族 TE 占比、串联重复占比和组装大小。

### Day 4–5 · Genome-size scaling pilot / 第 4–5 天：基因组大小关系试点

- Plot TE content and tandem-repeat content against assembly size across the pilot assemblies.
- Keep lineage-aware splits in mind: haplotypes of the same accession and homologous regions must not be split across training and test sets for later model work.
- 在试点组装上画 TE 含量、串联重复含量与组装大小的关系。注意按谱系划分：同一材料的单倍型和同源区域不能在后续模型工作中分到训练集和测试集两边。

## 4. Links / 链接

- Data / 数据: [DS16](../examples/vitis/data/DS16-vitaceae-assembly-index/README.md), [genome catalogue summary](../examples/vitis/projects/27-model-based-te-and-tandem-repeats/data/genomes/genome_set_ok_summary.md)
- Code / 代码: [RepeatMasker](https://github.com/Dfam-consortium/RepeatMasker), [EDTA](https://github.com/oushujun/EDTA), [PlantCAD2](https://github.com/plantcad/plantcad)
- Reference studies / 参考研究: He et al. 2023, [doi:10.1111/jse.12850](https://doi.org/10.1111/jse.12850); Sims et al. 2021, [doi:10.1038/s41467-020-20728-6](https://doi.org/10.1038/s41467-020-20728-6)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: repeat composition across Vitaceae genera.
- Fig. 2: repeat content versus genome size.
- Fig. 3: centromeric satellite and HOR turnover, including the chr7 fusion region.
- Deliverables: pilot repeat summaries, catalogue reconciliation table, lineage-aware split file.
- 交付物：试点重复序列汇总、目录对照表、按谱系划分的文件。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Contig-level assemblies underestimating repeats / 重叠群级组装低估重复 | Report assembly level; Tetrastigma is contig level |
| Homology leakage between train and test / 训练集与测试集之间的同源泄漏 | Lineage-aware splits |
| Model scores without simple baselines / 模型评分没有简单基线 | Compare with k-mer and GC baselines |
| Short tandem repeats overlapping project 31 / 短串联重复与课题 31 重叠 | Project 27 hands short tandem repeats to project 31 |
| Methylation data availability / 甲基化数据可得性 | Pinot noir ONT methylation public availability is [to confirm] |

**Failure criteria / 失败判据.** If model scores do not beat k-mer and GC baselines on held-out labelled chromosomes, report the baseline result and treat model-based claims as unsupported.
如果模型评分在留出的带标签染色体上不能超过 k-mer 和 GC 基线，就报告基线结果，并把基于模型的结论视为不成立。
