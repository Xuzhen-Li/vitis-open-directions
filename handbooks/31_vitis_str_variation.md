# Handbook 31 · Genome-wide short tandem repeat variation in grapevine
# 操作手册 31 · 葡萄全基因组短串联重复（STR）变异

Project page / 课题页: [README.md](../examples/vitis/projects/31-vitis-str-variation/README.md) · Depends on / 依赖: [handbook 08](08_harmonised_sample_panel.md), [handbook 28](28_hq_genome_inclusion_panels.md)

**Novelty audit (2027-01-02).** Partly scooped. Xia 2026 (bioRxiv, [10.64898/2026.10.21.760403](https://doi.org/10.64898/2026.10.21.760403)) already built a genome-wide STR catalogue in a perennial fruit crop: 117,119 polymorphic STRs in 212 olive accessions, with STR-based population structure compared with SNP ancestry. Genome-wide STR maps also exist for Arabidopsis (Zhang 2025, Genome Biology, [10.1186/s13059-025-03720-5](https://doi.org/10.1186/s13059-025-03720-5)) and rice (Tan 2025, Journal of Genetics and Genomics, [10.1016/j.jgg.2025.03.005](https://doi.org/10.1016/j.jgg.2025.03.005)). Searches of 2023 to 2027 found grapevine SSR marker studies only, and no genome-wide grapevine STR length-variation study. The angle that still works is grapevine itself: the comparison of STR mutations that arise during clonal propagation with STR polymorphisms in sexual populations, and the calibration of short-read STR genotypes against paired long reads. The short-read step compares HipSTR and ConSTRain on the paired samples instead of committing to one tool. Details: [novelty audit](../examples/vitis/NOVELTY_AUDIT_31_38_20270102.md).
**新颖性审查（2027-01-02）。** 部分已被抢先。Xia 2026（bioRxiv，[10.64898/2026.10.21.760403](https://doi.org/10.64898/2026.10.21.760403)）已在多年生果树中建立全基因组 STR 目录：212 份橄榄材料中有 117,119 个多态 STR，并把基于 STR 的群体结构与 SNP 祖先成分作了比较。拟南芥（Zhang 2025，Genome Biology，[10.1186/s13059-025-03720-5](https://doi.org/10.1186/s13059-025-03720-5)）和水稻（Tan 2025，Journal of Genetics and Genomics，[10.1016/j.jgg.2025.03.005](https://doi.org/10.1016/j.jgg.2025.03.005)）也已有全基因组 STR 图谱。2023 年至 2027 年的检索只找到葡萄 SSR 标记研究，没有找到葡萄全基因组 STR 长度变异研究。仍可做的角度是葡萄本身：比较无性繁殖过程中产生的 STR 突变与有性群体中分离的 STR 多态，并用配对长读长校准短读长 STR 分型。短读长步骤在配对样本上比较 HipSTR 和 ConSTRain，而不预先选定一个工具。

## 1. Question in one sentence / 一句话科学问题

**EN.** Do STR mutations that arise during clonal propagation differ in step size, expansion/contraction bias and motif from STR polymorphisms that segregate in sexual populations, and does STR length variation recover the SNP-based population structure?

**中文。** 克隆繁殖中产生的 STR 突变，在步长、扩张/收缩偏向和基序上，是否不同于有性群体中分离的 STR 多态？STR 长度变异能否重现基于 SNP 的群体结构？

## 2. Why it can be done now / 为什么现在能做

- **EN.** 72 samples have both PacBio and Illumina WGS in [PRJNA1021789](https://www.ebi.ac.uk/ena/browser/view/PRJNA1021789), and 26 more in [PRJNA1219332](https://www.ebi.ac.uk/ena/browser/view/PRJNA1219332). These pairs let short-read STR genotypes be calibrated against long reads.
- **EN.** Clonal long reads exist for 24 Pinot noir clones ([PRJEB106155](https://www.ebi.ac.uk/ena/browser/view/PRJEB106155)). Large short-read panels are public (PRJNA393611, PRJNA994294, PRJEB95058).
- **EN.** Long-read STR genotypers (TRGT, inquiSTR) and a short-read genotyper for raw reads (ConSTRain) are public.
- **中文。** PRJNA1021789 中有 72 个样本同时有 PacBio 和 Illumina 全基因组数据，PRJNA1219332 中另有 26 个。这些配对样本可以用长读长校准短读长 STR 分型。
- **中文。** 24 个黑皮诺克隆有长读长数据（PRJEB106155）。大型短读长群体也已公开（PRJNA393611、PRJNA994294、PRJEB95058）。长读长 STR 分型工具（TRGT、inquiSTR）和面向原始读长的短读长分型工具（ConSTRain）都公开可得。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Print the header before using column numbers. With the field list below, column 4 is `library_strategy` and column 5 is `instrument_platform`. Day-1 output: the four filereports and the paired-sample count. The STR caller choice stays open in [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md).
- **开始第一天之前。** 使用列号之前先打印表头。使用下面的字段列表时，第 4 列是 `library_strategy`，第 5 列是 `instrument_platform`。第一天的输出：四份 filereport 和配对样本计数。STR 分型工具的选择仍在 [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md) 中未决。

### Day 1 · Confirm the paired calibration set / 第 1 天：确认配对校准集

```bash
mkdir -p ~/vod_work/p31 && cd ~/vod_work/p31
for prj in PRJNA1021789 PRJNA1219332 PRJEB106155 PRJEB100755; do
  curl -s "https://www.ebi.ac.uk/ena/portal/api/filereport?accession=$prj&result=read_run&fields=run_accession,sample_accession,sample_alias,library_strategy,instrument_platform,instrument_model,read_count,base_count,submitted_ftp,fastq_ftp&format=tsv" -o "$prj.filereport.tsv"
done
# count BioSamples that have both a PacBio and an Illumina WGS run
awk -F'\t' 'NR>1 && $4 ~ /WGS/ {print $2"\t"$5}' PRJNA1021789.filereport.tsv | sort -u | \
  awk -F'\t' '{p[$1]=p[$1]","$2} END{for(s in p) if(p[s] ~ /PACBIO/ && p[s] ~ /ILLUMINA/) n++; print n}'
```

- **Gate G1 / 门槛 G1:** at least 72 paired calibration samples. If the count is lower, check PRJNA1219332 before stopping.
- Count usable clonal long-read samples in PRJEB106155. **Gate G5:** at least 10, otherwise drop the clonal arm.
- 门槛 G1：至少 72 个配对校准样本，不足时先查 PRJNA1219332 再决定是否停止。统计 PRJEB106155 中可用的克隆长读长样本，门槛 G5 为至少 10 个，否则去掉克隆部分。

### Day 2 · Reference and STR catalogue on chr1 / 第 2 天：参考基因组与 chr1 上的 STR 目录

```bash
datasets download genome accession GCF_030704535.1 --include genome,gff3 --filename pn_t2t.zip
unzip -n pn_t2t.zip -d pn_t2t
samtools faidx pn_t2t.fasta chr1 > chr1.fasta
# catalogue with the TRGT repeat-definition workflow, or with Tandem Repeats Finder:
trf chr1.fasta 2 7 7 80 10 50 500 -d -h > chr1.trf.out
```

- Keep motif lengths 1–6 bp; record the catalogue rules (minimum copies, merge distance) before genotyping.
- Annotate each locus by region (CDS, UTR, intron, promoter, intergenic) with `bedtools intersect` against the GFF3.
- 保留基序长度 1–6 bp；分型前记录目录规则（最少拷贝数、合并距离）。用 `bedtools intersect` 对照 GFF3，给每个位点标注所在区域。
- **Output / 输出:** `str_catalog_chr1.bed` with columns `chrom start end motif`.

### Day 3–4 · Long-read truth set on four paired samples / 第 3–4 天：四个配对样本的长读长真值集

```bash
# align HiFi reads to the reference
pbmm2 align pn_t2t.fasta sample1.hifi.bam sample1.aligned.bam --preset CCS --sort
# TRGT genotype (check the installed version's help for option names)
trgt genotype --genome pn_t2t.fasta --repeats str_catalog.bed --reads sample1.aligned.bam --output-prefix sample1.trgt
bcftools sort sample1.trgt.vcf.gz -Oz -o sample1.trgt.sorted.vcf.gz
```

- Genotype the same samples with inquiSTR and keep loci where the two long-read callers agree as the truth set.
- 同一批样本再用 inquiSTR 分型，两个长读长工具一致的位点作为真值集。

### Day 4–5 · Short-read genotyping and calibration / 第 4–5 天：短读长分型与校准

```bash
bwa-mem2 mem -t 16 pn_t2t.fasta sample1_1.fq.gz sample1_2.fq.gz | samtools sort -o sample1.illumina.bam
# ConSTRain needs raw reads or BAM, not a pre-called VCF; check its README for the exact call syntax
```

- Stratify loci by motif length (2–6 bp) and total allele length.
- Per stratum compute genotype concordance and allele-length r² between short-read and long-read calls, holding out samples.
- **Gates G2 and G3:** concordance >= 0.9 and r² >= 0.9 per stratum; otherwise drop the stratum. **Gate G4:** admitted locus fraction >= 0.5, otherwise fall back to a long-read-only study.
- Check that errors are not associated with read length or depth (batch association).
- 按基序长度（2–6 bp）和等位总长分层。每层在留出样本上计算短读长与长读长分型的基因型一致率和等位长度 r²。门槛 G2、G3：每层一致率 >= 0.9 且 r² >= 0.9，否则去掉该层。门槛 G4：通过的位点比例 >= 0.5，否则退回只用长读长的研究。检查误差是否与读长或深度相关。

## 4. Links / 链接

- Data / 数据: [PRJNA1021789](https://www.ebi.ac.uk/ena/browser/view/PRJNA1021789), [PRJNA1219332](https://www.ebi.ac.uk/ena/browser/view/PRJNA1219332), [PRJEB106155](https://www.ebi.ac.uk/ena/browser/view/PRJEB106155), [PRJEB100755](https://www.ebi.ac.uk/ena/browser/view/PRJEB100755), [PRJNA393611](https://www.ebi.ac.uk/ena/browser/view/PRJNA393611), [PRJNA994294](https://www.ebi.ac.uk/ena/browser/view/PRJNA994294), [PRJEB95058](https://www.ebi.ac.uk/ena/browser/view/PRJEB95058), [PRJNA1244791](https://www.ebi.ac.uk/ena/browser/view/PRJNA1244791), [PRJEB107006](https://www.ebi.ac.uk/ena/browser/view/PRJEB107006)
- Code / 代码: [TRGT](https://github.com/PacificBiosciences/trgt), [inquiSTR](https://github.com/wdecoster/inquiSTR), [TRumut](https://github.com/erkim11/TRumut), [ConSTRain](https://github.com/acg-team/ConSTRain), [TRTools](https://github.com/gymrek-lab/TRTools), [Olive_STRs](https://github.com/acg-team/Olive_STRs)
- Reference studies and their figures / 参考研究及其图: Zhang 2025, Arabidopsis STRs, [doi:10.1186/s13059-025-03720-5](https://doi.org/10.1186/s13059-025-03720-5) (mutation landscape in mutation-accumulation lines, within- and between-species landscapes, expression and splicing effects); Xia 2026, olive STRs, [doi:10.64898/2026.10.21.760403](https://doi.org/10.64898/2026.10.21.760403) (framework, STR landscape, population structure, trait association); Tan 2025, rice, [doi:10.1016/j.jgg.2025.03.005](https://doi.org/10.1016/j.jgg.2025.03.005)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: STR landscape on PN_T2T and calibration by motif and length stratum (concordance and r² heatmaps).
- Fig. 2: STR versus SNP population structure (PCA or clustering side by side) on `panel_unrelated_2nd`.
- Fig. 3: clonal versus sexual STR mutation spectra: step-size distribution, expansion/contraction, motif.
- Fig. 4: within-heterozygote allele-specific expression at candidate STRs (beta-binomial).
- Fig. 5: candidate regulatory STR loci.
- Deliverables: `str_catalog.bed`, long-read truth VCF, calibration table per stratum, admitted-locus list, clonal mutation table.
- 交付物：STR 目录、长读长真值 VCF、分层校准表、通过位点清单、克隆突变表。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Allelic dropout in a 1–2% heterozygous genome / 杂合度 1–2% 的基因组中等位脱落 | Measure dropout per stratum in the paired samples |
| Using a pre-called VCF for STR genotyping / 用预先分型的 VCF 做 STR 分型 | ConSTRain needs raw reads or BAMs |
| Comparing raw mutation rates between clones and populations / 直接比较克隆和群体的原始突变率 | Compare spectrum features only |
| PRJEB106155 is mostly ONT / PRJEB106155 主要是 ONT | Use platform-matched controls for clonal calls |
| Treating tissues or replicates of one cultivar as independent genotypes in ASE / 等位特异表达中把同一品种的组织或重复当作独立基因型 | Report the number of independent genotypes; no cross-sample OLS |
| Merging PRJEB123002 with re-called WGS / 合并 PRJEB123002 与重新分型的 WGS | Not allowed for STR analyses |

**Failure criteria / 失败判据.** G1 fails: stop. Admitted locus fraction < 0.5: long-read-only study (long-read STR landscape and clonal dynamics). Fewer than 10 clonal long-read samples: drop the clonal arm and keep calibration plus population structure. Too few independent genotypes for ASE: Fig. 4 and Fig. 5 become supporting notes.
G1 不通过：停止。通过位点比例 < 0.5：改为只用长读长的研究（长读长 STR 图谱与克隆动态）。克隆长读长样本少于 10 个：去掉克隆部分，保留校准和群体结构。等位特异表达的独立基因型太少：图 4、图 5 降为辅助说明。

**Note / 说明.** The publication spec for this project in `docs/publication-specs/03_project_31.md` names HipSTR and ExpansionHunter for short reads, while the project page names ConSTRain. Lock one choice, or a comparison of both, in the preregistration before running. Decision (2027-01-02): the short-read step compares HipSTR and ConSTRain on the paired long-read and short-read samples, and does not commit to one tool. ExpansionHunter, named in the publication spec, can be reported alongside as a third caller.
`docs/publication-specs/03_project_31.md` 中本课题的规格写的是短读长用 HipSTR 和 ExpansionHunter，而课题页写的是 ConSTRain。运行前在预注册中锁定一种选择，或锁定两者的比较。决定（2027-01-02）：短读长步骤在配对的长读长和短读长样本上比较 HipSTR 和 ConSTRain，不预先选定一个工具。发表规格中写到的 ExpansionHunter 可以作为第三个分型工具一并报告。
