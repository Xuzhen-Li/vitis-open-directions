# Handbook 13 · Somatic mutation spectra across grape cultivars
# 操作手册 13 · 跨品种体细胞突变谱（有日期时估速率上限）

Project page / 课题页: [README.md](../examples/vitis/projects/13-somatic-mutation-spectra-across-cultivars/README.md) · Data module / 数据模块: [DS13](../examples/vitis/data/DS13-clone-somatic-variation/README.md) · Depends on / 依赖: [handbook 08](08_harmonised_sample_panel.md)

## 1. Question in one sentence / 一句话科学问题

**EN.** Once artefact-prone regions are masked and loss of heterozygosity is separated from new alleles, do somatic mutation spectra differ between grape cultivars, and what upper bound do documented clone dates place on the somatic mutation rate?

**中文。** 在屏蔽易出错区域、并把杂合性丢失与新等位分开之后，葡萄不同品种的体细胞突变谱是否不同？有文献记载的克隆年代能给体细胞突变速率定出怎样的上限？

## 2. Why it can be done now / 为什么现在能做

- **EN.** Clone resequencing is public for several cultivars ([DS13](../examples/vitis/data/DS13-clone-somatic-variation/README.md)): Zinfandel/Primitivo ([PRJNA527006](https://www.ebi.ac.uk/ena/browser/view/PRJNA527006)), Chardonnay ([PRJNA399599](https://www.ebi.ac.uk/ena/browser/view/PRJNA399599)), Pinot noir ([PRJEB106155](https://www.ebi.ac.uk/ena/browser/view/PRJEB106155) and [PRJNA321480](https://www.ebi.ac.uk/ena/browser/view/PRJNA321480)), Malbec ([PRJNA663442](https://www.ebi.ac.uk/ena/browser/view/PRJNA663442)), Merlot root and leaf ([PRJEB59893](https://www.ebi.ac.uk/ena/browser/view/PRJEB59893)), and a four-cultivar panel ([PRJNA847341](https://www.ebi.ac.uk/ena/browser/view/PRJNA847341)).
- **EN.** Recent studies cover single cultivars (Callipo 2026, 23 Pinot noir clones; Garcia 2026, Carménère; Tello 2025, Tempranillo). This project compares cultivars under one pipeline.
- **中文。** 多个品种的克隆重测序已公开（DS13）：仙粉黛/普里米蒂沃（PRJNA527006）、霞多丽（PRJNA399599）、黑皮诺（PRJEB106155 和 PRJNA321480）、马尔贝克（PRJNA663442）、梅洛的根和叶（PRJEB59893），以及一个四品种面板（PRJNA847341）。
- **中文。** 近期研究多针对单一品种（Callipo 2026，23 个黑皮诺克隆；Garcia 2026，佳美娜；Tello 2025，丹魄）。本课题在同一流程下比较不同品种。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** With the field list below, column 3 is `sample_title` and column 4 is `library_strategy`. Day-1 output: the filereports, then `clone_table.tsv`. Hold PRJNA847341 until its data type is confirmed.
- **开始第一天之前。** 使用下面的字段列表时，第 3 列是 `sample_title`，第 4 列是 `library_strategy`。第一天的输出：各 filereport，然后是 `clone_table.tsv`。PRJNA847341 在数据类型确认前暂缓使用。

### Day 1 · Clone table / 第 1 天：克隆表

```bash
mkdir -p ~/vod_work/p13 && cd ~/vod_work/p13
for prj in PRJNA527006 PRJNA399599 PRJEB106155 PRJNA321480 PRJNA663442 PRJEB59893 PRJNA847341; do
  curl -s "https://www.ebi.ac.uk/ena/portal/api/filereport?accession=$prj&result=read_run&fields=run_accession,sample_accession,sample_title,library_strategy,instrument_platform,base_count,fastq_ftp,fastq_md5&format=tsv" -o "$prj.filereport.tsv"
done
cut -f3,4 PRJNA399599.filereport.tsv | sort | uniq -c | sort -rn | head -30
```

- Build `clone_table.tsv`: study, run, cultivar, clone name, tissue, platform, bases, documented date (with source).
- Keep cultivars with at least three clones for directional calls.
- Hold PRJNA847341 until its data type is confirmed: ENA lists WGS but the title says amplicon sequencing. Tribidrag clone accessions are [待确认].
- 建立 `clone_table.tsv`：研究、run、品种、克隆名、组织、平台、碱基数、文献记载年代（附来源）。做有方向的突变判断时，只保留至少有三个克隆的品种。PRJNA847341 在数据类型确认前暂缓使用：ENA 标为 WGS，但标题写的是扩增子测序。Tribidrag 克隆的登录号为 [待确认]。

### Day 2 · Masks before calling / 第 2 天：分型前先做掩膜

```bash
genmap index -F pn_t2t.fasta -I gm_index
genmap map -K 100 -E 2 -I gm_index -O mappability -t 16 -bg
RepeatMasker -pa 8 -lib grape_te_library.fa -xsmall -dir rm_out pn_t2t.fasta
```

- Combine low-mappability regions, repeats and centromeres into `mask.bed`. Spectra use masked calls only.
- 把低可比对区域、重复序列和着丝粒合并成 `mask.bed`。突变谱只用掩膜后的结果。

### Day 3 · Map and check identity / 第 3 天：比对并核对身份

```bash
bwa-mem2 mem -t 16 -R '@RG\tID:C1\tSM:C1' pn_t2t.fasta C1_1.fq.gz C1_2.fq.gz | samtools sort -o C1.bam
samtools markdup C1.bam C1.md.bam
mosdepth -t 4 C1 C1.md.bam
```

- Use AM04 to confirm that clones of one cultivar are the same genotype apart from somatic changes, and that no sample is mislabelled.
- Map all clones to PN_T2T, one reference for all cultivars. Downsample to matched depth before comparing studies.
- 用 AM04 确认同一品种的克隆除体细胞变化外是同一基因型，且没有样本标错。所有克隆都比对到 PN_T2T，所有品种用同一个参考。比较不同研究前先降采样到相同深度。

### Day 4–5 · Pilot somatic calls within one cultivar / 第 4–5 天：一个品种内的体细胞突变试点

- Call variants per clone, then compare clones of one cultivar.
- Separate three classes: new alleles, loss of heterozygosity (called by segment), and unpolarised states seen only in assemblies.
- The starting genotype at each site is the state shared by all clones, or the consensus where no phased assembly exists. The clone used for a public phased assembly is one tip of the clone tree, not the ancestor.
- 每个克隆分别分型，再比较同一品种的克隆。区分三类：新等位、杂合性丢失（按片段判断）、只在组装中看到且无法极化的状态。每个位点的起始基因型取所有克隆共有的状态；没有分相组装时取所有克隆的一致状态。用于公开分相组装的那个克隆是克隆树的一个末端，不是祖先。

```bash
bcftools mpileup -f pn_t2t.fasta -a AD,DP -b clones_one_cultivar.bamlist | bcftools call -m -Oz -o cultivar.vcf.gz
bcftools view -T ^mask.bed cultivar.vcf.gz -Oz -o cultivar.masked.vcf.gz
```

## 4. Links / 链接

- Data / 数据: [DS13](../examples/vitis/data/DS13-clone-somatic-variation/README.md)
- Modules / 模块: [AM20 somatic variants](../examples/vitis/analyses/AM20-somatic-variants/README.md), [AM04 identity](../examples/vitis/analyses/AM04-sample-identity/README.md)
- Code / 代码: [vafSOMA](https://github.com/jlab-code/vafSOMA), [simSOMA](https://github.com/jlab-code/simSOMA), [GenMap](https://github.com/cpockrandt/genmap), [mosdepth](https://github.com/brentp/mosdepth)
- Reference studies / 参考研究: Callipo 2026, [doi:10.1186/s13059-026-04184-x](https://doi.org/10.1186/s13059-026-04184-x); Tello 2025, [doi:10.1093/hr/uhaf237](https://doi.org/10.1093/hr/uhaf237); Garcia 2026, [doi:10.64898/2026.04.03.716224](https://doi.org/10.64898/2026.04.03.716224)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: artefact audit, share of raw clone-specific calls in low-mappability, repeat or centromere regions before and after masking.
- Fig. 2: method figure separating new alleles, loss of heterozygosity and cell-layer effects.
- Fig. 3: spectra by cultivar, clone-level model.
- Fig. 4: upper bound on the somatic rate from documented clone dates.
- Table 1: per-clone call sets, LOH table, masks, callable bp and depth thresholds.
- Deliverables: clone table, masks, per-clone call sets, LOH table, callable-base table.
- 交付物：克隆表、掩膜、每个克隆的分型集、LOH 表、可调用碱基数表。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Cultivar and study confounded / 品种与研究混杂 | Each cultivar comes from a different study; compare within the four-cultivar panel where possible |
| LOH counted as new mutations / 把 LOH 当作新突变 | Call LOH by segment and exclude it from spectra and branch lengths |
| Depth differences between studies / 研究之间深度不同 | Downsample to matched depth |
| Grapevine is an L1/L2 periclinal chimera / 葡萄是 L1/L2 周缘嵌合体 | Layer assignment only within one tissue and one high-depth platform cohort; validate VAF peaks on PRJEB59893 first |
| Human mutation models / 人类突变模型 | Use a plant 5-mer plus CG/CHG methylation expectation (shared with project 36) |
| Clone dates read as ancestor dates / 把克隆年代当作祖先年代 | A documented date is a lower bound on divergence time; report an upper bound on the rate only |

**Failure criteria / 失败判据.** If identity checks show mislabelled samples, remove them and record why. If callable bp differ strongly between clones after masking and downsampling, spectra are compared only within studies. If too few coding somatic mutations remain, stop the somatic-selection inference and keep the spectrum and artefact audit.
身份核对发现标错的样本时，剔除并记录原因。掩膜和降采样后各克隆可调用碱基数差异很大时，突变谱只在研究内部比较。剩余的编码区体细胞突变太少时，停止体细胞选择推断，保留突变谱和假象审计。
