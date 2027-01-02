# Handbook 02 · 45S and 5S rDNA arrays in near-complete grape assemblies
# 操作手册 02 · 近完整葡萄组装中的 45S 和 5S rDNA 阵列

Project page / 课题页: [README.md](../examples/vitis/projects/02-rdna-arrays/README.md) · Shared with / 共用: [handbook 01](01_telomeres_and_its.md), [handbook 28](28_hq_genome_inclusion_panels.md)

**Status / 状态.** The project page carries an **Archived / Closed (2026-12-16)** banner: the standalone rDNA paper is paused and closed, and the page names no successor. The later audit on the same page is `OPEN` and says paired long reads now cover the earlier gap. This handbook gives the week-1 steps for that later plan. It does not treat the closed banner as lifted.
课题页顶部有 **Archived / Closed (2026-12-16)** 标记：独立的 rDNA 论文已暂停并关闭，该页没有写后续课题。同一页后面的审查标为 `OPEN`，并说配对长读长补上了之前的缺口。本手册给出这一后续计划的第一周步骤，不把关闭标记当作已经解除。

**Status decision (2027-01-02).** Reopened. The 2026-12-28 audit class is OPEN, and paired long reads now cover the earlier gap. The 2026-12-16 closed marker on the project page is kept as a record and no longer applies.
**状态决定（2027-01-02）。** 已重新开放。2026-12-28 审查分类为 OPEN，配对长读长已补上之前的缺口。课题页上 2026-12-16 的关闭标记作为记录保留，不再适用。

## 1. Question in one sentence / 一句话科学问题

**EN.** Where are the 45S and 5S rDNA arrays in grape haplotypes, how often are they fully assembled, and are their positions conserved across Vitaceae?

**中文。** 葡萄单倍型中 45S 和 5S rDNA 阵列位于何处，它们有多常被完整组装出来，其位置在葡萄科中是否保守？

## 2. Why it can be done now / 为什么现在能做

- **EN.** Near-complete haplotypes (DS01, DS02, DS03) can contain whole rDNA arrays, and the assembly list is shared with project 01.
- **EN.** The updated plan notes that paired long reads now cover the earlier gap: [PRJNA1021789](https://www.ebi.ac.uk/ena/browser/view/PRJNA1021789) (72 PacBio samples) and [PRJNA1219332](https://www.ebi.ac.uk/ena/browser/view/PRJNA1219332) (26 PacBio samples). Read-based copy number can therefore be checked against assemblies.
- **中文。** 近完整单倍型（DS01、DS02、DS03）可能包含完整的 rDNA 阵列，组装清单与课题 01 共用。
- **中文。** 更新后的计划指出，配对长读长补上了之前的缺口：PRJNA1021789（72 个 PacBio 样本）和 PRJNA1219332（26 个 PacBio 样本）。因此可以用读长估计的拷贝数与组装结果对照。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Handbook 01 day 1 writes `chr_level.tsv`, not `assembly_manifest.tsv`. If the manifest and the QC pass list do not exist yet, copy `chr_level.tsv` as a new file and record that the QC list is still missing. Day-1 output: the working copies of those lists. Later deliverables are the seed set, the array table with closed/open flags, the position matrix and the read-based copy-number table.
- **开始第一天之前。** 手册 01 第一天写出的是 `chr_level.tsv`，不是 `assembly_manifest.tsv`。如果清单和质控通过清单还不存在，把 `chr_level.tsv` 复制为新文件，并记下质控清单仍然缺失。第一天的输出是这些清单的工作副本。之后的交付物是种子集、带闭合/开放标记的阵列表、位置矩阵和基于读长的拷贝数表。

### Day 1 · Reuse the project 01 manifest / 第 1 天：复用课题 01 的清单

- Copy the assembly manifest and QC pass list from handbook 01 into the working directory as new files.
- 把手册 01 的组装清单和质控通过清单复制到工作目录，作为新文件。

```bash
mkdir -p ~/vod_work/p02 && cd ~/vod_work/p02
# cp -n does not replace an existing file
if [ -f ~/vod_work/p01/assembly_manifest.tsv ]; then
  cp -n ~/vod_work/p01/assembly_manifest.tsv ./assembly_manifest.tsv
elif [ -f ~/vod_work/p01/chr_level.tsv ]; then
  cp -n ~/vod_work/p01/chr_level.tsv ./chr_level.tsv
  echo "QC pass list is still missing; chr_level.tsv was copied instead"
fi
if [ -f ~/vod_work/p01/qc_pass.tsv ]; then
  cp -n ~/vod_work/p01/qc_pass.tsv ./qc_pass.tsv
fi
```

### Day 1–2 · Build seed units / 第 1–2 天：构建种子单元

```bash
barrnap --kingdom euk --outseq rrna.fa pn_t2t.fasta > rrna.gff
grep -c '>' rrna.fa
# check seeds against public rRNA references; keep one 45S unit (18S-ITS1-5.8S-ITS2-28S) and one 5S unit
```

- **Output / 输出:** `seeds_45S.fa`, `seeds_5S.fa`.

### Day 2–3 · Find arrays / 第 2–3 天：寻找阵列

```bash
blastn -query seeds_45S.fa -subject pn_t2t.fasta -outfmt '6 qseqid sseqid pident length sstart send sstrand' -evalue 1e-20 > pn_45S.blast
blastn -query seeds_5S.fa  -subject pn_t2t.fasta -outfmt '6 qseqid sseqid pident length sstart send sstrand' -evalue 1e-10 > pn_5S.blast
# merge neighbouring hits into arrays
# BLAST columns: subject, subject start, subject end. Put start < end for minus-strand hits.
awk 'BEGIN{OFS="\t"} {s=$5; e=$6; if (s>e) {t=s; s=e; e=t} print $2, s, e}' pn_45S.blast | sort -k1,1 -k2,2n | bedtools merge -d 5000 -i - > pn_45S.arrays.bed
```

- Record start, end, unit count and orientation of each array.
- 记录每个阵列的起点、终点、单元数和方向。

### Day 3–4 · Closed or open arrays / 第 3–4 天：判断阵列是否闭合

- An array is closed when unique sequence flanks it on both sides; otherwise it is open and its assembled length is a lower bound.
- Check flanks with Merqury k-mers where reads exist.
- Handle rDNA separately from any HMM-Flagger mask so that real arrays are not labelled collapsed.
- 阵列两侧都有独特序列时记为闭合；否则为开放，其组装长度只是下限。有读长时用 Merqury k-mer 检查侧翼。任何 HMM-Flagger 掩膜都要单独处理 rDNA，避免把真实阵列标成塌缩。

### Day 4–5 · Positions and read-based copy number / 第 4–5 天：位置与基于读长的拷贝数

```bash
minimap2 -cx asm5 pn_t2t.fasta hap01.fasta > hap01_vs_pn.paf
# map array flanks to PN_T2T and compare positions across haplotypes
# read-based copy number: rDNA depth relative to single-copy genes
mosdepth --by reads_rdna.bed -t 4 sample1 sample1.bam
```

- Normalise array copy estimates by coverage and platform.
- 按覆盖度和平台归一化阵列拷贝数估计。

## 4. Links / 链接

- Data / 数据: [DS01](../examples/vitis/data/DS01-pn40024-references/README.md), [DS02](../examples/vitis/data/DS02-grapepan-v1/README.md), [DS03](../examples/vitis/data/DS03-vitis-super-pangenome-72/README.md), [DS05](../examples/vitis/data/DS05-vitaceae-family-genomes/README.md), [DS08](../examples/vitis/data/DS08-muscadinia-genomes/README.md), [PRJNA1021789](https://www.ebi.ac.uk/ena/browser/view/PRJNA1021789), [PRJNA1219332](https://www.ebi.ac.uk/ena/browser/view/PRJNA1219332)
- Code / 代码: [barrnap](https://github.com/tseemann/barrnap), [BLAST+](https://blast.ncbi.nlm.nih.gov/), [nhmmer](http://hmmer.org/), [Merqury](https://github.com/marbl/merqury), [mosdepth](https://github.com/brentp/mosdepth)
- Reference studies / 参考研究: Vitales 2026, rDNA unit reconstruction, [doi:10.1111/tpj.71174](https://doi.org/10.1111/tpj.71174); Rhie et al. 2020, Merqury, [doi:10.1186/s13059-020-02134-9](https://doi.org/10.1186/s13059-020-02134-9); Benson 1999, TRF, [doi:10.1093/nar/27.2.573](https://doi.org/10.1093/nar/27.2.573)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: array positions across haplotypes, mapped to PN_T2T.
- Fig. 2: assembled array length versus assembly technology (censored regression).
- Fig. 3: family-wide comparison on the Vitaceae ancestral karyotype (descriptive).
- Deliverables: seed set, array table with closed/open flags, position matrix, read-based copy-number table.
- 交付物：种子集、带闭合/开放标记的阵列表、位置矩阵、基于读长的拷贝数表。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Open arrays read as short arrays / 把开放阵列当作短阵列 | Report assembled length as a lower bound; use read-based copy number |
| Missing locus read as absence / 把缺失的位点当作不存在 | Call candidate presence/absence only when both flanks are assembled |
| rDNA masked as collapsed / rDNA 被掩膜为塌缩 | Separate rDNA in HMM-Flagger masks |
| Plastid or mitochondrial rRNA hits / 质体或线粒体 rRNA 命中 | Exclude organelle sequences and NUMT/NUPT regions (project 26) |
| Platform differences in depth / 平台间深度差异 | Normalise by coverage and platform |

**Failure criteria / 失败判据.** If few arrays are closed across haplotypes, assembled lengths are reported only as lower bounds and copy number comes from reads. If matching long reads are not public for most assemblies, the read-based table is secondary and limited to the samples that have reads.
如果各单倍型中闭合的阵列很少，组装长度只作为下限报告，拷贝数来自读长。如果大多数组装没有公开的配对长读长，基于读长的表只作为次要输出，并限于有读长的样本。
