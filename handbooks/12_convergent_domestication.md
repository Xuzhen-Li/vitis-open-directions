# Handbook 12 · Convergent domestication across crops, archived
# 操作手册 12 · 跨作物的趋同驯化：已归档

Project page / 课题页: [README.md](../examples/vitis/projects/12-convergent-domestication-cross-crop/README.md) · Paleopolyploid part moved to / 古多倍化基因部分移至: [handbook 38](38_vitaceae_paleologs.md)

**Status / 状态.** Audit class on the project page: `PARTIAL_OVERLAP_REFRAME`. The updated plan says: leave archived. The paleopolyploid-gene part of the cross-crop comparison is taken up by project 38.
课题页上的审查分类是 `PARTIAL_OVERLAP_REFRAME`。更新后的计划写明保持归档。跨作物比较中的古多倍化基因部分由课题 38 承接。

**Status decision (2027-01-02).** Closed. The project stays closed and can restart only after it is reframed.
**状态决定（2027-01-02）。** 已关闭。本课题保持关闭，只有在重新定位之后才能重新启动。

## 1. Question in one sentence / 一句话科学问题

**EN.** Do grape and other crops share selected genes or pathways more often than expected under a matched null?

**中文。** 在匹配的零假设下，葡萄与其他作物共享的受选择基因或通路是否多于预期？

## 2. Why it can be done now / 为什么现在能做

- **EN.** Public crop population genomes are indexed in DS21, and orthogroups can be built across crops. Which crops and accessions to use is [待确认].
- **EN.** Later work already covers related questions inside *Vitis*: Wang 2026 analysed parallel adaptation across 48 *Vitis* species. The cross-crop paleopolyploid comparison continues in project 38, so this project stays archived.
- **中文。** DS21 收录了公开的作物群体基因组，可以跨作物构建直系同源群。使用哪些作物和材料为 [待确认]。
- **中文。** 后续工作已在 *Vitis* 内部覆盖相关问题：Wang 2026 分析了 48 个 *Vitis* 物种的平行适应。跨作物的古多倍化比较在课题 38 继续，因此本课题保持归档。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Start from [DS21](../examples/vitis/data/DS21-other-crop-population-genomes/README.md). Day-1 output: `crop_table.tsv` with crop, panel, reference and domestication label. Accessions that are not fixed stay [待确认].
- **开始第一天之前。** 从 [DS21](../examples/vitis/data/DS21-other-crop-population-genomes/README.md) 开始。第一天的输出：`crop_table.tsv`，包含作物、群体、参考基因组和驯化标签。尚未固定的登录号保持 [待确认]。

Do not start a new cross-crop scan. If the archived plan is checked, use these steps only to see what project 38 still needs.
不要启动新的跨作物扫描。如果核对归档计划，只用这些步骤看课题 38 还需要什么。

### Day 1 · Crop table / 第 1 天：作物表

```bash
mkdir -p ~/vod_work/p12 && cd ~/vod_work/p12
# write the day-1 table as a new file; set -C refuses to replace an existing file
set -C
printf 'crop\tpanel\treference\tdomestication_label\taccession_status\n' > crop_table.tsv
set +C
```

- Confirm crops, panels, references and domestication labels from DS21. Record [待确认] where the accession is not fixed.
- 从 DS21 确认作物、群体、参考基因组和驯化标签。登录号未固定的地方记为 [待确认]。

### Day 2 · Same variant calling / 第 2 天：相同的变异检测

- Call variants the same way for each crop (AM03). Different pipelines would change scan power.
- 每个作物用相同方式检测变异（AM03）。流程不同会改变扫描功效。

### Day 3 · Same scans / 第 3 天：相同的扫描

- Run the same scans for each crop (diversity ratio, FST, XP-CLR or equivalent) with fixed windows (AM11).
- Downsample to equal sample sizes, because different sample sizes change scan power.
- 每个作物用固定窗口做相同扫描（多样性比、FST、XP-CLR 或同类方法）（AM11）。降采样到相同样本量，因为样本量不同会改变扫描功效。

### Day 4 · Orthogroups / 第 4 天：直系同源群

```bash
orthofinder -f proteomes/ -t 16
```

- Handle one-to-many orthology explicitly. Lineage-specific duplications make orthology one-to-many.
- 明确处理一对多的直系同源关系。谱系特异的重复会使直系同源成为一对多。

### Day 5 · Matched null / 第 5 天：匹配的零假设

- Build the null from matched gene bins (length, diversity, orthology class).
- Test gene and pathway overlap, and repeat with two orthology definitions.
- A dedicated literature search beyond the grape literature base has not been done [待确认].
- 用匹配的基因分组（长度、多样性、直系同源类别）构建零假设。检验基因和通路重叠，并用两种直系同源定义重复。葡萄文献库之外的专门文献检索尚未完成 [待确认]。

## 4. Links / 链接

- Data / 数据: [DS21](../examples/vitis/data/DS21-other-crop-population-genomes/README.md), grape panels from [handbook 08](08_harmonised_sample_panel.md)
- Code / 代码: [OrthoFinder](https://github.com/davidemms/OrthoFinder), [AM11](../examples/vitis/analyses/AM11-diversity-and-selection/README.md), [AM23](../examples/vitis/analyses/AM23-cross-crop-convergence/README.md)
- Reference studies and their figures / 参考研究及其图: Sow et al. 2025, Triticeae, [doi:10.1038/s41477-025-02128-0](https://doi.org/10.1038/s41477-025-02128-0) (palaeohistory, diversity structure, orthoSweeps between wheat and barley); Alberto et al. 2018, [doi:10.1038/s41467-018-03206-y](https://doi.org/10.1038/s41467-018-03206-y) (sampling, genome-wide maps of selected regions, a shared region in detail). Related: Wang 2026, [doi:10.1073/pnas.2607754123](https://doi.org/10.1073/pnas.2607754123)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: gene-level overlap versus the matched null.
- Fig. 2: pathway-level overlap.
- Fig. 3: sensitivity to orthology definition.
- Deliverables if the plan is checked: crop table, orthology table, null distributions. The paleopolyploid deliverable belongs to project 38.
- 若核对计划，交付物为：作物表、直系同源表、零假设分布。古多倍化相关交付物属于课题 38。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| One-to-many orthology / 一对多直系同源 | Handle explicitly; test two definitions |
| Unequal sample sizes / 样本量不等 | Downsample to equal sizes |
| Unmatched null / 未匹配的零假设 | Match bins on length, diversity and orthology class |
| Restarting an archived comparison / 重新启动已归档的比较 | Leave archived; continue paleopolyploid genes in project 38 |

**Failure criteria / 失败判据.** The project stays archived. If a check is made, an overlap that does not exceed the matched null is a valid negative result, and unresolved crop accessions stop the scan.
本课题保持归档。如果做核对，重叠不超过匹配零假设是有效的阴性结果；作物登录号未确定时停止扫描。
