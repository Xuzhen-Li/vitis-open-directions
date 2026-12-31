# Handbook 23 · Parentage checks on public grape whole-genome records
# 操作手册 23 · 公开葡萄全基因组记录的亲本关系核查

Project page / 课题页: [README.md](../examples/vitis/projects/23-family-parentage/README.md) · Package with / 与之组成一套: [handbook 08](08_harmonised_sample_panel.md), [handbook 24](24_recombination_maps.md)

## 1. Question in one sentence / 一句话科学问题

**EN.** Which reported grape parent-offspring links are supported, contradicted or untestable with public whole-genome genotypes, and how many independent meioses do the supported links give?

**中文。** 用公开全基因组基因型，哪些已报道的葡萄亲本-后代关系得到支持、被否定或无法检验？得到支持的关系能给出多少次独立减数分裂？

## 2. Why it can be done now / 为什么现在能做

- **EN.** Audit class on the project page: `OPEN`. No 2025–2026 systematic parentage check of public grapevine whole-genome records was found.
- **EN.** The updated plan runs this project with projects 08 and 24 as one pedigree–recombination package. Verified families supply the pedigree recombination map used to cross-validate LD maps in projects 24 and 35.
- **EN.** The DS18 trio is the calibration control.
- **中文。** 课题页上的审查分类是 `OPEN`。没有发现 2025–2026 年对公开葡萄全基因组记录的系统亲本核查。
- **中文。** 更新后的计划把本课题与课题 08 和 24 作为一套谱系-重组工作来做。核实过的家系提供谱系重组图谱，用于交叉验证课题 24 和 35 的 LD 图谱。
- **中文。** DS18 三元组是校准对照。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Input: the clone-collapsed sample table and the biallelic SNP set from project 08. Day-1 output: working copies of those two inputs, named as new files.
- **开始第一天之前。** 输入是课题 08 按克隆合并的样本表和双等位 SNP 集。第一天的输出：这两份输入的工作副本，写成新文件。

### Day 1 · Samples and SNPs / 第 1 天：样本和 SNP

```bash
mkdir -p ~/vod_work/p23 && cd ~/vod_work/p23
# write the day-1 table as a new file; set -C refuses to replace an existing file
set -C
printf 'input_file\tsource_project\tpresent\n' > parentage_inputs.tsv
set +C
```

- Take the clone-collapsed sample table and biallelic SNP set from project 08.
- 从课题 08 取得按克隆合并的样本表和双等位 SNP 集。

### Day 2 · Reported links / 第 2 天：已报道的关系

- Compile reported links from published lists and VIVC, and link names to runs.
- Name matching may fail for many cultivars [待确认: share linkable]. Keep unmatched names in the table.
- 从已发表清单和 VIVC 整理已报道的关系，并把名称对应到运行。许多品种的名称匹配可能失败 [待确认: share linkable]。未匹配的名称保留在表中。

### Day 3 · Filters and pair statistics / 第 3 天：过滤和配对统计

```bash
plink2 --vcf snps.vcf.gz --make-king-table --out king
plink2 --vcf snps.vcf.gz --genome --out ibs
```

- Fix depth and genotype-quality filters before computing IBS0, KING kinship and Mendelian error.
- Low depth can drop one heterozygous allele and mimic a Mendelian error.
- 在计算 IBS0、KING 亲缘系数和孟德尔错误之前，先固定深度和基因型质量过滤。低深度可能丢失一个杂合等位基因，从而看起来像孟德尔错误。

### Day 4 · Calibrate on the trio / 第 4 天：用三元组校准

- Calibrate thresholds on the DS18 trio and on literature trios.
- Positive controls should separate from unrelated triples before any reported link is judged.
- 在 DS18 三元组和文献三元组上校准阈值。在判断任何已报道关系之前，阳性对照应能与无关三元组分开。

### Day 5 · Test links and count meioses / 第 5 天：检验关系并计数减数分裂

- Label each reported link supported, contradicted or untestable.
- Run sequoia for unreported candidate parents as a separate, labelled analysis.
- Count edges, offspring and meioses in five layers. An edge count is not a meiosis count. Clones, aliases and sports add no meioses.
- Export the pedigree table for projects 10, 15, 16, 21 and 24.
- 把每条已报道关系标为支持、否定或无法检验。用 sequoia 寻找未报道的候选亲本，作为单独标注的分析。按五个层次计数边、后代和减数分裂。边的数量不是减数分裂的数量。克隆、别名和芽变不增加减数分裂。导出谱系表，供课题 10、15、16、21 和 24 使用。

## 4. Links / 链接

- Data / 数据: [DS18](../examples/vitis/data/DS18-methylome-and-trio/README.md), panels from [handbook 08](08_harmonised_sample_panel.md), [DS10](../examples/vitis/data/DS10-reseq-472-vitis/README.md), [DS11](../examples/vitis/data/DS11-reseq-3525-dong2023/README.md)
- Code / 代码: [KING](https://www.kingrelatedness.com/), [PLINK 2](https://www.cog-genomics.org/plink/2.0/), [sequoia](https://cran.r-project.org/package=sequoia), [AM04](../examples/vitis/analyses/AM04-sample-identity/README.md)
- Reference studies and their figures / 参考研究及其图: Muranty et al. 2020, apple pedigree, [doi:10.1186/s12870-019-2171-6](https://doi.org/10.1186/s12870-019-2171-6) (Mendelian error counts in candidate parent-offspring duos, pedigree network, error counts in candidate trios). Background: Xiao 2025, Pinot Noir pedigree, [doi:10.1038/s41467-025-56817-7](https://doi.org/10.1038/s41467-025-56817-7)

## 5. Expected figures and deliverables / 预期图表与交付物

- Table 1: identity and pedigree inventory.
- Fig. 1: threshold calibration on trios.
- Fig. 2: support for reported links.
- Table 2: meiosis counts in five layers.
- Deliverables: sample and SNP set, reported-link table, calibration plot data, pedigree table.
- 交付物：样本和 SNP 集、已报道关系表、校准图数据、谱系表。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Low depth mimicking Mendelian error / 低深度看起来像孟德尔错误 | Fix filters first |
| Name matching failure / 名称匹配失败 | Keep unmatched names; label links untestable |
| Edge count used as meiosis count / 把边数当作减数分裂数 | Report the five layers separately |
| sequoia candidates mixed with reported links / 把 sequoia 候选与已报道关系混在一起 | Keep sequoia as a separate labelled analysis |

**Failure criteria / 失败判据.** If the DS18 trio does not separate from unrelated triples, do not judge reported links. If too few names link to runs, report the untestable share and do not infer parentage from names alone.
如果 DS18 三元组不能与无关三元组分开，不要判断已报道关系。如果能对应到运行的名称太少，报告无法检验的比例，不要仅凭名称推断亲本关系。
