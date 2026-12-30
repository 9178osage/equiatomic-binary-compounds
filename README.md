# Equiatomic Binary Compounds

**1:1 二元化合物氧化态对照总表 | v3.0**

An independent, bilingual research dataset of 533 candidate binary compositions with an equiatomic (1:1) ratio, organized by nominal oxidation-state pairing. The project records reported experimental status and provides a reproducible, machine-readable transcription of the original report.

本项目为一份独立的中英双语化学研究数据集，以 1:1 化学计量比为范围，整理 533 个候选二元组成及其报告所列实验状态。数据按名义氧化态配对组织，并提供可机器读取的原始报告转录。

## Download / 数据与报告

- [Publication copy (PDF) / 双语发布版](report-v3.0.pdf)
- [Original submitted PDF / 原始提交版](original/report-v3.0-original.pdf)
- [25 classification changes / 25 项分类变更](data/changes-v3.0.csv)
- [Summary data / 统计数据](data/summary.csv)
- [Dataset (CSV) / 533 条结构化数据](data/compounds.csv)
- [Data dictionary / 字段及复核方法](DATA_DICTIONARY.md)
- [Version history / 版本记录](CHANGELOG.md)

The publication copy removes stale v2.0 summary and headings only; the original PDF is preserved, and all 533 formula cells, colors and markers are unchanged. Run `python scripts/validate.py` to check the CSV.

发布版仅清理遗留的 v2.0 统计表和重复、错误标题；原稿原样保留，533 个化学式及颜色、脚注标记均未改动。

## Dataset summary / 数据概览

| Tier / 分组 | Isolable / 可制可存 | Detected / 已观测、难存 | Unconfirmed / 尚未实验证实 | Total / 总计 |
| --- | ---: | ---: | ---: | ---: |
| +1 / -1 | 47 | 11 | 25 | 83 |
| +2 / -2 | 86 | 14 | 12 | 112 |
| +3 / -3 | 103 | 37 | 35 | 175 |
| +4 / -4 | 19 | 18 | 6 | 43 |
| Nominal +5 / -5 | 37 | 18 | 65 | 120 |
| **Total** | **292** | **98** | **143** | **533** |

The report classifies 390 of 533 entries (73.2%, rounded) as isolable or detected. This is a descriptive statistic of the current classification, not an independently established experimental success rate.

按原报告分类，390/533 项为可制可存或已观测，约占 73.2%。这一数值是当前数据分类的统计结果，并非独立验证所得的实验成功率。

## Scope and scientific limitations / 研究范围与局限

- The 533 entries are candidate compositions, not 533 individually demonstrated compounds. The selection is not an exhaustive catalog of all binary compounds.
- Oxidation-state tiers are an organizing convention. In particular, the nominal ±5 tier includes borides and intermetallic phases; it does not assign literal ±5 oxidation states to those materials.
- The blue category combines observed species and/or metastable or difficult-to-store materials. It is not a uniform measure of stability; radioactivity and chemical stability are distinct attributes.
- A composition alone does not establish a discrete phase, a stable crystal, or a particular oxidation state. Some entries may represent solid solutions or gas-phase species.
- The statuses are transcribed from the author's v3.0 report. The CSV has been checked for completeness, uniqueness and count consistency; it has **not** undergone a full independent 533-entry literature verification or peer review. Entry-level citations remain to be added or checked.
- The dataset is for education and literature-based research; it does not provide instructions for handling hazardous or radioactive substances.

上述 533 项是候选组成而非 533 种已经证实的化合物，亦不是二元化合物的穷尽目录。分组中的名义氧化态只是组织方式，尤其不代表硼化物或金属间相真的具有 ±5 价态。蓝色包含已检测、亚稳或难以保存等不同情形，放射性与化学稳定性应分别评价。本 CSV 已完成原报告转录、计数及去重校验，但尚未完成全部 533 项独立文献验证，也未经过同行评议。请勿将本数据作为危险物质或放射性物质的操作指南。

## Contributing / 参与完善

Corrections and evidence are welcome through GitHub Issues. Please specify the formula or entry ID, current classification, proposed change, and a verifiable DOI, database accession or primary literature link. Distinguish experimental observation from theoretical predictions and identify the physical phase when possible.

欢迎通过 Issues 提交纠错与文献证据。请提供化学式或条目 ID、当前分类、建议变更，以及可核查的 DOI、数据库编号或原始文献链接，并区分理论预测与实验观测。

## Attribution and license / 署名与许可

Project author / 项目作者: `9178osage` (GitHub handle).

Recommended citation: 9178osage. *Equiatomic Binary Compounds: 1:1 Binary Compounds by Oxidation States*, v3.0 (2026). GitHub repository.

Original compilation, report and project documentation: [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE.md). Third-party publications and data retain their respective rights.
