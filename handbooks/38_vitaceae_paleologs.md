# Handbook 38 · Retention and domestication of ancient triplication-derived genes across Vitaceae
# 操作手册 38 · 葡萄科古三倍化来源基因的保留与驯化

Project page / 课题页: [README.md](../examples/vitis/projects/38-vitaceae-paleologs/README.md) · Depends on / 依赖: [handbook 28](28_hq_genome_inclusion_panels.md), [handbook 08](08_harmonised_sample_panel.md), project 24

**Novelty audit (2027-01-02).** Open. Wang 2026 (Nature Plants, [10.1038/s41477-026-02442-1](https://doi.org/10.1038/s41477-026-02442-1)) reconstructed karyotype evolution across Vitaceae; its abstract describes chromosome rearrangements and NLR evolution and does not report paleolog retention or enrichment of paleologs among domestication candidates. McKibben 2026 (bioRxiv, [10.64898/2026.03.09.710542](https://doi.org/10.64898/2026.03.09.710542)) tested paleolog enrichment among domestication candidates in 22 crops; the full text names no Vitis species and mentions Vitaceae only as one family in a comparison of paleolog retention. These are precedents, not the same analysis in grape. Details: [novelty audit](../examples/vitis/NOVELTY_AUDIT_31_38_20270102.md).
**新颖性审查（2027-01-02）。** 开放。Wang 2026（Nature Plants，[10.1038/s41477-026-02442-1](https://doi.org/10.1038/s41477-026-02442-1)）重建了葡萄科的核型演化；摘要描述染色体重排和 NLR 演化，没有报告古多倍化基因的保留，也没有报告古多倍化基因在驯化候选基因中的富集。McKibben 2026（bioRxiv，[10.64898/2026.03.09.710542](https://doi.org/10.64898/2026.03.09.710542)）在 22 种作物中检验古多倍化基因在驯化候选基因中的富集；全文没有提到任何 Vitis 物种，只在古多倍化基因保留的比较中把葡萄科作为一个科提到。这些是先例，不是在葡萄中做过的同一分析。

## 1. Question in one sentence / 一句话科学问题

**EN.** Are genes derived from the ancient γ triplication more often targets of domestication selection than other duplicates of the same functional class, and how much lineage-specific loss of γ copies happened after the Vitaceae split?

**中文。** 源自古老 γ 三倍化的基因，是否比同一功能类别的其他重复基因更常成为驯化选择的靶点？葡萄科分化之后，γ 拷贝发生了多少谱系特异的丢失？

## 2. Why it can be done now / 为什么现在能做

- **EN.** Vitaceae has no whole-genome duplication after γ, which makes it a clean system for the fate of paleopolyploid genes.
- **EN.** Chromosome-level Vitaceae assemblies and annotations are public (PRJEB88780; figshare annotations, CC BY 4.0), and a Vitaceae ancestral karyotype is deposited ([Zenodo 18590277](https://doi.org/10.5281/zenodo.18590277)).
- **EN.** Domestication signals can be taken from public resequencing panels through project 08, and expression from PRJNA565689.
- **中文。** 葡萄科在 γ 之后没有再发生全基因组加倍，是研究古多倍化基因命运的干净体系。葡萄科染色体级组装和注释已公开（PRJEB88780；figshare 注释，CC BY 4.0），葡萄科祖先核型也已存放（Zenodo 18590277）。驯化信号可以通过课题 08 从公开重测序群体获得，表达数据来自 PRJNA565689。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Create `~/vod_work/p38` first. Day-1 output: `published_check.md` recording what Wang 2026 already reports about γ retention, and the chosen chromosome-level assemblies. Do not start the analysis before `published_fulltext_checked == 1`.
- **开始第一天之前。** 先建立 `~/vod_work/p38`。第一天的输出：`published_check.md`，记录 Wang 2026 已经报告的 γ 保留情况，以及选定的染色体级组装。在 `published_fulltext_checked == 1` 之前不要开始分析。

### Day 1 · Read the published source and choose assemblies / 第 1 天：阅读已发表来源并选择组装

```bash
mkdir -p ~/vod_work/p38 && cd ~/vod_work/p38
```

- **Gate G1:** read the published Wang 2026 Nature Plants full text and supplement named on the project page, and record what it already reports about γ retention. `published_fulltext_checked == 1` before analysis.
- Choose chromosome-level assemblies from rule D (project 28); exclude unphased polyploid Vitaceae assemblies.
- 门槛 G1：阅读课题页所指的 Wang 2026 Nature Plants 全文和补充材料，记录其中已经报告的 γ 保留情况。分析前 `published_fulltext_checked == 1`。从规则 D（课题 28）中选染色体级组装，排除非分相的多倍体葡萄科组装。

### Day 2 · Prepare proteins and gene positions / 第 2 天：准备蛋白和基因位置

```bash
mkdir -p ~/vod_work/p38 && cd ~/vod_work/p38
gffread annotation.gff3 -g paired.fasta -x cds.fa -y proteins.fa
# WGDI input: gff with chrom, gene, start, end, strand, and a simplified gene id
```

Use the paired FASTA from handbook 28 for coordinates.
坐标使用手册 28 的配对 FASTA。

### Day 3–4 · Synteny and γ blocks on a pilot pair / 第 3–4 天：试点物种对的共线性和 γ 区块

```bash
diamond makedb --in proteins.fa -d proteins
diamond blastp -d proteins -q proteins.fa -o self.blast --max-target-seqs 10 -e 1e-5
# WGDI: collinearity, dot plot, Ks estimation; follow the WGDI documentation for config files
# each step reads a config file; generate a template with e.g. `wgdi -d help` and edit it
wgdi -d dotplot.conf      # homologous gene dot plot
wgdi -icl collinearity.conf
wgdi -ks ks.conf
```

- Draw the dot plot and mark γ-derived syntenic blocks (1:3 patterns within grape, compared with the ancestral karyotype).
- 画点图并标出 γ 来源的共线性区块（葡萄内部的 1:3 模式，与祖先核型对照）。

### Day 5 · Classify duplicates / 第 5 天：重复基因分类

```bash
# duplicate classification (e.g. DupGen_finder) into WGD/paleopolyploid, tandem, proximal, transposed, dispersed
```

- **Output / 输出:** `gene_dup_class.tsv` with paleopolyploid, tandem, dispersed and singleton classes, plus TF and dosage-sensitive flags.
- 输出 `gene_dup_class.tsv`，包含古多倍化、串联、分散和单拷贝类别，以及转录因子和剂量敏感标记。

## 4. Links / 链接

- Data / 数据: [PRJEB88780](https://www.ebi.ac.uk/ena/browser/view/PRJEB88780), [figshare annotations](https://doi.org/10.6084/m9.figshare.33329247), [Zenodo 18590277](https://doi.org/10.5281/zenodo.18590277), [Zenodo 10846425](https://doi.org/10.5281/zenodo.10846425), [Zenodo 13982444](https://doi.org/10.5281/zenodo.13982444), [PRJNA565689](https://www.ebi.ac.uk/ena/browser/view/PRJNA565689)
- Code / 代码: [WGDI](https://github.com/SunPengChuan/wgdi), [JCVI](https://github.com/tanghaibao/jcvi), [OrthoFinder](https://github.com/davidemms/OrthoFinder), [DupGen_finder](https://github.com/qiao-xin/DupGen_finder), [HyPhy](https://github.com/veg/hyphy)
- Reference studies and their figures / 参考研究及其图: McKibben 2026, paleopolyploid genes and domestication in 22 crops, [doi:10.64898/2026.03.09.710542](https://doi.org/10.64898/2026.03.09.710542) (species tree with paleolog proportions, duplicate-type distributions, enrichment heatmaps, copy-class controls); Feng 2025, [doi:10.1186/s12864-024-11186-1](https://doi.org/10.1186/s12864-024-11186-1); Sun 2022, WGDI, [doi:10.1016/j.molp.2022.10.018](https://doi.org/10.1016/j.molp.2022.10.018)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: γ-triplication blocks on the Vitaceae tree (synteny ribbons).
- Fig. 2: lineage-specific loss and retention.
- Fig. 3: domestication enrichment within functional classes.
- Fig. 4: expression divergence of retained copies.
- Fig. 5: candidate genes.
- Deliverables: synteny block tables, `gene_dup_class.tsv`, retention pilot table, sweep-locus list.
- 交付物：共线性区块表、基因重复类别表、保留情况试点表、清除位点清单。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Gene-level chi-square tests with linked genes / 对连锁基因做基因水平卡方检验 | LD-clumped independent sweep loci or circular block-shift permutation |
| Transcription factors driving enrichment / 转录因子驱动富集 | Control TF and dosage-sensitive classes; compare γ and non-γ genes within TFs |
| Most fractionation predating the Vitaceae crown / 大部分基因分流发生在葡萄科冠群之前 | Retention pilot first; lineage-specific loss may be small |
| Unphased polyploid assemblies / 非分相多倍体组装 | Exclude them |
| Mixing annotation coordinate systems / 混用注释坐标系 | Use the paired FASTA |

**Failure criteria / 失败判据.** G1 not met: stop. **G2:** lineage-specific loss fraction < 0.05: refocus on expression divergence and domestication of retained γ copies versus other duplicates. **G3:** fewer than 30 independent sweep loci: descriptive only.
G1 未满足：停止。G2：谱系特异丢失比例 < 0.05：改为关注保留 γ 拷贝与其他重复基因在表达分化和驯化上的比较。G3：独立清除位点少于 30 个：只作描述。
