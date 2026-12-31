# Handbook 29 · Concordance of republished assemblies of the same grape genotype
# 操作手册 29 · 同一葡萄基因型重复发布组装之间的一致性

Project page / 课题页: [README.md](../examples/vitis/projects/29-assembly-republish-concordance/README.md) · Depends on / 依赖: [handbook 28](28_hq_genome_inclusion_panels.md)

## 1. Question in one sentence / 一句话科学问题

**EN.** For one grape genotype and one haplotype slot, how large are the false gene presence/absence rate and the structural-variant breakpoint disagreement that two public assembly or annotation versions produce on their own?

**中文。** 对同一个葡萄基因型和同一个单倍型槽，两份公开的组装或注释版本本身会造成多大的基因有无假差异，以及多大的结构变异断点不一致？

## 2. Why it can be done now / 为什么现在能做

- **EN.** The project page defines the input inside rule D: 26 materials, 40 haplotype slots and 81 comparison rows, with 41 alternates because one slot has three versions. All copies are public. No short reads are needed.
- **EN.** Steps 3 and 4 of the project page (projection and SyRI) have not been run, so the floor that projects 05, 06 and 17 are waiting for does not exist yet.
- **中文。** 课题页把输入限定在规则 D 之内：26 份材料、40 个单倍型槽、81 行比较；其中一个槽有三个版本，所以其他版本共 41 个。所有版本都公开，不需要短读长。
- **中文。** 课题页的第 3、4 步（投影和 SyRI）还没跑，05、06、17 等着用的误差下限因此还不存在。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** `primaries_249.tsv` and `alternates_41.tsv` come from handbook 28. `slot_table.tsv` is built on day 1; it is not an input stored in this repository. Write it before the `awk` count. If it is missing, `awk` stops with cannot open.
- **开始第一天之前。** `primaries_249.tsv` 和 `alternates_41.tsv` 来自手册 28。`slot_table.tsv` 在第一天建立，不是本仓库存放的输入。先写出它，再做 `awk` 计数。文件不存在时，`awk` 会报 cannot open 并停止。

### Day 1 · Build the slot table / 第 1 天：建立单倍型槽表

Take `primaries_249.tsv` and `alternates_41.tsv` from handbook 28. If they do not exist yet, list the 26 materials from the project 28 page first.
使用手册 28 产出的 `primaries_249.tsv` 和 `alternates_41.tsv`。如果还没有，先按课题 28 页列出这 26 份材料。

```bash
mkdir -p ~/vod_work/p29 && cd ~/vod_work/p29
# slot_table.tsv columns:
# material  slot  primary  alternate  primary_has_gff  alternate_has_gff  eligibility
# eligibility = both_sides | one_side | neither
# write slot_table.tsv before this count; the columns are listed above
test -f slot_table.tsv || echo "slot_table.tsv is not written yet"
awk -F'\t' 'NR>1{print $7}' slot_table.tsv | sort | uniq -c
```

- Count slots with annotation on both sides. **Stop rule from the project page:** if fewer than five slots have a gene annotation on both copies, the presence/absence floor is a case report and is not extrapolated.
- 统计两侧都有注释的槽数。**课题页的停止规则：** 两侧都有基因注释的槽少于 5 个时，基因有无误差下限只能作为个案报告，不能外推。
- Keep the four unphased multi-copy materials (eight assemblies) in a separate list.
- 四个非分相多拷贝材料（八个组装）单独列表。

### Day 2 · Download the pairs and PN_T2T / 第 2 天：下载配对组装和 PN_T2T

```bash
datasets download genome accession GCF_030704535.1 --include genome,gff3 --filename pn_t2t.zip
unzip -n pn_t2t.zip -d pn_t2t
# one line per assembly in the slot table; -n never overwrites an existing file
while read acc; do
  datasets download genome accession "$acc" --include genome,gff3 --filename "$acc.zip"
  unzip -n "$acc.zip" -d "$acc"
done < slot_accessions.txt
sha256sum */ncbi_dataset/data/*/*.fna > SHA256SUMS_assemblies
```

Use the FASTA named in the annotation–FASTA pairing table of handbook 28, not automatically the primary gzip.
使用手册 28 注释–FASTA 配对表中指定的 FASTA，不要默认用主 gzip。

### Day 3–4 · Pilot on two slots: gene projection both ways / 第 3–4 天：两个槽的试点，双向投影基因模型

```bash
# Liftoff: project the primary annotation onto the alternate, and the reverse
liftoff -g primary.gff3 -o primary_on_alternate.gff3 -u unmapped_p2a.txt alternate.fasta primary.fasta
liftoff -g alternate.gff3 -o alternate_on_primary.gff3 -u unmapped_a2p.txt primary.fasta alternate.fasta
wc -l unmapped_p2a.txt unmapped_a2p.txt
```

- Classify each gene on the source copy as mapped intact, mapped partial, or unmapped. Only both-sides slots enter the floor.
- A slot with an annotation on only one copy is reported as "annotation missing", never as biological absence.
- 源拷贝上的每个基因分为完整映射、部分映射、未映射。只有两侧都有注释的槽进入误差下限。只有一侧有注释的槽记为“注释缺失”，绝不记为生物学缺失。
- Record the projection settings (minimum coverage and identity) before looking at the counts, and keep them fixed for all slots.
- 在看计数之前记录投影参数（最低覆盖度和一致性），所有槽保持一致。

### Day 4–5 · Pilot on two slots: SyRI against PN_T2T / 第 4–5 天：两个槽的试点，对 PN_T2T 做 SyRI

```bash
minimap2 -ax asm5 --eqx pn_t2t.fasta primary.fasta > primary_vs_pn.sam
minimap2 -ax asm5 --eqx pn_t2t.fasta alternate.fasta > alternate_vs_pn.sam
syri -c primary_vs_pn.sam -r pn_t2t.fasta -q primary.fasta -k -F S
syri -c alternate_vs_pn.sam -r pn_t2t.fasta -q alternate.fasta -k -F S
# SyRI writes syri.out in the working directory; run each copy in its own directory so outputs do not collide
# compare breakpoint positions of the two syri.out files per chromosome, with a written tolerance (e.g. 100 bp)
```

- Write the breakpoint matching tolerance in the preregistration before comparing.
- 比较之前，把断点匹配容差写进预注册。
- **Output / 输出:** `pilot_pav_floor.tsv`, `pilot_breakpoint_floor.tsv`, and notes on runtime and disk per slot.

### End of week · Decide on the full run / 周末：决定是否全量运行

If the pilot tables are complete and the settings are locked, repeat for all eligible slots and compute the floor with an interval (for example a bootstrap over slots).
试点表完整且参数锁定后，对所有合格槽重复，并用区间（例如按槽自助抽样）给出误差下限。

## 4. Links / 链接

- [PN_T2T GCF_030704535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030704535.1/) · [DS16 assembly index](../examples/vitis/data/DS16-vitaceae-assembly-index/README.md)
- [Liftoff](https://github.com/agshumate/Liftoff) · [minimap2](https://github.com/lh3/minimap2) · [SyRI](https://github.com/schneebergerlab/syri)
- Shi et al. 2023, [doi:10.1093/hr/uhad061](https://doi.org/10.1093/hr/uhad061); Goel et al. 2019, SyRI, [doi:10.1186/s13059-019-1911-0](https://doi.org/10.1186/s13059-019-1911-0); Shumate and Salzberg 2021, Liftoff, [doi:10.1093/bioinformatics/btaa1016](https://doi.org/10.1093/bioinformatics/btaa1016)

## 5. Expected figures and deliverables / 预期图表与交付物

- Table: same-slot table (material, slot, primary, alternate, annotation on which copy, N50 on which copy).
- Figure: per-slot gene absence rate between versions, both directions, with the floor and its interval.
- Figure: per-slot share of SyRI breakpoints not shared by the two versions, by SV type.
- Figure: example alignment dot plot of one slot (primary vs alternate) showing where versions differ.
- Deliverable sentence for projects 05, 06 and 17: a difference below this floor is not written into a biological main text.
- 交付给 05、06、17 的一句话：低于这个下限的差异不写进生物学正文。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Reading one-sided annotation as gene absence / 把单侧注释当成基因缺失 | Label it "annotation missing" |
| Mixing unphased multi-copy assemblies into haplotype slots / 把非分相多拷贝组装混进单倍型槽 | Keep them in their own list |
| Comparing versions mapped to different references / 两个版本对到不同参考 | Both copies are compared against PN_T2T only |
| Editing the original contig N50 cell / 改动原始 contig N50 单元格 | Read an alternate's N50 for the slot, never overwrite the original cell |
| Projection settings tuned after seeing counts / 看到计数后再调投影参数 | Lock settings in the preregistration |

**Failure criteria / 失败判据.** Fewer than five both-sides slots: report cases only. SyRI fails on a slot because of chromosome naming or orientation: fix names with a written mapping table and rerun that slot; if it still fails, list the slot as not compared. If the two floors are near zero, that is a valid result: version differences are small and downstream projects can treat versions as interchangeable within the measured interval.
两侧都有注释的槽少于 5 个：只做个案报告。某个槽因染色体命名或方向问题导致 SyRI 失败：用书面的名称对照表修正后重跑该槽，仍失败则列为未比较。如果两个下限接近零，这也是有效结果：版本差异很小，下游课题可以在测得的区间内把不同版本视为可互换。
