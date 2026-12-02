# Module 02: Structured Bilingual Paper, Code & Dataset Catalogs / 模块二：297 篇论文链接、开源代码与 G01–G62 资源总表

> [🏠 Repository Home (EN)](../README.md) · [🏠 仓库中文主页](../README_zh.md) · [📖 Normalized BibTeX](../01_bibliography/README.md) · [📂 PDF Archive](../05_papers_corpus_pdf/README.md)

---

## Overview / 模块概述

This browser-first module transforms the locked 297-paper corpus and 62 platform/dataset entries (`G01–G62`) into **clean, clickable Markdown tables** and **machine-readable CSV/JSON datasets**. Every paper link (**607 official access links across 297/297 papers**), open-source code/project link (**191 verified unique URLs across 162 papers**), and platform link (**73 official URLs across G01–G62**) is extracted strictly from local authoritative sources with **zero fabrication** and **zero institutional proxy/VPN links**.

本模块提供**网页直读 + 机器可读**的全景检索索引，涵盖 **297/297 篇**论文的 **607 个官方访问链接**（DOI / arXiv / 出版商主页）、**162 篇**论文经逐条核验去噪后的 **191 个唯一开源代码/项目页链接**，以及 **G01–G62 共 62 项**仿真器/数据集/声场工具的 **73 个官方入口**。所有确无公开代码的条目均如实标注 `—`。

---

## Quick Access Hub / 核心入口直达

### 1. Machine-Readable Master Indexes / 机器可读全量总表
- **[`papers_master_index.csv`](./papers_master_index.csv)** — Complete 297-row CSV (UTF-8 with BOM, Excel/Pandas ready) containing `seq`, `paper_id`, `cat_id`, `category`, `subsection`, `year`, `ccf_tier`, `venue`, `entry_type`, `bib_key`, `authors`, `title_en`, `title_zh`, `doi`, `doi_url`, `arxiv_id`, `arxiv_url`, `official_urls`, `code_project_urls`, `g_refs`, `evidence_level`, `local_pdf_path`, and `pdf_size_mb`.
- **[`papers_master_index.json`](./papers_master_index.json)** — Structured JSON payload for automated scientometrics, citation graph construction, or programmatic filtering.

### 2. Open-Source Code, Datasets & Simulators / 开源代码与 G01–G62 平台专表
- **[`open_source_code_repositories.md`](./open_source_code_repositories.md)** — Dedicated bilingual directory of all **162 papers** with verified official GitHub / GitLab / HuggingFace / Zenodo / Project Pages (**191 unique URLs**), grouped by Categories `A–F`.
- **[`datasets_simulators_code_G01_G62.md`](./datasets_simulators_code_G01_G62.md)** ([CSV](./datasets_simulators_code_G01_G62.csv)) — All **62 simulators, 3D scene datasets, measured RIR corpora, evaluation benchmarks, and frontier differentiable acoustics / real-robot calibration toolkits (`G01–G62`)**, grouped into `G.1`, `G.2`, `G.3`, `G.4`, and `G.4b`.

### 3. Six Thematic Category Tables (Browser-Readable) / A–F 六大专题网页直读导航表

| Category / 专题 | ID Range | Papers / 篇数 | Verified Code / 有开源代码 | Interactive Table / 在线目录 | PDF Subfolder |
|:---:|:---:|---:|---:|:---:|:---:|
| **A · Core Audio-Visual Navigation** / 核心视听导航 | `A01–A46` | **46** | 19 (41.3%) | [View Table](./papers_by_category/A_core_audio_visual_navigation.md) | [`A_core_avn/`](../05_papers_corpus_pdf/A_core_avn/) |
| **B · Robot Audition & Active Localization** / 机器人听觉与主动定位 | `B01–B40` | **40** | 11 (27.5%) | [View Table](./papers_by_category/B_robot_audition_active_localization.md) | [`B_robot_audition/`](../05_papers_corpus_pdf/B_robot_audition/) |
| **C · Spatial Audio & AV Representation** / 空间音频与视听表征 | `C01–C63` | **63** | 39 (61.9%) | [View Table](./papers_by_category/C_spatial_audio_av_representation.md) | [`C_spatial_audio_representation/`](../05_papers_corpus_pdf/C_spatial_audio_representation/) |
| **D · Vision-and-Language Navigation & Interaction** / 视觉语言导航与交互 | `D01–D83` | **83** | 55 (66.3%) | [View Table](./papers_by_category/D_vision_language_navigation_interaction.md) | [`D_vision_language_navigation/`](../05_papers_corpus_pdf/D_vision_language_navigation/) |
| **E · Visual & Open-Vocabulary Navigation** / 纯视觉与开放目标导航 | `E01–E47` | **47** | 25 (53.2%) | [View Table](./papers_by_category/E_visual_open_vocab_navigation.md) | [`E_visual_open_vocab_navigation/`](../05_papers_corpus_pdf/E_visual_open_vocab_navigation/) |
| **F · Simulators, Scenes & Evaluation Methodology** / 场景模拟与评测方法 | `F01–F18` | **18** | 13 (72.2%) | [View Table](./papers_by_category/F_simulators_scenes_evaluation.md) | [`F_simulators_and_evaluation/`](../05_papers_corpus_pdf/F_simulators_and_evaluation/) |
| **Total / 合计** | **`A01–F18`** | **297** | **162 (54.5%)** | [Master CSV](./papers_master_index.csv) · [JSON](./papers_master_index.json) | [`05_papers_corpus_pdf/`](../05_papers_corpus_pdf/) |

---

## Data Provenance & Link Hygiene / 数据溯源与链接核验原则

1. **Multi-Source Fusion**: Paper metadata and links are strictly fused from `01_bibliography/avnav_references_normalized.bib`, `03_evidence_base/screening_and_alignment/corpus_297_manifest.csv`, OOXML hyperlinks embedded in `AVN_Literature_Catalog_Cutoff_20261125_ZH.docx`, author-declared links extracted via PyMuPDF from the 297 PDFs (strictly stopping before `References` and auditing out cited third-party libraries/baselines), and the 6 foundational deep-read reports.
2. **Strict arXiv Validation**: Noisy numeric fragments from IEEE/CVF DOIs are filtered out; every arXiv link corresponds to a validated `YYMM.NNNN(N)` identifier.
3. **Public-Only Links**: Institutional VPN/proxy links are excluded so every external hyperlink is globally accessible.
