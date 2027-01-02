# Handbook 22 · Population-level origins of hermaphrodite haplotypes, parked
# 操作手册 22 · 两性花单倍型的群体水平起源：暂停等待

Project page / 课题页: [README.md](../examples/vitis/projects/22-sex-region-population-level/README.md)

**Status / 状态.** The project stays demoted and archived. Massonnet 2025 already compared the sex-determining region across Vitaceae genera. The question kept is population-level: how many times, and from which wild male lineages, the hermaphrodite haplotype of cultivated grape arose. Gate: the project starts only if the inventory of sexed wild samples reaches the preregistered minimum; otherwise it stays parked.
本课题保持降级和归档。Massonnet 2025 已经比较了葡萄科各属的性别决定区域。保留的问题是群体水平的：栽培葡萄的两性花单倍型起源了几次，来自哪些野生雄性谱系。门槛：只有带性别记录的野生样本清单达到预注册的最低数量，课题才开始；否则继续暂停。

**Status decision (2027-01-02).** Closed. The project stays closed. The steps below are kept as a record.
**状态决定（2027-01-02）。** 已关闭。本课题保持关闭。下面的步骤作为记录保留。

## 1. Question in one sentence / 一句话科学问题

**EN.** How many times, and from which wild male lineages, did the hermaphrodite haplotype of cultivated grape arise, and how diverse are wild male and female haplotypes across the range?

**中文。** 栽培葡萄的两性花单倍型起源了几次，来自哪些野生雄性谱系？野生雄性和雌性单倍型在分布范围内的多样性如何？

## 2. Why it can be done now / 为什么现在能做

- **EN.** Sex-locus haplotypes are indexed in DS09, resequencing in DS10, and small RNA in DS20. Population studies already describe two hermaphrodite haplotypes, H1 and H2, in cultivars.
- **EN.** The cross-genus comparison is already published, so it is not repeated. The kept question depends on sexed wild samples, which are sparse.
- **中文。** 性别位点单倍型收录在 DS09，重测序在 DS10，小 RNA 在 DS20。群体研究已经描述了栽培品种中的两个两性花单倍型 H1 和 H2。
- **中文。** 跨属比较已经发表，因此不再重复。保留的问题依赖带性别记录的野生样本，而这类样本很少。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** The project stays parked. Day-1 output: `sexed_wild_inventory.tsv` and the count of wild samples with recorded sex. Whether that count is large enough stays [待确认].
- **开始第一天之前。** 课题继续暂停。第一天的输出：`sexed_wild_inventory.tsv`，以及有性别记录的野生样本数。这个数量是否足够，仍为 [待确认]。

### Day 1 · Sexed wild sample inventory / 第 1 天：带性别记录的野生样本清单

```bash
mkdir -p ~/vod_work/p22 && cd ~/vod_work/p22
# write the day-1 table as a new file; set -C refuses to replace an existing file
set -C
printf 'sample\tsex_recorded\tsource\n' > sexed_wild_inventory.tsv
set +C
```

- Count wild samples with recorded sex before any analysis.
- If the count is below the preregistered minimum, stop. The project stays parked.
- Whether public wild samples with recorded sex exist in sufficient number is [待确认].
- 任何分析之前，先统计有性别记录的野生样本。如果数量低于预注册的最低值，停止。课题继续暂停。公开的、有性别记录的野生样本是否足够，为 [待确认]。

### Day 2 · Only if the gate passes: variants / 第 2 天：仅在门槛通过后：变异

- Download and verify (AM01). Map and call variants in the sex region and in autosomal controls (AM03).
- 下载并核验（AM01）。在性别区域和常染色体对照中比对并检测变异（AM03）。

### Day 3 · Sex genotypes / 第 3 天：性别基因型

- Infer sex genotypes and check them against recorded sex. Keep inferred and recorded sex in separate columns.
- 推断性别基因型，并与记录的性别核对。推断性别和记录性别分列保存。

### Day 4 · Haplotypes and diversity / 第 4 天：单倍型与多样性

```bash
whatshap phase -o region_phased.vcf --reference pn_t2t.fasta region.vcf reads.bam
```

- Phase region haplotypes with WhatsHap or SHAPEIT5, and measure diversity by class with pixy.
- With a 1:1 sex ratio, F is expected to be more diverse than M under neutrality. A low M/F ratio is expected and is not evidence for another mechanism.
- 用 WhatsHap 或 SHAPEIT5 对区域单倍型定相，并用 pixy 按类别测量多样性。在 1:1 性别比下，中性预期是 F 比 M 更多样。较低的 M/F 比值是预期结果，不能作为其他机制的证据。

### Day 5 · Genealogy / 第 5 天：谱系

- Build haplotype networks and trees. Place cultivated H haplotypes among wild M and F haplotypes.
- Optional phasiRNA analysis only if flower small-RNA libraries by sex type exist [待确认].
- 构建单倍型网络和树。把栽培 H 单倍型放在野生 M 和 F 单倍型之中。只有存在按性别类型分开的花小 RNA 文库时，才做可选的 phasiRNA 分析 [待确认]。

## 4. Links / 链接

- Data / 数据: [DS09](../examples/vitis/data/DS09-sex-locus-haplotypes/README.md), [DS10](../examples/vitis/data/DS10-reseq-472-vitis/README.md), [DS20](../examples/vitis/data/DS20-small-rna-public/README.md)
- Code / 代码: [WhatsHap](https://github.com/whatshap/whatshap), [SHAPEIT5](https://github.com/odelaneau/shapeit5), [pixy](https://github.com/ksamuk/pixy), [AM25](../examples/vitis/analyses/AM25-small-rna-phasirna/README.md)
- Reference studies and their figures / 参考研究及其图: Torres et al. 2018, [doi:10.1038/s41467-018-06375-y](https://doi.org/10.1038/s41467-018-06375-y) (male-specific k-mers, sex-determining region, model of dioecy); Veltsos et al. 2019, [doi:10.1534/genetics.119.302045](https://doi.org/10.1534/genetics.119.302045) (male and female genetic maps, divergence between X and Y); Massonnet et al. 2020, [doi:10.1038/s41467-020-16700-z](https://doi.org/10.1038/s41467-020-16700-z) (sex-determination model); Massonnet et al. 2025, [doi:10.1038/s41467-025-61387-9](https://doi.org/10.1038/s41467-025-61387-9); Zou et al. 2021, [doi:10.1073/pnas.2023548118](https://doi.org/10.1073/pnas.2023548118)

## 5. Expected figures and deliverables / 预期图表与交付物

- Inventory count of sexed wild samples, compared with the preregistered minimum.
- Fig. 1: diversity of M, F and H haplotypes, only if the gate passes.
- Fig. 2: genealogy of H relative to M and F.
- Fig. 3: anther phasiRNA, optional and exploratory.
- Deliverables: sexed-sample inventory, and haplotype tables only after the gate.
- 交付物：带性别记录的样本清单；只有门槛通过后才有单倍型表。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Sparse sex records / 性别记录很少 | Count first; below the minimum, stay parked |
| Repeating the cross-genus comparison / 重复跨属比较 | Already answered; keep the population question |
| Low M/F diversity read as a new mechanism / 把低 M/F 多样性当作新机制 | It is expected under neutrality and linked selection |
| Inferred sex treated as recorded sex / 把推断性别当作记录性别 | Keep separate columns |

**Failure criteria / 失败判据.** If sexed wild samples stay below the preregistered minimum, the project remains demoted and parked. The fallback on the page is a short haplotype-diversity note on cultivated H haplotypes only.
如果带性别记录的野生样本仍低于预注册的最低数量，课题保持降级和暂停。课题页的备选是只针对栽培 H 单倍型的简短多样性说明。
