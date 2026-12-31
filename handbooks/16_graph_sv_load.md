# Handbook 16 · Inherited and clonally acquired hemizygous structural variants
# 操作手册 16 · 遗传的与克隆中获得的半合子结构变异

Project page / 课题页: [README.md](../examples/vitis/projects/16-graph-sv-load/README.md) · Panels / 面板: [handbook 08](08_harmonised_sample_panel.md)

## 1. Question in one sentence / 一句话科学问题

**EN.** Do hemizygous structural variants that arose between clones sit in different genomic contexts from hemizygous structural variants inherited at the cultivar's sexual origin, and how do inherited hemizygous structural variants relate to recombination and repeat density in cultivated versus wild grapes?

**中文。** 克隆之间产生的半合子结构变异，与品种有性起源时遗传下来的半合子结构变异，是否处在不同的基因组背景中？在栽培与野生葡萄中，遗传的半合子结构变异与重组和重复密度有何关系？

## 2. Why it can be done now / 为什么现在能做

- **EN.** Audit class on the project page: `PARTIAL_OVERLAP_REFRAME`. Related studies compare hemizygous genes across reproduction modes and report structural variants among clones, but the updated plan asks for inherited and clonally acquired SVs to be separated on the same haplotype.
- **EN.** The separation is calibrated on the trio in [PRJNA1244791](https://www.ebi.ac.uk/ena/browser/view/PRJNA1244791) and genotyped with both Varigraph and PanGenie. Clone panels are in DS13. Whether public long-read data from clones are sufficient for the clone-specific class is [待确认].
- **EN.** The updated plan also extends to phase-resolved sheltered load: test repulsion versus coupling phase of deleterious variants on long-read phased haplotypes.
- **中文。** 课题页上的审查分类是 `PARTIAL_OVERLAP_REFRAME`。相关研究比较了不同繁殖方式下的半合子基因，并报告了克隆之间的结构变异，但更新后的计划要求在同一单倍型上区分遗传的和克隆中获得的 SV。
- **中文。** 这一区分用 PRJNA1244791 的三元组校准，并用 Varigraph 和 PanGenie 两种方法分型。克隆面板在 DS13。公开的克隆长读长数据是否足以支持克隆特异类别，为 [待确认]。
- **中文。** 更新后的计划还扩展到相位分辨的庇护负荷：在长读长定相的单倍型上，检验有害变异处于相斥还是相引相位。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Input: project 08 identity groups and clone groups. Day-1 output: `group_lists.tsv`. Clone long reads stay [待确认].
- **开始第一天之前。** 输入是课题 08 的身份组和克隆组。第一天的输出：`group_lists.tsv`。克隆长读长仍为 [待确认]。

### Day 1 · Groups / 第 1 天：分组

```bash
mkdir -p ~/vod_work/p16 && cd ~/vod_work/p16
# write the day-1 table as a new file; set -C refuses to replace an existing file
set -C
printf 'sample\tidentity_group\tclone_group\n' > group_lists.tsv
set +C
```

- Take identity groups and clone groups from project 08.
- 从课题 08 取得身份组和克隆组。

### Day 2 · Graph genotyping / 第 2 天：图分型

- Genotype SVs in short-read panels through the graph with PanGenie and with Varigraph, and compare with linear calls (AM03, AM07).
- Graph genotyping recovers SVs already in the graph. New clone-specific SVs are mostly absent, so the graph component is biased toward old, shared SVs.
- 用 PanGenie 和 Varigraph 通过图对短读长群体做 SV 分型，并与线性分型比较（AM03、AM07）。图分型只能找回图中已有的 SV。新的克隆特异 SV 大多不在图中，因此图这一部分偏向古老、共享的 SV。

### Day 3 · Long-read validation / 第 3 天：长读长验证

- Validate a subset with long reads (AM18). Hemizygous calls from short reads are error-prone.
- 用长读长验证一部分（AM18）。短读长的半合子判定容易出错。

### Day 4 · Inherited versus clonal labels / 第 4 天：遗传与克隆标签

- Call clone-specific SVs from clone long reads or assemblies.
- Use the trio to label variants as inherited or clonally acquired. A variant present in a parent and the offspring is inherited; a variant present in one clone and absent from the parent and sibling clones is a candidate clonal SV, after checking depth.
- 从克隆长读长或组装中检测克隆特异 SV。用三元组把变异标为遗传或克隆中获得。亲本和后代都有的变异为遗传；只在一个克隆中出现、亲本和姊妹克隆中没有的变异，在检查深度后作为候选克隆 SV。

### Day 5 · Context / 第 5 天：背景

- Build window covariates: recombination from published maps, repeats, TE density, centromere distance (AM26, AM10). Recombination proxies from linkage maps are coarse.
- Polarise and score deleterious effects (est-sfs, AM12, AM26), split by zygosity, and fit the models.
- 建立窗口协变量：来自已发表图谱的重组、重复、TE 密度、到 centromere 的距离（AM26、AM10）。连锁图谱给出的重组代理较粗。极化并给有害效应打分（est-sfs，AM12，AM26），按合子状态拆分，再拟合模型。

## 4. Links / 链接

- Data / 数据: [DS13](../examples/vitis/data/DS13-clone-somatic-variation/README.md), [DS18](../examples/vitis/data/DS18-methylome-and-trio/README.md), [DS23](../examples/vitis/data/DS23-hemizygous-multiomics-vitis/README.md), [PRJNA1244791](https://www.ebi.ac.uk/ena/browser/view/PRJNA1244791)
- Code / 代码: [PanGenie](https://github.com/eblerjana/pangenie), [Varigraph](https://github.com/JiaoLab2021/varigraph), [AM07](../examples/vitis/analyses/AM07-graph-build-and-genotype/README.md), [AM18](../examples/vitis/analyses/AM18-long-read-sv/README.md)
- Reference studies and their figures / 参考研究及其图: Wang et al. 2021, [doi:10.1038/s41477-021-00941-x](https://doi.org/10.1038/s41477-021-00941-x) (sampling and mutant phenotypes, relationships, genomic positions of somatic variants, classes of somatic transposon movements); Ríos et al. 2008, [doi:10.1186/1471-2164-9-381](https://doi.org/10.1186/1471-2164-9-381) (gene content and order of a deletion). Related: Peng 2025, [doi:10.1073/pnas.2422487122](https://doi.org/10.1073/pnas.2422487122); Callipo 2026, [doi:10.1186/s13059-026-04184-x](https://doi.org/10.1186/s13059-026-04184-x)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: reference bias, graph versus linear genotyping.
- Fig. 2: inherited versus clone-specific hemizygous SVs.
- Fig. 3: inherited hemizygous SVs, cultivated versus wild.
- Fig. 4: load split by zygosity.
- Deliverables: sample table, SV VCFs from both genotypers, validation table, inherited/clonal labels, covariate table.
- 交付物：样本表、两种分型方法的 SV VCF、验证表、遗传/克隆标签、协变量表。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Short-read hemizygous calls / 短读长半合子判定 | Validate on long reads |
| Graph misses new clone-specific SVs / 图漏掉新的克隆特异 SV | Call clone-specific SVs from clone long reads or assemblies |
| Coarse recombination maps / 重组图谱较粗 | Treat map covariates as coarse; do not over-interpret windows |
| Clone long reads insufficient / 克隆长读长不足 | Mark the clone-specific class [待确认] and do not force labels |

**Failure criteria / 失败判据.** If the trio cannot separate inherited from clonal SVs, do not assign origin labels. If public clone long reads are not sufficient, report the inherited class only and say that the clone-specific class was not testable.
如果三元组不能区分遗传 SV 和克隆 SV，不要赋予起源标签。如果公开的克隆长读长不够，只报告遗传类别，并说明克隆特异类别无法检验。
