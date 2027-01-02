# Handbook 35 · Allelic and ectopic gene conversion in grapevine genomes
# 操作手册 35 · 葡萄基因组中的等位与异位基因转换

Project page / 课题页: [README.md](../examples/vitis/projects/35-vitis-gene-conversion/README.md) · Depends on / 依赖: [handbook 08](08_harmonised_sample_panel.md), projects 23, 24, [handbook 28](28_hq_genome_inclusion_panels.md)

**Novelty audit (2027-01-02).** Open. A search of grapevine or Vitaceae with gene conversion from 2023 to 2027 returned no grapevine gene-conversion study, and an abstract search for gene conversion in grapevine returned none. Plant precedents are in other groups: Jiang 2026 (Nature Communications, [10.1038/s41467-026-75279-z](https://doi.org/10.1038/s41467-026-75279-z)) reported GC-biased gene conversion in rice, and a Planta 2026 survey of 495 angiosperm genomes ([10.1007/s00425-026-05005-y](https://doi.org/10.1007/s00425-026-05005-y)) linked GC content to GC-biased gene conversion across families. Details: [novelty audit](../examples/vitis/NOVELTY_AUDIT_31_38_20270102.md).
**新颖性审查（2027-01-02）。** 开放。2023 年至 2027 年以葡萄或葡萄科加基因转换检索，没有找到葡萄基因转换研究；在摘要中检索葡萄与基因转换也没有结果。植物先例在其他类群：Jiang 2026（Nature Communications，[10.1038/s41467-026-75279-z](https://doi.org/10.1038/s41467-026-75279-z)）报告了水稻中的 GC 偏好基因转换，Planta 2026 对 495 个被子植物基因组的调查（[10.1007/s00425-026-05005-y](https://doi.org/10.1007/s00425-026-05005-y)）在科一级把 GC 含量与 GC 偏好基因转换联系起来。

## 1. Question in one sentence / 一句话科学问题

**EN.** Is GC-biased gene conversion detectable in wild outcrossing Vitis after jointly estimating ancestral-state mispolarisation, does it increase with recombination, and do tandem paralogue arrays show mosaic divergence from ectopic conversion?

**中文。** 在同时估计祖先状态误判率之后，野生异交葡萄中能否检测到 GC 偏向基因转换？它是否随重组率升高？串联旁系基因阵列是否表现出异位转换造成的镶嵌式分化？

## 2. Why it can be done now / 为什么现在能做

- **EN.** Wild Vitis resequencing panels are public (PRJNA393611, PRJNA994294, PRJEB95058), and project 08 defines the unrelated wild samples.
- **EN.** Outgroup assemblies exist for Muscadinia, Ampelopsis and Parthenocissus (rule D in project 28), so sites can be polarised with at least two outgroups.
- **EN.** Probabilistic polarisation tools (est-sfs, Ancestree) and T2T haplotypes for tandem arrays are available.
- **中文。** 野生葡萄重测序群体已公开（PRJNA393611、PRJNA994294、PRJEB95058），课题 08 定义了无亲缘的野生样本。
- **中文。** 葡萄属以外的 Muscadinia、Ampelopsis 和 Parthenocissus 都有组装（课题 28 的规则 D），因此可以用至少两个外类群极化位点。概率极化工具（est-sfs、Ancestree）和用于串联阵列的 T2T 单倍型也都可获得。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Create `~/vod_work/p35` first. Day-1 output: `input_check.tsv` recording whether the project 24 and 23 maps exist, the outgroup count (gate G1 >= 2) and the wild unrelated count in `panel_unrelated_2nd` (gate G2 >= 20). Polarisation can start even if the maps do not exist yet.
- **开始第一天之前。** 先建立 `~/vod_work/p35`。第一天的输出：`input_check.tsv`，记录课题 24 和 23 的图谱是否存在、外类群数量（门槛 G1 >= 2），以及 `panel_unrelated_2nd` 中无亲缘野生样本数（门槛 G2 >= 20）。即使图谱还不存在，极化也可以先开始。

### Day 1 · Check inputs / 第 1 天：检查输入

```bash
mkdir -p ~/vod_work/p35 && cd ~/vod_work/p35
# write input_check.tsv as a new file: maps_exist, outgroup_count, wild_unrelated_count
```

- Confirm whether the wild pyrho map and the pedigree map from projects 24 and 23 exist. If not, the recombination-trend test waits, but polarisation can start.
- Confirm at least two outgroups are aligned to PN_T2T. **Gate G1:** outgroup count >= 2.
- Count wild unrelated samples in `panel_unrelated_2nd`. **Gate G2:** >= 20.
- 确认课题 24 和 23 的野生 pyrho 图谱和家系图谱是否存在。不存在时，重组趋势检验要等，但极化可以先开始。确认至少两个外类群已比对到 PN_T2T（门槛 G1 >= 2）。统计 `panel_unrelated_2nd` 中无亲缘的野生样本数（门槛 G2 >= 20）。

### Day 2 · Outgroup alignment on one chromosome / 第 2 天：一条染色体上的外类群比对

```bash
mkdir -p ~/vod_work/p35 && cd ~/vod_work/p35
minimap2 -cx asm5 pn_t2t.chr1.fasta muscadinia.fasta > musc_vs_pn.chr1.paf
# project outgroup bases onto PN_T2T coordinates with a HAL/Cactus alignment if the shared alignment exists,
# otherwise from the PAF with a written rule for multi-mapping blocks
```

### Day 3–4 · Polarise / 第 3–4 天：极化

- Build the site table: PN_T2T position, alleles in the wild panel, allele counts, outgroup bases.
- Run est-sfs as primary and Ancestree (fixed-tree mode) as the check.
- Keep three sets: all sites, posterior >= 0.95, posterior >= 0.99, and compare results across them.
- 建立位点表：PN_T2T 位置、野生群体中的等位、等位计数、外类群碱基。est-sfs 为主，Ancestree（固定树模式）为核对。保留三套位点：全部位点、后验 >= 0.95、后验 >= 0.99，并比较三者结果。

```bash
# est-sfs input: one line per site with ingroup allele counts and outgroup bases; see est-sfs documentation
est-sfs config.txt sfs_input.txt seed.txt p_anc.txt
```

### Day 5 · Classify sites and pilot the negative control / 第 5 天：位点分类并试点阴性对照

- Label polarised sites by ancestral and derived state as W (A/T) or S (G/C): W→S, S→W, W→W, S→S.
- Pilot the four-class model on chr1. The W→W versus S→S comparison is the negative control; B is expected near 0. **Gate G3:** its CI covers zero.
- 按祖先和衍生状态把极化位点标为 W（A/T）或 S（G/C）：W→S、S→W、W→W、S→S。在 chr1 上试点四类模型。W→W 与 S→S 的比较是阴性对照，预期 B 接近 0。门槛 G3：其置信区间包含 0。

## 4. Links / 链接

- Data / 数据: [PRJNA393611](https://www.ebi.ac.uk/ena/browser/view/PRJNA393611), [PRJNA994294](https://www.ebi.ac.uk/ena/browser/view/PRJNA994294), [PRJEB95058](https://www.ebi.ac.uk/ena/browser/view/PRJEB95058), [Zenodo 10846425](https://doi.org/10.5281/zenodo.10846425), [Zenodo 13982444](https://doi.org/10.5281/zenodo.13982444), [PRJEB88780](https://www.ebi.ac.uk/ena/browser/view/PRJEB88780)
- Code / 代码: [est-sfs](https://sourceforge.net/projects/est-sfs/), [Ancestree](https://github.com/Sendrowski/Ancestree), [pyrho](https://github.com/popgenmethods/pyrho), [Interlocus_gene_conversion_modeling](https://github.com/y-zheng/Interlocus_gene_conversion_modeling), [HyPhy](https://github.com/veg/hyphy), [IQ-TREE 3](https://github.com/iqtree/iqtree3)
- Reference studies and their figures / 参考研究及其图: Jiang 2026, gBGC in rice, [doi:10.1038/s41467-026-75279-z](https://doi.org/10.1038/s41467-026-75279-z) (GC content and gradients, GC versus recombination, GC change among wild relatives); Pfalz 2025, [doi:10.1093/molbev/msaf086](https://doi.org/10.1093/molbev/msaf086); Schäfer 2025, tandem paralogues, [doi:10.1101/2025.10.29.685298](https://doi.org/10.1101/2025.10.29.685298); Chandra 2026, pitfalls, [doi:10.1093/gbe/evag310](https://doi.org/10.1093/gbe/evag310)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: GC landscape and wild recombination along chromosomes.
- Fig. 2: gBGC in the four-class polarised SFS with negative controls.
- Fig. 3: GC evolution across Vitis (branch GC*).
- Fig. 4: ectopic conversion in tandem arrays (mosaic divergence plots).
- Fig. 5: effect on selection scans (false-positive inflation from simulation).
- Deliverables: polarised site table with posteriors, four-class counts, model estimates with block-jackknife CIs.
- 交付物：带后验概率的极化位点表、四类计数、带区块刀切置信区间的模型估计。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Mispolarisation mimicking gBGC / 误极化模拟出 gBGC | Jointly estimate ε_WS and ε_SW; test posterior cutoffs |
| Methylation-driven CpG mutation / 甲基化驱动的 CpG 突变 | Refit on non-CpG/non-CHG sites |
| Clonal cultivars with little meiosis / 减数分裂很少的克隆品种 | Use wild outcrossing samples for meiotic gBGC |
| LD map disagreeing with pedigree map / LD 图谱与家系图谱不一致 | **Gate G4:** correlation >= 0.5; otherwise stop the recombination-trend test |
| Comparing GC of polymorphic sites across populations naively / 简单比较群体间多态位点的 GC | Follow the pitfalls described by Chandra 2026 |

**Failure criteria / 失败判据.** G1 or G2 fails: stop. Negative control CI excludes zero: stop and diagnose polarisation or mutation-context effects. G4 fails: drop the recombination-trend claim and keep the genome-wide B estimate if controls pass.
G1 或 G2 不通过：停止。阴性对照置信区间不含 0：停止并排查极化或突变背景效应。G4 不通过：去掉重组趋势结论；若对照通过，保留全基因组 B 估计。
