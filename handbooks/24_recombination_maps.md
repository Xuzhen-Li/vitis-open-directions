# Handbook 24 · Population LD recombination maps on PN_T2T
# 操作手册 24 · PN_T2T 上的群体 LD 重组图谱

Project page / 课题页: [README.md](../examples/vitis/projects/24-recombination-maps/README.md) · Package with / 与之组成一套: [handbook 23](23_family_parentage.md) · Feeds / 供给: [handbook 35](35_vitis_gene_conversion.md)

## 1. Question in one sentence / 一句话科学问题

**EN.** What does the fine-scale LD-based recombination landscape look like on PN_T2T in wild and cultivated grape groups, and how does it compare with published genetic maps?

**中文。** 在野生和栽培葡萄群体中，PN_T2T 上基于 LD 的精细重组景观是什么样？它与已发表的遗传图谱如何比较？

## 2. Why it can be done now / 为什么现在能做

- **EN.** Audit class on the project page: `OPEN` for a population LD map. No 2025–2026 population-level LD recombination map of grapevine was found. A limited search is not proof, so do not present the result as the first such map. An earlier 2019 study of recombination in an interspecific hybrid exists (Delame 2019; DOI not rechecked [to confirm]).
- **EN.** The updated plan estimates LD recombination with pyrho and pedigree recombination from families verified in project 23. The output feeds project 35.
- **中文。** 课题页把本课题的群体 LD 图谱标为 `OPEN`。没有发现 2025–2026 年葡萄群体水平的 LD 重组图谱。有限的检索不能证明没有，因此不要把结果写成第一张这样的图谱。2019 年有一项种间杂种重组研究（Delame 2019；DOI 未再核对 [to confirm]）。
- **中文。** 更新后的计划用 pyrho 估计 LD 重组，并用课题 23 核实的家系估计谱系重组。输出供给课题 35。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Inputs: clone-free, unrelated sample sets from projects 08 and 23. Day-1 output: `group_lists.tsv`. Use `panel_unrelated_2nd` when unrelated samples are required. Relate versus SMC++, and the published maps, stay [待确认].
- **开始第一天之前。** 输入是课题 08 和 23 中无克隆、无亲缘的样本集。第一天的输出：`group_lists.tsv`。需要无亲缘样本时使用 `panel_unrelated_2nd`。Relate 与 SMC++ 的选择，以及已发表图谱，仍为 [待确认]。

### Day 1 · Group lists / 第 1 天：群体清单

```bash
mkdir -p ~/vod_work/p24 && cd ~/vod_work/p24
# write the day-1 table as a new file; set -C refuses to replace an existing file
set -C
printf 'group\tsample\tpanel\n' > group_lists.tsv
set +C
```

- Take clone-free, unrelated sample sets per group from projects 08 and 23.
- Use `panel_unrelated_2nd` where the analysis needs unrelated samples. Do not merge the MAF-filtered PRJEB123002 call set with re-called WGS data.
- 从课题 08 和 23 取得每个群体中无克隆、无亲缘的样本集。分析需要无亲缘样本时使用 `panel_unrelated_2nd`。不要把按 MAF 过滤的 PRJEB123002 分型集与重新分型的 WGS 数据合并。

### Day 2 · Phase and mask / 第 2 天：定相与掩膜

```bash
SHAPEIT5_phase_common --input group.bcf --output group_phased.bcf --thread 16
```

- Phase on PN_T2T. Mask centromeres and low-mappability repeats (AM26).
- 在 PN_T2T 上定相。掩膜着丝粒和低可比对重复（AM26）。

### Day 3 · Demography / 第 3 天：群体历史

- Estimate population-size history per group. The tool is [待确认: Relate or SMC++].
- Bottlenecks, structure and clonal propagation distort LD-based estimates, so simulations must use each group's demography.
- 估计每个群体的群体大小历史。工具为 [待确认: Relate or SMC++]。瓶颈、群体结构和无性繁殖会扭曲基于 LD 的估计，因此模拟必须使用每个群体自己的群体历史。

### Day 4 · Simulation check / 第 4 天：模拟检查

```bash
# simulate under each inferred demography, then test whether pyrho recovers rho
```

- Simulate under each demography and test estimability before estimating maps on real data.
- 在每个群体历史下模拟，并在真实数据上估计图谱之前检验可估计性。

### Day 5 · Maps and comparison / 第 5 天：图谱与比较

```bash
pyrho optimize --vcffile group_phased.vcf --tablefile lookup_table.hdf5 --windowsize 50 --blockpenalty 50 --outfile group_rho.tsv
```

- Estimate rho_LD per group and window. Follow the installed pyrho documentation for lookup tables.
- Interpolate published maps and compare descriptively. Which published maps can be interpolated is [待确认].
- Compare pedigree recombination from project 23 families with the LD map.
- A gap in structural-variant regions may be a detection gap, not a cold spot.
- 按群体和窗口估计 rho_LD。查找表按所装 pyrho 文档。插值已发表图谱并做描述性比较。哪些已发表图谱可以插值为 [待确认]。把课题 23 家系的谱系重组与 LD 图谱比较。结构变异区域的空白可能是检测缺口，而不是冷点。

## 4. Links / 链接

- Data / 数据: panels from [handbook 08](08_harmonised_sample_panel.md), families from [handbook 23](23_family_parentage.md), [DS01](../examples/vitis/data/DS01-pn40024-references/README.md)
- Code / 代码: [pyrho](https://github.com/popgenmethods/pyrho), [SHAPEIT5](https://github.com/odelaneau/shapeit5), [AM26](../examples/vitis/analyses/AM26-phasing-polarisation-recombination/README.md)
- Reference studies and their figures / 参考研究及其图: Brazier and Glémin 2024, [doi:10.1093/molbev/msae183](https://doi.org/10.1093/molbev/msae183) (recombination concentrated in hotspots, rates around and within genes); Dreissig et al. 2019, wild barley, [doi:10.1093/molbev/msz141](https://doi.org/10.1093/molbev/msz141) (sampling, landscapes of wild barley and landraces, population recombination rate). Updated plan: Triay 2026, [doi:10.64898/2026.12.14.774011](https://doi.org/10.64898/2026.12.14.774011)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: simulation check that rho_LD is estimable at the planned sample sizes.
- Fig. 2: rho_LD landscapes per group.
- Fig. 3: comparison with published maps.
- Fig. 4: group differences beyond what demography explains.
- Deliverables: group lists, phased VCFs, demography inputs, simulation check, rho tables, pedigree-map comparison.
- 交付物：群体清单、定相 VCF、群体历史输入、模拟检查、rho 表、谱系图谱比较。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Demography distorting LD / 群体历史扭曲 LD | Simulate under each group's demography |
| Clones and relatives / 克隆和亲属 | Use clone-free, unrelated sets |
| SV gaps read as cold spots / 把 SV 区域空白当作冷点 | Check whether the gap is a detection gap |
| Claiming the first map / 声称第一张图谱 | A limited search is not proof |
| Published map interpolation / 已发表图谱插值 | Mark unresolved maps [待确认] |

**Failure criteria / 失败判据.** If simulations under the inferred demography do not recover rho at the planned sample size, do not interpret real landscapes. If project 23 families are not verified, the pedigree cross-check waits.
如果在推断的群体历史下，模拟不能在计划样本量上恢复 rho，不要解释真实景观。如果课题 23 的家系尚未核实，谱系交叉检查就等待。
