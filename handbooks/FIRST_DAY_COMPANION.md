# First-day companion · 第一天补充说明

English | 中文见下

Read this with the handbook of the project you chose, and with [GETTING_STARTED.md](GETTING_STARTED.md). It does not replace the handbook, and it does not change any gate, threshold or open question.

The existing handbooks were not edited in this round. Where a day-1 block only creates a directory, or reads a file that does not exist yet, the missing step is written here.

## Shared stuck points

1. **`REPO` is unset.** Handbooks 01 and 27 need `export REPO=/path/to/vitis-open-directions` before the `awk` line.
2. **ENA column numbers.** Print the header first. Handbook 31 is correct for the field list written in that handbook: columns 4 and 5 are `library_strategy` and `instrument_platform`. On 2027-01-01 that command counted 72 BioSamples in PRJNA1021789 with both a PacBio and an Illumina WGS run, which matches gate G1. A download that inserts `sample_title` shifts those columns and the same command then counts 0.
3. **Files that handbook 28 has not written yet.** `primaries_249.tsv`, `alternates_41.tsv` and `ruleD_rebuild.tsv` are outputs of handbook 28. The inventory behind rule D is not stored in this repository. Handbook 29 and handbook 30 read later files (`slot_table.tsv`, `hybrid_73.tsv`) that you build yourself. If the file is missing, `awk` stops with "cannot open".
4. **Handbook 02 and the project 01 manifest.** Handbook 01 day 1 writes `chr_level.tsv` (209 chromosome-level rows from the 2026-11-14 snapshot). `assembly_manifest.tsv` is described in the bullets under that block and is not written by the day-1 command. If handbook 01 has not produced the manifest and the QC pass list, start handbook 02 from `chr_level.tsv` and record that the QC list is still missing.
5. **Placeholder in handbook 09.** `pggb -i locus_haplotypes.fa -o pggb_colour -t 16 -n <number_of_haplotypes>` is not valid shell, because `<...>` is a redirection. Replace `<number_of_haplotypes>` with the number of haplotype sequences in `locus_haplotypes.fa`. PGGB documentation describes `-n` as the number of haplotypes.
6. **Zenodo API.** From some networks, `https://zenodo.org/api/records/...` returns HTTP 403. That is not evidence that the record is gone. The DOIs 10.5281/zenodo.10846425, 10.5281/zenodo.13982444, 10.5281/zenodo.8065808, 10.5281/zenodo.7751391 and 10.5281/zenodo.18590277 returned HTTP 200 from the DataCite API on 2027-01-01. If the file list command fails, open the DOI page in a browser and copy the file names by hand.
7. **Rerunning handbook 28.** The Python block opens `vitaceae_20270101.tsv` with mode `x`. A second run stops if that file already exists. Write the second run to a new file name.

## Day 1 by project

| Project | Input on day 1 | What day 1 should leave | If you get stuck |
|---|---|---|---|
| 01 | Snapshot `examples/vitis/data/assemblies_vitaceae_ncbi_20261114.tsv`, with `REPO` set | `chr_level.tsv`, then `assembly_manifest.tsv` | Line 1 of the snapshot is a comment and line 2 is the header, so the command starts at `NR>2`. The manifest columns are listed in the handbook; fill them after the chromosome-level list exists. |
| 02 | Manifest and QC pass list from handbook 01 | A working copy of those lists | See shared point 4. Day 1 of handbook 02 only creates the directory. |
| 03 | PN_T2T, plus a seed protein set that is still [待确认] | `pn_t2t/` after download, and a recorded seed list | `datasets` may not be installed. The download command matches the NCBI Datasets documentation (`--include`, `--filename`). Record every seed accession; do not invent the protein set. |
| 04 | DS15 metadata | A run sheet | Day 1 only creates the directory. Start from [DS15](../examples/vitis/data/DS15-rnaseq-public-vitis/README.md), which names the RNA-seq studies. The virus database release stays [待确认]. Run these steps only if the project is reopened. |
| 05 | Zenodo records 10846425, 13982444 and 8065808, plus handbook 28 | `zenodo_files.tsv`, then `manifest.tsv` | See shared point 6 if the API returns 403. |
| 06 | Project 28 primaries | A haplotype list with QC | Day 1 only creates the directory. Do handbook 28 first, or record that the primaries file is not built yet. |
| 07 | Haplotypes, and seed proteins or HMMs for STS, TPS, CCD and LOX | A haplotype list and a gene-name mapping table | Day 1 only creates the directory. Keep the name mapping; studies do not use the same gene names. |
| 08 | Seven ENA studies named in the handbook | One filereport per study | The downloads work. PRJEB95058 has 206 runs and 205 BioSamples. Merge runs of the same BioSample before counting samples. |
| 09 | PN_T2T and near-complete haplotypes | Locus alignments | `minimap2` may not be installed. The PGGB line on a later day has the placeholder in shared point 5. |
| 10 | Project 08 panels | One sample per clone group | Day 1 only creates the directory. Use the preregistered selection. μ and g stay [待确认]. |
| 11 | Expression from project 19, or salmon and tximport | A target table | Day 1 only creates the directory. If project 19 has no expression table yet, record that and do not invent values. |
| 12 | DS21 | A crop table | Day 1 only creates the directory. Start from [DS21](../examples/vitis/data/DS21-other-crop-population-genomes/README.md). Accessions that are not fixed stay [待确认]. |
| 13 | Seven ENA studies named in the handbook | `clone_table.tsv` | `cut -f3,4` reads `sample_title` and `library_strategy` when the handbook field list is used. Hold PRJNA847341 until its data type is confirmed. |
| 14 | Zenodo 7751391, PN_T2T, TE annotation | A file list and a pilot haplotype list | See shared point 6. |
| 15 | Project 08 identity groups | Recipient, donor and outgroup lists | Day 1 only creates the directory. |
| 16 | Project 08 identity and clone groups | Group lists | Day 1 only creates the directory. Clone long reads stay [待确认]. |
| 17 | Panel P4, or a pilot of 5 haplotypes including PN_T2T | The chosen haplotype list | There is no day-1 command. P4 is an output of handbook 28 and is not stored here. |
| 18 | Candidate centromere intervals | An N-base count | The project stays paused. The N count does not need TRASH. Do not treat this companion as a decision to resume. |
| 19 | PRJNA565689 run metadata | A run table with hybrid or parent labels | Day 1 only creates the directory. The handbook 32 query of the same study is a usable starting download; then assign genotype by hand from the titles. |
| 20 | DS14 | An inventory of ancient runs | Day 1 only creates the directory. Start from [DS14](../examples/vitis/data/DS14-ancient-grape-seeds/README.md). Whether raw reads are public stays [待确认] where the page says so. |
| 21 | DS22 | A phenotype inventory | Day 1 only creates the directory. Start from [DS22](../examples/vitis/data/DS22-phenotypes-and-gwas-summaries/README.md). |
| 22 | Public wild samples with recorded sex | A count | Day 1 only creates the directory. The project stays parked. Whether enough sexed wild samples are public stays [待确认]. |
| 23 | Project 08 clone-collapsed samples and SNPs | The sample table used for parentage | Day 1 only creates the directory. |
| 24 | Projects 08 and 23 | Group lists | Day 1 only creates the directory. Use `panel_unrelated_2nd` when unrelated samples are required. The choice between Relate and SMC++, and the published maps, stay [待确认]. |
| 25 | PN_T2T and Zenodo 7751391 | Downloaded reference and a TE file list | See shared point 6. Record software versions in one environment file. |
| 26 | DS16 and AM01 | An organelle and long-read inventory | Day 1 only creates the directory. Which assembly tools install on the compute site stays [待确认]. |
| 27 | `genome_set_ok_compact.tsv`, with `REPO` set | Genus and level counts | Column 3 is genus and column 5 is level. On 2027-01-01 the counts were Ampelopsis 1, Cissus 3, Muscadinia 7, Parthenocissus 1, Tetrastigma 6, Vitis 139. |
| 28 | NCBI Datasets taxon 3602 | `vitaceae_20270101.tsv` | The query returned 364 assemblies on 2027-01-01, with no next page. The 2026-11-14 snapshot has 360 data rows. List the difference; do not edit the snapshot. |
| 29 | `primaries_249.tsv` and `alternates_41.tsv` from handbook 28 | `slot_table.tsv` | Build the slot table before the `awk` count. Columns are listed in the handbook. If handbook 28 is not done, list the 26 materials from the project 28 page first. |
| 30 | The hybrid block of rule D | `hybrid_73.tsv` | The file is a deliverable, not an input stored here. After handbook 28, keep rule D rows that are hybrids of tier T1 or T2. Expected checks: 48 `yes` in the gene-annotation column, and 16 combination names. |
| 31 | Four ENA studies named in the handbook | A paired-sample count | See shared point 2. If PRJNA1021789 is below 72, check PRJNA1219332. The STR tool choice stays open in OPEN_QUESTIONS. |
| 32 | PRJNA565689 with `scientific_name` requested | Species counts | With the handbook field list, column 3 is `scientific_name` and column 6 is `base_count`. On 2027-01-01 the query returned 16 scientific names. |
| 33 | PRJNA1295527 | Control-sample titles, and `gai_della_targets.tsv` | The grep for control, mock or uninoculated titles matched 19 lines. One of those control runs, SRR34726563, has `base_count` 0. Another run in the same study, SRR34726561, also has `base_count` 0, but its title is infected rather than control. Do not count a zero-base run as a usable control. |
| 34 | Ctyper and PATs repositories | Cloned source trees | Day 1 clones code. Install from source, as the handbook says. No clone was run in the verification. |
| 35 | Projects 24 and 23, outgroups, `panel_unrelated_2nd` | Gate checks | There is no day-1 command. Polarisation can start even if the recombination maps do not exist yet. |
| 36 | PN_T2T FASTA | `callable_by_context.tsv` | Download PN_T2T first, as in handbook 28. GenMap is not required on day 1 of the other projects. The context count is described in a comment, not as a finished command. |
| 37 | UniProt proteome UP001227230 | `target_proteins.tsv` | The count of rows with an AlphaFold DB cross-reference was 2,404 on 2027-01-01, matching the handbook expectation. |
| 38 | Published Wang 2026 text, and rule D assemblies | A note that the full text was checked | There is no day-1 command and no working directory line. Create `~/vod_work/p38` yourself. Do not start the analysis before `published_fulltext_checked == 1`. |

## 中文

请和所选课题的手册、以及 [GETTING_STARTED.md](GETTING_STARTED.md) 一起阅读。本页不代替手册，也不改变任何门槛、阈值或未决问题。

这一轮没有修改已有手册。如果第一天的代码块只建立目录，或者读取一个还不存在的文件，缺少的步骤写在这里。

## 共同的卡点

1. **没有设置 `REPO`。** 手册 01 和 27 要在 `awk` 之前执行 `export REPO=/path/to/vitis-open-directions`。
2. **ENA 列号。** 先打印表头。手册 31 在它自己写出的字段列表下是正确的：第 4 列是 `library_strategy`，第 5 列是 `instrument_platform`。2027-01-01 这条命令在 PRJNA1021789 中数到 72 个同时有 PacBio 和 Illumina WGS run 的 BioSample，符合门槛 G1。如果下载时插入了 `sample_title`，列会错位，同一条命令会数到 0。
3. **手册 28 还没写出的文件。** `primaries_249.tsv`、`alternates_41.tsv` 和 `ruleD_rebuild.tsv` 是手册 28 的产出。规则 D 所依据的清单没有存放在本仓库。手册 29 和手册 30 读取的 `slot_table.tsv`、`hybrid_73.tsv` 需要自己建立。文件不存在时，`awk` 会报 cannot open 并停止。
4. **手册 02 和课题 01 的清单。** 手册 01 第一天写出 `chr_level.tsv`（从 2026-11-14 快照得到 209 行染色体级记录）。`assembly_manifest.tsv` 写在该代码块下面的条目里，第一天的命令并不写出它。如果手册 01 还没有产出清单和质控通过清单，手册 02 可以先从 `chr_level.tsv` 开始，并记下质控清单仍然缺失。
5. **手册 09 的占位符。** `pggb -i locus_haplotypes.fa -o pggb_colour -t 16 -n <number_of_haplotypes>` 不是合法的 shell，因为 `<...>` 会被当成重定向。把 `<number_of_haplotypes>` 换成 `locus_haplotypes.fa` 里的单倍型序列数。PGGB 文档把 `-n` 说明为单倍型数。
6. **Zenodo API。** 在部分网络中，`https://zenodo.org/api/records/...` 返回 HTTP 403。这不能说明记录已经不存在。2027-01-01，DOI 10.5281/zenodo.10846425、10.5281/zenodo.13982444、10.5281/zenodo.8065808、10.5281/zenodo.7751391 和 10.5281/zenodo.18590277 在 DataCite API 上返回 HTTP 200。如果列出文件的命令失败，在浏览器中打开 DOI 页面，手工抄下文件名。
7. **重跑手册 28。** Python 代码块用模式 `x` 打开 `vitaceae_20270101.tsv`。如果该文件已经存在，第二次运行会停止。第二次运行请写到新的文件名。

## 各课题第一天

| 课题 | 第一天的输入 | 第一天应留下什么 | 卡住时 |
|---|---|---|---|
| 01 | 快照 `examples/vitis/data/assemblies_vitaceae_ncbi_20261114.tsv`，并设置 `REPO` | `chr_level.tsv`，然后是 `assembly_manifest.tsv` | 快照第 1 行是注释，第 2 行是表头，所以命令从 `NR>2` 开始。清单的列写在手册里；有了染色体级列表之后再填写。 |
| 02 | 手册 01 的清单和质控通过清单 | 这些清单的工作副本 | 见共同卡点 4。手册 02 第一天只建立目录。 |
| 03 | PN_T2T，以及仍为 [待确认] 的种子蛋白集 | 下载后的 `pn_t2t/`，以及记录下来的种子列表 | 机器上可能没有 `datasets`。下载命令与 NCBI Datasets 文档一致（`--include`、`--filename`）。记录每一个种子登录号，不要自行编造蛋白集。 |
| 04 | DS15 元数据 | 运行清单 | 第一天只建立目录。从 [DS15](../examples/vitis/data/DS15-rnaseq-public-vitis/README.md) 开始，那里列出了 RNA-seq 研究。病毒数据库版本仍为 [待确认]。只有课题重新开放时才运行这些步骤。 |
| 05 | Zenodo 记录 10846425、13982444、8065808，以及手册 28 | `zenodo_files.tsv`，然后是 `manifest.tsv` | API 返回 403 时见共同卡点 6。 |
| 06 | 课题 28 的主版本 | 带质控的单倍型列表 | 第一天只建立目录。先做手册 28，或者记下主版本文件还没有建立。 |
| 07 | 单倍型，以及 STS、TPS、CCD、LOX 的种子蛋白或 HMM | 单倍型列表和基因名对照表 | 第一天只建立目录。保留名称对照；不同研究的基因名并不相同。 |
| 08 | 手册点名的七个 ENA 研究 | 每个研究一份 filereport | 下载可以完成。PRJEB95058 有 206 个 run、205 个 BioSample。计数样本之前，先合并同一 BioSample 的 run。 |
| 09 | PN_T2T 和近完整单倍型 | 位点比对 | 机器上可能没有 `minimap2`。后面某一天的 PGGB 行有共同卡点 5 所说的占位符。 |
| 10 | 课题 08 的面板 | 每个克隆组一个样本 | 第一天只建立目录。使用预注册的选择。μ 和 g 仍为 [待确认]。 |
| 11 | 课题 19 的表达量，或 salmon 与 tximport | 目标表 | 第一天只建立目录。如果课题 19 还没有表达表，记下这一点，不要编造数值。 |
| 12 | DS21 | 作物表 | 第一天只建立目录。从 [DS21](../examples/vitis/data/DS21-other-crop-population-genomes/README.md) 开始。尚未固定的登录号保持 [待确认]。 |
| 13 | 手册点名的七个 ENA 研究 | `clone_table.tsv` | 使用手册的字段列表时，`cut -f3,4` 读到的是 `sample_title` 和 `library_strategy`。PRJNA847341 在数据类型确认之前暂缓使用。 |
| 14 | Zenodo 7751391、PN_T2T、TE 注释 | 文件列表和试点单倍型列表 | 见共同卡点 6。 |
| 15 | 课题 08 的身份组 | 受体、供体和外类群列表 | 第一天只建立目录。 |
| 16 | 课题 08 的身份组和克隆组 | 分组列表 | 第一天只建立目录。克隆长读长仍为 [待确认]。 |
| 17 | P4 面板，或包括 PN_T2T 在内的 5 个单倍型试点 | 选定的单倍型列表 | 第一天没有命令。P4 是手册 28 的产出，这里没有存放。 |
| 18 | 候选着丝粒区间 | N 碱基计数 | 课题保持暂停。N 的计数不需要 TRASH。不要把本说明当成恢复该课题的决定。 |
| 19 | PRJNA565689 的 run 元数据 | 标出杂种或亲本的运行表 | 第一天只建立目录。手册 32 对同一研究的查询可以作为起始下载，然后根据标题手工标注基因型。 |
| 20 | DS14 | 古代 run 的清单 | 第一天只建立目录。从 [DS14](../examples/vitis/data/DS14-ancient-grape-seeds/README.md) 开始。页面写明未确认的地方，原始读长是否公开仍为 [待确认]。 |
| 21 | DS22 | 表型清单 | 第一天只建立目录。从 [DS22](../examples/vitis/data/DS22-phenotypes-and-gwas-summaries/README.md) 开始。 |
| 22 | 有性别记录的公开野生样本 | 一个计数 | 第一天只建立目录。课题继续暂停。有性别记录的野生样本是否足够公开，仍为 [待确认]。 |
| 23 | 课题 08 按克隆合并的样本和 SNP | 用于亲子鉴定的样本表 | 第一天只建立目录。 |
| 24 | 课题 08 和 23 | 群体清单 | 第一天只建立目录。需要无亲缘样本时使用 `panel_unrelated_2nd`。Relate 与 SMC++ 的选择，以及已发表图谱，仍为 [待确认]。 |
| 25 | PN_T2T 和 Zenodo 7751391 | 下载的参考序列和 TE 文件列表 | 见共同卡点 6。把软件版本记在同一个环境文件里。 |
| 26 | DS16 和 AM01 | 细胞器和长读长清单 | 第一天只建立目录。计算站点上能安装哪些组装工具，仍为 [待确认]。 |
| 27 | `genome_set_ok_compact.tsv`，并设置 `REPO` | 属和组装等级的计数 | 第 3 列是属，第 5 列是等级。2027-01-01 的计数为 Ampelopsis 1、Cissus 3、Muscadinia 7、Parthenocissus 1、Tetrastigma 6、Vitis 139。 |
| 28 | NCBI Datasets 分类单元 3602 | `vitaceae_20270101.tsv` | 2027-01-01 该查询返回 364 个组装，没有下一页。2026-11-14 快照有 360 行数据。列出差异，不要改快照。 |
| 29 | 手册 28 的 `primaries_249.tsv` 和 `alternates_41.tsv` | `slot_table.tsv` | 先建立槽表，再做 `awk` 计数。列名写在手册里。如果手册 28 还没做完，先按课题 28 页列出这 26 份材料。 |
| 30 | 规则 D 的杂交区块 | `hybrid_73.tsv` | 这个文件是交付物，不是这里存放的输入。手册 28 完成之后，保留规则 D 中等级为 T1 或 T2 的杂交行。预期检查：基因注释列为 48 个 `yes`，组合名为 16 个。 |
| 31 | 手册点名的四个 ENA 研究 | 配对样本计数 | 见共同卡点 2。如果 PRJNA1021789 少于 72，再查 PRJNA1219332。STR 工具的选择仍在 OPEN_QUESTIONS 中未决。 |
| 32 | 请求了 `scientific_name` 的 PRJNA565689 | 物种计数 | 使用手册的字段列表时，第 3 列是 `scientific_name`，第 6 列是 `base_count`。2027-01-01 该查询返回 16 个学名。 |
| 33 | PRJNA1295527 | 对照样本标题，以及 `gai_della_targets.tsv` | 检索 control、mock 或 uninoculated 标题得到 19 行。其中一条对照 run SRR34726563 的 `base_count` 为 0。同一研究中另一条 run SRR34726561 的 `base_count` 也是 0，但它的标题是感染样本，不是对照。不要把碱基数为 0 的 run 算作可用对照。 |
| 34 | Ctyper 和 PATs 仓库 | 克隆下来的源码 | 第一天克隆代码。按手册所说从源码安装。核验时没有执行克隆。 |
| 35 | 课题 24 和 23、外类群、`panel_unrelated_2nd` | 门槛检查 | 第一天没有命令。即使重组图谱还不存在，极化也可以先开始。 |
| 36 | PN_T2T 的 FASTA | `callable_by_context.tsv` | 先按手册 28 下载 PN_T2T。背景计数写在注释里，不是一条完整命令。 |
| 37 | UniProt 蛋白组 UP001227230 | `target_proteins.tsv` | 2027-01-01 带 AlphaFold DB 交叉引用的行数为 2,404，与手册的预期一致。 |
| 38 | 已发表的 Wang 2026 全文，以及规则 D 组装 | 已核对全文的记录 | 第一天没有命令，也没有建立工作目录的一行。请自己建立 `~/vod_work/p38`。在 `published_fulltext_checked == 1` 之前不要开始分析。 |
