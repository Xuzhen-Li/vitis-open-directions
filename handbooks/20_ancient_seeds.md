# Handbook 20 · Ancient grape seeds: complex loci, kinship and a time series
# 操作手册 20 · 古代葡萄种子：复杂位点、亲缘关系和时间序列

Project page / 课题页: [README.md](../examples/vitis/projects/20-ancient-seeds-on-graph/README.md)

**Status / 状态.** Audit class on the project page: `PARTIAL_OVERLAP_REFRAME`. Noraz 2026 (49 ancient seeds from France) and Pérez-Jordà 2026 (28 seeds from Iberia and Sardinia) are published. If restarted, the updated plan genotypes complex loci in low-coverage ancient samples with COSIGT, estimates ancient–modern kinship with mixKIN, and evaluates by simulation. A stronger biological option is a time series of diversity and clonal accumulation across the combined ancient seed sets.
课题页上的审查分类是 `PARTIAL_OVERLAP_REFRAME`。Noraz 2026（法国 49 粒古代种子）和 Pérez-Jordà 2026（伊比利亚和撒丁岛 28 粒种子）已经发表。如果重新启动，更新后的计划用 COSIGT 对低覆盖古代样本的复杂位点分型，用 mixKIN 估计古代与现代的亲缘关系，并用模拟评估。更强的生物学选项是在合并的古代种子集上做多样性和克隆积累的时间序列。

**Status decision (2027-01-02).** Closed. The project stays closed and can restart only after it is reframed.
**状态决定（2027-01-02）。** 已关闭。本课题保持关闭，只有在重新定位之后才能重新启动。

## 1. Question in one sentence / 一句话科学问题

**EN.** If this project is restarted, can complex loci be genotyped and ancient–modern kinship be estimated in low-coverage ancient grape seeds, and do the combined seed sets support a time series of diversity and clonal accumulation?

**中文。** 如果重新启动本课题，能否在低覆盖的古代葡萄种子中对复杂位点分型并估计古代与现代的亲缘关系？合并的种子集能否支持多样性和克隆积累的时间序列？

The older question asks whether graph mapping reduces reference bias for ancient grape seeds, and how accurate imputation is at their depths.
旧问题是：图比对能否降低古代葡萄种子的参考偏好，以及在它们的深度下 imputation 有多准确。

## 2. Why it can be done now / 为什么现在能做

- **EN.** Ancient seed data are indexed in DS14, with accessions [PRJEB94459](https://www.ebi.ac.uk/ena/browser/view/PRJEB94459) and [PRJNA489970](https://www.ebi.ac.uk/ena/browser/view/PRJNA489970) named in the updated plan. Whether raw reads for each ancient-seed dataset are public must be confirmed accession by accession [待确认].
- **EN.** The published seed studies already describe the samples, so a restart should not repeat that description. It should test complex loci, kinship, or the time series.
- **中文。** 古代种子数据收录在 DS14，更新后的计划点名了 PRJEB94459 和 PRJNA489970。每个古代种子数据集的原始读长是否公开，需要逐个登录号确认 [待确认]。
- **中文。** 已发表的种子研究已经描述了这些样本，因此重新启动时不应重复该描述，而应检验复杂位点、亲缘关系或时间序列。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Start from [DS14](../examples/vitis/data/DS14-ancient-grape-seeds/README.md). Day-1 output: `read_inventory.tsv` with run, depth, and whether raw reads are public. Mark [待确认] where the source page says so.
- **开始第一天之前。** 从 [DS14](../examples/vitis/data/DS14-ancient-grape-seeds/README.md) 开始。第一天的输出：`read_inventory.tsv`，包含 run、深度，以及原始读长是否公开。来源页面写明未确认的地方标为 [待确认]。

Do not restart unless the status changes. Week 1 is a feasibility check of public reads and depth.
除非状态改变，否则不要重新启动。第一周是对公开读长和深度的可行性检查。

### Day 1 · Inventory / 第 1 天：清单

```bash
mkdir -p ~/vod_work/p20 && cd ~/vod_work/p20
# write the day-1 table as a new file; set -C refuses to replace an existing file
set -C
printf 'run\tdepth\traw_reads_public\tnote\n' > read_inventory.tsv
set +C
```

- List ancient seed runs, depth, and whether raw reads are public. Mark [待确认] where this is not confirmed.
- 列出古代种子运行、深度，以及原始读长是否公开。未确认的地方标为 [待确认]。

### Day 2 · Ancient DNA processing / 第 2 天：古 DNA 处理

- Process seed reads with nf-core/eager (AM17): adapter removal, merging, damage profiles.
- 用 nf-core/eager（AM17）处理种子读长：去接头、合并、损伤图谱。

### Day 3 · Linear and graph mapping / 第 3 天：线性与图比对

```bash
bwa aln -l 1024 -n 0.01 pn_t2t.fasta seed.fq.gz > seed.sai
bwa samse pn_t2t.fasta seed.sai seed.fq.gz | samtools sort -o seed_linear.bam
```

- Map to PN_T2T and to the graph (vg giraffe or vg map, AM07). Compare allele balance at known heterozygous sites.
- 比对到 PN_T2T 和图（vg giraffe 或 vg map，AM07）。在已知杂合位点比较等位基因平衡。

### Day 4 · Depth and imputation check / 第 4 天：深度与 imputation 检查

- Downsample modern samples to seed depths and impute with GLIMPSE2. Record r² by allele-frequency bin.
- Very low coverage limits every analysis. Gains over linear mapping may be small.
- 把现代样本降采样到种子深度，并用 GLIMPSE2 做 imputation。按等位基因频率分组记录 r²。覆盖度很低会限制所有分析。相对线性比对的提升可能很小。

### Day 5 · Restart options / 第 5 天：重新启动的选项

- If restarted: genotype complex loci with COSIGT, estimate ancient–modern kinship with mixKIN, and evaluate both by simulation.
- Alternatively, build a time series of diversity and clonal accumulation across the combined ancient seed sets.
- 如果重新启动：用 COSIGT 对复杂位点分型，用 mixKIN 估计古代与现代亲缘关系，并用模拟评估两者。或者在合并的古代种子集上构建多样性和克隆积累的时间序列。

## 4. Links / 链接

- Data / 数据: [DS14](../examples/vitis/data/DS14-ancient-grape-seeds/README.md), [PRJEB94459](https://www.ebi.ac.uk/ena/browser/view/PRJEB94459), [PRJNA489970](https://www.ebi.ac.uk/ena/browser/view/PRJNA489970), [DS01](../examples/vitis/data/DS01-pn40024-references/README.md)
- Code / 代码: [nf-core/eager](https://github.com/nf-core/eager), [GLIMPSE2](https://github.com/odelaneau/GLIMPSE), [COSIGT](https://github.com/davidebolo1993/cosigt), [mixKIN](https://github.com/mskilic/mixKIN), [AM17](../examples/vitis/analyses/AM17-ancient-dna/README.md)
- Reference studies and their figures / 参考研究及其图: Martiniano et al. 2020, [doi:10.1186/s13059-020-02160-7](https://doi.org/10.1186/s13059-020-02160-7) (sequence tube map of linear and graph mapping, vg compared with bwa on simulated ancient DNA, downsampling); Kistler et al. 2020, [doi:10.1073/pnas.2015560117](https://doi.org/10.1073/pnas.2015560117) (genetic affinities and domestication status). Published seed studies: Noraz 2026, [doi:10.1038/s41467-026-70166-z](https://doi.org/10.1038/s41467-026-70166-z); Pérez-Jordà 2026, [doi:10.1016/j.cub.2026.08.039](https://doi.org/10.1016/j.cub.2026.08.039)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: reference bias, linear versus graph.
- Fig. 2: imputation accuracy on downsampled modern samples.
- Fig. 3: matches of seeds to modern cultivars, only if imputation passes the depth threshold.
- If restarted: complex-locus genotypes, ancient–modern kinship, or a time series of diversity and clonal accumulation.
- Deliverables for the feasibility check: read inventory, damage profiles, depth table.
- 可行性检查的交付物：读长清单、损伤图谱、深度表。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Very low coverage / 覆盖度很低 | Set a depth threshold before imputation |
| Raw reads not public / 原始读长未公开 | Confirm accession by accession; stop if reads are missing |
| Repeating published seed descriptions / 重复已发表的种子描述 | Ask the restarted question instead |
| Small graph gain / 图方法提升很小 | Report the gain; do not assume it |

**Failure criteria / 失败判据.** If raw reads are not public, the seed cannot enter the analysis. If downsampled accuracy is below the preregistered threshold, do not impute the seeds. The project is not restarted by this handbook.
如果原始读长未公开，该种子不能进入分析。如果降采样准确度低于预注册阈值，不要对种子做 imputation。本手册不重新启动该课题。
