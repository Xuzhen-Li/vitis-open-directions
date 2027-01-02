# Handbook 15 · Introgressed segments and structural variants, archived
# 操作手册 15 · 渗入片段与结构变异：已归档

Project page / 课题页: [README.md](../examples/vitis/projects/15-graph-introgression/README.md) · Hybrid-rootstock part moved to / 杂交砧木部分移至: [handbook 30](30_rootstock_resistance_haplotypes.md)

**Status / 状态.** Audit class on the project page: `SCOOPED_OR_CROWDED`. Wang 2026 estimates that about 14% of the genome on average comes from introgression across 639 accessions of 48 *Vitis* species, and Guo 2025 already did a haplotype-aware hybridisation history. The updated plan says: leave archived. The hybrid-rootstock haplotype part moves to project 30.
课题页上的审查分类是 `SCOOPED_OR_CROWDED`。Wang 2026 估计，在 48 个 *Vitis* 物种的 639 份材料中，平均约 14% 的基因组来自渗入；Guo 2025 已经做了单倍型分辨的杂交历史。更新后的计划写明保持归档。杂交砧木单倍型部分移到课题 30。

**Status decision (2027-01-02).** Closed. The project stays closed. The steps below are kept as a record.
**状态决定（2027-01-02）。** 已关闭。本课题保持关闭。下面的步骤作为记录保留。

## 1. Question in one sentence / 一句话科学问题

**EN.** Which introgressed segments carry structural variants that SNP-based maps miss, and how are donor species arranged along the genomes of hybrid cultivars and rootstocks?

**中文。** 哪些渗入片段携带了基于 SNP 的图谱会漏掉的结构变异？供体物种在杂交品种和砧木的基因组上如何排列？

## 2. Why it can be done now / 为什么现在能做

- **EN.** Public panels and graph SV genotypes make SV tracts comparable with SNP tracts, but the genome-wide introgression fraction and haplotype-aware hybridisation history are already published.
- **EN.** Resistance haplotypes of hybrid rootstocks are continued in project 30.
- **中文。** 公开群体和图 SV 分型使 SV 片段可以与 SNP 片段比较，但全基因组渗入比例和单倍型分辨的杂交历史已经发表。
- **中文。** 杂交砧木的抗性单倍型在课题 30 继续。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Input: project 08 identity groups. Day-1 output: `sample_sets.tsv` with recipient, donor and outgroup, one sample per identity group.
- **开始第一天之前。** 输入是课题 08 的身份组。第一天的输出：`sample_sets.tsv`，包含受体、供体和外类群，每个身份组一个样本。

Archived. Use these steps only if project 30 needs the older introgression checks.
已归档。只有课题 30 需要旧的渗入检查时才使用这些步骤。

### Day 1 · Sample sets / 第 1 天：样本集

```bash
mkdir -p ~/vod_work/p15 && cd ~/vod_work/p15
# write the day-1 table as a new file; set -C refuses to replace an existing file
set -C
printf 'sample\trole\tidentity_group\n' > sample_sets.tsv
set +C
```

- Define recipients, donors and outgroup, one sample per identity group from project 08.
- 定义受体、供体和外类群，按课题 08 每个身份组取一个样本。

### Day 2 · SNP and SV genotypes / 第 2 天：SNP 和 SV 分型

- Call SNPs (AM03) and graph SV genotypes with PanGenie or vg (AM07).
- Graph SV genotypes in diverged haplotypes are less accurate; record the haplotype divergence.
- 检测 SNP（AM03），并用 PanGenie 或 vg（AM07）做图 SV 分型。分化较大的单倍型中，图 SV 分型准确性较低；记录单倍型分化程度。

### Day 3 · Validate SVs / 第 3 天：验证 SV

- Validate a subset of SVs with long reads or assemblies (AM18).
- 用长读长或组装验证一部分 SV（AM18）。

### Day 4 · Window statistics / 第 4 天：窗口统计

```bash
Dsuite Dtrios dataset.vcf sets.txt
```

- Compute D, f4 and f_dM in windows, and compare with an ILS-only null by simulation (msprime, AM13).
- 在窗口中计算 D、f4 和 f_dM，并与模拟的仅含不完全谱系分选的零假设比较（msprime，AM13）。

### Day 5 · Local ancestry / 第 5 天：局部祖先

- Paint hybrids with RFMix using preregistered donor panels. Donor panels may be incomplete for some species.
- Compare SV and SNP tracts. Hybrid-rootstock haplotypes continue in handbook 30.
- 用预注册的供体面板，以 RFMix 对杂交材料做局部祖先推断。某些物种的供体面板可能不完整。比较 SV 片段和 SNP 片段。杂交砧木单倍型在手册 30 继续。

## 4. Links / 链接

- Data / 数据: [DS10](../examples/vitis/data/DS10-reseq-472-vitis/README.md), [DS04](../examples/vitis/data/DS04-na-vitis-super-pangenome/README.md), [DS19](../examples/vitis/data/DS19-wild-vitis-extra-panels/README.md), panels from [handbook 08](08_harmonised_sample_panel.md)
- Code / 代码: [Dsuite](https://github.com/millanek/Dsuite), [RFMix](https://github.com/slowkoni/rfmix), [PanGenie](https://github.com/eblerjana/pangenie), [AM13](../examples/vitis/analyses/AM13-ancestry-and-introgression/README.md)
- Reference studies and their figures / 参考研究及其图: Meng et al. 2025, [doi:10.1038/s41467-025-60254-x](https://doi.org/10.1038/s41467-025-60254-x) (assembly and genome composition, pangenome, SVs, haplotypes); Liang et al. 2025, [doi:10.1093/molbev/msaf088](https://doi.org/10.1093/molbev/msaf088) (pangenome, SVs, genetic groups, haplotypes). Overlap: Wang 2026, [doi:10.1073/pnas.2607754123](https://doi.org/10.1073/pnas.2607754123); Guo 2025, [doi:10.1038/s41588-025-02111-7](https://doi.org/10.1038/s41588-025-02111-7)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: SV versus SNP introgression tracts.
- Fig. 2: introgressed SVs near genes.
- Fig. 3: painting of hybrid cultivars against recorded pedigrees.
- Deliverables if checked for project 30: sample table, SNP and SV VCFs, validation table, tract calls.
- 若为课题 30 做核对，交付物为：样本表、SNP 和 SV 的 VCF、验证表、片段判定。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Incomplete donor panels / 供体面板不完整 | Mark species without donors; do not assign them |
| Inaccurate graph SVs in diverged haplotypes / 分化单倍型中图 SV 不准 | Validate with long reads or assemblies |
| ILS read as introgression / 把不完全谱系分选当作渗入 | Compare with an ILS-only simulation |
| Restarting a crowded genome-wide survey / 重新启动已拥挤的全基因组调查 | Leave archived; continue rootstock haplotypes in project 30 |

**Failure criteria / 失败判据.** The project stays archived. If a subset is checked for project 30, SV tracts without long-read or assembly support are not interpreted as introgressed SVs.
本课题保持归档。如果为课题 30 核对一部分，没有长读长或组装支持的 SV 片段不解释为渗入 SV。
