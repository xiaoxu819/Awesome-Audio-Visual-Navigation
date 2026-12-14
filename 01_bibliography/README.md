# Module 01: Normalized BibTeX Library & Verification Audit / 模块一：权威规范化 BibTeX 文献库与交叉核验档案

> [🏠 Repository Home (EN)](../README.md) · [🏠 仓库中文主页](../README_zh.md) · [📑 Browse 297 Papers](../02_catalogs_and_code/README.md) · [🧪 Reproducibility Script](../scripts/reproduce_corpus_stats.py)

---

## Overview / 模块概述

This module delivers the **sole authoritative, normalized BibTeX library** ([`avnav_references_normalized.bib`](./avnav_references_normalized.bib)) covering all **297 papers** in the locked Embodied Audio-Visual Navigation (AVN) corpus (`1997–2026`, cutoff `2026-11-25`, plus 1 WACV 2027 accepted paper `C53` preprinted before cutoff), accompanied by a complete, transparent audit trail ([`audit/`](./audit/)).

本模块提供 297 篇全库文献的**唯一权威最新版规范化 BibTeX**（[`avnav_references_normalized.bib`](./avnav_references_normalized.bib)）及完整可复核审计档案（[`audit/`](./audit/)）。所有旧版未清洗 BibTeX 均已隔离，确保学术引用零冲突、零冗余。

### Key Verification Highlights / 核心核验指标

| Audit Dimension / 核验维度 | Verified Result / 核验结果 | Source Proof / 溯源档案 |
|---|---|---|
| Total Entries / 收录总条数 | **297** (`@inproceedings`: 226 · `@article`: 40 · `@misc`: 31) | [`avnav_references_normalized.bib`](./avnav_references_normalized.bib) |
| 1-to-1 PDF Alignment / 原件一对一对齐 | **297 / 297** (`0` duplicates, `0` unverified entries) | [`audit/bib_manual_checklist.md`](./audit/bib_manual_checklist.md) |
| Crossref DOI Verification / Crossref 全量核验 | **226 / 226** DOIs resolved (`222` Crossref + `4` CNKI/Chinese DOI) | [`audit/bib_normalization_report.md`](./audit/bib_normalization_report.md) |
| Normalization Edits / 字段规范化修订 | **163 edits** across 72 entries (arXiv dedup, publisher unification, `eid` fix) | [`audit/bib_change_log.csv`](./audit/bib_change_log.csv) |
| Preprint 4-Source Check / 预印本四源检索 | **30** arXiv preprints checked via arXiv API, Crossref, OpenAlex & dblp | [`audit/bib_normalization_report.md`](./audit/bib_normalization_report.md) |
| Standard LaTeX/BibTeX Compile / 标准 LaTeX 编译验证 | **0 BibTeX errors** (TeX Live 2026, `\nocite{*}`, pure ASCII; compatible with `elsarticle-harv` & `natbib`) | [`audit/bib_normalization_report.md`](./audit/bib_normalization_report.md) |

---

## Directory Contents / 文件清单

| File / 文件 | Description (EN / 中文) |
|---|---|
| [`avnav_references_normalized.bib`](./avnav_references_normalized.bib) | **Primary BibTeX file** (`297` entries, sorted by `BibKey`, pure ASCII LaTeX fields, 0 redundant `doi+url` duplicates, annotated with `% [Corpus: ...]` and `% [Topics: ...]` tags). / **核心最新版 BibTeX 文献库**（297 条，纯 ASCII 规范字段，带语料与主题注释）。 |
| [`audit/bib_normalization_report.md`](./audit/bib_normalization_report.md) | Full Crossref/arXiv normalization, four-source preprint audit & LaTeX/BibTeX compilation report. / 四源交叉核验、163 处规范化与标准 LaTeX/BibTeX 编译验证报告。 |
| [`audit/bib_change_log.csv`](./audit/bib_change_log.csv) | Machine-readable changelog of all **163** normalization edits (`key, field, old_value, new_value, rationale, source_url`). / 163 处逐条变更溯源 CSV 台账。 |
| [`audit/doi_pages_verification_report.md`](./audit/doi_pages_verification_report.md) | Pre-normalization DOI completion and page-range / article-number (`eid`) verification report. / DOI 与页码补全逐条核对报告。 |
| [`audit/bib_manual_checklist.md`](./audit/bib_manual_checklist.md) | Initial 297-PDF deduplication audit and manual spot-check list (sanitized of local paths). / 初始去重映射核对与人工复核清单（已脱敏）。 |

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
- **Zotero**: `File -> Import...` -> select [`avnav_references_normalized.bib`](./avnav_references_normalized.bib) -> place into a new collection (`Awesome-AVN-297`).
- **JabRef**: `File -> Open library` -> open `avnav_references_normalized.bib` directly with full DOI/URL click-through and topic-tag preservation.
- **Mapping `BibKey` to Corpus IDs**: Every entry in [`../02_catalogs_and_code/papers_master_index.csv`](../02_catalogs_and_code/papers_master_index.csv) maps `BibKey` 1-to-1 to `{P001..P297}` and `{A01..F18}` with official DOI, arXiv, and publisher URLs (no third-party PDFs are hosted in this repository).
