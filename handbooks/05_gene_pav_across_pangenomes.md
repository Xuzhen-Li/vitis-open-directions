# Handbook 05 · Gene presence/absence across grape pangenomes under one pipeline
# 操作手册 05 · 统一流程下的葡萄基因有/无：哪些是真的

Project page / 课题页: [README.md](../examples/vitis/projects/05-gene-pav-across-pangenomes/README.md) · Depends on / 依赖: [handbook 28](28_hq_genome_inclusion_panels.md), [handbook 29](29_assembly_republish_concordance.md)

## 1. Question in one sentence / 一句话科学问题

**EN.** How much of the gene presence/absence variation (PAV) reported for grape pangenomes is reproduced when every haplotype is annotated the same way and every absence is checked at the sequence level, and which gene classes are truly variable?

**中文。** 当每个单倍型都用同一套流程注释、每个缺失都在序列水平核对之后，葡萄泛基因组中报道的基因有/无变异（PAV）还有多少能重现？哪些基因类别是真正可变的？

## 2. Why it can be done now / 为什么现在能做

- **EN.** Many haplotype-resolved grape assemblies and their published annotations and PAV tables are public: Grapepan T2T haplotypes (DS02), the 72-accession super-pangenome (DS03), North American Vitis (DS04), *V. amurensis* (DS06) and the 16 cultivated cultivars of Plastivigne (DS07).
- **EN.** Pierre 2026 reports that 55.3% of genes are dispensable and that about 12.6% of genes are classified differently from another study, which is the disagreement this project traces to its sources.
- **EN.** Project 29 measures the error floor caused by assembly and annotation versions; biological PAV claims in this project must sit above that floor.
- **中文。** 许多分相葡萄组装及其已发表的注释和 PAV 表都已公开：Grapepan T2T 单倍型（DS02）、72 份材料的超级泛基因组（DS03）、北美葡萄（DS04）、山葡萄（DS06）和 Plastivigne 的 16 个栽培品种（DS07）。
- **中文。** Pierre 2026 报道 55.3% 的基因是非必需基因，约 12.6% 的基因与另一项研究的分类不同，本课题要追溯这种不一致的来源。课题 29 测量组装和注释版本造成的误差下限，本课题的生物学 PAV 结论必须高于这个下限。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Do handbook 28 first if `primaries_249.tsv` does not exist. Day-1 output: `zenodo_files.tsv`, then `manifest.tsv`. If the Zenodo API returns HTTP 403, open the DOI in a browser and copy the file names; a 403 from this network is not evidence that the record is gone.
- **开始第一天之前。** 如果还没有 `primaries_249.tsv`，先做手册 28。第一天的输出：`zenodo_files.tsv`，然后是 `manifest.tsv`。如果 Zenodo API 返回 HTTP 403，在浏览器中打开 DOI 并抄下文件名；这个网络上的 403 不能说明记录已经不存在。

### Day 1 · Manifest of haplotypes and published tables / 第 1 天：单倍型与已发表表格的清单

```bash
mkdir -p ~/vod_work/p05 && cd ~/vod_work/p05
for rec in 10846425 13982444 8065808; do
  curl -s "https://zenodo.org/api/records/$rec" | python3 -c 'import json,sys; d=json.load(sys.stdin); [print(d["id"], f["key"], f["size"], sep="\t") for f in d["files"]]'
done > zenodo_files.tsv
wc -l zenodo_files.tsv
```

- Build `manifest.tsv`: haplotype, accession, source package, assembly tier, published annotation (yes/no), published PAV table (DOI and file).
- Keep only assemblies that pass rule D (handbook 28), and one primary per same-slot set.
- 建立 `manifest.tsv`：单倍型、登录号、来源包、组装等级、是否有已发表注释、已发表 PAV 表（DOI 和文件）。只保留通过规则 D（手册 28）的组装，同一单倍型槽只保留一个主版本。

### Day 2 · Assembly QC on a pilot set / 第 2 天：试点组装的质量检查

```bash
compleasm run -a hap01.fasta -o hap01_compleasm -t 16 -l embryophyta
# or BUSCO: busco -i hap01.fasta -o hap01_busco -l embryophyta_odb10 -m genome -c 16
```

- Record completeness per haplotype; drop haplotypes below the cut-off written in the preregistration.
- 记录每个单倍型的完整性；低于预注册中写定阈值的单倍型去掉。

### Day 3–4 · Uniform projection on three haplotypes / 第 3–4 天：三个单倍型上的统一投影

```bash
liftoff -g pn_t2t.gff3 -o hap01.liftoff.gff3 -u hap01.unmapped.txt hap01.fasta pn_t2t.fasta
miniprot -t 16 --gff hap01.fasta pn_t2t_proteins.fa > hap01.miniprot.gff
```

- Call each PN_T2T gene per haplotype as present, partial, absent or multi-copy, using the same coverage and identity rules for every haplotype.
- 用对所有单倍型一致的覆盖度和一致性规则，把每个 PN_T2T 基因在每个单倍型上判为存在、部分、缺失或多拷贝。

### Day 4–5 · Check absences at sequence level / 第 4–5 天：在序列水平核对缺失

```bash
# search the gene sequence in the whole haplotype, including unannotated sequence
blastn -query absent_gene_cds.fa -subject hap01.fasta -outfmt '6 qseqid sseqid pident length qcovs sstart send' -evalue 1e-20 > hap01.absence_check.tsv
# short-read depth where reads for that haplotype exist
mosdepth -t 4 hap01_reads hap01.bam
```

- An absence is confirmed only if the sequence search finds no intact copy and, where reads exist, depth supports absence. Otherwise it is an annotation difference.
- Compare with the published PAV table for the same haplotype and classify disagreements: annotation difference, assembly-error region, version difference, or confirmed PAV.
- 只有序列搜索找不到完整拷贝、且在有读长数据时深度支持缺失，才确认缺失；否则记为注释差异。与同一单倍型的已发表 PAV 表比较，把不一致分为：注释差异、组装错误区域、版本差异、确认的 PAV。

## 4. Links / 链接

- Data / 数据: [DS02](../examples/vitis/data/DS02-grapepan-v1/README.md), [DS03](../examples/vitis/data/DS03-vitis-super-pangenome-72/README.md), [DS04](../examples/vitis/data/DS04-na-vitis-super-pangenome/README.md), [DS06](../examples/vitis/data/DS06-vitis-amurensis-pangenome/README.md), [DS07](../examples/vitis/data/DS07-cultivated-16-pangenome/README.md), [Zenodo 10846425](https://doi.org/10.5281/zenodo.10846425), [Zenodo 13982444](https://doi.org/10.5281/zenodo.13982444)
- Code / 代码: [Liftoff](https://github.com/agshumate/Liftoff), [miniprot](https://github.com/lh3/miniprot), [compleasm](https://github.com/huangnengCSU/compleasm), [mosdepth](https://github.com/brentp/mosdepth), [TOGA2](https://github.com/hillerlab/TOGA2)
- Reference studies and their figures / 参考研究及其图: Hufford et al. 2021, maize, [doi:10.1126/science.abg5289](https://doi.org/10.1126/science.abg5289) (pan-genome of gene space split by annotation method and phylogenetic age; SVs among founders); Lian et al. 2024, Arabidopsis, [doi:10.1038/s41588-024-01715-9](https://doi.org/10.1038/s41588-024-01715-9) (assembly and annotation evaluation, whole-genome alignment, pan-genome core/dispensable); MacNish et al. 2025, Brassica graph pangenome, [doi:10.1002/tpg2.20535](https://doi.org/10.1002/tpg2.20535) (PAV as graph segments and as genes); Pierre 2026, [doi:10.1093/g3journal/jkag168](https://doi.org/10.1093/g3journal/jkag168); Liu 2024, [doi:10.1038/s41588-024-01967-5](https://doi.org/10.1038/s41588-024-01967-5)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: concordance of PAV calls between original and uniform annotation, with each absence re-tested by sequence search and read depth.
- Fig. 2: confirmed absences by gene class, tested against a length- and GC-matched background.
- Fig. 3: pangenome growth curves before and after correction, with bootstrap intervals over accessions.
- Deliverables: `manifest.tsv`, uniform gene models per haplotype, confirmed PAV matrix, disagreement classification table, corrected PAV table.
- 交付物：清单、每个单倍型的统一基因模型、确认的 PAV 矩阵、不一致分类表、校正后的 PAV 表。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Counting annotation differences as absence / 把注释差异当作缺失 | Sequence search in the whole haplotype |
| Version differences between republished assemblies / 重复发布组装之间的版本差异 | Compare with the project 29 floor |
| Collapsed or low-completeness haplotypes / 塌缩或完整性低的单倍型 | QC cut-off; HMM-Flagger only where reads aligned to the assembly exist |
| Different TE masking changing gene models / TE 屏蔽不同导致基因模型变化 | Soft-mask with one curated TE library; record its sha256 |
| Resampling haplotypes instead of accessions / 按单倍型而不是按材料重抽样 | Bootstrap with both haplotypes of an accession together |

**Failure criteria / 失败判据.** If the uniform pipeline cannot be run on enough haplotypes that also have a published PAV table, report concordance only for the haplotypes that have both. If most published PAV is reproduced, that is a valid outcome: grape PAV is robust, and the corrected table is still released.
如果同时有已发表 PAV 表、又能跑统一流程的单倍型不够多，只对两者都有的单倍型报告一致性。如果大部分已发表 PAV 能重现，这也是有效结果：葡萄 PAV 是稳健的，校正后的表照样发布。
