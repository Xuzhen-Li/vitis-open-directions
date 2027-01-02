# Handbook 01 · Telomeres and interstitial telomeric repeats across near-complete grape haplotypes
# 操作手册 01 · 近完整葡萄单倍型的端粒与间质端粒重复

Project page / 课题页: [README.md](../examples/vitis/projects/01-telomere-and-interstitial-telomeric-repeats/README.md) · [STATUS.md](../examples/vitis/projects/01-telomere-and-interstitial-telomeric-repeats/STATUS.md) · Shared with / 共用: [handbook 28](28_hq_genome_inclusion_panels.md), project 18

**Status / 状态.** The project page carries an **Archived / Closed (2026-12-16)** banner: the confirmatory telomere scan is closed because the decoy-motif control did not pass, and the folder is continued by project 18 only for an interstitial-telomere check after that project passes its gate. The later audit on the same page is `OPEN` and says to keep the scan closed until a new preregistered pilot passes. This handbook follows that pilot. It does not reopen the closed scan.
课题页顶部有 **Archived / Closed (2026-12-16)** 标记：确证性端粒扫描已关闭，原因是诱饵基序对照没有通过；该文件夹只由课题 18 在其门槛通过后，用于间质端粒检查。同一页后面的审查标为 `OPEN`，并要求在新的预注册试点通过之前保持扫描关闭。本手册按该试点写，不重新打开已关闭的扫描。

**Status decision (2027-01-02).** Reopened. The 2026-12-28 audit class is OPEN. The 2026-12-16 closed marker on the project page is kept as a record and no longer applies. The earlier confirmatory scan stays closed as a result; this handbook follows the new preregistered pilot.
**状态决定（2027-01-02）。** 已重新开放。2026-12-28 审查分类为 OPEN。课题页上 2026-12-16 的关闭标记作为记录保留，不再适用。此前的确认性扫描作为结果仍保持关闭；本手册按新的预注册试点进行。

## 1. Question in one sentence / 一句话科学问题

**EN.** How much do telomere array lengths and the positions of interstitial telomeric sequences (ITS) vary among grape haplotypes, and are ITS clusters found where karyotype changes are known, such as the *Vitis* chr7 fusion point?

**中文。** 葡萄各单倍型之间，端粒阵列长度和间质端粒序列（ITS）的位置差异有多大？ITS 簇是否出现在已知核型变化的位置，例如葡萄 chr7 的融合点？

## 2. Why it can be done now / 为什么现在能做

- **EN.** Many near-complete and T2T grape haplotypes are public: PN_T2T (DS01), Grapepan T2T haplotypes (DS02), the 72-accession super-pangenome (DS03), the 16 cultivated cultivars (DS07), and *Muscadinia* and other Vitaceae assemblies (DS05, DS08).
- **EN.** The 2026-12-28 audit found no 2025–2026 genome-wide telomere or ITS study of grapevine; the nearest, Iannuzzi 2026, compares telomere length by qPCR in one cultivar.
- **EN.** The updated plan keeps the scan closed until a preregistered pilot passes. The pilot estimates telomere length from the 72 PacBio samples of [PRJNA1021789](https://www.ebi.ac.uk/ena/browser/view/PRJNA1021789) with Topsicle.
- **中文。** 许多近完整和 T2T 葡萄单倍型已公开：PN_T2T（DS01）、Grapepan T2T 单倍型（DS02）、72 份材料的超级泛基因组（DS03）、16 个栽培品种（DS07），以及 *Muscadinia* 和其他葡萄科组装（DS05、DS08）。
- **中文。** 2026-12-28 的审查没有发现 2025–2026 年葡萄全基因组端粒或 ITS 研究；最接近的 Iannuzzi 2026 只用 qPCR 比较了一个品种在水分处理下的端粒长度。更新后的计划要求先通过预注册的试点再开始扫描。试点用 Topsicle 从 PRJNA1021789 的 72 个 PacBio 样本直接估计端粒长度。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Set `REPO` to the local clone. The day-1 command writes `chr_level.tsv` only (209 chromosome-level rows on the 2026-11-14 snapshot). `assembly_manifest.tsv` is filled afterwards, with the columns listed below. Technology, contig N50, gap count and sha256 are added after download; they are not in the snapshot.
- **开始第一天之前。** 把 `REPO` 设为本地克隆。第一天的命令只写出 `chr_level.tsv`（2026-11-14 快照中有 209 行染色体级记录）。`assembly_manifest.tsv` 在之后填写，列名见下。测序技术、contig N50、缺口数和 sha256 在下载后补上，快照里没有这些列。

### Day 1 · Assembly manifest / 第 1 天：组装清单

```bash
mkdir -p ~/vod_work/p01 && cd ~/vod_work/p01
# set REPO to the local clone of this repository
: "${REPO:?set REPO to the local clone}"
# start from the project 28 primaries, or from the DS16 snapshot
# snapshot in this repository; line 1 is a comment, line 2 is the header
awk -F'\t' 'NR>2 && $3=="Chromosome"{print $1"\t"$4"\t"$2}' "$REPO/examples/vitis/data/assemblies_vitaceae_ncbi_20261114.tsv" > chr_level.tsv
wc -l chr_level.tsv
```

- Build `assembly_manifest.tsv`: accession, organism, assembly level, technology, contig N50, gap count, sha256 after download.
- 建立 `assembly_manifest.tsv`：登录号、物种、组装等级、测序技术、contig N50、缺口数、下载后的 sha256。

### Day 2 · Download and QC a pilot set / 第 2 天：下载试点集合并做质控

```bash
datasets download genome accession GCF_030704535.1 --include genome --filename pn_t2t.zip
unzip -n pn_t2t.zip -d pn_t2t
compleasm run -a pn_t2t.fasta -o pn_compleasm -t 16 -l embryophyta
```

- Fix the completeness cut-off in the preregistration before scanning.
- 扫描前在预注册中定好完整性阈值。

### Day 2 · Confirm the motif / 第 2 天：确认端粒基序

- Look up the telomere motif for *Vitis* and related lineages in TeloBase and record it. The plant motif is usually TTTAGGG, but confirm it rather than assume it.
- 在 TeloBase 中查 *Vitis* 及相关谱系的端粒基序并记录。植物基序通常是 TTTAGGG，但要核实，不要直接假定。

### Day 3–4 · Scan chromosome ends and interiors / 第 3–4 天：扫描染色体末端和内部

```bash
tidk explore --minimum 5 --maximum 12 pn_t2t.fasta
tidk search --string TTTAGGG --output pn_tel --dir tidk_out pn_t2t.fasta
# tandem repeats in the interior
trf pn_t2t.fasta 2 7 7 80 10 50 500 -d -h
```

- Record, for each array: chromosome, start, end, length in repeat units, strand, distance to the chromosome end, purity.
- Classify arrays as terminal (telomere) or interstitial (ITS) by a distance rule written in advance.
- 记录每个阵列：染色体、起点、终点、重复单位数长度、链方向、到染色体末端的距离、纯度。按事先写好的距离规则把阵列分为末端（端粒）或间质（ITS）。

### Day 4–5 · Controls and read-level pilot / 第 4–5 天：对照与读长水平试点

- Decoy-motif controls: rerun the scan with motifs that are not telomeric, and with shuffled sequences. Lock the decoy pass line before the pilot.
- Positive control: an Arabidopsis T2T assembly with confirmed telomeres.
- Read-level pilot: download a few PacBio samples from PRJNA1021789 and estimate telomere length with Topsicle, following its documentation. Correct for read-length and platform differences between long-read sets.
- 诱饵基序对照：用非端粒基序和打乱的序列重跑扫描。试点前锁定诱饵对照的通过线。阳性对照：端粒已确认的拟南芥 T2T 组装。读长水平试点：从 PRJNA1021789 下载几个 PacBio 样本，按 Topsicle 文档估计端粒长度。对不同长读长数据集之间的读长和平台差异做校正。

## 4. Links / 链接

- Data / 数据: [DS01](../examples/vitis/data/DS01-pn40024-references/README.md), [DS02](../examples/vitis/data/DS02-grapepan-v1/README.md), [DS03](../examples/vitis/data/DS03-vitis-super-pangenome-72/README.md), [DS05](../examples/vitis/data/DS05-vitaceae-family-genomes/README.md), [DS07](../examples/vitis/data/DS07-cultivated-16-pangenome/README.md), [DS08](../examples/vitis/data/DS08-muscadinia-genomes/README.md), [DS16](../examples/vitis/data/DS16-vitaceae-assembly-index/README.md), [PRJNA1021789](https://www.ebi.ac.uk/ena/browser/view/PRJNA1021789)
- Code / 代码: [tidk](https://github.com/tolkit/telomeric-identifier), [Topsicle](https://github.com/jaeyoungchoilab/Topsicle), [TE-Lib non-TE repeats](https://github.com/Xuzhen-Li/TE-Lib/blob/main/docs/types/non_te_repeats.md), [paper-viz chromosome ideogram](https://github.com/Xuzhen-Li/paper-viz/tree/main/figures/genome/chromosome-ideogram)
- Reference studies and their figures / 参考研究及其图: Biocanin et al. 2026, Arabidopsis, [doi:10.64898/2026.05.10.723265](https://doi.org/10.64898/2026.05.10.723265) (telomeric motifs in ITRs and centromeric satellites, telomere length per chromosome end from long reads, mosaic higher-order repeats); Choi et al. 2021, Arabidopsis with rice and maize, [doi:10.1093/plcell/koab022](https://doi.org/10.1093/plcell/koab022) (repeat k-mer profile and length estimates, GWAS, length against geography and life-history traits); Iannuzzi 2026, [doi:10.3390/plants15131988](https://doi.org/10.3390/plants15131988)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: telomere presence at every chromosome end, by assembly and technology.
- Fig. 2: telomere array length within accession (haplotype 1 vs 2) and between accessions, with technology as a fixed effect.
- Fig. 3: ITS positions on chromosomes, tested for enrichment near rearrangement breakpoints including the chr7 fusion point.
- Table 1: per-haplotype telomere and ITS catalogue, every row traceable to an accession and a tool version.
- Deliverables: `assembly_manifest.tsv`, motif table, per-haplotype array tables, control report.
- 交付物：组装清单、基序表、各单倍型阵列表、对照报告。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Older assemblies missing chromosome ends / 旧组装缺染色体末端 | Assemblies below the completeness cut-off are excluded from length analyses and used only for ITS positions |
| Technology driving assembled length / 测序技术决定组装长度 | Model technology as a fixed effect; check with read-level lengths |
| Wrong motif / 基序错误 | Confirm in TeloBase; decoy controls |
| ITS confused with centromeric satellites carrying telomeric motifs / ITS 与带端粒基序的着丝粒卫星混淆 | Check distance to centromeric satellites; compare with project 18 |
| Read-length differences between long-read sets / 长读长数据集之间读长不同 | Correct for read length and platform |

**Failure criteria / 失败判据.** If decoy motifs pass the scan at a rate above the locked pass line, stop and revise the scan before any length analysis. If the between-accession variance does not exceed the within-accession variance after modelling technology, report that assembled length mainly reflects technology. No ITS enrichment at breakpoints is a valid negative result.
如果诱饵基序通过扫描的比例高于锁定的通过线，停止并修改扫描方法后再做长度分析。在建模考虑技术因素后，如果材料间方差不超过材料内方差，就报告组装长度主要反映测序技术。ITS 在断点处没有富集，也是有效的阴性结果。
