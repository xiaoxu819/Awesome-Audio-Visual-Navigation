<div align="center">

# 具身视听导航（AVN）开放学术资源库

**Awesome-Audio-Visual-Navigation：中英双语、可复核的具身视听导航（1997–2026）文献元数据索引（303 篇 = 297 基线 + 6 F01 补筛）、权威规范化与闭合 BibTeX 套件（303 语料 / 308 总库）、官方开源代码与数据集索引（G01–G62 / R1–R62）、52 篇核心实机协议台账、12 篇跨分类对照台账及离线复现校验脚本**

<p>
  <strong>🌐 Language / 语言切换：</strong>
  <a href="./README.md"><b>English</b></a> &nbsp;|&nbsp;
  <a href="./README_zh.md"><b>简体中文（当前）</b></a>
</p>

<p>
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="https://github.com/xiaoxu819/Awesome-Audio-Visual-Navigation/releases/tag/v1.3.1-avn-corpus-2026"><img src="https://img.shields.io/badge/Release-v1.3.1--avn--corpus--2026-0550ae?style=flat-square" alt="Release v1.3.1"></a>
  <img src="https://img.shields.io/badge/Papers-303%20Curated%20Metadata%20(297%2B6)-1f6feb?style=flat-square" alt="Papers: 303 Metadata">
  <img src="https://img.shields.io/badge/Code%20%26%20Datasets-164%20Papers%20%2B%2062%20Platforms-2da44e?style=flat-square" alt="Code and Datasets">
  <img src="https://img.shields.io/badge/BibTeX-308%20Master%20%7C%200%20Errors-8250df?style=flat-square" alt="BibTeX Verified">
  <img src="https://img.shields.io/badge/Coverage-1997--2026%20(Cutoff%202026--11--25)-0969da?style=flat-square" alt="Coverage">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-CC%20BY%204.0%20%2F%20MIT-d97706?style=flat-square" alt="License"></a>
  <a href="./README.md"><img src="https://img.shields.io/badge/Language-EN%20%2F%20%E4%B8%AD%E6%96%87-cf222e?style=flat-square" alt="Bilingual"></a>
</p>

<p>
  <a href="#-仓库分模块目录架构">目录结构</a> ·
  <a href="./02_catalogs_and_code/README.md">303 篇分类索引</a> ·
  <a href="./02_catalogs_and_code/open_source_code_repositories.md">开源代码专表 (164 篇)</a> ·
  <a href="./02_catalogs_and_code/datasets_simulators_code_G01_G62.md">数据集与仿真器 (G01–G62)</a> ·
  <a href="./01_bibliography/README.md">BibTeX 套件 (303 / 308)</a> ·
  <a href="./03_evidence_base/README.md">证据库与 52 篇实机协议</a> ·
  <a href="./04_tables_and_matrices/cross_taxonomy_12_studies.csv">12 篇跨分类对照</a> ·
  <a href="./04_foundational_deep_reads/README.md">6 篇奠基精读</a>
</p>

</div>

---

## 🎯 项目定位与开放科学标准（`v1.3.1-avn-corpus-2026`）

**Awesome-Audio-Visual-Navigation** 是面向 **具身视听导航（Embodied Audio-Visual Navigation, AVN）** 及相关交叉领域（机器人主动听觉、三维空间音频与脉冲响应 RIR 建模、视觉语言导航 VLN、纯视觉与开放词汇导航、具身仿真与评测协议）的**开放、版本化、全流程可审计**学术元数据资源库。

**`v1.3.1-avn-corpus-2026`**（`2026-12-16`）在 **`v1.3.0-avn-corpus-2026`**（`2026-12-15`）303 篇全库基线（**`303` 篇全库语料 = `297` 篇原始筛选基线 + `6` 篇 F01 独立有界补筛核心文献；检索截止日冻结于 `2026-11-25`；`308` 条总库闭合 BibTeX**）之上，保持 303 篇全库、BibTeX 与目录不变，正式同步 `core_52_protocols_evidence.csv`（`61 -> 62` 条协议 + `c2_evidence_status` 列、`A32` 表 1 `16–70 m²`/§§4.1–4.4 试次更正及 `A50` 表 V `EDFNR=0.10` 原表可还原性限定）、`f01_supplemental_screening_ledger.csv`（`F01-R032/R097`）与 `scripts/reproduce_core_strict_criteria.py`（新增 `--run-counterexamples` 4 类结构性反例校验），且**绝不托管或分发任何第三方受版权保护的论文 PDF**：

1. **网页直读的中英双语全景索引**：涵盖全部 **303 篇论文**（`A01–F18`，`P001–P303`）、**618 个官方访问链接**（DOI / arXiv / 出版商主页，100% 论文全覆盖）、**164 篇论文经逐条核验的 193 个官方开源代码与项目主页链接**，以及 **G01–G62（配套综述附表一对一对应 R1–R62）共 62 项仿真器/数据集/声场工具（73 个官方链接）**，支持 GitHub 网页直读与 CSV / JSON 程序化读取。
2. **出版级规范化与闭合 BibTeX 套件**：提供 [`avnav_references_normalized.bib`](./01_bibliography/avnav_references_normalized.bib)（`303` 条语料：`229` 会议、`41` 期刊、`33` 预印本；`230` 个已核验 DOI）、[`master_references_308.bib`](./01_bibliography/master_references_308.bib)（`+5` 篇奠基文献 `FND01–FND05` = `308` 条总库）、[`main_manuscript_192.bib`](./01_bibliography/main_manuscript_192.bib)（`192` 条）、[`supplementary_material_96.bib`](./01_bibliography/supplementary_material_96.bib)（`96` 条；共享 `80` / 并集 `208`）及 [`citation_mapping_table_308.csv`](./01_bibliography/citation_mapping_table_308.csv)，全字段纯 ASCII、零 `doi+url` 冗余，在 TeX Live 2026 标准作者-年份制 BibTeX 流程（`elsarticle-harv` / `natbib`）下零错误编译通过。
3. **透明筛选、核心 52 篇实机协议与 12 篇跨分类台账**：严格分列 `297` 篇原始筛选基线（含 `-7` 篇无公开全文透明剔除日志）与 `181` 条 F01 独立有界补筛台账（[`f01_supplemental_screening_ledger.csv`](./03_evidence_base/screening_and_alignment/f01_supplemental_screening_ledger.csv)，净增 `+6` 篇 `P298–P303` / `A47–A52`），公开 [`core_52_protocols_evidence.csv`](./03_evidence_base/core_52_protocols_evidence.csv)（52 篇核心研究 / 62 条协议 `C1–C4` 与 `c2_evidence_status` 证据）、[`cross_taxonomy_12_studies.csv`](./04_tables_and_matrices/cross_taxonomy_12_studies.csv)（固定 12 篇跨分类一手对照）、正交证据分级（`159 E1 / 105 E2 / 33 E3a / 6 E3b`）、五级物理真机分层（`35/6/16/54/192`）与 A 类 52 篇 **8×7 主机制 × 首要失败诊断精确矩阵**。
4. **三脚本一键离线复现校验（`scripts/`）**：纯 Python 3.9+ 标准库零依赖，一键复核全库统计、双独立实现精确 Fisher 检验、核心 52 篇严格四条件动态推导（无硬编码/无预填布尔值）、BibTeX 闭合及 9 组负向反例 + 1 组正向行重排拦截。
5. **六篇视听导航奠基论文交互式双语精读**：保留单文件离线交互网页报告，对 **SAVi、SAVN-CE/MAGNet、BeDAViN/ENMuS³、RAVN、FA-AFP、BCNav** 六篇里程碑工作进行中英双语逐句精读与复现拆解。

---

## 🗺️ 视听导航研究领域分类架构

```mermaid
flowchart TD
    Root["具身视听导航研究生态 (303 篇全库论文 = 297 基线 + 6 F01 + 62 项平台资源, 1997-2026)"]
    S1["板块一：核心视听导航 (52 篇, 17.2%)"]
    S2["板块二：机器人听觉与空间声学 (103 篇, 34.0%)"]
    S3["板块三：视觉与语言导航对照阵营 (130 篇, 42.9%)"]
    S4["板块四：仿真器、数据集与评测基准 (18 篇 + 62 项入口)"]

    Root --> S1
    Root --> S2
    Root --> S3
    Root --> S4

    S1 --> A["A 类：核心视听导航 (A01-A52, 52 篇)"]
    S2 --> B["B 类：机器人听觉与主动定位 (B01-B40, 40 篇)"]
    S2 --> C["C 类：空间音频与视听表征 (C01-C63, 63 篇)"]
    S3 --> D["D 类：视觉语言导航与交互 (D01-D83, 83 篇)"]
    S3 --> E["E 类：纯视觉与开放目标导航 (E01-E47, 47 篇)"]
    S4 --> F["F 类：场景模拟与评测方法 (F01-F18, 18 篇)"]
    S4 --> G["G01-G62：仿真引擎、实测声场与基准入口 (62 项)"]
```

---

## 📊 全库分类体量汇总（A–F 论文与 G01–G62 资源）

| 专题分类 | 编号区间 | 数量 | CCF-A / B / C / 未定级 | 已核实开源代码/项目 | 网页直达入口 |
|---|:---:|---:|:---:|---:|:---:|
| **A 类 · 核心视听导航**（Core AVN） | `A01–A52` | **52 篇** | `15 / 8 / 11 / 18` | 21 篇 (40.4%) | [双语索引表](./02_catalogs_and_code/papers_by_category/A_core_audio_visual_navigation.md) |
| **B 类 · 机器人听觉与主动定位**（Robot Audition） | `B01–B40` | **40 篇** | `1 / 9 / 7 / 23` | 11 篇 (27.5%) | [双语索引表](./02_catalogs_and_code/papers_by_category/B_robot_audition_active_localization.md) |
| **C 类 · 空间音频与视听表征**（Spatial Audio & AV） | `C01–C63` | **63 篇** | `34 / 8 / 6 / 15` | 39 篇 (61.9%) | [双语索引表](./02_catalogs_and_code/papers_by_category/C_spatial_audio_av_representation.md) |
| **D 类 · 视觉语言导航与交互**（VLN & Interaction） | `D01–D83` | **83 篇** | `47 / 14 / 2 / 20` | 55 篇 (66.3%) | [双语索引表](./02_catalogs_and_code/papers_by_category/D_vision_language_navigation_interaction.md) |
| **E 类 · 纯视觉与开放目标导航**（Visual & Open-Vocab） | `E01–E47` | **47 篇** | `23 / 10 / 4 / 10` | 25 篇 (53.2%) | [双语索引表](./02_catalogs_and_code/papers_by_category/E_visual_open_vocab_navigation.md) |
| **F 类 · 场景模拟与评测方法**（Simulators & Eval） | `F01–F18` | **18 篇** | `11 / 0 / 0 / 7` | 13 篇 (72.2%) | [双语索引表](./02_catalogs_and_code/papers_by_category/F_simulators_scenes_evaluation.md) |
| **论文全库合计（截至 `2026-11-25`：`297 + 6`）** | **`A01–F18`** | **303 篇** | **`131 / 49 / 30 / 93`** | **164 篇 (54.1%)** | [CSV 总表](./02_catalogs_and_code/papers_master_index.csv) · [JSON 总表](./02_catalogs_and_code/papers_master_index.json) |
| **G 类 · 数据集、仿真平台与评测工具** | `G01–G62` | **62 项** | 非论文平台资源 | **73 个官方直链** | [G01–G62 总表](./02_catalogs_and_code/datasets_simulators_code_G01_G62.md) · [CSV](./02_catalogs_and_code/datasets_simulators_code_G01_G62.csv) |

> **时间窗说明**：检索时间窗冻结为 **`1997-01` 至 `2026-11-25`**（其中 `C53` / `yang2027wacv-spatially` 系在截止日期前公开于 arXiv 并已正式录用于 WACV 2027，故其规范化 BibTeX 会议年份标注为 `2027`）。

---

## 📁 仓库分模块目录架构

```text
Awesome-Audio-Visual-Navigation/
├── README.md                                                  # 英文主门户（国际学术标准双语呈现）
├── README_zh.md                                               # 简体中文完整镜像门户（本页）
├── LICENSE                                                    # CC BY 4.0 主许可证（原创文档、索引、BibTeX 与证据整理）
├── LICENSE-CODE                                               # MIT 许可证（复现校验脚本与代码）
├── COPYRIGHT_AND_FAIR_USE.md                                  # 中英双语：纯元数据托管政策与版权归属声明
├── CITATION.cff                                               # GitHub 侧边栏原生“Cite this repository”标准元数据（v1.3.1）
├── CONTRIBUTING.md                                            # 中英双语：社区论文、开源代码与元数据 PR 贡献规范
│
├── scripts/
│   ├── reproduce_corpus_stats.py                              # 303 篇全库统计、双实现 Fisher 检验与 BibTeX 闭合校验
│   ├── reproduce_core_strict_criteria.py                      # 核心 52 篇 / 62 条协议严格 C1–C4 动态推导与反例校验
│   └── reproduce_cross_taxonomy.py                            # 12 篇跨分类对照与 9 组负向反例拦截校验
│
├── 01_bibliography/                                           # 【模块一】规范化与闭合 BibTeX 文献库（303 / 308）
│   ├── README.md                                              # LaTeX (elsarticle-harv / natbib) 与 Zotero / JabRef 导入指南
│   ├── avnav_references_normalized.bib                        # 303 条全库语料规范化 BibTeX（纯 ASCII，零错误）
│   ├── master_references_308.bib                              # 308 条总库 BibTeX（303 语料 + 5 篇奠基文献）
│   ├── main_manuscript_192.bib                                # 主稿闭合参考文献库（192 条）
│   ├── supplementary_material_96.bib                          # 补充材料闭合参考文献库（96 条）
│   ├── citation_mapping_table_308.csv                         # 308 条全量引用归属、证据等级与物理分层映射总表
│   └── audit/                                                 # 171 处变更 CSV 台账及历史 297 基线核验报告
│
├── 02_catalogs_and_code/                                      # 【模块二】303 篇论文链接、开源代码与 G01–G62 资源总表
│   ├── README.md                                              # 总览与链接去噪核验说明
│   ├── papers_master_index.csv                                # 303 篇全字段双语机器可读 CSV 总表（含 E1-E3b 与 T1-T5）
│   ├── papers_master_index.json                               # 结构化 JSON 总表（v1.3.1-avn-corpus-2026）
│   ├── open_source_code_repositories.md                       # 专表：164 篇论文的 193 个已核实官方开源代码/项目链接
│   ├── datasets_simulators_code_G01_G62.md                    # G01–G62 数据集、仿真器、实测 RIR 与真机校准平台（73 链接）
│   ├── datasets_simulators_code_G01_G62.csv                   # 对应结构化 CSV
│   └── papers_by_category/                                    # A–F 六大专题网页直读双语 Markdown 导航表
│
├── 03_evidence_base/                                          # 【模块三】结构化证据库、52 篇实机协议与筛选溯源
│   ├── README.md                                              # 证据架构导览与历史基线溯源说明
│   ├── core_52_protocols_evidence.csv                         # 52 篇核心研究 / 62 条协议 C1–C4 与 c2_evidence_status 台账
│   ├── screening_and_alignment/
│   │   ├── corpus_303_manifest.csv                            # 303 篇完整对齐清单 CSV（297 基线 + 6 F01 补筛）
│   │   ├── f01_supplemental_screening_ledger.csv              # 181 条 F01 独立有界补筛与排除台账
│   │   └── pdf_alignment_and_exclusions.md                    # 297 基线（-7）+ F01（+6）= 303 透明日志与双页码注记
│   ├── structured_exports/                                    # 网页直读：303 篇全库统计总览 & 52 篇 8×7 机制×失败矩阵
│   ├── master_evidence_base/                                  # 历史三轮 P001–P297 中文证据总库归档（.docx）
│   └── round_by_round_digests/                                # 历史第 1–3 轮原始中文消化档案（.docx，已脱敏）
│
├── 04_tables_and_matrices/                                    # 【模块四 a】跨分类对照核验台账
│   └── cross_taxonomy_12_studies.csv                          # 固定 12 篇跨分类对照与严格停机核验台账
│
└── 04_foundational_deep_reads/                                # 【模块四 b】6 篇视听导航奠基论文逐句精读报告
    ├── README.md                                              # SAVi、SAVN-CE、ENMuS³、RAVN、FA-AFP、BCNav 导览
    └── index.html                                             # 6.03 MB 单文件离线交互式双语精读网页
```

---

## 🔬 一键离线复现校验与核心实测统计

全库不含任何第三方 PDF，轻量克隆（`< 15 MB`）后仅需 Python 3.9+ 标准库即可离线运行全部 5 条复现校验命令：

```bash
git clone --branch main --depth 1 https://github.com/xiaoxu819/Awesome-Audio-Visual-Navigation.git
cd Awesome-Audio-Visual-Navigation
python -I -B scripts/reproduce_corpus_stats.py
python -I -B scripts/reproduce_core_strict_criteria.py
python -I -B scripts/reproduce_core_strict_criteria.py --run-counterexamples
python -I -B scripts/reproduce_cross_taxonomy.py
python -I -B scripts/reproduce_cross_taxonomy.py --run-counterexamples
```

### 全库与协议量化指标（`v1.3.1-avn-corpus-2026`，截止日 `2026-11-25`）
- **四板块分布（`303` = `297` 原始基线 + `6` F01 有界补筛 `P298–P303` / `A47–A52`）**：`52` 板块一（`A01–A52`）+ `103` 板块二（`B01–B40, C01–C63`）+ `130` 板块三（`D01–D83, E01–E47`）+ `18` 板块四（`F01–F18`）= `303`。
- **物理真机五级分层**：`35`（`T1`, `11.6%`）+ `6`（`T2`, `2.0%`）+ `16`（`T3`, `5.3%`）+ `54`（`T4`, `17.8%`）+ `192`（`T5`, `63.4%`）= `303`（`T1+T2 = 41 [13.5%]`；`T4+T5 = 246 [81.2%]`；核心板块一 `T1` 共 `6` 篇轮式实机：`A32, A33, A36, A37, A47, A50`；`A19` BeDAViN 归 `T5`、`A40` OmniEcho 归 `T3`、`A05` SoundSpaces 2.0 归 `T4`、`E33` SEEK 归 `T2`、`E01` SCITOS 归 `T3`）。
- **双实现双侧 Fisher 精确检验（板块一 vs 板块三+四，`math.comb` 与精确分数 `Fraction` 误差 `< 1e-12`）**：全样本 `T1+T2`（`6/52` vs `22/148`）**`p = 0.647`**（`0.647441`）；仅 `T1`（`6/52` vs `20/148`）**`p = 0.814`**（`0.814301`）；仅正式发表 `E1+E2`（`6/41` vs `17/131`）**`p = 0.795`**（`0.794983`）；剔除 `E3a`（`6/43` vs `18/133`）**`p = 1.000`**（`1.000000`）。
- **核心 52 篇严格四条件动态推导（62 条协议）**：`reproduce_core_strict_criteria.py` 直接由原始 `C1–C4`、`c2_evidence_status` 与 `stop_type` 字段动态推导（不含预填布尔或硬编码 ID），确认量化实机（`T1+T2`）为 `6/52 (11.5%)`，同协议同时满足 `C1–C4` 为 **`1/52 (1.9%)`**（仅 `A36` FA-AFP，规则峰值停机），确认学习式 `Stop` 为 **`0/52 (0.0%)`**，并支持 4 类结构性协议反例校验（`--run-counterexamples`）。
- **正交证据等级与出版状态（零空值）**：`E1 = 159`、`E2 = 105`、`E3a = 33`、`E3b = 6`；正式发表 `264`（会议 `223` + 期刊 `41`）、预印本 `33`、已录用待刊 `6`。
- **BibTeX 闭合与跨分类复核**：`303` 语料条目（`229` `@inproceedings`、`41` `@article`、`33` `@misc`；`230` 个已核验 DOI）+ `5` 篇奠基文献 = `308` 条总库（`Main = 192`、`SM = 96`、共享 `80`、并集 `208`）；`cross_taxonomy_12_studies.csv` 核定固定 `12` 篇（`10 T5 + 2 T1`，剩余核心板块一 `52 - 12 = 40`），含 6 处一手文献差异与 9 组负向反例 + 1 组正向行重排校验。
- **`v1.3.1-avn-corpus-2026` 协议台账精修说明（基于 `v1.3.0` 增量更新）**：在 `v1.3.0-avn-corpus-2026`（`2026-12-15`）基础上，`v1.3.1-avn-corpus-2026`（`2026-12-16`）在 `core_52_protocols_evidence.csv` 新增闭集 `c2_evidence_status` 列（实机闭环仅允许 `Confirmed` / `Confirmed_Absent` / `Unconfirmed`，保留 `F02-A40-REPLAY` 虚拟重放口径），将 `F02-A50-REAL` 拆分为共享 30 次公寓试验的 `F02-A50-REAL_AG`（AudioGoal，Oracle 停机，`C4=True`）与 `F02-A50-REAL_ED`（Emergency Detection，LLaVA-1.6 VLM 规则式自停，`C4=False`；并注明表 V 报告 `EDFNR=0.10`，但按所述正负各 15 例划分无法反向还原整数漏报次数），将 `F02-A32-REAL` `C3` 统一为 `Confirmed` / `Rule-based`（并更正表 1 为覆盖 `16–70 m²` 的五行搜索时间与误差记录、§§4.1–4.4 为重复次数 `3, 2, 3, 2` 的四组实验），并将 `F02-A47-REAL_AG/APG`（`depth+audio`、10 次报道测试）标记为 `c2_evidence_status=Unconfirmed`，同时在 `scripts/reproduce_core_strict_criteria.py` 新增 4 类结构性协议反例校验。
- **版本演进时间线**：`v1.1.0-avn-corpus-2026`（`2026-12-04`，纯元数据 297 篇基线）→ `v1.2.0-avn-corpus-2026`（`2026-12-14`，双语门户与校验脚本）→ `v1.3.0-avn-corpus-2026`（`2026-12-15`，303 篇语料与 308 条闭合 BibTeX）→ `v1.3.1-avn-corpus-2026`（`2026-12-16`，62 条协议严格 `C1–C4` 台账精修与结构性反例校验）。

---

## ⚖️ 开源协议与纯元数据合规声明

- **原创整理内容（`CC BY 4.0`）**：本仓库全部原创双语目录、规范化/闭合 BibTeX 元数据、结构化证据台账与精读报告采用 [CC BY 4.0 协议（`LICENSE`）](./LICENSE) 开放共享。
- **代码与脚本（`MIT License`）**：[`scripts/reproduce_*.py`](./scripts/) 等全部校验脚本采用 [MIT 协议（`LICENSE-CODE`）](./LICENSE-CODE)。
- **不托管第三方论文 PDF**：自 `v1.1.0-avn-corpus-2026` 起，本公开仓库不存储、不分发任何第三方受版权保护论文 PDF，100% 条目均提供官方 DOI / arXiv / 出版商正版链接。详见 [`COPYRIGHT_AND_FAIR_USE.md`](./COPYRIGHT_AND_FAIR_USE.md)。

---

## 📝 学术引用

点击 GitHub 页面右侧栏 **"Cite this repository"** 按钮（由 [`CITATION.cff`](./CITATION.cff) 自动驱动），或引用 **`v1.3.1-avn-corpus-2026`** 正式版本：

```bibtex
@misc{avn_corpus_2026,
  author       = {{Awesome-Audio-Visual-Navigation Maintainers (xiaoxu819)}},
  title        = {{Awesome-Audio-Visual-Navigation: A Curated Bilingual Literature Corpus, Normalized BibTeX, Open-Source Code \& Dataset Index, and Structured Evidence Base for Embodied Audio-Visual Navigation (1997--2026)}},
  year         = {2026},
  version      = {v1.3.1-avn-corpus-2026},
  howpublished = {\url{https://github.com/xiaoxu819/Awesome-Audio-Visual-Navigation}},
  note         = {Locked corpus cutoff: 2026-11-25 (303 metadata-indexed studies = 297 baseline + 6 F01 supplemental, 308 master BibTeX entries, 62 platform/dataset entries)}
}
```

> *注：配套同行评审综述论文正式发表后，将在此处同步更新期刊卷期、页码与正式 DOI 引用信息。*

---

## 🤝 社区贡献

欢迎提交 `2026-11-25` 之后的最新视听导航论文元数据、官方开源代码仓库链接、仿真器入口及预印本正式发表后的 BibTeX 更新！提交前请参阅 [`CONTRIBUTING.md`](./CONTRIBUTING.md)。
