# Day-1 verification, 2027-01-01 · 第一天核验记录，2027-01-01

English | 中文见下

This note records checks made on 2027-01-01 (UTC+8) against the handbooks on main at `ee1d177`. It separates commands that were run from commands that were only compared with documentation. It does not report scientific results, and it does not decide the items in [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md).

No genome package was downloaded. No specialist aligner or variant caller was installed. The box had `bash`, `python3` 3.13.5, `curl`, `awk` and `git`. It did not have `datasets`, `minimap2`, `samtools`, `bcftools`, `bedtools`, GenMap or Java.

## Executed

| Check | Result |
|---|---|
| `bash -n` and Python compile of 119 fenced blocks in the 38 handbooks | 118 passed. One failed: handbook 09, `pggb ... -n <number_of_haplotypes>`, because `<...>` is shell redirection. |
| Handbook 01 day-1 `awk` on the 2026-11-14 snapshot, with `REPO` set | 209 chromosome-level rows. |
| Handbook 27 day-1 counts | Genus: Ampelopsis 1, Cissus 3, Muscadinia 7, Parthenocissus 1, Tetrastigma 6, Vitis 139. Level: Chromosome 111, Complete 2, Complete Genome 1, Contig 16, Scaffold 27. Column 3 is genus and column 5 is level. |
| Handbook 28 Python block on the live NCBI Datasets taxon 3602 report | HTTP 200. 364 assemblies, no next page. Output written as a new TSV. |
| Handbook 08 day-1 downloads | HTTP 200. Line counts including header: PRJNA393611 477, PRJNA994294 325, PRJEB95058 207, PRJNA321480 13, PRJNA373967 444, PRJNA385116 8, PRJNA390884 2. PRJEB95058: 206 runs, 205 BioSamples. |
| Handbook 13 day-1 downloads | HTTP 200. Line counts including header: PRJNA527006 67, PRJNA399599 96, PRJEB106155 26, PRJNA321480 13, PRJNA663442 5, PRJEB59893 5, PRJNA847341 46. With the handbook field list, `cut -f3,4` returns sample titles and library strategy. |
| Handbook 31 day-1 paired count, using the handbook field list | PRJNA1021789: 72 BioSamples with both PacBio and Illumina WGS. PRJNA1219332: 26 paired. PRJEB106155 and PRJEB100755: 0 paired by that PacBio-plus-Illumina rule. |
| Handbook 32 day-1 species summary | HTTP 200. Column 3 is `scientific_name`. 16 scientific names, 475 runs. |
| Handbook 33 day-1 control grep | HTTP 200. 19 lines matched control, mock or uninoculated. SRR34726563 is a control run with `base_count` 0. |
| Handbook 37 day-1 UniProt count | HTTP 200. 2,404 rows with an AlphaFold DB cross-reference. |
| Toy tables for handbook 29 and handbook 30 | The column counts run when the files exist. If `slot_table.tsv` is absent, `awk` exits with "cannot open". |
| Relative links in `handbooks/` | 411 relative links, 0 missing. |
| Non-DOI URLs in the handbooks | 162 checked. 159 returned HTTP 200. Three returned HTTP 403: the Zenodo API records 13982444 and 7751391, and the SourceForge page for est-sfs. |
| Zenodo and figshare DOIs through DataCite | HTTP 200 for 10.5281/zenodo.10846425, 13982444, 8065808, 7751391, 18590277, and 10.6084/m9.figshare.33329247. |
| Other ENA studies cited in the handbooks | Filereports returned HTTP 200 for PRJEB107006, PRJEB88780, PRJNA1178252, PRJNA256276 and PRJNA984685. PRJEB123002 `read_run` returned only the header: the study has analysis files and no read runs. The ENA browser page returned HTTP 200. |

## Checked against documentation only

| Item | What was checked |
|---|---|
| NCBI `datasets download genome accession ... --include genome --filename ...` | NCBI Datasets command-line documentation lists `--include` and `--filename`. The tool is not installed here, so the download was not run. |
| PGGB `-n` | PGGB README describes `-n` as the number of haplotypes. PGGB was not run. |
| GenMap `index -F -I` and `map -K -E -I -O -t -bg` | The GenMap repository page shows these flags, including `-bg` for bedGraph. GenMap was not run. |
| Later-day tools named in the handbooks | Not installed and not executed. Their handbook commands remain starting points. |
| Handbook 34 `git clone` of Ctyper and PATs | Not cloned. The GitHub repository pages returned HTTP 200 in the URL check. |

## Not done

- Root `README.md` and `README.zh.md`, and `handbooks/README.md`, were not edited, because that would write into existing files. The new pages are `handbooks/GETTING_STARTED.md` and `handbooks/FIRST_DAY_COMPANION.md`. They are not linked from the root READMEs.
- Existing handbooks were not edited. The handbook 09 placeholder and the missing day-1 commands are described in the companion instead.
- DOI landing pages were not rechecked one by one in this round.

---

# 第一天核验记录，2027-01-01

本记录说明 2027-01-01（UTC+8）对照 main 上 `ee1d177` 的手册所做的检查。实际运行过的命令，和只与文档核对过的命令，分开列出。它不报告科学结果，也不决定 [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md) 中的事项。

没有下载基因组数据包，也没有安装专门的比对或分型软件。这台机器有 `bash`、`python3` 3.13.5、`curl`、`awk` 和 `git`，没有 `datasets`、`minimap2`、`samtools`、`bcftools`、`bedtools`、GenMap 或 Java。

## 实际运行

| 检查 | 结果 |
|---|---|
| 38 份手册中 119 个代码块的 `bash -n` 和 Python 编译 | 118 个通过。1 个失败：手册 09 的 `pggb ... -n <number_of_haplotypes>`，因为 `<...>` 是 shell 重定向。 |
| 手册 01 第一天对 2026-11-14 快照的 `awk`，已设置 `REPO` | 209 行染色体级记录。 |
| 手册 27 第一天的计数 | 属：Ampelopsis 1、Cissus 3、Muscadinia 7、Parthenocissus 1、Tetrastigma 6、Vitis 139。等级：Chromosome 111、Complete 2、Complete Genome 1、Contig 16、Scaffold 27。第 3 列是属，第 5 列是等级。 |
| 手册 28 的 Python 代码块，使用 NCBI Datasets 分类单元 3602 的实时报告 | HTTP 200。364 个组装，没有下一页。输出写成新的 TSV。 |
| 手册 08 第一天的下载 | HTTP 200。含表头的行数：PRJNA393611 477、PRJNA994294 325、PRJEB95058 207、PRJNA321480 13、PRJNA373967 444、PRJNA385116 8、PRJNA390884 2。PRJEB95058 有 206 个 run、205 个 BioSample。 |
| 手册 13 第一天的下载 | HTTP 200。含表头的行数：PRJNA527006 67、PRJNA399599 96、PRJEB106155 26、PRJNA321480 13、PRJNA663442 5、PRJEB59893 5、PRJNA847341 46。使用手册的字段列表时，`cut -f3,4` 得到样本标题和文库策略。 |
| 手册 31 第一天的配对计数，使用手册的字段列表 | PRJNA1021789：72 个同时有 PacBio 和 Illumina WGS 的 BioSample。PRJNA1219332：26 个配对。按这个 PacBio 加 Illumina 的规则，PRJEB106155 和 PRJEB100755 为 0 个配对。 |
| 手册 32 第一天的物种汇总 | HTTP 200。第 3 列是 `scientific_name`。16 个学名，475 个 run。 |
| 手册 33 第一天的对照检索 | HTTP 200。19 行匹配 control、mock 或 uninoculated。SRR34726563 是对照 run，但 `base_count` 为 0。 |
| 手册 37 第一天的 UniProt 计数 | HTTP 200。2,404 行带有 AlphaFold DB 交叉引用。 |
| 手册 29 和手册 30 的合成小表 | 文件存在时，列计数可以运行。没有 `slot_table.tsv` 时，`awk` 以 cannot open 退出。 |
| `handbooks/` 中的相对链接 | 411 个相对链接，缺失 0 个。 |
| 手册中的非 DOI 网址 | 检查 162 个。159 个返回 HTTP 200。3 个返回 HTTP 403：Zenodo API 记录 13982444 和 7751391，以及 est-sfs 的 SourceForge 页面。 |
| 经 DataCite 检查的 Zenodo 和 figshare DOI | 10.5281/zenodo.10846425、13982444、8065808、7751391、18590277，以及 10.6084/m9.figshare.33329247，均为 HTTP 200。 |
| 手册引用的其他 ENA 研究 | PRJEB107006、PRJEB88780、PRJNA1178252、PRJNA256276、PRJNA984685 的 filereport 返回 HTTP 200。PRJEB123002 的 `read_run` 只返回表头：该研究有分析文件，没有读长 run。ENA 浏览页返回 HTTP 200。 |

## 只与文档核对

| 项目 | 核对内容 |
|---|---|
| NCBI `datasets download genome accession ... --include genome --filename ...` | NCBI Datasets 命令行文档列出了 `--include` 和 `--filename`。这里没有安装该工具，因此没有运行下载。 |
| PGGB `-n` | PGGB README 把 `-n` 说明为单倍型数。没有运行 PGGB。 |
| GenMap `index -F -I` 和 `map -K -E -I -O -t -bg` | GenMap 仓库页面显示了这些参数，其中包括用于 bedGraph 的 `-bg`。没有运行 GenMap。 |
| 手册后面几天点名的工具 | 没有安装，也没有运行。手册中的这些命令仍是起点。 |
| 手册 34 对 Ctyper 和 PATs 的 `git clone` | 没有克隆。网址检查中，这两个 GitHub 仓库页面返回 HTTP 200。 |

## 没有做的事

- 没有修改根目录的 `README.md`、`README.zh.md` 和 `handbooks/README.md`，因为那会写入已有文件。新增页面是 `handbooks/GETTING_STARTED.md` 和 `handbooks/FIRST_DAY_COMPANION.md`。根目录 README 没有链接到它们。
- 没有修改已有手册。手册 09 的占位符和缺失的第一天命令，改在补充说明里写出。
- 这一轮没有逐条重新检查 DOI 落地页。
