<div align="center">

# 具身视听导航（AVN）开放学术资源库

**Awesome-Audio-Visual-Navigation：中英双语、可复核的具身视听导航（1997–2026）参考论文原文全集（297 篇）、权威规范化 BibTeX、官方开源代码与数据集索引（G01–G62）及三轮文献消化证据库**

<p>
  <strong>🌐 Language / 语言切换：</strong>
  <a href="./README.md"><b>English</b></a> &nbsp;|&nbsp;
  <a href="./README_zh.md"><b>简体中文（当前）</b></a>
</p>

<p>
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="https://github.com/xiaoxu819/Awesome-Audio-Visual-Navigation/releases/tag/v1.0.0-avn-corpus-2026"><img src="https://img.shields.io/badge/Release-v1.0.0--avn--corpus--2026-0550ae?style=flat-square" alt="Release v1.0.0"></a>
  <img src="https://img.shields.io/badge/Papers-297%20Verified%20PDFs-1f6feb?style=flat-square" alt="Papers: 297">
  <img src="https://img.shields.io/badge/Code%20%26%20Datasets-162%20Papers%20%2B%2062%20Platforms-2da44e?style=flat-square" alt="Code and Datasets">
  <img src="https://img.shields.io/badge/BibTeX-Springer%20sn--basic%20Verified-8250df?style=flat-square" alt="BibTeX Verified">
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

**Awesome-Audio-Visual-Navigation** 是面向 **具身视听导航（Embodied Audio-Visual Navigation, AVN）** 及相关交叉领域（机器人主动听觉、三维空间音频与脉冲响应 RIR 建模、视觉语言导航 VLN、纯视觉与开放词汇导航、具身仿真与评测协议）的**开放、版本化、全流程可审计**学术参考资源库。

本仓库对标 **Springer Nature《Artificial Intelligence Review》（中科院一区 Top / JCR Q1）** 的数据可用性与可复现性规范构建，提供五大核心资源模块：

1. **网页直读的中英双语全景索引**：将全部 **297 篇论文**（`A01–F18`，`P001–P297`）、**607 个官方访问链接**（DOI / arXiv / 出版商主页，100% 论文全覆盖）、**162 篇论文经逐条核验的 191 个官方开源代码与项目主页链接**，以及 **G01–G62 共 62 项仿真器/数据集/声场工具（73 个官方链接）** 渲染为可直接点击的 Markdown 表格，并同步提供机器可读的 CSV / JSON 总表。
2. **顶刊模板零警告规范化 BibTeX**：提供唯一权威最新版 [`avnav_references_normalized.bib`](./01_bibliography/avnav_references_normalized.bib)（297 条），经 Crossref REST API、arXiv API、OpenAlex、dblp 四源交叉核验，附 163 处清洗变更溯源台账，并在 TeX Live 2026 + Springer Nature `sn-basic` 下实测 **`0 warning / 0 error`**。
3. **PRISMA 透明筛选与三轮全库证据库**：完整公开 `3,239` 条初检 → `304` 篇全文候选 → **`297` 篇实有 PDF 锁定语料**的透明筛选过程（显式记录 7 篇无公开/机构全文的剔除原因），开放三轮文献消化总库（`M0–M6`）、**物理真机部署五级证据分层**以及 A 类 46 篇核心 AVN 的 **8×7 主机制 × 首要失败诊断精确矩阵**。
4. **六篇视听导航奠基论文交互式双语精读**：内置单文件离线交互网页报告，对 **SAVi、SAVN-CE/MAGNet、BeDAViN/ENMuS³、RAVN、FA-AFP、BCNav** 六篇里程碑工作进行中英双语逐句精读与复现工程拆解。
5. **跨平台安全短命名的 297 篇论文原文 PDF 档案**：按 `A–F` 六大专题整洁分类归档全部 **297 份完整性核验 PDF**（合计 `1.68 GB`，单文件最大 `43.87 MB`），统一采用 `{001..297}_{A01..F18}_{BibKey}.pdf` 短文件名彻底避免 Windows 路径过长克隆报错，并提供 `git sparse-checkout` 按需拉取教程（不含 PDF 仅 `< 15 MB`）。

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

| 专题分类 | 编号区间 | 数量 | CCF-A / B / C / 未定级 | 已核实开源代码/项目 | PDF 体量 | 网页直达入口 |
|---|:---:|---:|:---:|---:|---:|:---:|
| **A 类 · 核心视听导航**（Core AVN） | `A01–A46` | **46 篇** | `13 / 6 / 10 / 17` | 19 篇 (41.3%) | 193.0 MB | [双语索引表](./02_catalogs_and_code/papers_by_category/A_core_audio_visual_navigation.md) · [PDF 目录](./05_papers_corpus_pdf/A_core_avn/) |
| **B 类 · 机器人听觉与主动定位**（Robot Audition） | `B01–B40` | **40 篇** | `5 / 11 / 8 / 16` | 11 篇 (27.5%) | 175.7 MB | [双语索引表](./02_catalogs_and_code/papers_by_category/B_robot_audition_active_localization.md) · [PDF 目录](./05_papers_corpus_pdf/B_robot_audition/) |
| **C 类 · 空间音频与视听表征**（Spatial Audio & AV） | `C01–C63` | **63 篇** | `24 / 10 / 8 / 21` | 39 篇 (61.9%) | 319.1 MB | [双语索引表](./02_catalogs_and_code/papers_by_category/C_spatial_audio_av_representation.md) · [PDF 目录](./05_papers_corpus_pdf/C_spatial_audio_representation/) |
| **D 类 · 视觉语言导航与交互**（VLN & Interaction） | `D01–D83` | **83 篇** | `54 / 12 / 2 / 15` | 55 篇 (66.3%) | 593.7 MB | [双语索引表](./02_catalogs_and_code/papers_by_category/D_vision_language_navigation_interaction.md) · [PDF 目录](./05_papers_corpus_pdf/D_vision_language_navigation/) |
| **E 类 · 纯视觉与开放目标导航**（Visual & Open-Vocab） | `E01–E47` | **47 篇** | `23 / 8 / 1 / 15` | 25 篇 (53.2%) | 215.7 MB | [双语索引表](./02_catalogs_and_code/papers_by_category/E_visual_open_vocab_navigation.md) · [PDF 目录](./05_papers_corpus_pdf/E_visual_open_vocab_navigation/) |
| **F 类 · 场景模拟与评测方法**（Simulators & Eval） | `F01–F18` | **18 篇** | `10 / 0 / 0 / 8` | 13 篇 (72.2%) | 225.9 MB | [双语索引表](./02_catalogs_and_code/papers_by_category/F_simulators_scenes_evaluation.md) · [PDF 目录](./05_papers_corpus_pdf/F_simulators_and_evaluation/) |
| **论文全库合计（语料锁定截至 `2026-11-25`）** | **`A01–F18`** | **297 篇** | **`129 / 47 / 29 / 92`** | **162 篇 (54.5%)** | **1,723.0 MB** | [CSV 总表](./02_catalogs_and_code/papers_master_index.csv) · [JSON 总表](./02_catalogs_and_code/papers_master_index.json) |
| **G 类 · 数据集、仿真平台与评测工具** | `G01–G62` | **62 项** | 非论文平台资源 | **73 个官方直链** | — | [G01–G62 总表](./02_catalogs_and_code/datasets_simulators_code_G01_G62.md) · [CSV](./02_catalogs_and_code/datasets_simulators_code_G01_G62.csv) |

> **时间窗说明**：检索时间窗锁定为 **`1997-01` 至 `2026-11-25`**（其中 `C53` / `yang2027wacv-spatially` 系在截止日期前公开于 arXiv 并已正式录用于 WACV 2027，故其规范化 BibTeX 会议年份标注为 `2027`）。

---

## 📁 仓库分模块目录架构

```text
Awesome-Audio-Visual-Navigation/
├── README.md                                  # 英文主门户（AIR 顶刊国际视觉呈现）
├── README_zh.md                               # 简体中文完整镜像门户（本页）
├── LICENSE                                    # CC BY 4.0 主许可证（原创文档、索引、BibTeX 与证据整理）
├── LICENSE-CODE                               # MIT 许可证（配套辅助脚本与代码）
├── COPYRIGHT_AND_FAIR_USE.md                  # 中英双语：297 篇论文 PDF 版权归属、学术合理使用与下架通道声明
├── CITATION.cff                               # GitHub 侧边栏原生“Cite this repository”标准元数据
├── CONTRIBUTING.md                            # 中英双语：社区论文、开源代码与元数据 PR 贡献规范
│
├── 01_bibliography/                           # 【模块一】权威规范化 BibTeX 文献库与交叉核验审计
│   ├── README.md                              # LaTeX (sn-basic) 与 Zotero / JabRef 导入指南
│   ├── avnav_references_normalized.bib        # 最新权威版 297 条规范化 BibTeX（0 warning / 0 error）
│   └── audit/                                 # 核验规范化报告、163 处变更 CSV、DOI 页码与人工校验清单
│
├── 02_catalogs_and_code/                      # 【模块二】297 篇论文链接、开源代码与 G01–G62 资源总表（网页直读）
│   ├── README.md                              # 总览与链接去噪核验说明
│   ├── papers_master_index.csv                # 297 篇全字段双语机器可读 CSV 总表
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
├── 04_foundational_deep_reads/                # 【模块四】6 篇视听导航奠基论文逐句精读与复现分析报告
│   ├── README.md                              # SAVi、SAVN-CE、ENMuS³、RAVN、FA-AFP、BCNav 导览与打开指引
│   └── index.html                             # 6.03 MB 单文件离线交互式双语精读网页
│
└── 05_papers_corpus_pdf/                      # 【模块五】297 篇参考论文原文 PDF（A–F 六大专题整洁归档）
    ├── README.md                              # 短命名规则、版权声明与 Git 稀疏检出（sparse-checkout）教程
    ├── A_core_avn/                            # A01–A46（46 篇，193.0 MB）
    ├── B_robot_audition/                      # B01–B40（40 篇，175.7 MB）
    ├── C_spatial_audio_representation/        # C01–C63（63 篇，319.1 MB）
    ├── D_vision_language_navigation/          # D01–D83（83 篇，593.7 MB）
    ├── E_visual_open_vocab_navigation/        # E01–E47（47 篇，215.7 MB）
    └── F_simulators_and_evaluation/           # F01–F18（18 篇，225.9 MB）
```

---

## 🔬 学术可复核性与方法学亮点

### 1. 顶刊规范化 BibTeX 快速引用示例（Springer `sn-basic` 实测 0 报错 0 警告）
```latex
\documentclass[sn-basic]{sn-jnl}
\begin{document}
  具身视听导航基准正从离散网格 SoundSpaces~\cite{chen2020eccv-soundspaces} 与间歇语义目标
  SAVi~\cite{chen2021cvpr-semantic}，演进至连续空间 SAVN-CE~\cite{zeng2026cvpr-semantic}
  与多声源噪声实录基准 BeDAViN/ENMuS$^3$~\cite{shi2025aaai-audiovisual}。
  \bibliography{avnav_references_normalized}
\end{document}
```
- **297 条完整覆盖**：会议论文 `226` 条、期刊论文 `40` 条、预印本/技术报告 `31` 条；
- **226 / 226 个 DOI 全量核验**，**163 处字段清洗**逐条可追溯（[`01_bibliography/audit/bib_change_log.csv`](./01_bibliography/audit/bib_change_log.csv)），在 TeX Live 2026 下以 `sn-basic` 全量编译零警告通过。

### 2. PRISMA 筛选透明度与五级真机部署剪刀差
- **PRISMA 透明漏斗**：初始跨库导入 `3,239` 条 → 全文候选 `304` 篇 → 透明剔除 `7` 篇无公开或机构全文原件（详见 [`pdf_alignment_and_exclusions.md`](./03_evidence_base/screening_and_alignment/pdf_alignment_and_exclusions.md)）→ 最终锁定 **`297` 篇 100% 实有可读 PDF** 的权威语料库。
- **物理真机五级证据分层（`M0-3`）**：全库 297 篇中，**Tier 1**（多回合自主闭环定量真机评测）共 `35` 篇（`11.8%`），而在核心视听导航 A 类 46 篇中仅占 **`4` 篇（`8.7%`，均为低噪轮式平台）**，纯仿真与静态资产（`Tier 5`）高达 `188` 篇（`63.3%`）。完整统计与 46 篇核心 AVN 的 **8×7 主机制 × 首要失败诊断矩阵**可直接在网页端查阅：[`corpus_statistics_summary.md`](./03_evidence_base/structured_exports/corpus_statistics_summary.md) · [`core_avn_mechanism_failure_matrix.md`](./03_evidence_base/structured_exports/core_avn_mechanism_failure_matrix.md)。

### 3. 六篇视听导航奠基论文双语精读
下载 [`04_foundational_deep_reads/index.html`](./04_foundational_deep_reads/index.html) 并在本地浏览器双击打开（或通过 GitHub Pages 在线访问），即可交互式阅览 **SAVi (`A04`)**、**SAVN-CE / MAGNet (`A06`)**、**BeDAViN & ENMuS³ (`A19`)**、**RAVN (`A26`)**、**FA-AFP (`A36`)** 与 **BCNav (`A37`)** 的逐句中英精读与复现分析。

---

## ⚡ 按需轻量稀疏克隆教程（`git sparse-checkout`）

由于 `05_papers_corpus_pdf/` 包含全部 297 份论文原件（约 `1.68 GB`），若您**只需要 BibTeX、论文链接与开源代码索引、证据库及精读报告（合计 `< 15 MB`）**，或仅需拉取某一专题的 PDF，强烈推荐使用 Git 稀疏检出：

```bash
# 1. 仅拉取 BibTeX、全部双语总表、证据库与 6 篇精读网页（不含 PDF，< 15 MB）
git clone --filter=blob:none --no-checkout https://github.com/xiaoxu819/Awesome-Audio-Visual-Navigation.git
cd Awesome-Audio-Visual-Navigation
git sparse-checkout init --cone
git sparse-checkout set 01_bibliography 02_catalogs_and_code 03_evidence_base 04_foundational_deep_reads
git checkout main

# 2. （可选）按需追加下载 A 类核心视听导航 46 篇 PDF（约 193 MB）
git sparse-checkout add 05_papers_corpus_pdf/A_core_avn
```

---

## ⚖️ 开源协议与第三方论文版权合规声明

- **原创整理内容（`CC BY 4.0`）**：本仓库全部原创双语目录、规范化 BibTeX 元数据、结构化证据摘要与精读报告采用 [CC BY 4.0 协议（`LICENSE`）](./LICENSE) 开放共享。
- **代码与脚本（`MIT License`）**：配套工具脚本与社区代码贡献采用 [MIT 协议（`LICENSE-CODE`）](./LICENSE-CODE)。
- **第三方论文原文 PDF（`05_papers_corpus_pdf/`）**：全部 297 份论文 PDF 的版权**完全归原论文作者及对应出版商所有**，本仓库仅出于非商业学术研究与综述透明可复核目的归档，且已为 100% 论文提供官方 DOI / arXiv / 出版商正版链接。版权方如需下架某份 PDF，请参阅 [`COPYRIGHT_AND_FAIR_USE.md`](./COPYRIGHT_AND_FAIR_USE.md) 中的快速下架通道。

---

## 📝 学术引用

点击 GitHub 页面右侧栏 **"Cite this repository"** 按钮（由 [`CITATION.cff`](./CITATION.cff) 自动驱动），或引用锁定语料快照 `v1.0.0-avn-corpus-2026`：

```bibtex
@misc{avn_corpus_2026,
  author       = {{Awesome-Audio-Visual-Navigation Maintainers (xiaoxu819)}},
  title        = {{Awesome-Audio-Visual-Navigation: A Curated Bilingual Literature Corpus, Normalized BibTeX, Open-Source Code \& Dataset Index, and Structured Evidence Base for Embodied Audio-Visual Navigation (1997--2026)}},
  year         = {2026},
  version      = {v1.0.0-avn-corpus-2026},
  howpublished = {\url{https://github.com/xiaoxu819/Awesome-Audio-Visual-Navigation}},
  note         = {Locked corpus cutoff: 2026-11-25 (297 full-text-verified papers, 62 platform/dataset entries)}
}
```

> *注：配套同行评审综述论文正式发表后，将在此处同步更新期刊卷期、页码与正式 DOI 引用信息。*

---

## 🤝 社区贡献

欢迎提交 `2026-11-25` 之后的最新视听导航论文、官方开源代码仓库链接、仿真器入口及预印本正式发表后的 BibTeX 更新！提交前请参阅 [`CONTRIBUTING.md`](./CONTRIBUTING.md)。
