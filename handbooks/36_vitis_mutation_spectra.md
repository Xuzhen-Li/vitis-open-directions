# Handbook 36 · Context-dependent mutation spectra and methylation-associated mutagenesis in grapevine
# 操作手册 36 · 葡萄序列背景依赖的突变谱与甲基化相关突变

Project page / 课题页: [README.md](../examples/vitis/projects/36-vitis-mutation-spectra/README.md) · Depends on / 依赖: [handbook 08](08_harmonised_sample_panel.md), [handbook 28](28_hq_genome_inclusion_panels.md), project 13, [handbook 35](35_vitis_gene_conversion.md)

**Novelty audit (2027-01-02).** Open. Searches of grapevine with mutation spectrum, mutation rate, de novo mutation or mutagenesis from 2023 to 2027 returned grapevine clonal-diversity studies, not methylation-associated spectra. The cross-eukaryote study of methylation-associated mutagenesis (PNAS 2026, [10.1073/pnas.2516368123](https://doi.org/10.1073/pnas.2516368123)) covers 108 species; its abstract does not name grapevine, and the full text on PubMed Central contains no mention of Vitis or grape. Wang 2026 (bioRxiv, [10.64898/2026.11.23.768609](https://doi.org/10.64898/2026.11.23.768609)) modelled trinucleotide composition from mutation spectra in 25 plants, without a grapevine-specific methylation test in the abstract. Details: [novelty audit](../examples/vitis/NOVELTY_AUDIT_31_38_20270102.md).
**新颖性审查（2027-01-02）。** 开放。2023 年至 2027 年以葡萄加突变谱、突变率、新生突变或诱变检索，得到的是葡萄无性系多样性研究，不是甲基化相关突变谱。跨真核生物的甲基化相关突变研究（PNAS 2026，[10.1073/pnas.2516368123](https://doi.org/10.1073/pnas.2516368123)）覆盖 108 个物种；摘要没有提到葡萄，PubMed Central 上的全文也没有出现 Vitis 或 grape。Wang 2026（bioRxiv，[10.64898/2026.11.23.768609](https://doi.org/10.64898/2026.11.23.768609)）用 25 种植物的突变谱建模三核苷酸组成，摘要中没有针对葡萄的甲基化检验。

## 1. Question in one sentence / 一句话科学问题

**EN.** Does local CG and CHG methylation measured by V. vinifera WGBS predict the within-genome mutation rate of each sequence context?

**中文。** 葡萄 WGBS 测得的局部 CG 和 CHG 甲基化，能否预测基因组内各序列背景的突变率？

## 2. Why it can be done now / 为什么现在能做

- **EN.** V. vinifera bisulfite data are public: 9 runs from the Cabernet Sauvignon trio ([PRJNA1244791](https://www.ebi.ac.uk/ena/browser/view/PRJNA1244791)) and 15 berry runs ([PRJNA1174706](https://www.ebi.ac.uk/ena/browser/view/PRJNA1174706)).
- **EN.** Large resequencing panels give within-species polymorphism spectra, and project 13 provides somatic mutation calls for calibration.
- **EN.** Branch-specific substitution methods (CORAL) and reference code for pentanucleotide spectra are public.
- **中文。** 葡萄亚硫酸氢盐测序数据已公开：赤霞珠三口之家的 9 个 run（PRJNA1244791）和 15 个果实 run（PRJNA1174706）。大型重测序群体可提供种内多态谱，课题 13 提供用于校准的体细胞突变。分支特异替换方法（CORAL）和五核苷酸谱的参考代码也都公开。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Download PN_T2T first, as in handbook 28, so that `pn_t2t.fasta` exists. Needs GenMap. Day-1 output: `callable_by_context.tsv`. The context count is described in the comment; write the table with columns context and callable site count.
- **开始第一天之前。** 先按手册 28 下载 PN_T2T，使 `pn_t2t.fasta` 存在。需要 GenMap。第一天的输出：`callable_by_context.tsv`。背景计数写在注释里；表格列名为背景和可调用位点数。

### Day 1 · Callable sites and mappability mask / 第 1 天：可调用位点和可比对性掩膜

```bash
mkdir -p ~/vod_work/p36 && cd ~/vod_work/p36
genmap index -F pn_t2t.fasta -I gm_index
genmap map -K 100 -E 2 -I gm_index -O mappability -t 16 -bg
# callable_sites(context): count each 3-mer (or 5-mer) context in callable, mappable regions
```

- **Output / 输出:** `callable_by_context.tsv`.

### Day 2 · Methylation pilot on one WGBS run / 第 2 天：一个 WGBS run 的甲基化试点

```bash
bismark_genome_preparation pn_t2t_dir/
bismark --genome pn_t2t_dir/ -1 wgbs_1.fq.gz -2 wgbs_2.fq.gz -o bismark_out
deduplicate_bismark --bam bismark_out/*.bam
bismark_methylation_extractor --comprehensive --bedGraph --CX deduplicated.bam
methylDackel extract pn_t2t.fasta deduplicated.bam -o meth
```

- Check the bisulfite conversion rate from the chloroplast or a lambda spike if present. **Gate G3:** conversion >= 0.99, otherwise drop the sample.
- Keep tissues separate.
- 如果有叶绿体或 lambda 掺入，用它检查亚硫酸氢盐转化率。门槛 G3：转化率 >= 0.99，否则去掉该样本。不同组织分开处理。

### Day 3–4 · Within-species spectrum with error controls / 第 3–4 天：带误差对照的种内突变谱

- Use one high-depth cohort from `panel_single_callset`. Keep sites at 0.5×–2× median depth.
- Count derived alleles per context with the polarisation from project 35; normalise every rate by `callable_sites(context)`.
- Compare DAC=1 singletons with DAC=2–3. **Gate G1:** cosine similarity >= 0.98; otherwise switch to DAC=2–5.
- **Gate G2:** at least 95% of 5-mer contexts have expected count >= 5; otherwise use 3-mers.
- 使用 `panel_single_callset` 中一个高深度队列，保留深度在中位深度 0.5×–2× 的位点。用课题 35 的极化结果按背景统计衍生等位，每个速率都除以 `callable_sites(context)`。比较 DAC=1 的 singleton 与 DAC=2–3。门槛 G1：余弦相似度 >= 0.98，否则改用 DAC=2–5。门槛 G2：至少 95% 的 5-mer 背景期望计数 >= 5，否则用 3-mer。

```bash
bcftools view -m2 -M2 -v snps cohort.vcf.gz | bcftools +fill-tags -- -t AC,AN | \
  bcftools query -f '%CHROM\t%POS\t%REF\t%ALT\t%AC\t%DP\n' > sites.tsv
bedtools getfasta -fi pn_t2t.fasta -bed sites_flank.bed -s > sites_context.fa
```

### Day 5 · Join methylation and spectrum / 第 5 天：合并甲基化与突变谱

- Bin callable sites by local CG/CHG methylation level and compute context-specific rates per bin with block-jackknife CIs.
- 按局部 CG/CHG 甲基化水平对可调用位点分箱，计算每箱各背景的突变率，并给出区块刀切置信区间。

## 4. Links / 链接

- Data / 数据: [PRJNA1244791](https://www.ebi.ac.uk/ena/browser/view/PRJNA1244791), [PRJNA1174706](https://www.ebi.ac.uk/ena/browser/view/PRJNA1174706), [PRJNA1178252](https://www.ebi.ac.uk/ena/browser/view/PRJNA1178252) (exploratory), [PRJNA393611](https://www.ebi.ac.uk/ena/browser/view/PRJNA393611), [PRJNA994294](https://www.ebi.ac.uk/ena/browser/view/PRJNA994294), [PRJEB95058](https://www.ebi.ac.uk/ena/browser/view/PRJEB95058)
- Code / 代码: [GenMap](https://github.com/cpockrandt/genmap), [Bismark](https://github.com/FelixKrueger/Bismark), [MethylDackel](https://github.com/dpryan79/MethylDackel), [CORAL](https://github.com/MaruvkaLab/CORAL), [MutationSpectraEvolutionAcrossEukaryotes](https://github.com/framos99/MutationSpectraEvolutionAcrossEukaryotes), [Ancestree](https://github.com/Sendrowski/Ancestree)
- Reference studies and their figures / 参考研究及其图: Ramos-Almodóvar 2025, [doi:10.1101/2025.05.28.656604](https://doi.org/10.1101/2025.05.28.656604) (PCA of pentanucleotide probabilities, CpG and CHG methylation versus mutation); Katori 2026, [doi:10.64898/2026.01.30.702885](https://doi.org/10.64898/2026.01.30.702885); Monroe 2025, [doi:10.1101/2025.11.01.686053](https://doi.org/10.1101/2025.11.01.686053); Wang 2026, [doi:10.64898/2026.11.23.768609](https://doi.org/10.64898/2026.11.23.768609)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: within-genome mutation spectrum of V. vinifera with error controls (DAC comparison).
- Fig. 2: methylation level versus mutation rate by context.
- Fig. 3: genome-wide predicted mutation-rate map.
- Fig. 4: calibrated genic bias after separating gBGC.
- Fig. 5: exploratory spectra across Vitis.
- Deliverables: callable-site table, methylation bedGraphs per tissue, spectrum tables per context and DAC class.
- 交付物：可调用位点表、各组织甲基化 bedGraph、按背景和 DAC 类别的突变谱表。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Sequencing errors inflating singletons / 测序误差抬高 singleton | DAC comparison; depth window 0.5×–2× |
| Context counts not normalised by opportunity / 背景计数未按可突变位点数归一 | Divide by callable sites per context |
| Mixing tissues in methylation / 混合不同组织的甲基化 | Analyse per tissue |
| gBGC mistaken for mutation bias in genes / 把基因中的 gBGC 误当作突变偏好 | Recheck W→W and S→S classes (project 35) |
| CORAL on introgressed or non-syntenic windows / 在渗入或非共线窗口上用 CORAL | Syntenic single-copy windows matching the species tree only |

**Failure criteria / 失败判据.** G3 fails for most WGBS samples: methylation arm stops. G1 fails: use DAC=2–5. **Gate G4:** fewer than 500 neutral de novo or somatic calibration mutations: drop the genic-bias claim and keep the genome-wide spectrum and methylation result.
多数 WGBS 样本 G3 不通过：甲基化部分停止。G1 不通过：改用 DAC=2–5。门槛 G4：中性新发或体细胞校准突变少于 500 个时，去掉基因偏好结论，保留全基因组突变谱和甲基化结果。
