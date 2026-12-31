# Handbook 25 · TE annotation methods benchmarked on grape
# 操作手册 25 · 在葡萄上比较转座元件注释方法

Project page / 课题页: [README.md](../examples/vitis/projects/25-te-annotation-methods/README.md) · Depends on / 依赖: [handbook 28](28_hq_genome_inclusion_panels.md)

## 1. Question in one sentence / 一句话科学问题

**EN.** How much do current TE annotation pipelines differ on grape genomes (PN_T2T and one wild haplotype), and does the choice of pipeline change downstream calls such as TE insertion polymorphisms and gene presence/absence?

**中文。** 当前的 TE 注释流程在葡萄基因组（PN_T2T 和一个野生单倍型）上差异有多大？流程的选择是否会改变下游结果，例如 TE 插入多态和基因有/无判断？

## 2. Why it can be done now / 为什么现在能做

- **EN.** PN_T2T and its published TE annotation are public (Zenodo 7751391), and wild haplotypes are public in the pangenome packages (DS02, DS03).
- **EN.** Several TE pipelines are open source: EDTA, RepeatModeler/RepeatMasker, EarlGrey, HiTE, and curation tools such as TEtrimmer and TEsorter.
- **EN.** General benchmarks exist (TE_Bench, Kania 2026; EDTA benchmark, Ou 2019), so this project is a grape case study rather than a general survey.
- **中文。** PN_T2T 及其已发表的 TE 注释已公开（Zenodo 7751391），野生单倍型在泛基因组数据包中公开（DS02、DS03）。多个 TE 流程开源可得：EDTA、RepeatModeler/RepeatMasker、EarlGrey、HiTE，以及 TEtrimmer、TEsorter 等整理工具。已有通用基准（TE_Bench，Kania 2026；EDTA 基准，Ou 2019），因此本课题是葡萄个案研究，而不是通用综述。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Needs NCBI `datasets`. Day-1 output: `pn_t2t/`, the Zenodo file list, and one environment file of software versions. If the Zenodo API returns HTTP 403, open doi:10.5281/zenodo.7751391 in a browser and copy the file names.
- **开始第一天之前。** 需要 NCBI `datasets`。第一天的输出：`pn_t2t/`、Zenodo 文件列表，以及记录软件版本的一个环境文件。如果 Zenodo API 返回 HTTP 403，在浏览器中打开 doi:10.5281/zenodo.7751391 并抄下文件名。

### Day 1 · Inputs and published annotation / 第 1 天：输入与已发表注释

```bash
mkdir -p ~/vod_work/p25 && cd ~/vod_work/p25
datasets download genome accession GCF_030704535.1 --include genome --filename pn_t2t.zip
unzip -n pn_t2t.zip -d pn_t2t
curl -s https://zenodo.org/api/records/7751391 | python3 -c 'import json,sys; [print(f["key"], f["size"]) for f in json.load(sys.stdin)["files"]]'
```

- Download PN_T2T and its TE annotation, plus one wild haplotype from the panel of project 28.
- Record software versions of every pipeline in one environment file.
- 下载 PN_T2T 及其 TE 注释，再从课题 28 的面板中取一个野生单倍型。把每个流程的软件版本记录在同一个环境文件中。

### Day 2–4 · Run pipelines on chr1 / 第 2–4 天：在 chr1 上运行各流程

```bash
samtools faidx pn_t2t.fasta chr1 > chr1.fasta
# RepeatModeler + RepeatMasker
BuildDatabase -name chr1 chr1.fasta
RepeatModeler -database chr1 -threads 16
RepeatMasker -pa 8 -lib chr1-families.fa -xsmall -gff -dir rm_chr1 chr1.fasta
# EDTA
EDTA.pl --genome chr1.fasta --species others --sensitive 1 --anno 1 --threads 16
# EarlGrey and HiTE: follow their documentation for input and output names
```

- Record runtime, memory and disk per pipeline.
- 记录每个流程的运行时间、内存和磁盘占用。

### Day 4–5 · Compare annotations / 第 4–5 天：比较注释

```bash
# genome fraction covered by TE per pipeline and per class
for gff in */*.gff*; do echo "$gff"; bedtools merge -i <(grep -v '^#' "$gff" | cut -f1,4,5 | sort -k1,1 -k2,2n) | awk '{s+=$3-$2+1} END{print s}'; done
# overlap with the published PN_T2T TE annotation
bedtools jaccard -a published_te.bed -b pipeline_te.bed
```

- Harmonise class names across pipelines before comparing (a mapping table from each pipeline's labels to one class scheme).
- Compare: total TE fraction, fraction per class, number of intact LTR elements, and agreement with the published annotation.
- 比较前先统一各流程的类别名称（建立从各流程标签到统一类别体系的对照表）。比较内容：TE 总占比、各类别占比、完整 LTR 元件数量，以及与已发表注释的一致性。

## 4. Links / 链接

- Data / 数据: [DS01](../examples/vitis/data/DS01-pn40024-references/README.md), [Zenodo 7751391](https://doi.org/10.5281/zenodo.7751391), [DS02](../examples/vitis/data/DS02-grapepan-v1/README.md), [DS03](../examples/vitis/data/DS03-vitis-super-pangenome-72/README.md)
- Code / 代码: [EDTA](https://github.com/oushujun/EDTA), [EarlGrey](https://github.com/TobyBaril/EarlGrey), [HiTE](https://github.com/CSU-KangHu/HiTE), [TEtrimmer](https://github.com/qjiangzhao/TEtrimmer), [TE-Lib scripts](https://github.com/Xuzhen-Li/TE-Lib/blob/main/scripts/03_run_edta.sh)
- Reference studies / 参考研究: Kania et al. 2026, TE_Bench, [doi:10.1186/s13100-026-00405-z](https://doi.org/10.1186/s13100-026-00405-z); Ou et al. 2019, EDTA, [doi:10.1186/s13059-019-1905-y](https://doi.org/10.1186/s13059-019-1905-y); Hu et al. 2024, HiTE, [doi:10.1038/s41467-024-49912-8](https://doi.org/10.1038/s41467-024-49912-8)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: TE fraction per class and pipeline on PN_T2T and the wild haplotype.
- Fig. 2: agreement between pipelines and with the published annotation (overlap matrices).
- Fig. 3: downstream effect: TIP calls (project 14) and gene PAV (project 05) under each pipeline.
- Deliverables: pipeline outputs, class mapping table, comparison tables, a recommended grape TE library with versioned files.
- 交付物：各流程输出、类别对照表、比较表、带版本号的推荐葡萄 TE 文库。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Different class vocabularies / 类别名称体系不同 | Harmonise with a written mapping table |
| Treating the published annotation as absolute truth / 把已发表注释当作绝对真值 | Use it as a partial standard; add curated families |
| Library contamination with gene fragments / 文库中混入基因片段 | Check libraries against coding sequences; curate |
| Comparing pipelines run with different settings / 比较设置不同的流程 | Record versions and parameters; use defaults unless preregistered otherwise |
| Downstream effect not tested / 没有检验下游影响 | Include at least one downstream test |

**Failure criteria / 失败判据.** If a pipeline cannot be installed or fails repeatedly on chr1, record the failure and exclude it, listing it in the methods. If downstream calls do not change with the pipeline, report that robustness as the main result.
某个流程装不上或在 chr1 上反复失败时，记录失败原因并排除，在方法中列出。如果下游结果不随流程改变，就把这种稳健性作为主要结果报告。
