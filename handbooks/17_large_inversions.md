# Handbook 17 · Large inversions: discovery in assemblies, population genotyping and suppressed recombination
# 操作手册 17 · 大倒位：组装发现、群体分型与重组抑制

Project page / 课题页: [README.md](../examples/vitis/projects/17-large-inversions-in-populations/README.md) · Depends on / 依赖: [handbook 08](08_harmonised_sample_panel.md), [handbook 28](28_hq_genome_inclusion_panels.md), [handbook 29](29_assembly_republish_concordance.md), project 10

## 1. Question in one sentence / 一句话科学问题

**EN.** How many large inversions segregate in grape populations, at what frequencies, and do they show the haplotype structure expected when recombination between arrangements is suppressed?

**中文。** 葡萄群体中有多少大倒位在分离，频率如何？它们是否表现出两种排列之间重组受到抑制时应有的单倍型结构？

## 2. Why it can be done now / 为什么现在能做

- **EN.** Many haplotype-resolved assemblies allow inversion discovery by whole-genome alignment (DS02, DS03, DS07; panel P4 of project 28).
- **EN.** Short-read panels (DS10 and others) allow population genotyping through a graph.
- **EN.** Inversions have been counted across Vitis species (Wang 2026 preprint) and Mb-scale inversions were reported in Cabernet Sauvignon (Khan 2026). The open part is population frequency, age and maintenance.
- **中文。** 许多分相组装可以通过全基因组比对发现倒位（DS02、DS03、DS07；课题 28 的 P4 面板）。短读长群体（DS10 等）可以通过图做群体分型。葡萄属各物种的倒位已有计数（Wang 2026 预印本），赤霞珠中也报道了 Mb 级倒位（Khan 2026）。待解决的是群体频率、年龄和维持机制。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** P4 is an output of handbook 28 and is not stored in this repository. If P4 does not exist, use the pilot of 5 haplotypes including PN_T2T. Day-1 output: `haplotype_list.tsv`.
- **开始第一天之前。** P4 是手册 28 的产出，本仓库没有存放。如果还没有 P4，先用包括 PN_T2T 在内的 5 个单倍型做试点。第一天的输出：`haplotype_list.tsv`。

### Day 1 · Choose haplotypes / 第 1 天：选择单倍型

```bash
mkdir -p ~/vod_work/p17 && cd ~/vod_work/p17
# write haplotype_list.tsv as a new file: accession, assembly_name, source panel
```

- Start from panel P4 (131 non-redundant chromosome-level assemblies inside rule D) or a smaller pilot of 5 haplotypes including PN_T2T.
- Use one primary per same-slot set; version differences are measured by project 29.
- 从 P4 面板（规则 D 内 131 个非冗余染色体级组装）开始，或先用包括 PN_T2T 在内的 5 个单倍型做试点。同一单倍型槽只取一个主版本；版本差异由课题 29 测量。

### Day 2–3 · Align and call inversions / 第 2–3 天：比对并判断倒位

```bash
mkdir -p ~/vod_work/p17/hap01 && cd ~/vod_work/p17/hap01
minimap2 -ax asm5 --eqx ../pn_t2t.fasta ../hap01.fasta > hap01_vs_pn.sam
syri -c hap01_vs_pn.sam -r ../pn_t2t.fasta -q ../hap01.fasta -k -F S
awk '$11=="INV"' syri.out > hap01.inv.tsv
```

- Keep inversions above a length cut-off written in the preregistration (for example >= 10 kb) and record both breakpoints.
- 保留长度超过预注册中写定阈值（例如 >= 10 kb）的倒位，并记录两个断点。

### Day 3–4 · Merge across haplotypes / 第 3–4 天：跨单倍型合并

```bash
# merge inversions whose breakpoints agree within a written tolerance on PN_T2T coordinates
bedtools merge -d 10000 -c 4 -o count -i all_inv_sorted.bed > merged_inv.bed
```

- **Output / 输出:** `inversion_catalogue.tsv`: ID, chromosome, start, end, length, haplotypes carrying the inverted arrangement.

### Day 4–5 · Breakpoint validation and genotype pilot / 第 4–5 天：断点验证与分型试点

- Validate both breakpoints with long reads where available (split reads spanning the breakpoint).
- Add validated inversions to a graph; genotype short reads of samples with assemblies and compare with assembly genotypes.
- 在有长读长时验证两个断点（跨越断点的拆分读段）。把验证过的倒位加入图；对有组装的样本的短读长分型，并与组装基因型比较。

## 4. Links / 链接

- Data / 数据: [DS02](../examples/vitis/data/DS02-grapepan-v1/README.md), [DS03](../examples/vitis/data/DS03-vitis-super-pangenome-72/README.md), [DS07](../examples/vitis/data/DS07-cultivated-16-pangenome/README.md), [DS10](../examples/vitis/data/DS10-reseq-472-vitis/README.md)
- Code / 代码: [SyRI](https://github.com/schneebergerlab/syri), [PanGenie](https://github.com/eblerjana/pangenie), [vg](https://github.com/vgteam/vg), [pixy](https://github.com/ksamuk/pixy), [vitis-pangenome SyRI merge script](https://github.com/Xuzhen-Li/vitis-pangenome/blob/main/pipeline/10_syri_pan_sv_merge.py)
- Reference studies / 参考研究: Wang 2026, [doi:10.1038/s41477-026-02442-1](https://doi.org/10.1038/s41477-026-02442-1); Khan 2026, [doi:10.1038/s41597-026-06910-3](https://doi.org/10.1038/s41597-026-06910-3); Romain 2026, graph-based inversion detection, [doi:10.1093/nargab/lqag125](https://doi.org/10.1093/nargab/lqag125); Goel et al. 2019, SyRI, [doi:10.1186/s13059-019-1911-0](https://doi.org/10.1186/s13059-019-1911-0)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: inversion catalogue along chromosomes, with length distribution.
- Fig. 2: concordance between graph genotypes and assembly genotypes.
- Fig. 3: FST and dXY between arrangements along each inversion, and LD with inner SNPs (LD triangle).
- Deliverables: `inversion_catalogue.tsv`, breakpoint validation table, inversion genotypes, differentiation tables.
- 交付物：倒位目录、断点验证表、倒位基因型、分化度表。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Chromosome names or orientation differ between assemblies / 组装之间染色体名称或方向不同 | Harmonise names before SyRI; SyRI expects matching homologous chromosome IDs |
| Misassemblies read as inversions / 把错误组装当作倒位 | Long-read breakpoint validation |
| Version differences between republished assemblies / 重复发布组装的版本差异 | Use primaries; compare with project 29 floor |
| Inversions compared with unmatched regions / 倒位与不匹配的区域比较 | Compare each inversion with matched non-inverted regions on the same arm and similar background recombination |
| Related samples inflating LD / 亲缘样本抬高 LD | Use `panel_unrelated_2nd` |

**Failure criteria / 失败判据.** If graph genotypes disagree with assembly genotypes for an inversion, drop that inversion from population analyses. ARG-derived suppression candidates need long-read breakpoint validation before they are reported.
某个倒位的图基因型与组装基因型不一致时，该倒位不进入群体分析。由 ARG 推出的重组抑制候选，在报告前需要长读长断点验证。
