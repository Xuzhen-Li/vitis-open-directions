# Handbook 30 · Haplotype structure of known resistance loci in chromosome-level grape hybrid rootstocks
# 操作手册 30 · 染色体级葡萄杂交砧木中已知抗性位点的单倍型结构

Project page / 课题页: [README.md](../examples/vitis/projects/30-rootstock-resistance-haplotypes/README.md) · Depends on / 依赖: [handbook 28](28_hq_genome_inclusion_panels.md)

## 1. Question in one sentence / 一句话科学问题

**EN.** At resistance loci that have already been published, how do presence, copy number and flanking synteny differ among the haplotypes of chromosome-level hybrid rootstock and hybrid cultivar assemblies?

**中文。** 在已经发表的抗性位点上，染色体级杂交砧木和杂交品种组装的各个单倍型之间，基因的有无、拷贝数和侧翼共线性有什么差别？

## 2. Why it can be done now / 为什么现在能做

- **EN.** The hybrid block of rule D holds 73 chromosome-level hybrid assemblies (two Shine Muscat T1 and 71 T2); 48 of them have a gene annotation. All are public, and the first study needs no short reads.
- **EN.** Many grape resistance loci (for example the *Rpv* and *Run* downy and powdery mildew loci) have published chromosome positions, so a seed-locus table can be built from papers that are opened one by one.
- **中文。** 规则 D 的杂交区块有 73 个染色体级杂交组装（两个 Shine Muscat T1 和 71 个 T2），其中 48 个有基因注释。全部公开，第一项研究不需要短读长。
- **中文。** 许多葡萄抗性位点（例如霜霉病 *Rpv* 和白粉病 *Run* 位点）已发表染色体位置，可以逐篇打开文献建立种子位点表。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** `hybrid_73.tsv` is a day-1 deliverable, not a file stored in this repository. Build it from the rule D hybrid block of handbook 28: keep hybrids of tier T1 or T2. Then run the two checks below (expect 48 `yes`, and 16 combination names).
- **开始第一天之前。** `hybrid_73.tsv` 是第一天的交付物，不是本仓库存放的文件。从手册 28 的规则 D 杂交区块建立它：保留等级为 T1 或 T2 的杂交组装。然后再做下面两项检查（预期 48 个 `yes`，以及 16 个组合名）。

### Day 1 · Lock the 73-assembly list / 第 1 天：锁定 73 个组装的清单

```bash
mkdir -p ~/vod_work/p30 && cd ~/vod_work/p30
# hybrid_73.tsv columns: accession, combination_name, tier, gene_annotation(yes/no), te_annotation(yes/no)
# write hybrid_73.tsv from the rule D hybrid block before these checks
test -f hybrid_73.tsv || echo "hybrid_73.tsv is not written yet"
awk -F'\t' 'NR>1{print $4}' hybrid_73.tsv | sort | uniq -c     # expect 48 yes
awk -F'\t' 'NR>1{print $2}' hybrid_73.tsv | sort -u | wc -l    # expect 16 combination names
```

Keep the 16 combination names as written in the inventory; do not collapse them into their parents. Keep these 73 assemblies out of the pure-species panels.
16 个组合名按清单原样保留，不合并到亲本。这 73 个组装不进入纯种面板。

### Day 1–3 · Build the seed-locus table from papers / 第 1–3 天：从文献建立种子位点表

For each candidate locus, open the paper and record: locus name, trait, chromosome, start, end, reference assembly named in the paper, marker names, DOI, and the page or table where the coordinates appear.
每个候选位点都打开原文，记录：位点名、性状、染色体、起点、终点、原文所用参考组装、标记名、DOI，以及坐标出现的页码或表格。

| Column | Rule |
|---|---|
| `reference_assembly` | as named in the paper (12X, PN40024.v4, T2T, or a cultivar assembly) |
| `coord_checked` | yes only if the coordinates were read in the paper or its supplement |
| `coords_on_pnt2t` | filled after liftover, with the liftover method recorded |

```bash
# liftover locus intervals to PN_T2T when the paper used 12X or v4
# build a chain with minimap2 + a chain tool, or use an existing public chain if one is verified
minimap2 -cx asm5 pn_t2t.fasta pn40024_v4.fasta > v4_to_pnt2t.paf
# then lift each interval and record whether both ends lifted to the same chromosome
```

- A locus whose coordinates cannot be checked does not enter the main table.
- 坐标无法核对的位点不进入主表。
- **Stop rule / 停止规则:** if fewer than three published loci can be placed after the coordinate check, stop at the haplotype list and do not write a resistance catalogue.
- 坐标核对后能定位的已发表位点少于 3 个时，停在单倍型清单，不写成抗性目录。

### Day 3–5 · Pilot one locus on the annotated haplotypes / 第 3–5 天：在有注释的单倍型上试点一个位点

```bash
# 1. extract the locus plus flanks (e.g. 200 kb each side) from PN_T2T
samtools faidx pn_t2t.fasta chr18:START-END > locus_ref.fasta
# 2. align the locus to each haplotype assembly
for hap in haplotypes_annotated/*.fasta; do
  minimap2 -cx asm5 "$hap" locus_ref.fasta > "aln/$(basename "$hap" .fasta).paf"
done
# 3. count locus genes per haplotype from the annotation, and check flanking genes by synteny
#    e.g. with MMseqs2 protein search plus neighbour check, or JCVI synteny blocks
mmseqs easy-search locus_proteins.fa hap_proteins.fa hits.tsv tmp --min-seq-id 0.8 -c 0.8
```

- Record presence, copy number and flanking synteny on the 48 annotated haplotypes.
- On the 25 haplotypes without a gene annotation, record sequence-level alignment only, in a separate column.
- Add a background column for the same locus on the 49 pure-species assemblies of the balanced panel; never mix it into a hybrid frequency.
- 在 48 个有注释的单倍型上记录有无、拷贝数和侧翼共线性。25 个无基因注释的单倍型只记录序列水平的比对，单列一栏。同一位点在平衡面板 49 个纯种组装上的结果作为背景栏，绝不混入杂交频率。

## 4. Links / 链接

- [DS16 assembly index](../examples/vitis/data/DS16-vitaceae-assembly-index/README.md) · [project 28](../examples/vitis/projects/28-hq-genome-inclusion-panels/README.md)
- [minimap2](https://github.com/lh3/minimap2) · [MMseqs2](https://github.com/soedinglab/MMseqs2) · [JCVI](https://github.com/tanghaibao/jcvi) · [miniprot](https://github.com/lh3/miniprot)
- Locus papers are added only after each paper has been opened, as the project page requires. Candidate starting points for the search are the published *Rpv*/*Run* locus papers; none is pre-listed here.
- 位点文献按课题页要求，逐篇打开后才加入。检索可以从已发表的 *Rpv*/*Run* 位点文献开始，这里不预先列出。

## 5. Expected figures and deliverables / 预期图表与交付物

- Table: haplotype list of the 73 assemblies (combination name, tier, gene annotation, TE annotation).
- Table: seed loci with DOI and checked coordinates.
- Figure: heatmap of copy number per locus (rows) by haplotype (columns), annotated haplotypes only.
- Figure: microsynteny strips of one locus across representative haplotypes, showing flanking genes.
- Deliverables: `hybrid_73.tsv`, `seed_loci.tsv`, `locus_by_haplotype.tsv`, background column file.
- 交付物：73 个组装的单倍型清单、带 DOI 和已核对坐标的种子位点表、位点×单倍型表、背景栏文件。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Filling the seed table with unchecked locus names / 用未核对的位点名填种子表 | Unchecked names stay off the main table |
| Writing hybrid combinations into a species-frequency table / 把杂交组合写进物种频率表 | The 73 assemblies stay out of project 05 tables |
| Reading Shine Muscat T2T as the state of every rootstock / 把 Shine Muscat 的 T2T 当作所有砧木的状态 | Quality tier is a column |
| Counting NLR or STS paralogues as copies of the locus gene / 把 NLR 或 STS 旁系同源当作位点基因的拷贝 | Require flanking synteny, not sequence similarity alone |
| Coordinates from a different reference lifted wrongly / 不同参考的坐标转换错误 | Check both interval ends land on the same PN_T2T chromosome |

**Failure criteria / 失败判据.** Fewer than three coordinate-checked loci: haplotype list only. If contig N50 is missing across much of one combination, that combination moves to an appendix. If a locus cannot be lifted to PN_T2T unambiguously, report it on its original reference and exclude it from the cross-haplotype heatmap.
能核对坐标的位点少于 3 个：只交单倍型清单。某个组合大部分组装缺 contig N50 时，该组合移到附录。某个位点无法明确转换到 PN_T2T 时，按原文参考报告，并从跨单倍型热图中排除。
