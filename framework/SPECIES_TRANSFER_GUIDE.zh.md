# 把框架迁移到其他物种

撰写于 2026-11-21（UTC+8）。[English](SPECIES_TRANSFER_GUIDE.md)

以下流程可将任意新物种从空白起点推进至一份已完成排序、可直接进入预注册的研究方向清单。完整成稿的页面形态可参见 [examples/vitis/](../examples/vitis/) 中的葡萄范例。

## 步骤

1. 阅读 [README.zh.md](../README.zh.md) 与 [START_HERE.zh.md](../START_HERE.zh.md) 中的工作规则：先完成预注册再开展分析，证据日志仅作追加，未打开核实的 DOI 一律标为 [待确认]，仅使用公开数据，严禁编造任何数值。
2. 填写 [templates/SPECIES_INTAKE_CHECKLIST.md](../templates/SPECIES_INTAKE_CHECKLIST.md)，逐项盘点参考基因组、群体面板、转录组、细胞器基因组、表型、繁殖系统及数据访问限制。
3. 通过数据库 API 逐一核验清单中的所有输入数据，并标定唯一状态（`available`、`portal`、`blocked` 或 `not found`，参见 [GAP_FRAMEWORK.zh.md](GAP_FRAMEWORK.zh.md)），同时记录登录号、所用 API、核查日期及文件大小。
4. 对照 [GAP_FRAMEWORK.zh.md](GAP_FRAMEWORK.zh.md) 的六个维度逐项排查，为每个候选缺口填写一份 [templates/GAP_AUDIT_TEMPLATE.md](../templates/GAP_AUDIT_TEMPLATE.md)。
5. 结合 Crossref 或 DataCite 元数据记录与论文全文核查既有文献，并记录完整的检索式与检索日期。
6. 整理该物种的未收入清单（列出已被已有研究覆盖或公开数据无法支撑的方向，并附对应文献）以及候选方向清单。
7. 依据 [EVALUATION_RUBRIC.zh.md](EVALUATION_RUBRIC.zh.md) 对所有候选方向打分，完成独立复评，并注明日期将分数冻结。
8. 为每个保留方向撰写项目页与状态页；项目页须写明研究缺口、已有工作、科学问题、假设与判据、数据集、分析步骤、论文拆分、风险评估及集群运行计划。
9. 在查看任何主要结果之前填写 [templates/PREREGISTRATION.md](../templates/PREREGISTRATION.md)。数据下载、校验和核对与小规模试跑参照 [templates/DATA_PREP.md](../templates/DATA_PREP.md) 与 [templates/HPC_JOBS.md](../templates/HPC_JOBS.md) 执行，并将每一步操作追加写入项目证据日志（[templates/EVIDENCE_LOG_TEMPLATE.md](../templates/EVIDENCE_LOG_TEMPLATE.md)）。

新物种的目录建议设为 `examples/<物种>/`，沿用葡萄范例的结构，包含 `data/`、`analyses/`、`projects/` 以及索引页、排序页、默认值页和未收入清单。

## 没有外网时

许多模型会话与集群计算节点无法直接访问外部数据库。在离线环境下：

- 所有未能在线实测的登录号与 DOI 一律标为 [待确认]。
- 写出明确的查询命令，便于移交至联网登录节点执行，例如：

```bash
# 项目下的测序 run 与 FASTQ 大小（ENA portal API）
curl -s "https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJNAxxxxxx&result=read_run&fields=run_accession,instrument_platform,fastq_bytes,fastq_md5&format=tsv"
# 组装概要（NCBI Datasets 命令行工具）
datasets summary genome accession GCF_xxxxxxxxx.x
# Zenodo 记录的文件列表
curl -s "https://zenodo.org/api/records/RECORD_ID"
# DOI 记录
curl -s "https://api.crossref.org/works/DOI_HERE"
```

- 待核查结果返回后再进入候选方向打分与预注册。
