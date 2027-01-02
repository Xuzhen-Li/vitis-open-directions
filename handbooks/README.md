# Hands-on handbooks · 上手操作手册

English | 中文见下

Each handbook turns one project page into steps a person can start in the first week. The project pages stay the source for scope, gates and status; the handbooks add commands, inputs, outputs, deliverables and failure criteria. No handbook contains results.

Before the first handbook, read [GETTING_STARTED.md](GETTING_STARTED.md) for the environment and for choosing a project. Day-1 inputs, outputs and stuck points are also collected in [FIRST_DAY_COMPANION.md](FIRST_DAY_COMPANION.md). Which day-1 checks were run, and which were only compared with documentation, is recorded in [DAY1_VERIFICATION_20270101.md](DAY1_VERIFICATION_20270101.md).

All 38 projects have a handbook. Contradictions left for review are in [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md). The six handbooks added in the second batch are also listed on [CONTINUED.md](CONTINUED.md).

Every handbook has the same six parts:

1. Question in one sentence
2. Why it can be done now (public data and existing material)
3. First week, step by step (commands or software, with inputs and outputs)
4. Links to public data, code and reference papers, including the figures those papers used
5. Expected figures and deliverables
6. Common pitfalls and failure criteria

**Status on 2027-01-02.** The last column gives the current status: 26 open, 11 closed, 1 paused. 01, 02 and 10 are reopened. 04, 07, 09, 15, 21 and 22 stay closed, and 09 is kept as a teaching example. 06 is closed as scooped. 11, 12, 20 and 26 stay closed and can restart only after they are reframed. 18 stays paused because TRASH could not be installed. 31 is open but partly scooped, and its short-read step compares HipSTR and ConSTRain. The novelty audit of 31–38 is in [the audit record](../examples/vitis/NOVELTY_AUDIT_31_38_20270102.md).

| Project | Handbook | Project page | Status on 2027-01-02 |
|---|---|---|---|
| 01 | [01 · Telomeres and interstitial telomeric repeats across near-complete grape haplotypes](01_telomeres_and_its.md) | [01](../examples/vitis/projects/01-telomere-and-interstitial-telomeric-repeats/README.md) | Reopened |
| 02 | [02 · 45S and 5S rDNA arrays in near-complete grape assemblies](02_rdna_arrays.md) | [02](../examples/vitis/projects/02-rdna-arrays/README.md) | Reopened |
| 03 | [03 · Endogenous florendovirus insertions across grape haplotypes](03_endogenous_florendoviruses.md) | [03](../examples/vitis/projects/03-endogenous-florendoviruses/README.md) | Open |
| 04 | [04 · Virus discovery in public grape sequencing data](04_virus_discovery.md) | [04](../examples/vitis/projects/04-virus-discovery-in-public-data/README.md) | Closed |
| 05 | [05 · Gene presence/absence across grape pangenomes under one pipeline](05_gene_pav_across_pangenomes.md) | [05](../examples/vitis/projects/05-gene-pav-across-pangenomes/README.md) | Open; reframed |
| 06 | [06 · NLR catalogue across grape haplotypes, kept as a methods check](06_pan_nlrome.md) | [06](../examples/vitis/projects/06-vitis-pan-nlrome/README.md) | Closed / scooped |
| 07 | [07 · STS, TPS, CCD and LOX copy number across grape haplotypes](07_metabolic_gene_families.md) | [07](../examples/vitis/projects/07-metabolic-gene-families/README.md) | Closed |
| 08 | [08 · A harmonised identity table for public grape resequencing panels](08_harmonised_sample_panel.md) | [08](../examples/vitis/projects/08-harmonised-sample-panel/README.md) | Open |
| 09 | [09 · Berry colour locus on a graph, kept as a teaching example](09_berry_colour_locus_graph.md) | [09](../examples/vitis/projects/09-berry-colour-locus-graph/README.md) | Closed; teaching example |
| 10 | [10 · Ancestral recombination graphs as relative time and structure](10_arg_relative_time.md) | [10](../examples/vitis/projects/10-arg-domestication-timing/README.md) | Reopened |
| 11 | [11 · Sequence-to-function models as a shared scoring module](11_sequence_to_function.md) | [11](../examples/vitis/projects/11-sequence-to-function-models/README.md) | Closed; restart only after reframing |
| 12 | [12 · Convergent domestication across crops, archived](12_convergent_domestication.md) | [12](../examples/vitis/projects/12-convergent-domestication-cross-crop/README.md) | Closed; restart only after reframing |
| 13 | [13 · Somatic mutation spectra across grape cultivars](13_somatic_mutation_spectra.md) | [13](../examples/vitis/projects/13-somatic-mutation-spectra-across-cultivars/README.md) | Open; reframed |
| 14 | [14 · TE insertion polymorphisms in cultivated grape from graph genotyping](14_te_insertion_polymorphisms.md) | [14](../examples/vitis/projects/14-te-insertion-polymorphisms-cultivated/README.md) | Open; reframed |
| 15 | [15 · Introgressed segments and structural variants, archived](15_graph_introgression.md) | [15](../examples/vitis/projects/15-graph-introgression/README.md) | Closed |
| 16 | [16 · Inherited and clonally acquired hemizygous structural variants](16_graph_sv_load.md) | [16](../examples/vitis/projects/16-graph-sv-load/README.md) | Open; reframed |
| 17 | [17 · Large inversions: discovery in assemblies, population genotyping and suppressed recombination](17_large_inversions.md) | [17](../examples/vitis/projects/17-large-inversions-in-populations/README.md) | Open; reframed |
| 18 | [18 · Centromeric satellite mutation dynamics](18_centromere_satellites.md) | [18](../examples/vitis/projects/18-vitis-muscadinia-centromeres/README.md) | Paused |
| 19 | [19 · Cross-species allele-specific expression in interspecific hybrids](19_cross_species_ase.md) | [19](../examples/vitis/projects/19-public-rnaseq-on-t2t/README.md) | Open; reframed |
| 20 | [20 · Ancient grape seeds: complex loci, kinship and a time series](20_ancient_seeds.md) | [20](../examples/vitis/projects/20-ancient-seeds-on-graph/README.md) | Closed; restart only after reframing |
| 21 | [21 · Inventory of public grape GWAS data, archived](21_gwas_inventory.md) | [21](../examples/vitis/projects/21-gwas-meta-and-cross-ancestry-prediction/README.md) | Closed |
| 22 | [22 · Population-level origins of hermaphrodite haplotypes, parked](22_sex_region.md) | [22](../examples/vitis/projects/22-sex-region-population-level/README.md) | Closed |
| 23 | [23 · Parentage checks on public grape whole-genome records](23_family_parentage.md) | [23](../examples/vitis/projects/23-family-parentage/README.md) | Open |
| 24 | [24 · Population LD recombination maps on PN_T2T](24_recombination_maps.md) | [24](../examples/vitis/projects/24-recombination-maps/README.md) | Open |
| 25 | [25 · TE annotation methods benchmarked on grape](25_te_annotation_methods.md) | [25](../examples/vitis/projects/25-te-annotation-methods/README.md) | Open; reframed |
| 26 | [26 · Mitochondrial assembly-graph complexity](26_mitochondrial_graphs.md) | [26](../examples/vitis/projects/26-mitochondrial-genomes/README.md) | Closed; restart only after reframing |
| 27 | [27 · Model-based analysis of TEs and tandem repeats across Vitaceae reference genomes](27_model_based_te_and_tandem_repeats.md) | [27](../examples/vitis/projects/27-model-based-te-and-tandem-repeats/README.md) | Open; reframed |
| 28 | [28 · Inclusion rules and versioned panels for public high-quality Vitaceae genomes](28_hq_genome_inclusion_panels.md) | [28](../examples/vitis/projects/28-hq-genome-inclusion-panels/README.md) | Open |
| 29 | [29 · Concordance of republished assemblies of the same grape genotype](29_assembly_republish_concordance.md) | [29](../examples/vitis/projects/29-assembly-republish-concordance/README.md) | Open |
| 30 | [30 · Haplotype structure of known resistance loci in chromosome-level grape hybrid rootstocks](30_rootstock_resistance_haplotypes.md) | [30](../examples/vitis/projects/30-rootstock-resistance-haplotypes/README.md) | Open; reframed |
| 31 | [31 · Genome-wide short tandem repeat variation in grapevine](31_vitis_str_variation.md) | [31](../examples/vitis/projects/31-vitis-str-variation/README.md) | Open; partly scooped |
| 32 | [32 · De novo gene birth and turnover across the genus Vitis](32_vitis_de_novo_genes.md) | [32](../examples/vitis/projects/32-vitis-de-novo-genes/README.md) | Open |
| 33 | [33 · Cell-type-resolved evolutionary constraint in grapevine](33_vitis_celltype_constraint.md) | [33](../examples/vitis/projects/33-vitis-celltype-constraint/README.md) | Open |
| 34 | [34 · Sequence-resolved copy-number haplotypes of duplicated grape genes](34_vitis_paralog_resolved_cnv.md) | [34](../examples/vitis/projects/34-vitis-paralog-resolved-cnv/README.md) | Open |
| 35 | [35 · Allelic and ectopic gene conversion in grapevine genomes](35_vitis_gene_conversion.md) | [35](../examples/vitis/projects/35-vitis-gene-conversion/README.md) | Open |
| 36 | [36 · Context-dependent mutation spectra and methylation-associated mutagenesis in grapevine](36_vitis_mutation_spectra.md) | [36](../examples/vitis/projects/36-vitis-mutation-spectra/README.md) | Open |
| 37 | [37 · Protein-structure-aware constraint on coding variation in grapevine](37_vitis_structural_constraint.md) | [37](../examples/vitis/projects/37-vitis-structural-constraint/README.md) | Open |
| 38 | [38 · Retention and domestication of ancient triplication-derived genes across Vitaceae](38_vitaceae_paleologs.md) | [38](../examples/vitis/projects/38-vitaceae-paleologs/README.md) | Open |

## Shared rules

- Work in a new directory outside this repository. Write each output as a new file.
- Use the three population panels of project 08. Do not merge the MAF-filtered PRJEB123002 call set with re-called WGS data.
- Lock thresholds and analysis choices in the preregistration before looking at pilot results.
- Commands are starting points checked against tool documentation where possible; check the help of the installed version before a full run.
- Reference [GCF_030704535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030704535.1/) (PN_T2T) unless a handbook says otherwise.


## Coverage

Projects 01–38 all have handbooks.

---

# 上手操作手册

每份手册把一个课题页写成第一周就能开工的步骤。课题范围、门槛和状态仍以课题页为准；手册补充命令、输入、输出、交付物和失败判据。手册不含任何结果。

读第一份手册之前，先看 [GETTING_STARTED.md](GETTING_STARTED.md)，了解环境和如何选择课题。第一天的输入、输出和容易卡住的地方也汇总在 [FIRST_DAY_COMPANION.md](FIRST_DAY_COMPANION.md)。哪些第一天检查实际运行过、哪些只与文档核对过，记录在 [DAY1_VERIFICATION_20270101.md](DAY1_VERIFICATION_20270101.md)。

38 个课题都有手册。留给复核的矛盾列在 [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md)。第二批加入的六份手册也列在 [CONTINUED.md](CONTINUED.md)。

每份手册都有相同的六个部分：

1. 一句话科学问题
2. 为什么现在能做（公开数据和已有材料）
3. 第一周逐步操作（命令级或软件级，写明输入和输出）
4. 公开数据、代码和参考论文链接，包括这些论文用过的图
5. 预期图表与交付物
6. 常见坑与失败判据

**2027-01-02 状态。** 最后一列是当前状态：开放 26 个，关闭 11 个，暂停 1 个。01、02、10 重新开放。04、07、09、15、21、22 保持关闭，09 作为教学示例保留。06 因已被抢先而关闭。11、12、20、26 保持关闭，只有在重新定位之后才能重新启动。18 因 TRASH 未能安装而保持暂停。31 开放但部分已被抢先，其短读长步骤比较 HipSTR 和 ConSTRain。31–38 的新颖性审查见[审查记录](../examples/vitis/NOVELTY_AUDIT_31_38_20270102.md)。

| 课题 | 手册 | 课题页 | 2027-01-02 状态 |
|---|---|---|---|
| 01 | [01 · 近完整葡萄单倍型的端粒与间质端粒重复](01_telomeres_and_its.md) | [01](../examples/vitis/projects/01-telomere-and-interstitial-telomeric-repeats/README.md) | 已重新开放 |
| 02 | [02 · 近完整葡萄组装中的 45S 和 5S rDNA 阵列](02_rdna_arrays.md) | [02](../examples/vitis/projects/02-rdna-arrays/README.md) | 已重新开放 |
| 03 | [03 · 葡萄单倍型中的内源 florendovirus 插入](03_endogenous_florendoviruses.md) | [03](../examples/vitis/projects/03-endogenous-florendoviruses/README.md) | 开放 |
| 04 | [04 · 在公开葡萄测序数据中发现病毒](04_virus_discovery.md) | [04](../examples/vitis/projects/04-virus-discovery-in-public-data/README.md) | 已关闭 |
| 05 | [05 · 统一流程下的葡萄基因有/无：哪些是真的](05_gene_pav_across_pangenomes.md) | [05](../examples/vitis/projects/05-gene-pav-across-pangenomes/README.md) | 开放；已重新定位 |
| 06 | [06 · 葡萄单倍型的 NLR 目录：保留为方法核对](06_pan_nlrome.md) | [06](../examples/vitis/projects/06-vitis-pan-nlrome/README.md) | 已关闭 / 已被抢先 |
| 07 | [07 · 葡萄单倍型中 STS、TPS、CCD 和 LOX 的拷贝数](07_metabolic_gene_families.md) | [07](../examples/vitis/projects/07-metabolic-gene-families/README.md) | 已关闭 |
| 08 | [08 · 公开葡萄重测序群体的统一样本身份表](08_harmonised_sample_panel.md) | [08](../examples/vitis/projects/08-harmonised-sample-panel/README.md) | 开放 |
| 09 | [09 · 图上的浆果颜色位点：保留为教学示例](09_berry_colour_locus_graph.md) | [09](../examples/vitis/projects/09-berry-colour-locus-graph/README.md) | 已关闭；教学示例 |
| 10 | [10 · 用祖先重组图描述相对时间和结构](10_arg_relative_time.md) | [10](../examples/vitis/projects/10-arg-domestication-timing/README.md) | 已重新开放 |
| 11 | [11 · 序列到功能模型：作为共用打分模块](11_sequence_to_function.md) | [11](../examples/vitis/projects/11-sequence-to-function-models/README.md) | 已关闭；重新定位后才能重启 |
| 12 | [12 · 跨作物的趋同驯化：已归档](12_convergent_domestication.md) | [12](../examples/vitis/projects/12-convergent-domestication-cross-crop/README.md) | 已关闭；重新定位后才能重启 |
| 13 | [13 · 跨品种体细胞突变谱（有日期时估速率上限）](13_somatic_mutation_spectra.md) | [13](../examples/vitis/projects/13-somatic-mutation-spectra-across-cultivars/README.md) | 开放；已重新定位 |
| 14 | [14 · 栽培葡萄的图泛基因组 TE 插入多态（含 solo-LTR）](14_te_insertion_polymorphisms.md) | [14](../examples/vitis/projects/14-te-insertion-polymorphisms-cultivated/README.md) | 开放；已重新定位 |
| 15 | [15 · 渗入片段与结构变异：已归档](15_graph_introgression.md) | [15](../examples/vitis/projects/15-graph-introgression/README.md) | 已关闭 |
| 16 | [16 · 遗传的与克隆中获得的半合子结构变异](16_graph_sv_load.md) | [16](../examples/vitis/projects/16-graph-sv-load/README.md) | 开放；已重新定位 |
| 17 | [17 · 大倒位：组装发现、群体分型与重组抑制](17_large_inversions.md) | [17](../examples/vitis/projects/17-large-inversions-in-populations/README.md) | 开放；已重新定位 |
| 18 | [18 · 着丝粒卫星的突变动态](18_centromere_satellites.md) | [18](../examples/vitis/projects/18-vitis-muscadinia-centromeres/README.md) | 暂停 |
| 19 | [19 · 种间杂种中的跨物种等位基因特异表达](19_cross_species_ase.md) | [19](../examples/vitis/projects/19-public-rnaseq-on-t2t/README.md) | 开放；已重新定位 |
| 20 | [20 · 古代葡萄种子：复杂位点、亲缘关系和时间序列](20_ancient_seeds.md) | [20](../examples/vitis/projects/20-ancient-seeds-on-graph/README.md) | 已关闭；重新定位后才能重启 |
| 21 | [21 · 公开葡萄 GWAS 数据清单：已归档](21_gwas_inventory.md) | [21](../examples/vitis/projects/21-gwas-meta-and-cross-ancestry-prediction/README.md) | 已关闭 |
| 22 | [22 · 两性花单倍型的群体水平起源：暂停等待](22_sex_region.md) | [22](../examples/vitis/projects/22-sex-region-population-level/README.md) | 已关闭 |
| 23 | [23 · 公开葡萄全基因组记录的亲本关系核查](23_family_parentage.md) | [23](../examples/vitis/projects/23-family-parentage/README.md) | 开放 |
| 24 | [24 · PN_T2T 上的群体 LD 重组图谱](24_recombination_maps.md) | [24](../examples/vitis/projects/24-recombination-maps/README.md) | 开放 |
| 25 | [25 · 在葡萄上比较转座元件注释方法](25_te_annotation_methods.md) | [25](../examples/vitis/projects/25-te-annotation-methods/README.md) | 开放；已重新定位 |
| 26 | [26 · 线粒体组装图的复杂性](26_mitochondrial_graphs.md) | [26](../examples/vitis/projects/26-mitochondrial-genomes/README.md) | 已关闭；重新定位后才能重启 |
| 27 | [27 · 基于模型的葡萄科参考基因组转座元件与串联重复序列分析](27_model_based_te_and_tandem_repeats.md) | [27](../examples/vitis/projects/27-model-based-te-and-tandem-repeats/README.md) | 开放；已重新定位 |
| 28 | [28 · 葡萄科公开高质量基因组的纳入标准与版本化面板](28_hq_genome_inclusion_panels.md) | [28](../examples/vitis/projects/28-hq-genome-inclusion-panels/README.md) | 开放 |
| 29 | [29 · 同一葡萄基因型重复发布组装之间的一致性](29_assembly_republish_concordance.md) | [29](../examples/vitis/projects/29-assembly-republish-concordance/README.md) | 开放 |
| 30 | [30 · 染色体级葡萄杂交砧木中已知抗性位点的单倍型结构](30_rootstock_resistance_haplotypes.md) | [30](../examples/vitis/projects/30-rootstock-resistance-haplotypes/README.md) | 开放；已重新定位 |
| 31 | [31 · 葡萄全基因组短串联重复（STR）变异](31_vitis_str_variation.md) | [31](../examples/vitis/projects/31-vitis-str-variation/README.md) | 开放；部分已被抢先 |
| 32 | [32 · 葡萄属从头起源基因的产生与周转](32_vitis_de_novo_genes.md) | [32](../examples/vitis/projects/32-vitis-de-novo-genes/README.md) | 开放 |
| 33 | [33 · 葡萄细胞类型分辨的演化约束](33_vitis_celltype_constraint.md) | [33](../examples/vitis/projects/33-vitis-celltype-constraint/README.md) | 开放 |
| 34 | [34 · 葡萄重复基因的序列分辨拷贝数单倍型](34_vitis_paralog_resolved_cnv.md) | [34](../examples/vitis/projects/34-vitis-paralog-resolved-cnv/README.md) | 开放 |
| 35 | [35 · 葡萄基因组中的等位与异位基因转换](35_vitis_gene_conversion.md) | [35](../examples/vitis/projects/35-vitis-gene-conversion/README.md) | 开放 |
| 36 | [36 · 葡萄序列背景依赖的突变谱与甲基化相关突变](36_vitis_mutation_spectra.md) | [36](../examples/vitis/projects/36-vitis-mutation-spectra/README.md) | 开放 |
| 37 | [37 · 基于蛋白质结构的葡萄编码变异约束](37_vitis_structural_constraint.md) | [37](../examples/vitis/projects/37-vitis-structural-constraint/README.md) | 开放 |
| 38 | [38 · 葡萄科古三倍化来源基因的保留与驯化](38_vitaceae_paleologs.md) | [38](../examples/vitis/projects/38-vitaceae-paleologs/README.md) | 开放 |

## 共用规则

- 在本仓库之外新建工作目录，每个输出都写成新文件。
- 使用课题 08 的三个群体面板。不要把按 MAF 过滤的 PRJEB123002 分型集与重新分型的 WGS 数据合并。
- 看试点结果之前，在预注册中锁定阈值和分析选择。
- 命令是起点，已尽量对照工具文档核对；全量运行前先查看所装版本的帮助。
- 除手册另有说明外，参考基因组用 [GCF_030704535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030704535.1/)（PN_T2T）。


## 覆盖情况

课题 01–38 都有手册。
