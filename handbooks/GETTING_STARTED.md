# Getting started with the handbooks · 操作手册入门

English | 中文见下

This page is for a person who wants to start one project in the first week. It covers the working environment, how to choose among the projects, and where the first-day notes are. The project pages remain the source for scope, gates and status. The 38 handbooks are listed in [README.md](README.md).

## 1. Environment

Work on a Linux machine or a cluster login node with these tools already present: `bash`, `curl`, `python3`, `awk`, `git`. The day-1 commands in the handbooks use only these, plus public web services.

Later days name specialist tools (for example NCBI `datasets`, `minimap2`, `samtools`, `bcftools`, `bedtools`, GenMap, PGGB). Install those on the compute site you will actually use, and record the version of each one in one environment file. Do not treat a command in a handbook as tested on your machine until `tool --help` matches the flags written there.

Clone this repository once, then work outside it:

```bash
git clone https://github.com/Xuzhen-Li/vitis-open-directions.git
export REPO="$PWD/vitis-open-directions"
mkdir -p ~/vod_work
```

`REPO` must point at the clone. Handbooks 01 and 27 stop with a message if it is unset.

Rules that apply to every project:

- Write outputs as new files in `~/vod_work/pNN`. Do not write results into the repository clone.
- `unzip -n` and Python `open(..., "x")` refuse to replace an existing file. If a command stops because the output already exists, keep the old file and choose a new name.
- Reference genome, unless a handbook says otherwise: [GCF_030704535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030704535.1/) (PN_T2T).
- Population work uses the three panels of project 08: `panel_dedup_clone`, `panel_unrelated_2nd` (KING kinship < 0.0884) and `panel_single_callset`. Do not merge the MAF-filtered PRJEB123002 call set with re-called WGS data. PRJEB123002 has analysis VCF files and no read runs, so an ENA `read_run` report for it is empty.
- Lock thresholds in the preregistration before looking at pilot results.

Before using column numbers on an ENA table, print the header:

```bash
awk 'NR==1' study.filereport.tsv
```

The column order is the order of the `fields=` list in that handbook's own `curl` command. A table downloaded with a different field list will make the same `awk` columns point at the wrong fields.

## 2. How to choose a project

Start with the two base layers unless you already have their outputs:

1. [Handbook 28](28_hq_genome_inclusion_panels.md) builds the assembly panels. Many assembly projects wait for `ruleD_rebuild.tsv`, `primaries_249.tsv` and the panel files. Those files are outputs of handbook 28. They are not stored in this repository.
2. [Handbook 08](08_harmonised_sample_panel.md) builds the sample panels used by the population projects.

Then follow the order on [START_HERE.md](../START_HERE.md):

- After 28 and 08: 23 parentage, 24 recombination maps, 25 TE annotation methods.
- New directions: 31, then 32 after 05, and 35 after 24. Also 33 and 34.
- Reframed studies: 05 with 29, 13, 17 with 10, 18 with 01 and 02, 16, 20.
- Later new directions: 36, 37, 38.

A practical first choice, if you have no preference:

| If you want to… | Start with | Why |
|---|---|---|
| Build shared inputs | 28, then 08 | Other handbooks read their output files |
| Work from assemblies only | 01 or 27 after the 28 pilot list | Day 1 reads files already in this repository |
| Work from public run metadata | 31 or 32 | Day 1 is an ENA metadata query, no genome download |
| Avoid a paused or archived line | Read the project `STATUS.md` first | Some pages still carry an older banner; see below |

Some project pages still show **Archived / Closed (2026-12-16)**, while the 2026-12-28 catalogue gives those projects a later class. Project 18 stays paused, and the STR caller for project 31 is not settled. These points are listed in [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md). They were decided on 2027-01-02: 01, 02 and 10 are reopened, and their 2026-12-16 markers are kept only as records; 04, 07, 09, 15, 21 and 22 stay closed, with 09 kept as a teaching example; 11, 12, 20 and 26 stay closed and can restart only after they are reframed; 06 is closed as scooped; 18 stays paused. Project 31 compares HipSTR and ConSTRain instead of committing to one short-read tool. The current status of all 38 projects is the last column of the catalogue in [README.md](../README.md). Read the latest `STATUS.md` and do not treat a handbook as permission to reopen a project.

## 3. First day

[FIRST_DAY_COMPANION.md](FIRST_DAY_COMPANION.md) lists, for each of the 38 handbooks, the input that day 1 expects, the file it should leave behind, and the place a beginner is likely to get stuck. Use it together with the handbook, not instead of it.

[DAY1_VERIFICATION_20270101.md](DAY1_VERIFICATION_20270101.md) records which day-1 commands were actually run on a small public or synthetic input, and which were only compared with documentation.

---

# 操作手册入门

本页给第一周要开始某一个课题的人使用。内容包括工作环境、如何在课题之间做选择，以及第一天的补充说明放在哪里。范围、门槛和状态仍以课题页为准。38 份手册的目录在 [README.md](README.md)。

## 1. 环境

在已有这些工具的 Linux 机器或集群登录节点上工作：`bash`、`curl`、`python3`、`awk`、`git`。手册里第一天的命令只用这些工具和公共服务。

后面几天会用到专门的软件，例如 NCBI `datasets`、`minimap2`、`samtools`、`bcftools`、`bedtools`、GenMap、PGGB。在真正要计算的站点上安装，并把每个软件的版本记在同一个环境文件里。在 `tool --help` 与手册所写参数一致之前，不要把手册里的命令当成已在你的机器上验证过。

仓库只克隆一次，然后在仓库外面工作：

```bash
git clone https://github.com/Xuzhen-Li/vitis-open-directions.git
export REPO="$PWD/vitis-open-directions"
mkdir -p ~/vod_work
```

`REPO` 必须指向这份克隆。手册 01 和 27 在它未设置时会停下来并给出提示。

每个课题都适用的规则：

- 输出写成 `~/vod_work/pNN` 里的新文件。不要把结果写进仓库克隆。
- `unzip -n` 和 Python 的 `open(..., "x")` 不会替换已有文件。如果因为输出已存在而停止，保留旧文件，换一个新名字。
- 除非手册另有说明，参考基因组是 [GCF_030704535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030704535.1/)（PN_T2T）。
- 群体分析使用课题 08 的三个面板：`panel_dedup_clone`、`panel_unrelated_2nd`（KING 亲缘系数 < 0.0884）和 `panel_single_callset`。不要把按 MAF 过滤的 PRJEB123002 分型集与重新分型的 WGS 数据合并。PRJEB123002 只有分析用的 VCF，没有读长 run，所以它的 ENA `read_run` 报告是空的。
- 看试点结果之前，先在预注册里锁定阈值。

对 ENA 表格使用列号之前，先打印表头：

```bash
awk 'NR==1' study.filereport.tsv
```

列的顺序就是该手册自己的 `curl` 命令里 `fields=` 列表的顺序。如果用另一套字段下载，同样的 `awk` 列号会指到别的字段。

## 2. 如何选择课题

除非已经有这两层的产出，否则先做两个基础层：

1. [手册 28](28_hq_genome_inclusion_panels.md) 建立组装面板。许多组装类课题要等 `ruleD_rebuild.tsv`、`primaries_249.tsv` 和各面板文件。这些文件是手册 28 的产出，本仓库里没有存放。
2. [手册 08](08_harmonised_sample_panel.md) 建立群体课题所用的样本面板。

然后按 [START_HERE.zh.md](../START_HERE.zh.md) 的顺序：

- 28 和 08 之后：23 亲子鉴定、24 重组图谱、25 TE 注释方法。
- 新方向：先做 31；32 在 05 之后，35 在 24 之后。还有 33 和 34。
- 重新定位的研究：05 与 29，13，17 与 10，18 与 01 和 02，16，20。
- 稍后的新方向：36、37、38。

如果没有偏好，可以这样开始：

| 如果你想… | 从这里开始 | 原因 |
|---|---|---|
| 先做共用输入 | 先 28，再 08 | 其他手册要读它们的产出文件 |
| 只做组装 | 有了 28 的试点清单之后做 01 或 27 | 第一天读取本仓库里已有的文件 |
| 只做公开 run 的元数据 | 31 或 32 | 第一天是 ENA 元数据查询，不用下载基因组 |
| 避开暂停或归档的路线 | 先读课题的 `STATUS.md` | 有些页面仍保留较早的横幅，见下 |

有些课题页仍写着 **Archived / Closed (2026-12-16)**，而 2026-12-28 的目录给这些课题标了后来的分类。课题 18 保持暂停，课题 31 的 STR 分型工具也还没有定。这些事项列在 [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md)。它们已于 2027-01-02 决定：01、02、10 重新开放，其 2026-12-16 标记仅作为记录保留；04、07、09、15、21、22 保持关闭，09 作为教学示例保留；11、12、20、26 保持关闭，只有在重新定位之后才能重新启动；06 因已被抢先而关闭；18 保持暂停。课题 31 比较 HipSTR 和 ConSTRain，不预先选定一个短读长工具。38 个课题的当前状态见 [README.zh.md](../README.zh.md) 目录的最后一列。请阅读最新的 `STATUS.md`，不要把手册当成重新开放某个课题的许可。

## 3. 第一天

[FIRST_DAY_COMPANION.md](FIRST_DAY_COMPANION.md) 按 38 份手册分别列出第一天需要的输入、应当留下的文件，以及新手容易卡住的地方。它和手册一起用，不能代替手册。

[DAY1_VERIFICATION_20270101.md](DAY1_VERIFICATION_20270101.md) 记录了哪些第一天命令在小型公开数据或合成数据上实际运行过，哪些只和文档核对过。
