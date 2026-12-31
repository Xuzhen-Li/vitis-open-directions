# Handbook 08 · A harmonised identity table for public grape resequencing panels
# 操作手册 08 · 公开葡萄重测序群体的统一样本身份表

Project page / 课题页: [README.md](../examples/vitis/projects/08-harmonised-sample-panel/README.md) · Shared modules / 共用模块: [AM01](../examples/vitis/analyses/AM01-download-and-verify/README.md), [AM03](../examples/vitis/analyses/AM03-short-read-variants/README.md), [AM04](../examples/vitis/analyses/AM04-sample-identity/README.md)

## 1. Question in one sentence / 一句话科学问题

**EN.** How many public grape samples are genetic duplicates across resequencing panels, and how many sample labels conflict with the genetic identity?

**中文。** 公开的葡萄重测序群体之间有多少样本在遗传上是重复的，又有多少样本标签与遗传身份不一致？

## 2. Why it can be done now / 为什么现在能做

- **EN.** The main panels are public: the 472-accession panel ([PRJNA393611](https://www.ebi.ac.uk/ena/browser/view/PRJNA393611), DS10), the 3,525-accession panel of Dong et al. 2023 (DS11), the European panels of Magris et al. 2021 (DS12), the Grapepan resequencing panel ([PRJNA994294](https://www.ebi.ac.uk/ena/browser/view/PRJNA994294), DS02) and the 547 accessions of de Miguel 2026 ([PRJEB123002](https://www.ebi.ac.uk/ena/browser/view/PRJEB123002), pre-called and filtered at MAF >= 0.05).
- **EN.** Almost every population project (13, 14, 16, 17, 31–38) depends on the three panels defined here: `panel_dedup_clone`, `panel_unrelated_2nd` and `panel_single_callset`.
- **中文。** 主要群体都已公开：472 份群体（PRJNA393611，DS10）、Dong 等 2023 的 3,525 份群体（DS11）、Magris 等 2021 的欧洲群体（DS12）、Grapepan 重测序群体（PRJNA994294，DS02），以及 de Miguel 2026 的 547 份（PRJEB123002，已预先分型并按 MAF >= 0.05 过滤）。
- **中文。** 几乎所有群体课题（13、14、16、17、31–38）都依赖这里定义的三个面板：`panel_dedup_clone`、`panel_unrelated_2nd` 和 `panel_single_callset`。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Day-1 output: one `*.filereport.tsv` per study, then one sample sheet per panel. Print the header before using column numbers. PRJEB95058 has 206 runs and 205 BioSamples; merge runs of the same BioSample before counting samples. PRJEB123002 has analysis VCF files and no read runs, so do not expect it in a `read_run` report.
- **开始第一天之前。** 第一天的输出：每个研究一份 `*.filereport.tsv`，然后每个群体一张样本表。使用列号之前先打印表头。PRJEB95058 有 206 个 run、205 个 BioSample；计数样本之前先合并同一 BioSample 的 run。PRJEB123002 只有分析用的 VCF，没有读长 run，不要指望它出现在 `read_run` 报告里。

### Day 1 · One sample sheet per panel / 第 1 天：每个群体一张样本表

```bash
mkdir -p ~/vod_work/p08 && cd ~/vod_work/p08
for prj in PRJNA393611 PRJNA994294 PRJEB95058 PRJNA321480 PRJNA373967 PRJNA385116 PRJNA390884; do
  curl -s "https://www.ebi.ac.uk/ena/portal/api/filereport?accession=$prj&result=read_run&fields=run_accession,sample_accession,sample_alias,sample_title,library_strategy,instrument_platform,read_count,base_count,fastq_ftp,fastq_md5&format=tsv" -o "$prj.filereport.tsv"
  wc -l "$prj.filereport.tsv"
done
```

- Merge runs that belong to the same BioSample (PRJEB95058 has 205 samples in 206 runs).
- Columns to keep: `study_id, run, biosample, given_name, species_or_group, library, platform, bases`.
- 把属于同一 BioSample 的多个 run 合并（PRJEB95058 有 205 个样本、206 个 run）。

### Day 2 · Reference and a shared SNP set / 第 2 天：参考基因组和共用 SNP 集

```bash
datasets download genome accession GCF_030704535.1 --include genome --filename pn_t2t.zip
unzip -n pn_t2t.zip -d pn_t2t
bwa-mem2 index pn_t2t.fasta
```

Choose a shared biallelic SNP set that is present in every panel, for example sites from a published grape SNP list lifted to PN_T2T, or a pilot joint call on a subset. Record the source.
选一套每个群体都有的共用双等位 SNP，例如把已发表的葡萄 SNP 列表转换到 PN_T2T，或在子集上做试点联合分型。记录来源。

### Day 2–4 · Pilot: map and genotype 20 samples from two panels / 第 2–4 天：试点，两个群体各取若干样本比对和分型

```bash
bwa-mem2 mem -t 16 -R '@RG\tID:S1\tSM:S1' pn_t2t.fasta S1_1.fq.gz S1_2.fq.gz | samtools sort -o S1.bam
samtools index S1.bam
samtools coverage S1.bam > S1.coverage.tsv
# genotype the shared sites only
bcftools mpileup -f pn_t2t.fasta -R shared_sites.bed -a AD,DP S1.bam | \
  bcftools call -m -Oz -o S1.shared.vcf.gz
```

### Day 4–5 · Identity and kinship / 第 4–5 天：身份与亲缘关系

```bash
plink2 --vcf merged_shared.vcf.gz --indep-pairwise 50 5 0.2 --out prune
plink2 --vcf merged_shared.vcf.gz --extract prune.prune.in --make-king-table --out king
# king.kin0 columns include KINSHIP; thresholds from the project page:
#   clone / duplicate: KING kinship >= 0.354
#   panel_unrelated_2nd: remove one of each pair with kinship >= 0.0884
awk 'NR>1 && $NF>=0.354' king.kin0 | wc -l
```

- Cross-check duplicates with an alignment-based identity method (Somalier) on the same BAMs.
- Cluster duplicate pairs into identity groups; within each clone group keep the sample with the highest mean depth, then the lowest missingness.
- Compare given names with VIVC prime names and list conflicts with evidence. VIVC reuse terms are marked [待确认] on the project page.
- 用基于比对的身份方法（Somalier）在同一批 BAM 上交叉核对重复样本。把重复对聚成身份组；每个克隆组保留平均深度最高、其次缺失率最低的样本。把样本名与 VIVC 主名对照，列出有证据的冲突。VIVC 的再利用条款在课题页上标为 [待确认]。

### Day 5 · Chain files between references / 第 5 天：参考基因组之间的坐标转换链

```bash
minimap2 -cx asm5 pn_t2t.fasta pn40024_12x.fasta > 12x_to_pnt2t.paf
minimap2 -cx asm5 pn_t2t.fasta pn40024_v4.fasta  > v4_to_pnt2t.paf
# convert to chain format with a paf-to-chain tool, lift a test SNP list, and report the lift rate
```

## 4. Links / 链接

- Panels / 群体: [DS10](../examples/vitis/data/DS10-reseq-472-vitis/README.md), [DS11](../examples/vitis/data/DS11-reseq-3525-dong2023/README.md), [DS12](../examples/vitis/data/DS12-reseq-204-magris2021/README.md), [DS02](../examples/vitis/data/DS02-grapepan-v1/README.md), [DOWNLOADS.md](../examples/vitis/data/DOWNLOADS.md)
- Tools / 工具: [PLINK 2](https://www.cog-genomics.org/plink/2.0/) · [KING](https://www.kingrelatedness.com/) · [Somalier](https://github.com/brentp/somalier) · [bcftools](https://github.com/samtools/bcftools) · [VIVC](https://www.vivc.de/)
- Papers / 文献: Dong et al. 2023, [doi:10.1126/science.add8655](https://doi.org/10.1126/science.add8655); Magris et al. 2021, [doi:10.1038/s41467-021-27487-y](https://doi.org/10.1038/s41467-021-27487-y); de Miguel et al. 2026, [doi:10.1016/j.dib.2026.113429](https://doi.org/10.1016/j.dib.2026.113429); Manichaikul et al. 2010, KING kinship, [doi:10.1093/bioinformatics/btq559](https://doi.org/10.1093/bioinformatics/btq559)

## 5. Expected figures and deliverables / 预期图表与交付物

- Deliverables: one sample sheet per panel, `sample_sheet_harmonised.tsv` (one row per unique genotype), duplicate groups, kinship table, name-conflict table, chain files with lift rates, and the three panel lists.
- Figure: heatmap or network of cross-panel duplicate groups.
- Figure: distribution of pairwise KING kinship within and between panels, with the 0.0884 and 0.354 lines.
- Figure: counts of label conflicts by panel.
- 交付物：每个群体的样本表、统一样本表（每个独特基因型一行）、重复组、亲缘关系表、名称冲突表、带转换率的坐标链文件，以及三个面板清单。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Merging the MAF-filtered PRJEB123002 set with re-called WGS / 把 MAF 过滤的 PRJEB123002 与重新分型的 WGS 合并 | Never merge for SFS, rare-variant, load, STR or CNV work; use it only as an external replication cohort for common variants |
| Counting runs as samples / 把 run 当样本 | Merge runs per BioSample first |
| Kinship on unpruned SNPs in LD / 在未去 LD 的 SNP 上算亲缘 | LD-prune first (`--indep-pairwise 50 5 0.2`) |
| Low-depth samples giving unstable genotypes / 低深度样本基因型不稳 | Record mean depth and missing rate; flag samples below a written depth floor |
| Treating synonyms as different cultivars / 把同物异名当成不同品种 | Match through VIVC prime names |

**Failure criteria / 失败判据.** If the shared SNP set has too few sites genotyped in every panel to separate duplicates from first-degree relatives (check on known duplicate pairs in the pilot), rebuild the shared set before any panel is released. If a panel's run list cannot be exported (DS11 is released only after its run list can be exported), that panel stays out of the harmonised table and is listed as pending.
如果共用 SNP 集在每个群体中都能分型的位点太少，无法区分重复样本和一级亲属（在试点中用已知重复对检查），先重建共用集再发布面板。某个群体的 run 清单无法导出时（DS11 要等 run 清单能导出后才纳入），该群体不进入统一表，列为待定。
