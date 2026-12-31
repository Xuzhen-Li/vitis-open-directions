# Handbook 19 · Cross-species allele-specific expression in interspecific hybrids
# 操作手册 19 · 种间杂种中的跨物种等位基因特异表达

Project page / 课题页: [README.md](../examples/vitis/projects/19-public-rnaseq-on-t2t/README.md)

**Status / 状态.** Audit class on the project page: `PARTIAL_OVERLAP_REFRAME`. The updated plan reframes it as cross-species allele-specific expression and cis/trans regulatory divergence, using interspecific hybrids in [PRJNA565689](https://www.ebi.ac.uk/ena/browser/view/PRJNA565689). The earlier eQTL/sQTL plan is retired.
课题页上的审查分类是 `PARTIAL_OVERLAP_REFRAME`。更新后的计划把它改写为跨物种等位基因特异表达和顺式/反式调控分化，使用 PRJNA565689 中的种间杂种。先前的 eQTL/sQTL 计划已停用。

## 1. Question in one sentence / 一句话科学问题

**EN.** In interspecific grape hybrids, which genes show allele-specific expression between the parental species, and which of those differences are cis rather than trans?

**中文。** 在葡萄种间杂种中，哪些基因在亲本物种之间表现等位基因特异表达？这些差异中哪些是顺式而不是反式？

## 2. Why it can be done now / 为什么现在能做

- **EN.** Interspecific hybrid RNA-seq is public in PRJNA565689. A hybrid carries both parental alleles in one nucleus, so allele-specific expression can separate cis effects from trans effects when parental expression is also available.
- **EN.** Public RNA-seq is indexed in DS15. The trio in DS18 can be used to estimate residual mapping bias.
- **中文。** 种间杂种 RNA-seq 在 PRJNA565689 中公开。杂种在同一个细胞核中带有两个亲本的等位基因，因此在也有亲本表达时，等位基因特异表达可以区分顺式和反式效应。
- **中文。** 公开 RNA-seq 收录在 DS15。DS18 的三元组可用于估计残余比对偏好。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Day-1 output: `run_table.tsv` for PRJNA565689, with each run labelled hybrid or parent. A starting download is the handbook 32 query of the same study; then assign genotype from the sample titles. Do not assume the default annotation equals the Grapedia release.
- **开始第一天之前。** 第一天的输出：PRJNA565689 的 `run_table.tsv`，每个 run 标为杂种或亲本。可以用手册 32 对同一研究的查询作为起始下载，再根据样本标题标注基因型。不要假定默认注释等于 Grapedia 版本。

### Day 1 · Run table / 第 1 天：运行表

```bash
mkdir -p ~/vod_work/p19 && cd ~/vod_work/p19
# write the day-1 table as a new file; set -C refuses to replace an existing file
set -C
printf 'run\tsample\tgenotype\ttissue\tstudy\n' > run_table.tsv
set +C
```

- Curate run metadata for PRJNA565689 and assign each run to a genotype: hybrid or parent. Study, tissue and genotype are often collinear in public data; record that.
- Map gene IDs rather than assuming the default annotation equals the Grapedia release.
- 整理 PRJNA565689 的运行元数据，并把每个运行归到基因型：杂种或亲本。公开数据中研究、组织和基因型常常共线，要记录下来。映射基因 ID，不要假定默认注释等于 Grapedia 版本。

### Day 2 · Annotation and atlas quantification / 第 2 天：注释与图谱定量

```bash
salmon index -t pn_transcripts.fa -i salmon_index
salmon quant -i salmon_index -l A -1 run_1.fastq.gz -2 run_2.fastq.gz -o salmon_run
```

- Fix the annotation first. Build transcript and ID maps.
- 先固定注释。建立转录本和 ID 对照。

### Day 3 · Allele-aware alignment / 第 3 天：等位基因感知的比对

```bash
STAR --runMode genomeGenerate --genomeDir star_index --genomeFastaFiles pn_t2t.fasta
# WASP filtering follows the STAR documentation for the installed version
```

- Use STAR with WASP filtering so that reads overlapping heterozygous sites are not preferentially mapped to the reference allele.
- 使用带 WASP 过滤的 STAR，避免覆盖杂合位点的读长优先比对到参考等位基因。

### Day 4 · Count alleles / 第 4 天：计数等位基因

- Count allele-specific reads at sites that distinguish the two parental species.
- Estimate residual bias from the trio in DS18: a parent-offspring comparison where the transmitted allele is known.
- 在能区分两个亲本物种的位点上计数等位基因特异读长。用 DS18 三元组估计残余偏好：在已知传递等位基因的亲本-后代比较中检查。

### Day 5 · Cis and trans / 第 5 天：顺式与反式

- Compare the hybrid allele ratio with the ratio of parental expression.
- A difference present in both the parents and the hybrid is cis. A difference present in the parents but not between alleles in the hybrid is trans. Write the classification rule before looking at counts.
- Long-read isoforms, if used later, follow IsoQuant, SQANTI3 and longrnaseq. They are not required in week 1.
- 比较杂种的等位基因比例与亲本表达比例。亲本和杂种中都存在的差异是顺式。亲本中存在、但杂种的两个等位基因之间不存在的差异是反式。在看计数之前写好分类规则。如果以后使用长读长异构体，按 IsoQuant、SQANTI3 和 longrnaseq。第一周不要求做。

## 4. Links / 链接

- Data / 数据: [PRJNA565689](https://www.ebi.ac.uk/ena/browser/view/PRJNA565689), [DS15](../examples/vitis/data/DS15-rnaseq-public-vitis/README.md), [DS18](../examples/vitis/data/DS18-methylome-and-trio/README.md), [DS01](../examples/vitis/data/DS01-pn40024-references/README.md)
- Code / 代码: [salmon](https://github.com/COMBINE-lab/salmon), [STAR](https://github.com/alexdobin/STAR), [IsoQuant](https://github.com/ablab/IsoQuant), [SQANTI3](https://github.com/ConesaLab/SQANTI3), [AM15](../examples/vitis/analyses/AM15-rnaseq-quant-and-ase/README.md)
- Reference studies and their figures / 参考研究及其图: Noble et al. 2020, [doi:10.3389/fpls.2020.00590](https://doi.org/10.3389/fpls.2020.00590) (splicing event types, isoform heritability, isoform presence and absence); Yumiya et al. 2025, [doi:10.3390/life15071088](https://doi.org/10.3390/life15071088) (curation of public data, samples and tissues per crop). Reframe references: Zhao 2026, [doi:10.1186/s13059-026-04279-5](https://doi.org/10.1186/s13059-026-04279-5)

## 5. Expected figures and deliverables / 预期图表与交付物

- A run table assigning each hybrid and parent run to a genotype.
- Allele-specific counts after WASP filtering.
- A cis/trans classification table for genes with informative sites.
- The retired eQTL/sQTL figures are not week-1 deliverables.
- Deliverables: run table, annotation ID map, expression matrix, ASE table, residual-bias check.
- 交付物：运行表、注释 ID 对照、表达矩阵、ASE 表、残余偏好检查。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Reference mapping bias / 参考比对偏好 | WASP filtering; trio residual-bias check |
| Collinear study, tissue and genotype / 研究、组织和基因型共线 | Record the confounding; do not attribute it to species |
| Gene ID mismatch / 基因 ID 不一致 | Map IDs |
| Restarting the retired eQTL plan / 重新启动已停用的 eQTL 计划 | Follow the cross-species ASE reframe |
| Few hybrids / 杂种很少 | Report counts; do not pool unrelated studies without a rule |

**Failure criteria / 失败判据.** If parental runs cannot be matched to the hybrids, cis and trans cannot be separated; report allele ratios in the hybrids only. If residual bias in the trio is large, stop before classifying genes.
如果亲本运行无法与杂种匹配，就不能区分顺式和反式；只报告杂种中的等位基因比例。如果三元组中的残余偏好很大，在给基因分类之前停止。
