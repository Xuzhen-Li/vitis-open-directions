# Handbook 32 · De novo gene birth and turnover across the genus Vitis
# 操作手册 32 · 葡萄属从头起源基因的产生与周转

Project page / 课题页: [README.md](../examples/vitis/projects/32-vitis-de-novo-genes/README.md) · Depends on / 依赖: project 05, [handbook 28](28_hq_genome_inclusion_panels.md), [handbook 08](08_harmonised_sample_panel.md)

**Novelty audit (2027-01-02).** Open. Searches of grapevine with de novo gene, orphan gene and taxonomically restricted gene from 2023 to 2027 returned no grapevine de novo gene study. The closest plant studies are in Brassicaceae: Owoyemi 2026 (bioRxiv, [10.64898/2026.10.13.758884](https://doi.org/10.64898/2026.10.13.758884)) traced de novo genes across 21 Brassicaceae genomes, and Patiou 2025 (bioRxiv, [10.1101/2025.09.04.674254](https://doi.org/10.1101/2025.09.04.674254)) studied translation of intergenic ORFs and de novo gene emergence in Arabidopsis. These are method precedents, not grapevine results. Details: [novelty audit](../examples/vitis/NOVELTY_AUDIT_31_38_20270102.md).
**新颖性审查（2027-01-02）。** 开放。2023 年至 2027 年以葡萄加 de novo gene、orphan gene、taxonomically restricted gene 检索，没有找到葡萄从头起源基因研究。最接近的植物研究在十字花科：Owoyemi 2026（bioRxiv，[10.64898/2026.10.13.758884](https://doi.org/10.64898/2026.10.13.758884)）在 21 个十字花科基因组中追踪从头起源基因，Patiou 2025（bioRxiv，[10.1101/2025.09.04.674254](https://doi.org/10.1101/2025.09.04.674254)）研究拟南芥基因间 ORF 的翻译和从头起源基因的出现。这些是方法先例，不是葡萄的结果。

## 1. Question in one sentence / 一句话科学问题

**EN.** How often do transcribed de novo ORFs arise and disappear across Vitis species, and are high-confidence de novo ORFs under purifying selection, measured as class-aggregated ΣπN/ΣπS against matched neutral ORFs?

**中文。** 在葡萄属各物种中，被转录的从头起源 ORF 以多快的速度产生和消失？高可信的从头起源 ORF 是否受到纯化选择（用类别聚合的 ΣπN/ΣπS 与匹配的中性 ORF 比较）？

## 2. Why it can be done now / 为什么现在能做

- **EN.** Many Vitis species now have haplotype-resolved or chromosome-level assemblies: nine T2T diploid grapevines ([Zenodo 10846425](https://doi.org/10.5281/zenodo.10846425)), the 72-accession super-pangenome ([Zenodo 13982444](https://doi.org/10.5281/zenodo.13982444)), the North American wild super-pangenome ([Zenodo 8065808](https://doi.org/10.5281/zenodo.8065808)) and Vitaceae chromosome-level assemblies ([PRJEB88780](https://www.ebi.ac.uk/ena/browser/view/PRJEB88780)).
- **EN.** RNA-seq across several Vitis species and hybrids is public ([PRJNA565689](https://www.ebi.ac.uk/ena/browser/view/PRJNA565689), 475 samples), with FL-cDNA runs in [PRJNA984685](https://www.ebi.ac.uk/ena/browser/view/PRJNA984685).
- **EN.** Without translation evidence, candidates are reported as de novo transcribed ORFs (proto-genes), which keeps the claim matched to the data.
- **中文。** 许多葡萄属物种已有分相或染色体级组装：9 个 T2T 二倍体葡萄（Zenodo 10846425）、72 份材料的超级泛基因组（Zenodo 13982444）、北美野生葡萄超级泛基因组（Zenodo 8065808）以及葡萄科染色体级组装（PRJEB88780）。
- **中文。** 多个葡萄属物种和杂交种的 RNA-seq 已公开（PRJNA565689，475 个样本），PRJNA984685 中还有全长 cDNA 数据。没有翻译证据时，候选只报告为从头起源的转录 ORF（原基因），使结论与数据相称。

## 3. First week, step by step / 第一周逐步操作

- **Before day 1 / 开始第一天之前.** With the field list below, column 3 is `scientific_name` and column 6 is `base_count`. Day-1 output: the species summary, then `species_candidates.tsv`.
- **开始第一天之前。** 使用下面的字段列表时，第 3 列是 `scientific_name`，第 6 列是 `base_count`。第一天的输出：物种汇总，然后是 `species_candidates.tsv`。

### Day 1 · Choose species and check RNA-seq coverage / 第 1 天：选物种并检查 RNA-seq 覆盖

```bash
mkdir -p ~/vod_work/p32 && cd ~/vod_work/p32
curl -s "https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJNA565689&result=read_run&fields=run_accession,sample_accession,scientific_name,sample_title,library_strategy,base_count&format=tsv" -o PRJNA565689.filereport.tsv
awk -F'\t' 'NR>1{n[$3]++; b[$3]+=$6} END{for(s in n) print s"\t"n[s]"\t"b[s]}' PRJNA565689.filereport.tsv | sort
```

- Build `species_candidates.tsv`: species, assembly accession, tier, RNA-seq runs, total bases.
- **Gate G1:** at least 12 species with RNA-seq or FL-cDNA coverage.
- Confirm whether the harmonised annotation and assembly-error mask of project 05 exist; if not, plan one annotation protocol for every species.
- 建立 `species_candidates.tsv`：物种、组装登录号、质量等级、RNA-seq run 数、总碱基数。门槛 G1：至少 12 个物种有 RNA-seq 或全长 cDNA 覆盖。确认课题 05 的统一注释和组装错误掩膜是否存在；不存在时，计划对每个物种使用同一套注释流程。

### Day 2 · Download assemblies and pick one haplotype per species / 第 2 天：下载组装，每个物种取一个单倍型

```bash
curl -s https://zenodo.org/api/records/13982444 | python3 -c 'import json,sys; [print(f["key"], f["size"]) for f in json.load(sys.stdin)["files"]]'
# download only the haplotypes chosen for the pilot
```

### Day 3 · Pilot alignment of three genomes on one chromosome / 第 3 天：三个基因组、一条染色体的比对试点

```bash
# Progressive Cactus pilot; record peak memory and disk
cactus jobstore seqfile.txt pilot.hal --maxCores 16
halStats pilot.hal
```

- Budget memory and disk from the pilot before the full alignment. The same alignment is shared with projects 35 and 36.
- 根据试点估算内存和磁盘，再做全量比对。该比对与课题 35、36 共用。

### Day 3–4 · Assemble transcripts per species / 第 3–4 天：每个物种独立组装转录本

```bash
hisat2-build speciesA.fasta speciesA
hisat2 -p 16 -x speciesA -1 A_1.fq.gz -2 A_2.fq.gz | samtools sort -o A.bam
stringtie A.bam -o A.gtf
```

- Assemble transcripts independently per species, because lifting the reference annotation alone cannot find genes absent from the reference.
- 每个物种独立组装转录本，因为只把参考注释迁移过去找不到参考中不存在的基因。

### Day 4–5 · Candidate ORFs and first filters on the pilot / 第 4–5 天：试点上的候选 ORF 与初步过滤

```bash
# ORF finding on assembled transcripts
TransDecoder.LongOrfs -t A.transcripts.fasta
# remove ORFs overlapping TE annotations
bedtools intersect -v -a candidate_orfs.bed -b speciesA.TE.gff > candidate_orfs.noTE.bed
# homology filter against known proteins
mmseqs easy-search candidate_orfs.pep known_proteins.fa hom.tsv tmp -s 5.7
```

- Check both haplotypes so that haplotype-specific loss or assembly collapse is not read as a new gene.
- 检查两个单倍型，避免把单倍型特异的丢失或组装塌缩误读为新基因。
- LINGUA (enabling mutations) comes after the full HAL alignment exists.
- LINGUA（使能突变分析）在完整 HAL 比对生成之后再做。

## 4. Links / 链接

- Data / 数据: [Zenodo 10846425](https://doi.org/10.5281/zenodo.10846425), [Zenodo 13982444](https://doi.org/10.5281/zenodo.13982444), [Zenodo 8065808](https://doi.org/10.5281/zenodo.8065808), [PRJEB88780](https://www.ebi.ac.uk/ena/browser/view/PRJEB88780), [figshare annotations](https://doi.org/10.6084/m9.figshare.33329247), [PRJNA565689](https://www.ebi.ac.uk/ena/browser/view/PRJNA565689), [PRJNA984685](https://www.ebi.ac.uk/ena/browser/view/PRJNA984685)
- Code / 代码: [LINGUA](https://github.com/CasolaLab/LINGUA), [Cactus](https://github.com/ComparativeGenomicsToolkit/cactus), [HAL](https://github.com/ComparativeGenomicsToolkit/hal), [IGOR](https://github.com/Ludtson/IGOR), [MMseqs2](https://github.com/soedinglab/MMseqs2), [HH-suite](https://github.com/soedinglab/hh-suite), [ASTER](https://github.com/chaoszhang/ASTER), [StringTie](https://github.com/gpertea/stringtie), [TransDecoder](https://github.com/TransDecoder/TransDecoder)
- Reference studies and their figures / 参考研究及其图: Owoyemi 2026, 21 Brassicaceae genomes, [doi:10.64898/2026.10.13.758884](https://doi.org/10.64898/2026.10.13.758884) (family catalogue, alignment coverage and enabling mutations, birth and loss rates, neighbourhood and orientation); Patiou 2025, Arabidopsis intergenic ORFs, [doi:10.1101/2025.09.04.674254](https://doi.org/10.1101/2025.09.04.674254)
- Introgression context / 渗入背景: Wang 2026, [doi:10.1073/pnas.2607754123](https://doi.org/10.1073/pnas.2607754123) (about 14% of the genome introgressed on average, as cited on the project page)

## 5. Expected figures and deliverables / 预期图表与交付物

- Fig. 1: catalogue of de novo ORFs on the species tree (gain/loss counts per branch).
- Fig. 2: evidence for enabling mutations (alignment coverage tracks around candidates).
- Fig. 3: turnover rates before and after introgression filtering.
- Fig. 4: genomic location and orientation of candidates.
- Fig. 5: class-aggregated ΣπN/ΣπS with block-bootstrap CIs, and expression specificity.
- Deliverables: `species_candidates.tsv`, per-species transcript GTFs, candidate ORF table with filter flags, local-tree concordance table.
- 交付物：物种候选表、各物种转录本 GTF、带过滤标记的候选 ORF 表、局部基因树一致性表。

## 6. Common pitfalls and failure criteria / 常见坑与失败判据

| Pitfall / 坑 | What to do / 处理 |
|---|---|
| Introgressed genes read as new births / 把渗入的基因当成新产生 | Local gene trees; exclude loci discordant with the species tree or in high D-statistic regions |
| TE-derived ORFs / 来自 TE 的 ORF | Remove TE overlaps; remote homology with HH-suite |
| RNA-seq depth differences driving birth rates / RNA-seq 深度差异驱动产生速率 | Downsample depth; include assembly completeness as a covariate |
| Averaging per-gene πN/πS ratios / 对每个基因的 πN/πS 取平均 | Use class-aggregated ΣπN/ΣπS only |
| Liftoff-only annotation / 只用 Liftoff 注释 | Assemble transcripts per species |

**Failure criteria / 失败判据.** G1 < 12 species, G2 < 50 high-confidence candidates, or G3 local-tree-concordant fraction < 0.5: stop. G4 class synonymous sites < 1,000: report selection descriptively only.
G1 少于 12 个物种、G2 高可信候选少于 50 个、或 G3 局部树一致比例 < 0.5：停止。G4 类别同义位点数 < 1,000：选择结果只作描述。
