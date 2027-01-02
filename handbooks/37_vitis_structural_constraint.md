# Handbook 37 · Protein-structure-aware constraint on coding variation in grapevine
# 操作手册 37 · 基于蛋白质结构的葡萄编码变异约束

Project page / 课题页: [README.md](../examples/vitis/projects/37-vitis-structural-constraint/README.md) · Depends on / 依赖: [handbook 08](08_harmonised_sample_panel.md), [handbook 28](28_hq_genome_inclusion_panels.md)

**Novelty audit (2027-01-02).** Open. Grapevine load studies measure deleterious variants without protein structure. The Nature Communications 2025 study of reproductive systems ([10.1038/s41467-025-56817-7](https://doi.org/10.1038/s41467-025-56817-7)) compares deleterious and structural burdens among crossing, selfing and cloning, and the Vitis arizonica study (New Phytologist 2025, [10.1111/nph.70238](https://doi.org/10.1111/nph.70238)) estimates mutational load across a species range. Neither abstract uses predicted protein structures. A structure-aware study of natural variation exists in yeast and across eukaryotes (bioRxiv 2025, [10.64898/2025.12.19.695599](https://doi.org/10.64898/2025.12.19.695599)). No proteome-wide structural constraint analysis in grapevine was found. Details: [novelty audit](../examples/vitis/NOVELTY_AUDIT_31_38_20270102.md).
**新颖性审查（2027-01-02）。** 开放。葡萄的负荷研究在不使用蛋白质结构的情况下衡量有害变异：Nature Communications 2025 关于繁殖方式的研究（[10.1038/s41467-025-56817-7](https://doi.org/10.1038/s41467-025-56817-7)）比较杂交、自交和无性繁殖下的有害负荷和结构变异负荷，Vitis arizonica 的研究（New Phytologist 2025，[10.1111/nph.70238](https://doi.org/10.1111/nph.70238)）估计物种分布范围内的突变负荷。两篇摘要都没有使用预测的蛋白质结构。基于结构的自然变异研究见于酵母和跨真核生物的比较（bioRxiv 2025，[10.64898/2025.12.19.695599](https://doi.org/10.64898/2025.12.19.695599)）。没有找到葡萄全蛋白质组的结构约束分析。

## 1. Question in one sentence / 一句话科学问题

**EN.** Does outgroup-polarised load at structurally constrained missense sites (R_X/Y) differ between wild and cultivated grape, and do clonal cultivars carry a larger masked (heterozygous) share of that load than realised (homozygous) load?

**中文。** 在结构上受约束的错义位点上，用外类群极化的负荷（R_X/Y）在野生和栽培葡萄之间是否不同？克隆品种中这部分负荷被杂合遮蔽的比例，是否高于纯合暴露的比例？

## 2. Why it can be done now / 为什么现在能做

- **EN.** The PN_T2T proteome [UP001227230](https://www.uniprot.org/proteomes/UP001227230) has 33,207 proteins, of which 2,404 have AlphaFold DB models, so a structure set exists without folding everything.
- **EN.** Population missense variants come from the public resequencing panels through project 08, with wild, sexually bred and clonal groups defined there.
- **EN.** Structural constraint methods and code are public (Jakobson 2025), as are sequence-based scores (SIFT4G) for comparison.
- **中文。** PN_T2T 蛋白质组 UP001227230 有 33,207 个蛋白，其中 2,404 个有 AlphaFold DB 模型，不必全部重新预测就有一套结构。群体错义变异通过课题 08 从公开重测序群体获得，野生、有性杂交和克隆类群也在那里定义。结构约束方法和代码已公开（Jakobson 2025），用于比较的序列评分（SIFT4G）也可获得。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** Day-1 output: `UP001227230.tsv`, then `target_proteins.tsv`. The expected count of rows with an AlphaFold DB cross-reference is about 2,404.
- **开始第一天之前。** 第一天的输出：`UP001227230.tsv`，然后是 `target_proteins.tsv`。带 AlphaFold DB 交叉引用的行数预期约为 2,404。

### Day 1 · Fix the target protein set / 第 1 天：确定目标蛋白集

```bash
mkdir -p ~/vod_work/p37 && cd ~/vod_work/p37
curl -s "https://rest.uniprot.org/uniprotkb/stream?query=proteome:UP001227230&fields=accession,id,protein_name,length,xref_alphafolddb&format=tsv" -o UP001227230.tsv
awk -F'\t' 'NR>1 && $5!=""' UP001227230.tsv | wc -l    # expect about 2,404
```

- Write `target_proteins.tsv`: accession, length, structure source (AFDB or to-fold), mean pLDDT.
- Set the GPU budget before folding; fold only the preregistered target set.
- 写出 `target_proteins.tsv`：登录号、长度、结构来源（AFDB 或待预测）、平均 pLDDT。预测前确定 GPU 预算，只预测预注册的目标集。

### Day 2 · Download AFDB models / 第 2 天：下载 AFDB 模型

```bash
while read acc; do
  curl -s "https://alphafold.ebi.ac.uk/api/prediction/$acc" | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d[0]["pdbUrl"] if d else "")'
done < afdb_accessions.txt > afdb_urls.txt
wget -nc -i afdb_urls.txt
```

### Day 3 · Structural features / 第 3 天：结构特征

```bash
# solvent accessibility per residue
mkdssp model.cif model.dssp
# relative ASA and local packing complexity following the pop-gen-structure code
```

- **Gate G1:** fraction of models with mean pLDDT >= 70 is >= 0.6; otherwise stop.
- 门槛 G1：平均 pLDDT >= 70 的模型比例 >= 0.6，否则停止。

### Day 4 · Map missense variants to residues / 第 4 天：把错义变异映射到残基

```bash
# annotate variants from panel_single_callset
bcftools csq -f pn_t2t.fasta -g pn_t2t.gff3 cohort.vcf.gz -Ob -o cohort.csq.bcf
bcftools query -f '%CHROM\t%POS\t%REF\t%ALT\t%INFO/BCSQ\n' cohort.csq.bcf | grep missense > missense.tsv
```

- Check that the protein sequence in the model matches the transcript translation used for annotation; record mismatches.
- 检查模型中的蛋白序列与注释所用转录本翻译是否一致，记录不一致的情况。

### Day 5 · Pilot load statistic / 第 5 天：试点负荷统计

- Polarise missense sites with outgroups (project 35 polarisation).
- Compute R_X/Y for structurally constrained sites on chr1 between wild and cultivated samples of `panel_unrelated_2nd`, split into heterozygous and homozygous counts.
- 用外类群极化错义位点（课题 35 的极化）。在 chr1 上，对 `panel_unrelated_2nd` 中的野生和栽培样本计算结构受约束位点的 R_X/Y，并分为杂合计数和纯合计。

## 4. Links / 链接

- Data / 数据: [UP001227230](https://www.uniprot.org/proteomes/UP001227230), [AlphaFold DB](https://alphafold.ebi.ac.uk/), [PRJNA393611](https://www.ebi.ac.uk/ena/browser/view/PRJNA393611), [PRJNA994294](https://www.ebi.ac.uk/ena/browser/view/PRJNA994294), [PRJEB95058](https://www.ebi.ac.uk/ena/browser/view/PRJEB95058)
- Code / 代码: [ColabFold](https://github.com/sokrypton/ColabFold), [Foldseek](https://github.com/steineggerlab/foldseek), [pop-gen-structure](https://github.com/cjakobson/pop-gen-structure), [SIFT4G](https://github.com/rvaser/sift4g), [PlantCAD2](https://github.com/plantcad/plantcad), [bcftools](https://samtools.github.io/bcftools/bcftools.html)
- Reference studies and their figures / 参考研究及其图: Jakobson 2025, [doi:10.64898/2025.12.19.695599](https://doi.org/10.64898/2025.12.19.695599) (structural constraint, structural and functional basis, selection in wild yeast); Long 2026, sugar beet, [doi:10.64898/2026.03.18.712733](https://doi.org/10.64898/2026.03.18.712733); Aalborg 2026, tetraploid potato load, [doi:10.1371/journal.pgen.1012271](https://doi.org/10.1371/journal.pgen.1012271)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: structural coverage by source and confidence.
- Fig. 2: structural features versus variant frequency.
- Fig. 3: comparison of scoring schemes.
- Fig. 4: masked versus realised load across reproductive groups.
- Fig. 5: candidate loci.
- Deliverables: `target_proteins.tsv`, residue feature table, residue-mapped missense table, R_X/Y table with block-jackknife CIs.
- 交付物：目标蛋白表、残基特征表、映射到残基的错义变异表、带区块刀切置信区间的 R_X/Y 表。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Fitting score weights on the same SFS used to test load / 在检验负荷的同一 SFS 上拟合评分权重 | Unsupervised standardisation or chromosome-held-out cross-validation; **G2** overlap of training and test chromosomes == 0 |
| Mixing AFDB and ColabFold models without labels / 混用 AFDB 和 ColabFold 模型而不标注 | Stratify by source and by pLDDT (>= 70 vs < 70) |
| Isoform or coordinate mismatch / 异构体或坐标不匹配 | Match model sequence to annotation translation |
| Folding the whole proteome / 预测整个蛋白质组 | Fold only the preregistered target set; local databases can need very large RAM |
| Training-set leakage in DNA models / DNA 模型的训练集泄漏 | Check leakage before using PlantCAD2 |

**Failure criteria / 失败判据.** G1 fails: stop. G2 fails: stop and redo scoring with held-out chromosomes. **G3:** fewer than 20 unrelated samples per group: descriptive only.
G1 不通过：停止。G2 不通过：停止，改用留出染色体重新评分。G3：每组无亲缘样本少于 20 个：只作描述。
