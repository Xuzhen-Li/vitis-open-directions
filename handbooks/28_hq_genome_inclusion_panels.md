# Handbook 28 · Inclusion rules and versioned panels for public high-quality Vitaceae genomes
# 操作手册 28 · 葡萄科公开高质量基因组的纳入标准与版本化面板

Project page / 课题页: [README.md](../examples/vitis/projects/28-hq-genome-inclusion-panels/README.md) · [STATUS.md](../examples/vitis/projects/28-hq-genome-inclusion-panels/STATUS.md)

This handbook turns the project page into steps a person can start in the first week. It adds no results. Counts quoted below are the counts written on the project page.
本手册把课题页写成第一周就能开工的步骤，不含任何结果。下文引用的数字都来自课题页。

## 1. Question in one sentence / 一句话科学问题

**EN.** Which public Vitaceae assemblies may enter a cross-assembly comparison, which FASTA shares coordinates with each gene annotation, and which versioned panels (P1, P2, P3, P4, the 249 primaries) are drawn from that set?

**中文。** 哪些公开的葡萄科组装可以进入跨组装比较，每份基因注释与哪一份 FASTA 共用坐标系，以及从这套组装中如何划出带版本号的面板（P1、P2、P3、P4 和 249 个主版本）？

## 2. Why it can be done now / 为什么现在能做

- **EN.** The assemblies are public at NCBI, and the repository already holds a dated NCBI snapshot: [assemblies_vitaceae_ncbi_20261114.tsv](../examples/vitis/data/assemblies_vitaceae_ncbi_20261114.tsv) (362 lines including the header, taxon 3602). The inclusion rule (rule D), the pairing rule and the panel sizes are written on the project page.
- **EN.** Nothing has been run yet: the project STATUS says no checksum audit, no panel file and no CDS extraction exists in the repository. The first deliverable is therefore a set of new files, not a re-analysis.
- **中文。** 组装都在 NCBI 公开，仓库里已有一份带日期的 NCBI 快照 [assemblies_vitaceae_ncbi_20261114.tsv](../examples/vitis/data/assemblies_vitaceae_ncbi_20261114.tsv)（含表头 362 行，taxon 3602）。纳入规则（规则 D）、配对规则和面板规模都写在课题页上。
- **中文。** 目前一步都还没跑：STATUS 写明仓库里没有校验和审计、没有面板文件、也没有 CDS 提取。所以第一批交付物是新建文件，不是重新分析。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Day-1 output: `vitaceae_20270101.tsv`. The Python block opens that file with mode `x`, so a second run stops if the file already exists; write a rerun to a new name. The inventory behind rule D is not stored in this repository, so days 1–2 rebuild it.
- **开始第一天之前。** 第一天的输出：`vitaceae_20270101.tsv`。Python 代码块用模式 `x` 打开该文件，如果文件已存在，第二次运行会停止；重跑时写到新文件名。规则 D 所依据的清单没有存放在本仓库，所以第 1–2 天要重建它。

Work in a new directory outside this repository, for example `~/vod_work/p28/`. Write every output as a new file.
在本仓库之外新建工作目录，例如 `~/vod_work/p28/`。每个输出都写成新文件。

### Day 1 · Refresh the public assembly list / 第 1 天：刷新公开组装清单

```bash
mkdir -p ~/vod_work/p28 && cd ~/vod_work/p28
# NCBI Datasets v2 report for Vitaceae (taxon 3602), the same query DS16 used
curl -s 'https://api.ncbi.nlm.nih.gov/datasets/v2/genome/taxon/3602/dataset_report?page_size=1000' -o vitaceae_20270101.json
python3 - <<'PY'
import json, csv
d = json.load(open("vitaceae_20270101.json"))
rows = d.get("reports", [])
with open("vitaceae_20270101.tsv", "x", newline="") as fh:
    w = csv.writer(fh, delimiter="\t")
    w.writerow(["accession","assembly_name","assembly_level","organism","bioproject","contig_n50","total_length_bp"])
    for r in rows:
        info = r.get("assembly_info", {}); st = r.get("assembly_stats", {}); org = r.get("organism", {})
        w.writerow([r.get("accession"), info.get("assembly_name"), info.get("assembly_level"),
                    org.get("organism_name"), info.get("bioproject_accession"),
                    st.get("contig_n50"), st.get("total_sequence_length")])
print(len(rows), "assemblies")
PY
```

- **Input / 输入:** NCBI Datasets API. **Output / 输出:** `vitaceae_20270101.tsv`.
- Compare with the 2026-11-14 snapshot and list accessions that are new, replaced by a newer version, or suppressed. Keep both lists.
- 与 2026-11-14 快照对比，列出新增、被新版本取代或被撤销的登录号，两份清单都保留。

### Day 1–2 · Rebuild the rule D table / 第 1–2 天：重建规则 D 表

The inventory that rule D was applied to (452 nuclear primary assemblies, with panel tags) is **not stored in this repository**. Only the rules and the resulting counts are written down. Week 1 therefore rebuilds the table and checks it against those counts.
规则 D 所依据的清单（452 个核基因组主组装，带面板标签）**没有存放在本仓库**，仓库里只有规则和结果计数。因此第一周要重建这张表，并与这些计数核对。

1. Start from `vitaceae_20270101.tsv` plus the assemblies cited package by package on the project 27 and DS02–DS08 pages (Zenodo and figshare packages are not all in the NCBI taxon query).
2. De-duplicate GCA/GCF copies of the same assembly; keep nuclear primary assemblies.
3. Assign a quality tier: T1 = T2T or complete; T2 = chromosome level; T3 = contig or scaffold level kept only as an outgroup; T4 = fragment.
4. Apply rule D as written on the project page: keep an assembly when its recommended use is a high-quality core, a chromosome-level assembly without an N50, or a T3 outgroup, or when it is a hybrid of tier T1 or T2.
5. Write `ruleD_rebuild.tsv` with columns `accession, organism, hybrid, tier, gene_annotation, te_annotation, panel_tags, keep_ruleD`.

```bash
# expected counts to reproduce (from the project page)
# rule D total 290 = T1 30 + T2 253 + T3 7
# pure-species T1/T2 210; hybrid T1/T2 73; T3 outgroup 7
# by genus: Vitis 267, Muscadinia 12, Tetrastigma 6, Cissus 3, Ampelopsis 1, Parthenocissus 1
awk -F'\t' 'NR>1 && $8=="yes"' ruleD_rebuild.tsv | wc -l
awk -F'\t' 'NR>1 && $8=="yes"{print $4}' ruleD_rebuild.tsv | sort | uniq -c
```

- **Pass / 通过:** the rebuilt counts match 290, 30/253/7, 210/73/7 and the genus counts.
- **If they differ / 不一致时:** write a difference table (accession, reason) and do not change the project page counts. The difference is the result of the audit.

### Day 2–3 · Choose primaries and list same-slot alternates / 第 2–3 天：确定主版本并列出同一单倍型槽的其他版本

Primary choice, in the order written on the project page: a copy with a gene annotation, then T1 before T2, then higher contig N50, then earlier order in the source inventory.
主版本的选择顺序按课题页：先看有无基因注释，再 T1 先于 T2，再 contig N50 更高，最后按来源清单中靠前的顺序。

- **Output / 输出:** `primaries_249.tsv` and `alternates_41.tsv`. The four unphased multi-copy materials (eight assemblies) stay primaries and are listed separately.
- These two files are the input of [handbook 29](29_assembly_republish_concordance.md).

### Day 3–4 · Pair annotations with FASTA / 第 3–4 天：把注释与 FASTA 配对

```bash
# download one assembly with its annotation (example: PN_T2T)
datasets download genome accession GCF_030704535.1 --include genome,gff3 --filename pn_t2t.zip
unzip -n pn_t2t.zip -d pn_t2t
# compare sequence names and lengths of the FASTA with the seqids used in the GFF3
samtools faidx pn_t2t/ncbi_dataset/data/GCF_030704535.1/*_genomic.fna
cut -f1 pn_t2t/ncbi_dataset/data/GCF_030704535.1/*.gff | grep -v '^#' | sort -u > gff_seqids.txt
```

- For each of the 205 annotated assemblies, record whether the annotation coordinates match the primary FASTA or a borrowed coordinate-matched FASTA. Expected from the project page: 185 borrowed, 20 primary.
- If chromosome names disagree, the borrowed FASTA is the coordinate system.
- 对 205 个有注释的组装逐一记录：注释坐标对应主 FASTA，还是对应另一份坐标匹配的借用 FASTA。课题页给出的预期是借用 185、主 FASTA 20。染色体名称不一致时，以借用 FASTA 为坐标系。
- **Output / 输出:** `annotation_fasta_pairs.tsv`.

### Day 4–5 · Write the versioned panel files / 第 4–5 天：写出带版本号的面板文件

| File | Expected rows inside rule D |
|---|---:|
| `P1_v1.tsv` one assembly per pure species | 32 |
| `P2_v1.tsv` T1 pilot | 12 |
| `P3_balanced_v1.tsv` gene PAV and NLR | 49 |
| `P3_published_check_v1.tsv` published gene counts | 186 |
| `P4_v1.tsv` non-redundant chromosome level | 131 |

```bash
sha256sum P*_v1.tsv primaries_249.tsv alternates_41.tsv annotation_fasta_pairs.tsv > SHA256SUMS_panels_v1
```

### Optional, separate run · CDS extraction / 可选的单独步骤：CDS 提取

```bash
gffread annotation.gff3 -g paired_coordinates.fasta -x cds.fa
```

Run it only after the pairing table is locked, and only on the paired FASTA. Until then, downstream gene-region work stays marked "CDS pending".
只有在配对表锁定之后才运行，而且只对配对的 FASTA 运行。在此之前，下游基因区分析继续标为“CDS pending”。

## 4. Links / 链接

- Data / 数据: [DS16 assembly index](../examples/vitis/data/DS16-vitaceae-assembly-index/README.md); [NCBI Datasets API](https://api.ncbi.nlm.nih.gov/datasets/v2/genome/taxon/3602/dataset_report?page_size=1000); [PN_T2T GCF_030704535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030704535.1/)
- Tools / 工具: [NCBI Datasets](https://github.com/ncbi/datasets); [gffread](https://github.com/gpertea/gffread); [samtools](https://github.com/samtools/samtools)
- Reference / 参考: Shi et al. 2023, PN40024 T2T, [doi:10.1093/hr/uhad061](https://doi.org/10.1093/hr/uhad061)

## 5. Expected figures and deliverables / 预期图表与交付物

- Table: rule D membership with tier, hybrid flag and annotation flag (one row per assembly).
- Table: annotation–FASTA pairing (205 rows).
- Figure: stacked bar of assemblies by genus and tier, before and after rule D (counts only, drawn from the rebuilt table).
- Figure: flow diagram from the full inventory to rule D, primaries and panels.
- Deliverables: `ruleD_rebuild.tsv`, `primaries_249.tsv`, `alternates_41.tsv`, `annotation_fasta_pairs.tsv`, five panel files, `SHA256SUMS_panels_v1`, and a difference table if counts do not match.
- 交付物：重建的规则 D 表、249 主版本表、41 其他版本表、注释–FASTA 配对表、五个面板文件、校验和文件；计数不一致时另附差异表。图只画计数，不画任何未计算的结果。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Counting GCA and GCF copies of one assembly twice / GCA 与 GCF 重复计数 | De-duplicate before applying rule D |
| Treating the four annotated *sylvestris* libraries as wild references / 把四个有注释的 sylvestris 文库当野生参考 | None of the five public *sylvestris* assemblies pass rule D; wild Eurasian frequencies come from short reads through project 08 |
| Using the 17 protein files as CDS / 用 17 个蛋白文件代替 CDS | Not allowed; CDS come only from `gffread -x` on the paired annotation |
| Calling the outgroup a complete Vitaceae set / 把外类群称为完整的葡萄科 | *Cayratia* and *Leea* are absent; *Tetrastigma* is contig level only |
| Silently changing panel membership / 悄悄改动面板成员 | Any change bumps the version number |

**Failure criteria / 失败判据.** If the rebuilt rule D table cannot reproduce 290 assemblies within a documented difference list, downstream projects keep citing the counts on the project page and do not cite the rebuilt files. If more than a few annotated assemblies cannot be paired with any FASTA by sequence names and lengths, the pairing table is released as partial, with the unpaired rows listed.
若重建的规则 D 表无法在有记录的差异清单范围内复现 290 个组装，下游课题继续引用课题页上的计数，不引用重建文件。若有不少有注释的组装无法按序列名和长度配对到任何 FASTA，配对表按部分完成发布，并列出未配对的行。
