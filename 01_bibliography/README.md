# Module 01: Normalized & Closed BibTeX Libraries & Verification Audit / 模块一：权威规范化 BibTeX 文献库与交叉核验档案

> [🏠 Repository Home (EN)](../README.md) · [🏠 仓库中文主页](../README_zh.md) · [📑 Browse 303 Papers](../02_catalogs_and_code/README.md) · [🧪 Reproducibility Script](../scripts/reproduce_corpus_stats.py)

---

## Overview / 模块概述

This module delivers the **sole authoritative, normalized BibTeX libraries** covering the complete **303-study** locked Embodied Audio-Visual Navigation (AVN) corpus (`297` original screening baseline + `6` F01 bounded supplemental Block I inclusions; `1997–2026`, cutoff frozen `2026-11-25`, plus 1 WACV 2027 accepted paper `C53` preprinted before cutoff) together with **5 foundational citations (`FND01–FND05`)** for a closed **308-entry master archive** (`Main = 192`, `SM = 96`, `Main ∩ SM = 80`, `Main ∪ SM = 208`), accompanied by a transparent changelog and historical audit trail ([`audit/`](./audit/)).

本模块提供 `v1.3.0-avn-corpus-2026` **303 篇全库语料（297 原始基线 + 6 篇 F01 有界补筛）+ 5 篇奠基文献 = 308 条总库闭合书目**的权威规范化 BibTeX 文件集及完整可复核审计档案（[`audit/`](./audit/)），在标准 LaTeX 作者-年份制 BibTeX 流程（`elsarticle-harv` / `natbib`）下实测零错误编译闭合。

### Key Verification Highlights (`v1.3.0-avn-corpus-2026`) / 核心核验指标

| Audit Dimension / 核验维度 | Verified Result / 核验结果 | Source Proof / 溯源档案 |
|---|---|---|
| Corpus BibTeX Entries / 语料总条数 | **303** (`@inproceedings`: 229 · `@article`: 41 · `@misc`: 33) | [`avnav_references_normalized.bib`](./avnav_references_normalized.bib) |
| Master & Closed Subsets / 总库与闭合子集 | **308** master (`303` corpus + `5` foundational); `Main = 192`, `SM = 96`, `Shared = 80`, `Union = 208` | [`master_references_308.bib`](./master_references_308.bib) · [`citation_mapping_table_308.csv`](./citation_mapping_table_308.csv) |
| Verified DOIs / 全量核验 DOI | **230** verified DOIs across `avnav_references_normalized.bib` (`0` redundant `doi+url` duplicates) | [`avnav_references_normalized.bib`](./avnav_references_normalized.bib) |
| Normalization & Audit Edits / 规范化与终审修订 | **171 edits** logged in machine-readable changelog (including `D01–D22`, `F01`, `F09` audits) | [`audit/bib_change_log.csv`](./audit/bib_change_log.csv) |
| Standard LaTeX/BibTeX Compile / 标准编译验证 | **0 BibTeX errors** (TeX Live 2026, `\nocite{*}` outputs `308 \bibitem`, pure ASCII; `elsarticle-harv` & `natbib` compatible) | [`../scripts/reproduce_corpus_stats.py`](../scripts/reproduce_corpus_stats.py) |

---

## Directory Contents / 文件清单

| File / 文件 | Description (EN / 中文) |
|---|---|
| [`avnav_references_normalized.bib`](./avnav_references_normalized.bib) | **Normalized 303-study corpus BibTeX** (pure ASCII fields, `0` redundant `doi+url` duplicates, annotated with `% [Corpus: ...]` and `% [Topics: ...]` tags). / **303 篇语料规范化 BibTeX**（纯 ASCII 字段，带语料与主题注释）。 |
| [`master_references_308.bib`](./master_references_308.bib) | **Complete 308-entry master BibTeX** (`303` corpus + `5` foundational `FND01–FND05`, pure ASCII). / **308 条完整总库 BibTeX**（含 5 篇奠基文献）。 |
| [`main_manuscript_192.bib`](./main_manuscript_192.bib) | **Closed Main Manuscript bibliography** (`192` entries: `187` corpus + `5` foundational). / **主稿闭合参考文献库（192 条）**。 |
| [`supplementary_material_96.bib`](./supplementary_material_96.bib) | **Closed Supplementary Material bibliography** (`96` corpus entries; `80` shared with Main + `16` SM-only). / **补充材料闭合参考文献库（96 条）**。 |
| [`citation_mapping_table_308.csv`](./citation_mapping_table_308.csv) | **Full 308-entry citation, status, evidence-level & physical-tier mapping table**. / **308 条引用归属与分层映射总表 CSV**。 |
| [`audit/bib_change_log.csv`](./audit/bib_change_log.csv) | Machine-readable changelog of all **171** normalization, `D01–D22`, `F01`, and `F09` audit edits. / 171 处逐条变更溯源 CSV 台账。 |
| [`audit/bib_normalization_report.md`](./audit/bib_normalization_report.md) | Historical `297`-study baseline normalization & four-source preprint audit report (`2026-11-30`). / 历史 297 篇基线四源交叉核验报告（归档留痕）。 |
| [`audit/doi_pages_verification_report.md`](./audit/doi_pages_verification_report.md) | Historical `297`-study baseline DOI & pagination verification report. / 历史 297 篇基线 DOI 与页码补全报告（归档留痕）。 |
| [`audit/bib_manual_checklist.md`](./audit/bib_manual_checklist.md) | Historical `297`-study baseline deduplication audit checklist (sanitized of local paths). / 历史 297 篇基线去重映射人工复核清单（已脱敏）。 |

---

## Quick Usage Guide / 快速使用指南

### 1. LaTeX (Standard `natbib` / Elsevier `elsarticle-harv` Compatible)
```latex
\documentclass{article}
\usepackage[authoryear]{natbib}
% ...
\begin{document}
  % Example citations from Core AVN (Category A):
  Foundational benchmarks such as SoundSpaces~\citep{chen2020eccv-soundspaces},
  SAVi~\citep{chen2021cvpr-semantic}, and SAVN-CE~\citep{zeng2026cvpr-semantic}
  established discrete-to-continuous audio-visual navigation evaluation.

  \bibliographystyle{plainnat} % or elsarticle-harv / IEEEtranN
  \bibliography{avnav_references_normalized}
\end{document}
```

### 2. Reference Managers (Zotero / JabRef / Mendeley)
- **Zotero**: `File -> Import...` -> select [`avnav_references_normalized.bib`](./avnav_references_normalized.bib) (or [`master_references_308.bib`](./master_references_308.bib)) -> place into a new collection (`Awesome-AVN-303`).
- **JabRef**: `File -> Open library` -> open `avnav_references_normalized.bib` directly with full DOI/URL click-through and topic-tag preservation.
- **Mapping `BibKey` to Corpus IDs**: Every entry in [`../02_catalogs_and_code/papers_master_index.csv`](../02_catalogs_and_code/papers_master_index.csv) maps `BibKey` 1-to-1 to `{P001..P303}` and `{A01..F18}` (joined strictly by `paper_id`/`cat_id`, noting `P298–P303` correspond to `A47–A52`) with official DOI, arXiv, and publisher URLs (no third-party PDFs are hosted in this repository).
