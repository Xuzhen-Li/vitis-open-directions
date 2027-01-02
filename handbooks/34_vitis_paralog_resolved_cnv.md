# Handbook 34 · Sequence-resolved copy-number haplotypes of duplicated grape genes
# 操作手册 34 · 葡萄重复基因的序列分辨拷贝数单倍型

Project page / 课题页: [README.md](../examples/vitis/projects/34-vitis-paralog-resolved-cnv/README.md) · Depends on / 依赖: [handbook 28](28_hq_genome_inclusion_panels.md), [handbook 08](08_harmonised_sample_panel.md), project 05

**Novelty audit (2027-01-02).** Open. Grapevine copy-number studies remain limited to single families or a few cultivars: Bosman 2023 (Frontiers in Plant Science, [10.3389/fpls.2023.1112214](https://doi.org/10.3389/fpls.2023.1112214)) linked copy number to monoterpenes in a mapping population, and Petersen 2026 (bioRxiv, [10.64898/2026.08.03.742548](https://doi.org/10.64898/2026.08.03.742548)) compared TPS loci in seven cultivars and found expression, not copy number, explains aroma differences. Population-scale copy-number surveys exist in apple (BMC Genomics 2023, [10.1186/s12864-023-09347-9](https://doi.org/10.1186/s12864-023-09347-9), 346 accessions; BMC Genomics 2025, [10.1186/s12864-025-11677-9](https://doi.org/10.1186/s12864-025-11677-9), 116 accessions) but report copy number, not sequence-resolved copy haplotypes. Sequence-resolved copy-number genotyping with ctyper was developed in humans (Ma 2025, Nature Genetics, [10.1038/s41588-025-02346-4](https://doi.org/10.1038/s41588-025-02346-4)). No population-scale sequence-resolved copy-number genotyping in grapevine was found. Details: [novelty audit](../examples/vitis/NOVELTY_AUDIT_31_38_20270102.md).
**新颖性审查（2027-01-02）。** 开放。葡萄拷贝数研究仍限于单个家系或少数品种：Bosman 2023（Frontiers in Plant Science，[10.3389/fpls.2023.1112214](https://doi.org/10.3389/fpls.2023.1112214)）在一个作图群体中把拷贝数与单萜联系起来，Petersen 2026（bioRxiv，[10.64898/2026.08.03.742548](https://doi.org/10.64898/2026.08.03.742548)）比较了 7 个品种的 TPS 位点，发现解释香气差异的是表达而不是拷贝数。苹果已有群体规模的拷贝数调查（BMC Genomics 2023，[10.1186/s12864-023-09347-9](https://doi.org/10.1186/s12864-023-09347-9)，346 份材料；BMC Genomics 2025，[10.1186/s12864-025-11677-9](https://doi.org/10.1186/s12864-025-11677-9)，116 份材料），但报告的是拷贝数，不是序列分辨的拷贝单倍型。用 ctyper 做序列分辨拷贝数分型的方法是在人类中开发的（Ma 2025，Nature Genetics，[10.1038/s41588-025-02346-4](https://doi.org/10.1038/s41588-025-02346-4)）。没有找到葡萄群体规模的序列分辨拷贝数分型。

## 1. Question in one sentence / 一句话科学问题

**EN.** Among tandem gene arrays with the same total copy number, do different copy haplotypes (which copies are present, intact or truncated) have different population distributions and expression consequences?

**中文。** 在总拷贝数相同的串联基因阵列中，不同的拷贝单倍型（哪些拷贝存在、完整还是截短）是否有不同的群体分布和表达后果？

## 2. Why it can be done now / 为什么现在能做

- **EN.** Haplotype-resolved T2T assemblies show the real copy structure of tandem arrays: nine T2T diploid grapevines ([Zenodo 10846425](https://doi.org/10.5281/zenodo.10846425)) and the 72-accession super-pangenome ([Zenodo 13982444](https://doi.org/10.5281/zenodo.13982444)).
- **EN.** 72 samples with both PacBio and Illumina WGS ([PRJNA1021789](https://www.ebi.ac.uk/ena/browser/view/PRJNA1021789)) give assembly truth and short reads for the same samples, which is what a genotyping benchmark needs.
- **EN.** ctyper and PATs genotype sequence-resolved copy haplotypes from short reads; they were developed on human data, so grape needs its own benchmark.
- **中文。** 分相 T2T 组装能显示串联阵列真实的拷贝结构：9 个 T2T 二倍体葡萄（Zenodo 10846425）和 72 份材料的超级泛基因组（Zenodo 13982444）。
- **中文。** 72 个样本同时有 PacBio 和 Illumina 数据（PRJNA1021789），同一样本既有组装真值又有短读长，正是分型基准测试所需。ctyper 和 PATs 能从短读长分型序列分辨的拷贝单倍型；它们是在人类数据上开发的，所以葡萄需要自己的基准测试。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Day-1 output: the cloned source trees. Install from source, as noted below. Day-1 does not yet write `target_arrays.bed`; that is a later deliverable.
- **开始第一天之前。** 第一天的输出：克隆下来的源码。按下面的说明从源码安装。第一天还不写出 `target_arrays.bed`；那是之后的交付物。

### Day 1 · Install and check collapse / 第 1 天：安装并检查塌缩

```bash
mkdir -p ~/vod_work/p34 && cd ~/vod_work/p34
git clone https://github.com/Walfred-MA/Ctyper.git
git clone https://github.com/Walfred-MA/PATs.git
# install from source; the ctyper README reports a version conflict in the conda package
```

- Check target arrays for haplotype collapse with HMM-Flagger where reads aligned to each assembly are available. Collapsed arrays are flagged, not used as truth.
- 在有比对到各组装读长的情况下，用 HMM-Flagger 检查目标阵列是否有单倍型塌缩。塌缩的阵列做标记，不作为真值。

### Day 2 · Define target arrays on T2T haplotypes / 第 2 天：在 T2T 单倍型上定义目标阵列

```bash
# candidate tandem arrays from annotation: genes of the same family within e.g. 100 kb
# example with protein self-search
mmseqs easy-cluster pn_t2t_proteins.fa fam tmp --min-seq-id 0.5 -c 0.8
bedtools sort -i genes.bed | bedtools cluster -d 100000 -i - > genes_clustered.bed
```

- Stratify arrays by divergence: low/moderate divergence versus highly variable NLR arrays.
- Start with a few well-known arrays (NLR, STS, TPS, MYB) as the pilot.
- 按分化程度分层：低/中等分化与高度可变的 NLR 阵列。试点先选几个熟知的阵列（NLR、STS、TPS、MYB）。
- **Output / 输出:** `target_arrays.bed` with family, divergence stratum and collapse flag.

### Day 3 · Build a pilot allele database / 第 3 天：建立试点等位数据库

- Use PATs to build a grapevine allele database from the haplotype-resolved assemblies and `target_arrays.bed`, following the PATs documentation. The ctyper README suggests contacting the authors before building a custom database; record whether that was done.
- 按 PATs 文档，用分相组装和 `target_arrays.bed` 建立葡萄等位数据库。ctyper README 建议建立自定义数据库前联系作者；记录是否已联系。

### Day 4 · Kinship-filtered hold-out / 第 4 天：按亲缘关系过滤的留出集

```bash
plink2 --vcf paired72_snps.vcf.gz --extract prune.prune.in --make-king-table --out king72
```

- Split the 72 paired samples into database/training and held-out sets so that no training sample has KING kinship >= 0.0884 with a held-out sample. **Gate G1:** hold-out maximum kinship <= 0.0883.
- 把 72 个配对样本分成建库/训练组和留出组，使任何训练样本与留出样本的 KING 亲缘系数都不 >= 0.0884。门槛 G1：留出集最大亲缘系数 <= 0.0883。

### Day 5 · Pilot benchmark / 第 5 天：试点基准测试

- Genotype held-out short reads with ctyper; compare with copy haplotypes read from the assemblies of the same samples.
- Report per array and per divergence stratum: copy-number r² (**G2** >= 0.85) and intact-versus-pseudogene accuracy (**G3** >= 0.8).
- **G4:** admitted array fraction >= 0.3; otherwise switch to the long-read fallback.
- 用 ctyper 对留出样本的短读长分型，与同一样本组装读出的拷贝单倍型比较。按阵列和分化层报告拷贝数 r²（G2 >= 0.85）和完整与假基因判别准确率（G3 >= 0.8）。G4：通过阵列比例 >= 0.3，否则转入长读长备选方案。

## 4. Links / 链接

- Data / 数据: [Zenodo 10846425](https://doi.org/10.5281/zenodo.10846425), [Zenodo 13982444](https://doi.org/10.5281/zenodo.13982444), [Zenodo 8065808](https://doi.org/10.5281/zenodo.8065808), [PRJNA1021789](https://www.ebi.ac.uk/ena/browser/view/PRJNA1021789), [PRJNA984685](https://www.ebi.ac.uk/ena/browser/view/PRJNA984685), [PRJNA393611](https://www.ebi.ac.uk/ena/browser/view/PRJNA393611), [PRJNA994294](https://www.ebi.ac.uk/ena/browser/view/PRJNA994294), [PRJEB95058](https://www.ebi.ac.uk/ena/browser/view/PRJEB95058)
- Code / 代码: [ctyper](https://github.com/Walfred-MA/Ctyper), [PATs](https://github.com/Walfred-MA/PATs), [HMM-Flagger](https://github.com/mobinasri/flagger), [miniprot](https://github.com/lh3/miniprot), [mosdepth](https://github.com/brentp/mosdepth), [Varigraph](https://github.com/JiaoLab2021/varigraph), [syntelogfinder](https://github.com/NIB-SI/syntelogfinder)
- Reference studies and their figures / 参考研究及其图: Ma 2025, ctyper, [doi:10.1038/s41588-025-02346-4](https://doi.org/10.1038/s41588-025-02346-4) (method overview, pangenome allele database, genotyping benchmarks, allele-specific copy-number diversity, expression effects); Wei 2025, wild tomato CNVs, [doi:10.1093/molbev/msaf191](https://doi.org/10.1093/molbev/msaf191); Xiong 2026, NLR neighbourhoods, [doi:10.64898/2026.09.10.750634](https://doi.org/10.64898/2026.09.10.750634)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: target arrays and allele database (array maps across haplotypes).
- Fig. 2: kinship-filtered benchmark by divergence stratum.
- Fig. 3: population distribution of copy haplotypes.
- Fig. 4: intact versus incomplete copies.
- Fig. 5: expression association (supporting only while independent genotypes are below 30).
- Deliverables: `target_arrays.bed`, allele database, hold-out split with kinship table, benchmark table.
- 交付物：目标阵列表、等位数据库、带亲缘表的留出划分、基准测试表。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Related samples in training and test / 训练和测试中有亲缘样本 | Kinship filter at 0.0884 |
| Collapsed arrays used as truth / 把塌缩阵列当真值 | HMM-Flagger flags |
| Depth-based copy number taken as sequence-resolved / 把基于深度的拷贝数当作序列分辨结果 | mosdepth is a baseline only |
| Human-tuned defaults / 人类数据调出的默认参数 | Re-benchmark on grape; record parameters |
| Expression tested with few genotypes / 基因型很少时做表达检验 | Supporting evidence only below 30 independent genotypes |

**Failure criteria / 失败判据.** If G4 fails, drop short-read genotyping and analyse NLR, STS, TPS and MYB arrays directly on long-read haplotypes: array structure, intact versus truncated copies and copy-specific long-read expression. If G1 cannot be met because the 72 samples are too related, report the benchmark as descriptive.
G4 不通过时，放弃短读长分型，直接在长读长单倍型上分析 NLR、STS、TPS 和 MYB 阵列：阵列结构、完整与截短拷贝、拷贝特异的长读长表达。如果 72 个样本亲缘太近导致 G1 无法满足，基准测试只作描述。
