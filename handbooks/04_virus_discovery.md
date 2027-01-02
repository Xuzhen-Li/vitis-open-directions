# Handbook 04 · Virus discovery in public grape sequencing data
# 操作手册 04 · 在公开葡萄测序数据中发现病毒

Project page / 课题页: [README.md](../examples/vitis/projects/04-virus-discovery-in-public-data/README.md)

**Status / 状态.** Audit class on the project page: `SCOOPED_OR_CROWDED` and says: leave archived; no new run is planned. This handbook keeps the week-1 steps so the archived plan can be checked or reused, and it does not restart the project.
课题页上的审查分类是 `SCOOPED_OR_CROWDED`，并写明：保持归档，不计划新的运行。本手册保留第一周步骤，便于核对或复用归档计划，并不重新启动该课题。

**Status decision (2027-01-02).** Closed. The project stays closed. The steps below are kept as a record.
**状态决定（2027-01-02）。** 已关闭。本课题保持关闭。下面的步骤作为记录保留。

## 1. Question in one sentence / 一句话科学问题

**EN.** Which viruses are detectable in public grape sequencing data, and how much does detection depend on library preparation?

**中文。** 公开葡萄测序数据中能检出哪些病毒？检出结果在多大程度上取决于文库制备方式？

## 2. Why it can be done now / 为什么现在能做

- **EN.** Public *Vitis* RNA-seq runs with library, tissue and country metadata are indexed in DS15. Unmapped reads from the WGS panels DS10 and DS12 can be screened for DNA viruses and integrated sequences.
- **EN.** Grapevine virome mining is crowded: Daghino 2026 reanalysed downy-mildew lesion metatranscriptomes and found new viruses, and Debat 2025 studied the xylem fungal virome. That is why the updated plan leaves the project archived.
- **中文。** DS15 收录了带文库、组织和国家元数据的公开 *Vitis* RNA-seq。WGS 群体 DS10 和 DS12 的未比对读长可用于筛查 DNA 病毒和整合序列。
- **中文。** 葡萄病毒组挖掘已经很拥挤：Daghino 2026 重新分析了霜霉病病斑宏转录组并发现新病毒，Debat 2025 研究了木质部真菌病毒组。因此更新后的计划保持该课题归档。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** These steps are a record of the archived plan. Start the run sheet from [DS15](../examples/vitis/data/DS15-rnaseq-public-vitis/README.md). Day-1 output: `run_sheet.tsv` with run, library type, strategy, tissue, country, year and study. Mark missing metadata instead of guessing. The virus database release stays [待确认].
- **开始第一天之前。** 这些步骤是归档计划的记录。运行清单从 [DS15](../examples/vitis/data/DS15-rnaseq-public-vitis/README.md) 开始。第一天的输出：`run_sheet.tsv`，包含 run、文库类型、测序策略、组织、国家、年份和研究。元数据缺失时做标记，不要猜测。病毒数据库版本仍为 [待确认]。

These steps are a record of the archived plan. Run them only if the project is reopened.
以下步骤是归档计划的记录。只有课题重新开放时才运行。

### Day 1 · Run sheet / 第 1 天：运行清单

```bash
mkdir -p ~/vod_work/p04 && cd ~/vod_work/p04
# write the day-1 table as a new file; set -C refuses to replace an existing file
set -C
printf 'run\tlibrary_type\tstrategy\ttissue\tcountry\tyear\tstudy\n' > run_sheet.tsv
set +C
# from DS15 metadata, keep: run, library type, strategy, tissue, country, year, study
```

- Build a run sheet with library type, strategy, tissue, country, year and study. Mark runs with missing metadata instead of guessing.
- 建立运行清单，记录文库类型、测序策略、组织、国家、年份和研究。元数据缺失的运行要标记出来，不要猜测。

### Day 2 · Host removal on a pilot / 第 2 天：试点去除宿主读长

```bash
fastp -i run_1.fastq.gz -I run_2.fastq.gz -o clean_1.fastq.gz -O clean_2.fastq.gz
minimap2 -ax sr pn_t2t.fasta clean_1.fastq.gz clean_2.fastq.gz | samtools view -b -f 4 -o unmapped.bam -
```

- Keep unmapped reads. For single-end or RNA libraries, follow AM02 and the mapper documentation for the library type.
- 保留未比对读长。单端或 RNA 文库按 AM02 和比对软件文档中对应文库类型的用法处理。

### Day 3 · Screen known viruses / 第 3 天：筛查已知病毒

```bash
kraken2 --db viral_db --paired unmapped_1.fastq unmapped_2.fastq --report kraken.report --output kraken.out
diamond blastx -d viral_proteins.dmnd -q unmapped.fa -o diamond_hits.tsv --evalue 1e-5
```

- Record known-virus hits per run. The virus database release is [待确认] on the project page; write the release used.
- 记录每个运行的已知病毒命中。课题页把病毒数据库版本标为 [待确认]；写下实际使用的版本。

### Day 4 · Assemble positives / 第 4 天：组装阳性运行

```bash
megahit -1 unmapped_1.fastq -2 unmapped_2.fastq -o megahit_run
# RNA virus assembly alternative: rnaviralSPAdes, following its documentation
checkv end_to_end contigs.fa checkv_out -d checkv-db
```

- Keep RdRp-containing contigs and record CheckV completeness. Call them candidates until an independent check.
- 保留含 RdRp 的 contig，并记录 CheckV 完整性。在独立核查之前只称为候选。

### Day 5 · Controls / 第 5 天：对照

- Add blank-library and cross-study controls for index hopping.
- A candidate found in only one study, or shared across unrelated studies sequenced together, is flagged.
- 加入空白文库对照和跨研究对照，检查 index hopping。只在一个研究中出现、或在同一批测序的无关研究之间共享的候选，要标记出来。

## 4. Links / 链接

- Data / 数据: [DS15](../examples/vitis/data/DS15-rnaseq-public-vitis/README.md), [DS10](../examples/vitis/data/DS10-reseq-472-vitis/README.md), [DS12](../examples/vitis/data/DS12-reseq-204-magris2021/README.md), [DS01](../examples/vitis/data/DS01-pn40024-references/README.md)
- Code / 代码: [Kraken2](https://github.com/DerrickWood/kraken2), [DIAMOND](https://github.com/bbuchfink/diamond), [MEGAHIT](https://github.com/voutcn/megahit), [SPAdes / rnaviralSPAdes](https://github.com/ablab/spades), [CheckV](https://bitbucket.org/berkeleylab/checkv), [AM16](../examples/vitis/analyses/AM16-virus-and-eve-search/README.md)
- Reference studies and their figures / 参考研究及其图: Edgar et al. 2022, [doi:10.1038/s41586-021-04332-2](https://doi.org/10.1038/s41586-021-04332-2) (searched data by sample type and geography, RdRP palmprints); Gilbert et al. 2019, [doi:10.1371/journal.pone.0219207](https://doi.org/10.1371/journal.pone.0219207) (Sankey of hosts and virus status, RdRP trees, genome organisation); Jiang et al. 2019, [doi:10.1186/s12985-019-1257-y](https://doi.org/10.1186/s12985-019-1257-y) (virus presence across datasets, read coverage, genome organisation, phylogeny). Overlap noted on the project page: Daghino 2026, [doi:10.1016/j.virusres.2026.199780](https://doi.org/10.1016/j.virusres.2026.199780); Debat 2025, [doi:10.1016/j.virol.2025.110604](https://doi.org/10.1016/j.virol.2025.110604)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: detection by library type, with study as a random effect.
- Fig. 2: known viruses by country, tissue and year (descriptive; no prevalence claims beyond the sampled studies).
- Table 1: candidate new viruses, RdRp-containing contigs with CheckV completeness.
- Deliverables if reopened: run sheet, known-virus hit table, candidate table, control report.
- 若重新开放，交付物为：运行清单、已知病毒命中表、候选表、对照报告。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Index hopping and contamination / 标签跳跃和污染 | Blank-library and cross-study controls |
| Incomplete metadata / 元数据不完整 | Mark missing fields; do not impute library type |
| Host reads left in / 宿主读长未去净 | Check unmapped reads against PN_T2T again |
| Endogenous viral elements counted as infections / 把内源病毒元件当作感染 | Compare contigs with assemblies; see handbook 03 |
| Poly(A) selection missing non-polyadenylated viruses / poly(A) 筛选漏掉无 poly(A) 尾的病毒 | Stratify by library type |

**Failure criteria / 失败判据.** The project stays archived unless it is reopened. If reopened, candidates that fail the index-hopping controls are not reported as detections, and incomplete metadata that prevents the library-type comparison stops Fig. 1.
除非重新开放，本课题保持归档。若重新开放，未通过标签跳跃对照的候选不作为检出报告；元数据不完整到无法做文库类型比较时，停止 Fig. 1。
