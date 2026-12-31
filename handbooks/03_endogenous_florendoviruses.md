# Handbook 03 · Endogenous florendovirus insertions across grape haplotypes
# 操作手册 03 · 葡萄单倍型中的内源 florendovirus 插入

Project page / 课题页: [README.md](../examples/vitis/projects/03-endogenous-florendoviruses/README.md) · Depends on / 依赖: [handbook 28](28_hq_genome_inclusion_panels.md)

## 1. Question in one sentence / 一句话科学问题

**EN.** Which endogenous florendovirus insertions are shared by all grapes and which are polymorphic, and does the sharing of insertions follow the species tree?

**中文。** 哪些内源 florendovirus 插入是所有葡萄共有的，哪些是多态的？插入的共享模式是否符合物种树？

## 2. Why it can be done now / 为什么现在能做

- **EN.** Many haplotype-resolved assemblies across cultivated and wild *Vitis* are public (DS02, DS03, DS04, DS06), with other Vitaceae genera as outgroups (DS05).
- **EN.** The 2026-12-28 audit found no 2025–2026 locus-level florendovirus study in grapevine. The *Prunus* study (Vicient 2026) counts and classifies elements per genome but does not genotype insertions across haplotypes.
- **EN.** Methylation and small-RNA data for silencing checks are public ([PRJNA1244791](https://www.ebi.ac.uk/ena/browser/view/PRJNA1244791), [PRJNA256276](https://www.ebi.ac.uk/ena/browser/view/PRJNA256276)).
- **中文。** 栽培和野生葡萄的许多分相组装已公开（DS02、DS03、DS04、DS06），其他葡萄科属可作为外类群（DS05）。
- **中文。** 2026-12-28 的审查没有发现 2025–2026 年葡萄位点水平的 florendovirus 研究。*Prunus* 研究（Vicient 2026）按基因组计数和分类元件，但没有在单倍型之间对插入进行分型。用于沉默检查的甲基化和小 RNA 数据已公开（PRJNA1244791、PRJNA256276）。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Needs NCBI `datasets`. Day-1 output: `pn_t2t/` and a recorded seed-protein list. The exact seed set stays [待确认]; record every accession and do not invent the set. Later deliverables: seed list, insertion table per haplotype, locus table, presence/absence matrix.
- **开始第一天之前。** 需要 NCBI `datasets`。第一天的输出：`pn_t2t/`，以及记录下来的种子蛋白列表。确切的种子集仍为 [待确认]；记录每一个登录号，不要自行编造。之后的交付物：种子清单、各单倍型插入表、位点表、有/无矩阵。

### Day 1 · Haplotypes and seed proteins / 第 1 天：单倍型和种子蛋白

```bash
mkdir -p ~/vod_work/p03 && cd ~/vod_work/p03
datasets download genome accession GCF_030704535.1 --include genome --filename pn_t2t.zip
unzip -n pn_t2t.zip -d pn_t2t
```

- Build a seed set of *Caulimoviridae* proteins (reverse transcriptase, coat protein, movement protein) from published papers and public virus databases. The exact protein set is [待确认] on the project page; record every accession used.
- 从已发表文献和公共病毒数据库构建 *Caulimoviridae* 蛋白种子集（逆转录酶、外壳蛋白、运动蛋白）。课题页把确切的蛋白集标为 [待确认]；记录所用的每个登录号。

### Day 2 · Search PN_T2T as a positive control / 第 2 天：以 PN_T2T 作为阳性对照

```bash
miniprot -t 16 --gff pn_t2t.fasta caulimovirid_seeds.fa > pn_miniprot.gff
# or translated search
diamond blastx -d caulimovirid_seeds.dmnd -q pn_t2t_chunks.fa -o pn_hits.tsv --evalue 1e-10
```

- Check that known grape florendovirus insertions reported by Geering et al. 2014 are recovered.
- 检查 Geering 等 2014 报道的已知葡萄 florendovirus 插入能否被找回。

### Day 3–4 · Merge hits into insertions and define loci / 第 3–4 天：把命中合并为插入并定义位点

```bash
# pn_hits.tsv is DIAMOND blastx tabular output (default outfmt 6):
# qseqid sseqid pident length mismatch gapopen qstart qend sstart send evalue bitscore
# Here the query is a genome chunk, so columns 7 and 8 are coordinates on that chunk.
# If the query was split into chunks, add each chunk's offset before merging. Start < end.
awk 'BEGIN{OFS="\t"} {s=$7; e=$8; if (s>e) {t=s; s=e; e=t} print $1, s, e, $2}' pn_hits.tsv | sort -k1,1 -k2,2n | bedtools merge -d 8000 -c 4 -o distinct -i - > pn_insertions.bed
bedtools slop -b 20000 -i pn_insertions.bed -g pn_t2t.chrom.sizes > pn_insertions_flanks.bed
```

- Define each locus by its flanking sequence, so the same insertion site can be recognised across haplotypes.
- Number insertion sites by synteny on the project 28 panels.
- 用侧翼序列定义每个位点，这样同一插入位点可以在不同单倍型中被识别。按课题 28 面板上的共线性给插入位点编号。

### Day 4–5 · Score presence or absence on a few haplotypes / 第 4–5 天：在几个单倍型上判断有无

```bash
minimap2 -cx asm5 pn_t2t.fasta hap01.fasta > hap01_vs_pn.paf
syri -c hap01_vs_pn.sam -r pn_t2t.fasta -q hap01.fasta -k -F S
```

- Score each locus per haplotype as present, absent, or not assessable.
- Call a true absence only when syntenic anchors on both sides are present; otherwise record NA.
- 把每个位点在每个单倍型上判为存在、缺失或无法评估。只有两侧共线性锚定序列都存在时才判为真正缺失，否则记为 NA。
- **Output / 输出:** pilot locus-by-haplotype matrix with flanking-synteny evidence.

## 4. Links / 链接

- Data / 数据: [DS01](../examples/vitis/data/DS01-pn40024-references/README.md), [DS02](../examples/vitis/data/DS02-grapepan-v1/README.md), [DS03](../examples/vitis/data/DS03-vitis-super-pangenome-72/README.md), [DS04](../examples/vitis/data/DS04-na-vitis-super-pangenome/README.md), [DS05](../examples/vitis/data/DS05-vitaceae-family-genomes/README.md), [DS06](../examples/vitis/data/DS06-vitis-amurensis-pangenome/README.md)
- Code / 代码: [miniprot](https://github.com/lh3/miniprot), [DIAMOND](https://github.com/bbuchfink/diamond), [SyRI](https://github.com/schneebergerlab/syri), [MAFFT](https://mafft.cbrc.jp/alignment/software/), [IQ-TREE](http://www.iqtree.org/), [TE-Lib florendovirus note](https://github.com/Xuzhen-Li/TE-Lib/blob/main/docs/types/pararetrovirus_florendovirus.md)
- Reference studies and their figures / 参考研究及其图: Geering et al. 2014, [doi:10.1038/ncomms6269](https://doi.org/10.1038/ncomms6269) (genome organisation, Caulimoviridae phylogeny, rice loci placed on the *Oryza* tree for dating, distance to TEs and genes, co-location with (TA)n repeats); Vicient 2026, *Prunus*, [doi:10.3389/fpls.2026.1886618](https://doi.org/10.3389/fpls.2026.1886618) (RT tree, copy density per assembly on the species tree, genome map, complete and fragmentary elements)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: locus-by-haplotype presence/absence matrix, ordered by the species tree.
- Fig. 2: reverse-transcriptase phylogeny and ORF integrity of insertions.
- Fig. 3: consistency of sharing with the species tree, with a permutation or coalescent null.
- Deliverables: seed list, insertion table per haplotype, locus table, presence/absence matrix.
- 交付物：种子清单、各单倍型插入表、位点表、有/无矩阵。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Assembly gaps read as absence / 把组装缺口当作缺失 | Require syntenic anchors on both sides; otherwise NA |
| Fragmentary elements split into several loci / 片段化元件被拆成多个位点 | Merge hits within a written distance; check element structure |
| Incomplete lineage sorting read as introgression / 把不完全谱系分选当作渗入 | Test against a coalescent ILS null or a four-taxon test |
| Retrotransposon RT hits / 逆转录转座子的 RT 命中 | Check domains and flanking structure |
| Version differences between assemblies / 组装版本差异 | Use project 28 primaries |

**Failure criteria / 失败判据.** If too few polymorphic insertions are found, report the catalogue and the tree test as a resource and say so in the preregistration. If the positive control on PN_T2T misses known insertions, revise seeds and thresholds before searching other haplotypes.
如果多态插入太少，就把目录和物种树检验作为资源报告，并在预注册中说明。如果 PN_T2T 阳性对照找不回已知插入，先修改种子和阈值，再搜索其他单倍型。
