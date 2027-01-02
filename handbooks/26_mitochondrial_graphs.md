# Handbook 26 · Mitochondrial assembly-graph complexity
# 操作手册 26 · 线粒体组装图的复杂性

Project page / 课题页: [README.md](../examples/vitis/projects/26-mitochondrial-genomes/README.md)

**Status / 状态.** Audit class on the project page: `PARTIAL_OVERLAP_REFRAME`. Hou 2025 built pan-mitogenomes and pan-plastomes for 33 accessions and identified NUMTs and NUPTs. If restarted, the updated plan studies only mitochondrial assembly-graph complexity and recombination potential, assembling with Oatk on PRJNA1021789 and PRJNA1219332. The maternal phylogeny option is dropped.
课题页上的审查分类是 `PARTIAL_OVERLAP_REFRAME`。Hou 2025 为 33 份材料构建了泛线粒体基因组和泛质体基因组，并鉴定了 NUMT 和 NUPT。如果重新启动，更新后的计划只研究线粒体组装图的复杂性和重组潜力，用 Oatk 在 PRJNA1021789 和 PRJNA1219332 上组装。母系系统发育这一选项已去掉。

**Status decision (2027-01-02).** Closed. The project stays closed and can restart only after it is reframed.
**状态决定（2027-01-02）。** 已关闭。本课题保持关闭，只有在重新定位之后才能重新启动。

## 1. Question in one sentence / 一句话科学问题

**EN.** If restarted, how complex are mitochondrial assembly graphs across public grape long reads, and what recombination potential do those graphs show?

**中文。** 如果重新启动，公开葡萄长读长中的线粒体组装图有多复杂？这些图显示出怎样的重组潜力？

The older page lists candidate questions, including a catalogue of complete mitochondrial graphs, NUMT and NUPT masks, a maternal phylogeny, and heteroplasmy. The updated plan keeps graph complexity and drops the maternal phylogeny.
旧课题页列出候选问题，包括完整线粒体图目录、NUMT 和 NUPT 掩膜、母系系统发育和异质性。更新后的计划保留图复杂性，去掉母系系统发育。

## 2. Why it can be done now / 为什么现在能做

- **EN.** Long reads are public in [PRJNA1021789](https://www.ebi.ac.uk/ena/browser/view/PRJNA1021789) and [PRJNA1219332](https://www.ebi.ac.uk/ena/browser/view/PRJNA1219332). The PN40024 mitochondrion NC_012119.1 (773,279 bp) is the positive control.
- **EN.** The 33-accession pan-mitogenome covers much of a catalogue, so a restart is limited to assembly-graph complexity and recombination potential.
- **中文。** 长读长在 PRJNA1021789 和 PRJNA1219332 中公开。PN40024 线粒体 NC_012119.1（773,279 bp）是阳性对照。
- **中文。** 33 份材料的泛线粒体基因组已经覆盖了目录的大部分，因此重新启动只限于组装图复杂性和重组潜力。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Start from DS16 and AM01. Day-1 output: `organelle_inventory.tsv`. Which assembly tools install on the compute site stays [待确认].
- **开始第一天之前。** 从 DS16 和 AM01 开始。第一天的输出：`organelle_inventory.tsv`。计算站点上能安装哪些组装工具，仍为 [待确认]。

Do not restart unless the status changes. Week 1 checks whether Oatk runs and whether the positive control is recovered.
除非状态改变，否则不要重新启动。第一周检查 Oatk 能否运行，以及能否恢复阳性对照。

### Day 1 · Inventory / 第 1 天：清单

```bash
mkdir -p ~/vod_work/p26 && cd ~/vod_work/p26
# write the day-1 table as a new file; set -C refuses to replace an existing file
set -C
printf 'record\ttype\tlong_reads_public\tnote\n' > organelle_inventory.tsv
set +C
```

- Inventory public organelle records and long-read sets (DS16, AM01).
- Record which assembly tools install on the compute site [待确认].
- 清点公共细胞器记录和长读长集（DS16、AM01）。记录计算站点上能安装哪些组装工具 [待确认]。

### Day 2 · Positive control / 第 2 天：阳性对照

```bash
# -m is the mitochondrial profile from OatkDB; without it Oatk does not parse the mitochondrion
oatk -k 1001 -c 100 -t 16 -m embryophyta_mito.fam -o pn_oatk pn40024_hifi.fq.gz
```

- Follow the Oatk documentation for the installed version. Assemble PN40024 and compare with NC_012119.1.
- The graph should cover NC_012119.1 at a preregistered identity and coverage.
- 按所装版本的 Oatk 文档操作。组装 PN40024，并与 NC_012119.1 比较。图应在预注册的一致性和覆盖度上覆盖 NC_012119.1。

### Day 3 · Graph complexity / 第 3 天：图复杂性

- For a few further long-read samples, record graph nodes, edges, repeated segments and alternative configurations.
- Do not reduce a graph to one circular sequence before recording alternative paths.
- 对另外几个长读长样本，记录图的节点、边、重复片段和替代构型。在记录替代路径之前，不要把图简化成一条环状序列。

### Day 4 · NUMT and NUPT masks / 第 4 天：NUMT 和 NUPT 掩膜

```bash
minimap2 -cx asm20 pn_t2t.fasta organelle.fa > organelle_vs_nuclear.paf
```

- Align organelle sequences to PN_T2T and build NUMT and NUPT masks with depth and synteny checks (AM06).
- NUMT reads mimic heteroplasmy, so filtering comes first. Heteroplasmy is not a week-1 aim.
- 把细胞器序列比对到 PN_T2T，并结合深度和共线性检查建立 NUMT 和 NUPT 掩膜（AM06）。NUMT 读长会模拟异质性，因此先过滤。异质性不是第一周目标。

### Day 5 · Stop or record / 第 5 天：停止或记录

- If the positive control fails, stop and record the tool and version.
- If restarted later, scale the graph description to other public long-read sets. Do not add a maternal phylogeny.
- 如果阳性对照失败，停止并记录工具和版本。如果以后重新启动，把图的描述扩展到其他公开长读长集。不要加入母系系统发育。

## 4. Links / 链接

- Data / 数据: [DS16](../examples/vitis/data/DS16-vitaceae-assembly-index/README.md), [DS01](../examples/vitis/data/DS01-pn40024-references/README.md), [PRJNA1021789](https://www.ebi.ac.uk/ena/browser/view/PRJNA1021789), [PRJNA1219332](https://www.ebi.ac.uk/ena/browser/view/PRJNA1219332), [NC_012119.1](https://www.ncbi.nlm.nih.gov/nuccore/NC_012119.1)
- Code / 代码: [Oatk](https://github.com/c-zhou/oatk), [AM06](../examples/vitis/analyses/AM06-wga-and-sv/README.md)
- Reference studies and their figures / 参考研究及其图: Wei et al. 2022, [doi:10.1038/s41586-022-05288-7](https://doi.org/10.1038/s41586-022-05288-7) (NUMT detection pipeline, NUMTs by population, NUMT characteristics); Fields et al. 2022, [doi:10.1093/gbe/evac059](https://doi.org/10.1093/gbe/evac059) (NUMT structure and origin); Zou et al. 2025, [doi:10.1186/s13059-025-03717-0](https://doi.org/10.1186/s13059-025-03717-0) (HiFi assembly pipeline, repeats as drivers of structural variation, mitochondrial conformation groups). Overlap: Hou 2025, [doi:10.1111/jipb.13968](https://doi.org/10.1111/jipb.13968). Updated plan: Brown 2026, [doi:10.64898/2026.10.26.761860](https://doi.org/10.64898/2026.10.26.761860); Zhou 2025 Oatk, [doi:10.1186/s13059-025-03676-6](https://doi.org/10.1186/s13059-025-03676-6)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: positive control, public PN40024 long reads against NC_012119.1.
- Table 1: mitochondrial catalogue of graphs, configurations and annotations, if restarted.
- Fig. 2: NUMT and NUPT masks on PN_T2T, as a supporting check.
- The optional maternal phylogeny is dropped. Heteroplasmy is not started before masks.
- Deliverables for the check: inventory, positive-control comparison, graph summary, mask draft.
- 检查的交付物：清单、阳性对照比较、图摘要、掩膜草稿。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Collapsing the graph to one circle / 把图压成一个环 | Keep alternative configurations |
| NUMT reads read as heteroplasmy / 把 NUMT 读长当作异质性 | Filter with NUMT masks first |
| Repeating the 33-accession catalogue / 重复 33 份材料的目录 | Limit a restart to graph complexity |
| Tool not installed / 工具未安装 | Record which tools install [待确认]; do not switch silently |
| Maternal phylogeny / 母系系统发育 | Dropped by the updated plan |

**Failure criteria / 失败判据.** If public PN40024 long reads do not reproduce NC_012119.1, do not scale to other samples. This handbook does not restart the project.
如果公开的 PN40024 长读长不能重现 NC_012119.1，不要扩展到其他样本。本手册不重新启动该课题。
