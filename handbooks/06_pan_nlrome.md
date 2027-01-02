# Handbook 06 · NLR catalogue across grape haplotypes, kept as a methods check
# 操作手册 06 · 葡萄单倍型的 NLR 目录：保留为方法核对

Project page / 课题页: [README.md](../examples/vitis/projects/06-vitis-pan-nlrome/README.md) · Remainder moved to / 剩余部分移至: [handbook 34](34_vitis_paralog_resolved_cnv.md)

**Status / 状态.** Audit class on the project page: `SCOOPED_OR_CROWDED`. Guo 2025 already built an NLR repertoire across 72 accessions, and Wang 2026 has a dedicated pan-NLRome section. The updated plan is to archive it or keep it only as a methods validation set. The usable remainder, the ratio of DNA copies to intact coding copies in NLR neighbourhoods, moves to project 34.
课题页上的审查分类是 `SCOOPED_OR_CROWDED`。Guo 2025 已在 72 份材料中建立 NLR 组成，Wang 2026 有专门的泛 NLR 组部分。更新后的计划是归档，或只保留为方法验证集。仍可用的部分，即 NLR 邻近区域中 DNA 拷贝与完整编码拷贝的比例，移到课题 34。

**Status decision (2027-01-02).** Closed / scooped. A genus-wide NLR catalogue is already published (Guo 2025, [doi:10.1038/s41588-025-02111-7](https://doi.org/10.1038/s41588-025-02111-7); Wang 2026 preprint, [doi:10.64898/2026.04.20.719760](https://doi.org/10.64898/2026.04.20.719760); Nature Plants, [doi:10.1038/s41477-026-02442-1](https://doi.org/10.1038/s41477-026-02442-1)). The steps below are kept as a methods check. The usable remainder, the ratio of DNA copies to intact coding copies in NLR neighbourhoods, moves to project 34.
**状态决定（2027-01-02）。** 已关闭 / 已被抢先。葡萄属范围的 NLR 目录已经发表（Guo 2025，[doi:10.1038/s41588-025-02111-7](https://doi.org/10.1038/s41588-025-02111-7)；Wang 2026 预印本，[doi:10.64898/2026.04.20.719760](https://doi.org/10.64898/2026.04.20.719760)；Nature Plants，[doi:10.1038/s41477-026-02442-1](https://doi.org/10.1038/s41477-026-02442-1)）。下面的步骤作为方法核查保留。仍可用的部分，即 NLR 邻近区域中 DNA 拷贝与完整编码拷贝的比例，移到课题 34。

## 1. Question in one sentence / 一句话科学问题

**EN.** How large is the grape NLR repertoire across lineages, which integrated domains occur, and does the repertoire saturate? Under the updated plan this is asked only as a methods check against published repertoires.

**中文。** 葡萄 NLR 组成在各谱系中有多大，出现哪些整合结构域，组成是否饱和？按更新后的计划，这个问题只作为与已发表组成对照的方法核对。

## 2. Why it can be done now / 为什么现在能做

- **EN.** Haplotype assemblies of cultivated and wild *Vitis*, North American species, *V. amurensis* and *Muscadinia* are public (DS02, DS03, DS04, DS06, DS08). *Muscadinia* haplotypes carry cloned loci that can serve as positive controls.
- **EN.** Published repertoires (Guo 2025; Wang 2026) give an external check of any annotation run here.
- **中文。** 栽培和野生 *Vitis*、北美种、*V. amurensis* 和 *Muscadinia* 的单倍型组装已公开（DS02、DS03、DS04、DS06、DS08）。*Muscadinia* 单倍型带有已克隆位点，可作为阳性对照。
- **中文。** 已发表的组成（Guo 2025；Wang 2026）可为这里的任何注释运行提供外部核对。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Input: the project 28 primaries. Those files are outputs of handbook 28 and are not stored in this repository. Day-1 output: `haplotype_manifest.tsv` with haplotype, accession and QC. If the primaries are not built yet, record that and do not invent the list.
- **开始第一天之前。** 输入是课题 28 的主版本。这些文件是手册 28 的产出，本仓库没有存放。第一天的输出：`haplotype_manifest.tsv`，包含单倍型、登录号和质控。如果主版本还没有建立，记下这一点，不要编造清单。

Use these steps only as a methods validation set. Do not start a new repertoire study.
这些步骤只用作方法验证集。不要启动新的组成研究。

### Day 1 · Manifest / 第 1 天：清单

```bash
mkdir -p ~/vod_work/p06 && cd ~/vod_work/p06
# write the day-1 table as a new file; set -C refuses to replace an existing file
set -C
printf 'haplotype\taccession\tqc\n' > haplotype_manifest.tsv
set +C
```

- Collect haplotypes from the project 28 primaries and record QC.
- 从课题 28 的主组装收集单倍型并记录质控。

### Day 2 · Annotate NLR loci / 第 2 天：注释 NLR 位点

```bash
# -x and -y are the motif and store files shipped with NLR-Annotator, not outputs
java -jar NLR-Annotator-v2.0.jar -i pn_t2t.fasta -x mot.txt -y store.txt -o pn_nlr.txt -g pn_nlr.gff
miniprot -t 16 --gff pn_t2t.fasta nlr_proteins.fa > pn_miniprot.gff
```

- Also run HMMER and InterProScan as in AM08. The gene-function-annotation scripts named on the project page give a candidate list from InterProScan output, not an NLR cluster copy-number pipeline.
- 同时按 AM08 运行 HMMER 和 InterProScan。课题页提到的 gene-function-annotation 脚本只从 InterProScan 输出给出候选清单，不是 NLR 簇拷贝数流程。

### Day 3 · Benchmark on cloned loci / 第 3 天：用已克隆位点做基准

```bash
diamond blastp -d haplotype_proteins.dmnd -q cloned_nlr.fa -o cloned_recall.tsv --outfmt 6 --evalue 1e-20
```

- Measure recall on cloned grape loci (Run1, Rpv1, Run1.2, Run2.2, Rpv2) and RefPlantNLR.
- 在已克隆的葡萄位点（Run1、Rpv1、Run1.2、Run2.2、Rpv2）和 RefPlantNLR 上计算召回率。

### Day 4 · Collapse checks / 第 4 天：塌缩检查

```bash
minimap2 -ax map-hifi haplotype.fasta reads.fq.gz | samtools sort -o reads.bam
mosdepth --by nlr_clusters.bed -t 4 depth reads.bam
```

- Flag clustered arrays whose read depth disagrees with the assembled copy count. Long reads exist for some haplotypes only [待确认 per accession].
- 标记读长深度与组装拷贝数不一致的成簇阵列。只有部分单倍型有长读长 [待确认 per accession]。

### Day 5 · Domains and a small saturation check / 第 5 天：结构域与小规模饱和检查

- List non-canonical integrated domains with InterProScan or Pfam.
- If a saturation curve is drawn, compare it with the published repertoire rather than presenting it as a new census.
- For DNA copies versus intact coding copies in NLR neighbourhoods, continue in handbook 34.
- 用 InterProScan 或 Pfam 列出非典型整合结构域。如果画饱和曲线，要与已发表组成对照，不要当作新的普查。NLR 邻近区域中 DNA 拷贝与完整编码拷贝的比较，接着在手册 34 中做。

## 4. Links / 链接

- Data / 数据: [DS01](../examples/vitis/data/DS01-pn40024-references/README.md), [DS02](../examples/vitis/data/DS02-grapepan-v1/README.md), [DS03](../examples/vitis/data/DS03-vitis-super-pangenome-72/README.md), [DS04](../examples/vitis/data/DS04-na-vitis-super-pangenome/README.md), [DS06](../examples/vitis/data/DS06-vitis-amurensis-pangenome/README.md), [DS08](../examples/vitis/data/DS08-muscadinia-genomes/README.md)
- Code / 代码: [NLR-Annotator](https://github.com/steuernb/NLR-Annotator), [miniprot](https://github.com/lh3/miniprot), [OrthoFinder](https://github.com/davidemms/OrthoFinder), [AM08](../examples/vitis/analyses/AM08-gene-family-annotation/README.md)
- Reference studies and their figures / 参考研究及其图: Van de Weyer et al. 2019, Arabidopsis pan-NLRome, [doi:10.1016/j.cell.2019.07.038](https://doi.org/10.1016/j.cell.2019.07.038) (NLR complements, integrated domains, orthogroup sizes and saturation, core/shell/cloud); Teasdale et al. 2025, [doi:10.1016/j.chom.2025.07.011](https://doi.org/10.1016/j.chom.2025.07.011) (anchors that define an NLR neighbourhood, neighbourhood length and composition). Overlap: Guo 2025, [doi:10.1038/s41588-025-02111-7](https://doi.org/10.1038/s41588-025-02111-7); Wang 2026, [doi:10.1038/s41477-026-02442-1](https://doi.org/10.1038/s41477-026-02442-1)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: NLR count per haplotype before and after collapse checks.
- Fig. 2: integrated domains by lineage.
- Fig. 3: saturation curves by lineage, read against the published repertoires.
- Deliverables for a methods check: NLR table per haplotype, cloned-locus recall, collapse flags, domain table.
- 方法核对的交付物：各单倍型 NLR 表、已克隆位点召回率、塌缩标记、结构域表。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Collapsed tandem NLR clusters / 串联 NLR 簇塌缩 | Read-depth and k-mer checks where reads exist |
| Repeating a published census / 重复已发表的普查 | Compare with Guo 2025 and Wang 2026; keep this as validation |
| Integrated domains called from partial hits / 用不完整命中判定整合结构域 | Require the domain in at least two haplotypes of the lineage, as on the project page |
| Missing long reads / 缺少长读长 | Do not correct counts without reads; mark them unchecked |

**Failure criteria / 失败判据.** If cloned loci are not recovered, the annotation is not usable even as a validation set. If the preprint or paper already reports the same within-genus analyses, the older fallback is to merge this project into project 05; the updated plan instead moves the DNA-copy remainder to project 34.
如果找不回已克隆位点，注释即使作为验证集也不能用。如果预印本或论文已经报告了相同的属内分析，旧的备选方案是把本课题并入课题 05；更新后的计划则把 DNA 拷贝这一剩余部分移到课题 34。
