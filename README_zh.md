<div align="center">

# 具身视听导航（AVN）开放学术资源库

**Awesome-Audio-Visual-Navigation：中英双语、可复核的具身视听导航（1997–2026）文献元数据索引（297 篇）、权威规范化 BibTeX、官方开源代码与数据集索引（G01–G62 / R1–R62）、三轮文献消化证据库及可复现性校验脚本**

<p>
  <strong>🌐 Language / 语言切换：</strong>
  <a href="./README.md"><b>English</b></a> &nbsp;|&nbsp;
  <a href="./README_zh.md"><b>简体中文（当前）</b></a>
</p>

<p>
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="https://github.com/xiaoxu819/Awesome-Audio-Visual-Navigation/releases/tag/v1.2.0-avn-corpus-2026"><img src="https://img.shields.io/badge/Release-v1.2.0--avn--corpus--2026-0550ae?style=flat-square" alt="Release v1.2.0"></a>
  <img src="https://img.shields.io/badge/Papers-297%20Curated%20Metadata-1f6feb?style=flat-square" alt="Papers: 297 Metadata">
  <img src="https://img.shields.io/badge/Code%20%26%20Datasets-162%20Papers%20%2B%2062%20Platforms-2da44e?style=flat-square" alt="Code and Datasets">
  <img src="https://img.shields.io/badge/BibTeX-LaTeX%20%26%20Crossref%20Verified-8250df?style=flat-square" alt="BibTeX Verified">
  <img src="https://img.shields.io/badge/Coverage-1997--2026%20(Cutoff%202026--11--25)-0969da?style=flat-square" alt="Coverage">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-CC%20BY%204.0%20%2F%20MIT-d97706?style=flat-square" alt="License"></a>
  <a href="./README.md"><img src="https://img.shields.io/badge/Language-EN%20%2F%20%E4%B8%AD%E6%96%87-cf222e?style=flat-square" alt="Bilingual"></a>
</p>

<p>
  <a href="#-仓库分模块目录架构">目录结构</a> ·
  <a href="./02_catalogs_and_code/README.md">297 篇分类索引</a> ·
  <a href="./02_catalogs_and_code/open_source_code_repositories.md">开源代码专表 (162 篇)</a> ·
  <a href="./02_catalogs_and_code/datasets_simulators_code_G01_G62.md">数据集与仿真器 (G01–G62)</a> ·
  <a href="./01_bibliography/avnav_references_normalized.bib">规范化 BibTeX</a> ·
  <a href="./03_evidence_base/README.md">三轮证据库</a> ·
  <a href="./04_foundational_deep_reads/README.md">6 篇奠基精读</a>
</p>

</div>

---

## 🎯 项目定位与顶刊开放科学标准

**Awesome-Audio-Visual-Navigation** 是面向 **具身视听导航（Embodied Audio-Visual Navigation, AVN）** 及相关交叉领域（机器人主动听觉、三维空间音频与脉冲响应 RIR 建模、视觉语言导航 VLN、纯视觉与开放词汇导航、具身仿真与评测协议）的**开放、版本化、全流程可审计**学术元数据资源库。

本仓库对标国际权威期刊的开放研究数据可用性与长期可复现性规范构建，**仅公开托管客观书目元数据、官方出版商 DOI/链接、规范化 BibTeX、结构化证据表与统计复现脚本（不托管、不分发任何第三方受版权保护论文原文 PDF）**：

1. **网页直读的中英双语全景索引**：将全部 **297 篇论文**（`A01–F18`，`P001–P297`）、**607 个官方访问链接**（DOI / arXiv / 出版商主页，100% 论文全覆盖）、**162 篇论文经逐条核验的 191 个官方开源代码与项目主页链接**，以及 **G01–G62（配套综述附表中亦一对一编为 R1–R62）共 62 项仿真器/数据集/声场工具（73 个官方链接）** 渲染为可直接点击的 Markdown 表格，并同步提供机器可读的 CSV / JSON 总表。
2. **出版级规范化 BibTeX**：提供唯一权威最新版 [`avnav_references_normalized.bib`](./01_bibliography/avnav_references_normalized.bib)（297 条），经 Crossref REST API、arXiv API、OpenAlex、dblp 四源交叉核验，实现全字段纯 ASCII 规范化、零 `doi`+`url` 冗余，并在 TeX Live 2026 标准作者-年份制 BibTeX 流程下实测零错误通过（兼容 Elsevier `elsarticle-harv`、`natbib` 及 Zotero/JabRef）。
3. **透明筛选与三轮全库证据库**：完整公开 `3,239` 条初检 → `2,198` 条去重与初筛候选 → `304` 篇全文候选 → **`297` 篇锁定语料**的透明筛选过程（显式记录 7 篇无公开/机构全文的剔除原因），开放三轮文献消化总库（`M0–M6`）、正交**证据质量分级（`E1/E2/E3a/E3b`）**、**物理真机部署五级分层（`35/5/15/54/188`）**以及 A 类 46 篇核心 AVN 的 **8×7 主机制 × 首要失败诊断精确矩阵**。
4. **六篇视听导航奠基论文交互式双语精读**：内置单文件离线交互网页报告，对 **SAVi、SAVN-CE/MAGNet、BeDAViN/ENMuS³、RAVN、FA-AFP、BCNav** 六篇里程碑工作进行中英双语逐句精读与复现工程拆解。
5. **自动化可复现性校验脚本（`scripts/reproduce_corpus_stats.py`）**：一键复现并校验四大板块分布（`46/103/130/18`）、五级物理执行分层（`35/5/15/54/188`）、证据等级分布（`154/106/31/6`）、BibTeX 与 `G01–G62` 闭合账目；全库轻量克隆仅 `< 15 MB`。

---

## 🗺️ 视听导航研究领域分类架构

```mermaid
flowchart TD
    Root["具身视听导航研究生态 (297 篇全库论文 + 62 项平台资源, 1997-2026)"]
    S1["板块一：核心视听导航 (46 篇, 15.5%)"]
    S2["板块二：机器人听觉与空间声学 (103 篇, 34.7%)"]
    S3["板块三：视觉与语言导航对照阵营 (130 篇, 43.8%)"]
    S4["板块四：仿真器、数据集与评测基准 (18 篇 + 62 项入口)"]

    Root --> S1
    Root --> S2
    Root --> S3
    Root --> S4

    S1 --> A["A 类：核心视听导航 (A01-A46, 46 篇)"]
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
| **A 类 · 核心视听导航**（Core AVN） | `A01–A46` | **46 篇** | `13 / 6 / 10 / 17` | 19 篇 (41.3%) | [双语索引表](./02_catalogs_and_code/papers_by_category/A_core_audio_visual_navigation.md) |
| **B 类 · 机器人听觉与主动定位**（Robot Audition） | `B01–B40` | **40 篇** | `5 / 11 / 8 / 16` | 11 篇 (27.5%) | [双语索引表](./02_catalogs_and_code/papers_by_category/B_robot_audition_active_localization.md) |
| **C 类 · 空间音频与视听表征**（Spatial Audio & AV） | `C01–C63` | **63 篇** | `24 / 10 / 8 / 21` | 39 篇 (61.9%) | [双语索引表](./02_catalogs_and_code/papers_by_category/C_spatial_audio_av_representation.md) |
| **D 类 · 视觉语言导航与交互**（VLN & Interaction） | `D01–D83` | **83 篇** | `54 / 12 / 2 / 15` | 55 篇 (66.3%) | [双语索引表](./02_catalogs_and_code/papers_by_category/D_vision_language_navigation_interaction.md) |
| **E 类 · 纯视觉与开放目标导航**（Visual & Open-Vocab） | `E01–E47` | **47 篇** | `23 / 8 / 1 / 15` | 25 篇 (53.2%) | [双语索引表](./02_catalogs_and_code/papers_by_category/E_visual_open_vocab_navigation.md) |
| **F 类 · 场景模拟与评测方法**（Simulators & Eval） | `F01–F18` | **18 篇** | `10 / 0 / 0 / 8` | 13 篇 (72.2%) | [双语索引表](./02_catalogs_and_code/papers_by_category/F_simulators_scenes_evaluation.md) |
| **论文全库合计（语料锁定截至 `2026-11-25`）** | **`A01–F18`** | **297 篇** | **`129 / 47 / 29 / 92`** | **162 篇 (54.5%)** | [CSV 总表](./02_catalogs_and_code/papers_master_index.csv) · [JSON 总表](./02_catalogs_and_code/papers_master_index.json) |
| **G 类 · 数据集、仿真平台与评测工具** | `G01–G62` | **62 项** | 非论文平台资源 | **73 个官方直链** | [G01–G62 总表](./02_catalogs_and_code/datasets_simulators_code_G01_G62.md) · [CSV](./02_catalogs_and_code/datasets_simulators_code_G01_G62.csv) |

> **时间窗说明**：检索时间窗锁定为 **`1997-01` 至 `2026-11-25`**（其中 `C53` / `yang2027wacv-spatially` 系在截止日期前公开于 arXiv 并已正式录用于 WACV 2027，故其规范化 BibTeX 会议年份标注为 `2027`）。

---

## 📁 仓库分模块目录架构

```text
Awesome-Audio-Visual-Navigation/
├── README.md                                  # 英文主门户（国际学术标准双语呈现）
├── README_zh.md                               # 简体中文完整镜像门户（本页）
├── LICENSE                                    # CC BY 4.0 主许可证（原创文档、索引、BibTeX 与证据整理）
├── LICENSE-CODE                               # MIT 许可证（配套辅助脚本与代码）
├── COPYRIGHT_AND_FAIR_USE.md                  # 中英双语：纯元数据托管政策与版权归属声明
├── CITATION.cff                               # GitHub 侧边栏原生“Cite this repository”标准元数据
├── CONTRIBUTING.md                            # 中英双语：社区论文、开源代码与元数据 PR 贡献规范
│
├── scripts/
│   └── reproduce_corpus_stats.py              # 一键复现与核验 R3 全库统计口径的 Python 脚本
│
├── 01_bibliography/                           # 【模块一】权威规范化 BibTeX 文献库与交叉核验审计
│   ├── README.md                              # LaTeX (natbib / elsarticle-harv) 与 Zotero / JabRef 导入指南
│   ├── avnav_references_normalized.bib        # 最新权威版 297 条规范化 BibTeX（纯 ASCII，零错误）
│   └── audit/                                 # 核验规范化报告、163 处变更 CSV、DOI 页码与人工校验清单
│
├── 02_catalogs_and_code/                      # 【模块二】297 篇论文链接、开源代码与 G01–G62 资源总表（网页直读）
│   ├── README.md                              # 总览与链接去噪核验说明
│   ├── papers_master_index.csv                # 297 篇全字段双语机器可读 CSV 总表（含 E1-E3b 与 T1-T5）
│   ├── papers_master_index.json               # 结构化 JSON 总表（支持文献计量与二次开发）
│   ├── open_source_code_repositories.md       # 专表：162 篇论文的 191 个已核实官方开源代码/项目链接
│   ├── datasets_simulators_code_G01_G62.md    # G01–G62 数据集、仿真器、实测 RIR 与真机校准平台（73 链接）
│   ├── datasets_simulators_code_G01_G62.csv   # 对应结构化 CSV
│   └── papers_by_category/                    # A–F 六大专题网页直读双语 Markdown 导航表
│
├── 03_evidence_base/                          # 【模块三】三轮全库文献消化证据库与筛选溯源
│   ├── README.md                              # M0–M6、E1–E5 与五级物理真机证据体系导览
│   ├── structured_exports/                    # 网页直读：全库统计总览表 & A 类 46 篇 8×7 主机制×失败诊断矩阵
│   ├── screening_and_alignment/               # 297 篇对齐清单 CSV & 7 篇无全文透明剔除日志
│   ├── master_evidence_base/                  # 三轮全库文献消化总库（P001–P297）& 893 链接文献集原件 (.docx)
│   └── round_by_round_digests/                # 第 1–3 轮原始分轮消化档案（.docx，已清洗本地路径）
│
└── 04_foundational_deep_reads/                # 【模块四】6 篇视听导航奠基论文逐句精读与复现分析报告
    ├── README.md                              # SAVi、SAVN-CE、ENMuS³、RAVN、FA-AFP、BCNav 导览与打开指引
    └── index.html                             # 6.03 MB 单文件离线交互式双语精读网页
```

---

## 🔬 学术可复核性与方法学亮点

### 1. 出版级规范化 BibTeX 快速引用示例（兼容标准 `natbib` 与 `elsarticle-harv`）
```latex
\documentclass{article}
\usepackage[authoryear]{natbib}
\begin{document}
  具身视听导航基准正从离散网格 SoundSpaces~\citep{chen2020eccv-soundspaces} 与间歇语义目标
  SAVi~\citep{chen2021cvpr-semantic}，演进至连续空间 SAVN-CE~\citep{zeng2026cvpr-semantic}
  与多声源噪声实录基准 BeDAViN/ENMuS$^3$~\citep{shi2025aaai-audiovisual}。
  \bibliographystyle{plainnat} % 亦兼容 elsarticle-harv / IEEEtranN 等标准样式
  \bibliography{avnav_references_normalized}
\end{document}
```
- **297 条完整覆盖**：会议论文 `226` 条、期刊论文 `40` 条、预印本/技术报告 `31` 条（正式出版 `260`、E3a 预印本 `31`、E3b 已录用待刊 `6`；已同步 `bi2026arxiv-audiogs` IEEE ICME 2026 双时点注记）；
- **226 / 226 个 DOI 全量核验**，全字段纯 ASCII 编码且零 `doi+url` 重复链接，在 TeX Live 2026 标准作者-年份制 BibTeX 流程下零错误通过。

### 2. 四阶段筛选透明度、证据等级与五级真机部署分层
- **四阶段筛选漏斗**：初始检索 `3,239` 条 → 候选 `2,198` 条（`-1,041`）→ 初选 `289` 篇（`-1,909`）+ 补充 `15` 篇（`304` 篇）→ 透明剔除 `7` 篇无公开或机构全文原件（详见 [`pdf_alignment_and_exclusions.md`](./03_evidence_base/screening_and_alignment/pdf_alignment_and_exclusions.md)）→ 最终锁定 **`297` 篇经本地全文核验的文献**（`46` 板块一 + `103` 板块二 + `130` 板块三 + `18` 板块四）。
- **物理真机五级证据分层（R3 审计基线）**：全库 297 篇呈 **`35`（T1, 11.8%）+ `5`（T2, 1.7%）+ `15`（T3, 5.1%）+ `54`（T4, 18.2%）+ `188`（T5, 63.3%）= 297**（`Tier 4 + Tier 5 = 242`，占 `81.5%`）。核心视听导航 A 类 46 篇中仅 **`4` 篇（`8.7%`，均为轮式平台）** 开展多回合定量真机测试，严格四条件编码下仅 `1/46`（`FA-AFP`，规则停止）达标、`0/46` 确认使用学得 `Stop` 动作（`BeDAViN A19` 归 `Tier 5`、`OmniEcho A40` 归 `Tier 3`）。
- **正交证据质量分级**：`E1` `154` 篇 + `E2` `106` 篇 + `E3a` `31` 篇 + `E3b` `6` 篇 = `297` 篇（`A02` 为 `E1`，`A41`/`A27` 为 `E3b`）。完整统计与 **8×7 主机制 × 首要失败诊断矩阵**可直接在网页端查阅：[`corpus_statistics_summary.md`](./03_evidence_base/structured_exports/corpus_statistics_summary.md) · [`core_avn_mechanism_failure_matrix.md`](./03_evidence_base/structured_exports/core_avn_mechanism_failure_matrix.md)。

### 3. 一键克隆与统计复现（全库仅 `< 15 MB`）
本仓库不含任何第三方 PDF 原文，普通克隆即可秒级完成并本地运行复现校验：
```bash
git clone https://github.com/xiaoxu819/Awesome-Audio-Visual-Navigation.git
cd Awesome-Audio-Visual-Navigation
python scripts/reproduce_corpus_stats.py
```

### 4. 六篇视听导航奠基论文双语精读
下载 [`04_foundational_deep_reads/index.html`](./04_foundational_deep_reads/index.html) 并在本地浏览器双击打开（或通过 GitHub Pages 在线访问），即可交互式阅览 **SAVi (`A04`)**、**SAVN-CE / MAGNet (`A06`)**、**BeDAViN & ENMuS³ (`A19`)**、**RAVN (`A26`)**、**FA-AFP (`A36`)** 与 **BCNav (`A37`)** 的逐句中英精读与复现分析。

---

## ⚖️ 开源协议与纯元数据合规声明

- **原创整理内容（`CC BY 4.0`）**：本仓库全部原创双语目录、规范化 BibTeX 元数据、结构化证据摘要与精读报告采用 [CC BY 4.0 协议（`LICENSE`）](./LICENSE) 开放共享。
- **代码与脚本（`MIT License`）**：[`scripts/reproduce_corpus_stats.py`](./scripts/reproduce_corpus_stats.py) 等配套工具脚本与社区代码贡献采用 [MIT 协议（`LICENSE-CODE`）](./LICENSE-CODE)。
- **不托管第三方论文 PDF**：自 `v1.1.0-avn-corpus-2026` 起，本公开仓库不存储、不分发任何第三方受版权保护论文 PDF，100% 条目均提供官方 DOI / arXiv / 出版商正版链接。详见 [`COPYRIGHT_AND_FAIR_USE.md`](./COPYRIGHT_AND_FAIR_USE.md)。

---

## 📝 学术引用

点击 GitHub 页面右侧栏 **"Cite this repository"** 按钮（由 [`CITATION.cff`](./CITATION.cff) 自动驱动），或引用 `v1.2.0-avn-corpus-2026` 语料快照：

```bibtex
@misc{avn_corpus_2026,
  author       = {{Awesome-Audio-Visual-Navigation Maintainers (xiaoxu819)}},
  title        = {{Awesome-Audio-Visual-Navigation: A Curated Bilingual Literature Corpus, Normalized BibTeX, Open-Source Code \& Dataset Index, and Structured Evidence Base for Embodied Audio-Visual Navigation (1997--2026)}},
  year         = {2026},
  version      = {v1.2.0-avn-corpus-2026},
  howpublished = {\url{https://github.com/xiaoxu819/Awesome-Audio-Visual-Navigation}},
  note         = {Locked corpus cutoff: 2026-11-25 (297 metadata-indexed studies, 62 platform/dataset entries)}
}
```

> *注：配套同行评审综述论文正式发表后，将在此处同步更新期刊卷期、页码与正式 DOI 引用信息。*

---

## 🤝 社区贡献

欢迎提交 `2026-11-25` 之后的最新视听导航论文元数据、官方开源代码仓库链接、仿真器入口及预印本正式发表后的 BibTeX 更新！提交前请参阅 [`CONTRIBUTING.md`](./CONTRIBUTING.md)。
