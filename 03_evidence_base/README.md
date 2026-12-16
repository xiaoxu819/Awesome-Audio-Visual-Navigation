# Module 03: Structured Evidence Base, Core Real-Robot Protocols & Screening Audit / 模块三：全库结构化证据库、核心实机协议与筛选溯源

> [🏠 Repository Home (EN)](../README.md) · [🏠 仓库中文主页](../README_zh.md) · [📑 Paper & Code Catalogs](../02_catalogs_and_code/README.md) · [📖 Normalized BibTeX](../01_bibliography/README.md)

---

## Overview / 模块概述

To maximize methodological transparency and reproducibility in alignment with rigorous open-science reporting standards, this module opens the authoritative **303-study machine-readable evidence base** (`297` original screening baseline + `6` independent F01 bounded supplemental Block I inclusions, cutoff frozen `2026-11-25`), including the **52-study / 62-protocol strict four-criterion (`C1–C4` + `c2_evidence_status`) real-robot ledger**, the **181-record F01 supplemental screening ledger**, and browser-readable statistical exports, alongside the preserved historical 3-round Chinese digestion archives (`P001–P297`).

本模块公开 **303 篇全库权威机器可读证据库**（严格区分 `297` 篇原始筛选基线 + `6` 篇 F01 独立有界补筛，检索截止日冻结于 `2026-11-25`），涵盖 **52 篇核心 AVN / 62 条实验协议的严格四条件（`C1–C4` 与 `c2_evidence_status`）实机台账**、**181 条 F01 补筛去重台账**、7 篇无公开全文透明剔除日志及网页直读统计导出表，并保留原始三轮中文文献消化历史归档（`P001–P297`）供全流程溯源。

---

## Browser-Readable & Machine-Readable Evidence (`v1.3.1-avn-corpus-2026`: 303-Study Corpus & 62-Protocol Ledger) / 权威结构化证据（`v1.3.1`：303 篇全库与 62 条协议台账）

| File / 文件 | Highlights (EN / 中文) |
|---|---|
| [`core_52_protocols_evidence.csv`](./core_52_protocols_evidence.csv) | **Machine-readable 62-protocol `C1–C4` & `c2_evidence_status` ledger across all 52 Core AVN studies (`A01–A52`)**: dynamically verified by [`../scripts/reproduce_core_strict_criteria.py`](../scripts/reproduce_core_strict_criteria.py) without pre-written booleans (`6/52 [11.5%]` wheeled quantitative real-robot → `1/52 [1.9%]` simultaneous `C1–C4` [`A36`, rule-based peak stopping] → `0/52` confirmed learned `Stop`; incorporates `A32` Table 1 `16–70 m²` / §§4.1–4.4 trial-count clarification and `A50` Table V `EDFNR = 0.10` source-limitation note). / **52 篇核心 AVN 共 62 条协议的 `C1–C4` 与 `c2_evidence_status` 机器可读证据台账**（含 `A32` 场地/试次说明更正与 `A50` `EDFNR=0.10` 原表可还原性限定）。 |
| [`screening_and_alignment/corpus_303_manifest.csv`](./screening_and_alignment/corpus_303_manifest.csv) | **303-study screening manifest** (`297` baseline + `6` F01 supplemental) mapping paper IDs (`P001–P303`), `cat_id` (`A01–F18`), DOIs, arXiv IDs, `BibKey`, publication status, evidence level, and physical tier. / **303 篇完整对齐清单 CSV**（替代旧版 `corpus_297_manifest.csv`）。 |
| [`screening_and_alignment/f01_supplemental_screening_ledger.csv`](./screening_and_alignment/f01_supplemental_screening_ledger.csv) | **181-record F01 bounded supplemental screening & exclusion ledger** documenting all candidate records audited within the frozen `2026-11-25` cutoff and the `+6` Block I inclusions (`P298–P303` / `A47–A52`). / **181 条 F01 独立有界补筛与排除台账**。 |
| [`screening_and_alignment/pdf_alignment_and_exclusions.md`](./screening_and_alignment/pdf_alignment_and_exclusions.md) | Transparency log on the 1-to-1 full-text verification rule, the **7 excluded baseline records**, the **+6 F01 inclusions**, and official dual-pagination notes (`P004`, `P299`). / 全文核验规范、7 篇基线剔除与 +6 篇 F01 补筛透明日志。 |
| [`structured_exports/corpus_statistics_summary.md`](./structured_exports/corpus_statistics_summary.md) | Multi-dimensional `303`-study statistics: `297 + 6` funnel, 4-block (`52/103/130/18`), audio/speech boundary (`161/162/141`), **5-tier physical execution (`35/6/16/54/192`)**, dual-implementation Fisher exact tests (`p = 0.647 / 0.814 / 0.795 / 1.000`), and orthogonal evidence levels (`159/105/33/6`). / 303 篇全库多维统计、五级真机分层与双实现 Fisher 精确检验总览。 |
| [`structured_exports/core_avn_mechanism_failure_matrix.md`](./structured_exports/core_avn_mechanism_failure_matrix.md) | Exact **8×7 Primary Mechanism × Primary Failure Diagnosis matrix** across all **52 Core AVN studies (`A01–A52`)**. / A 类 52 篇核心视听导航“主机制 × 首要失败诊断”8×7 精确交叉矩阵。 |

---

## Historical Three-Round Baseline Archives (`P001–P297`, `.docx`, Chinese) / 历史三轮基线原始消化档案

> **Provenance Note / 溯源说明**: The `.docx` archives below are preserved verbatim from the original three-round digestion of the **`297`-study screening baseline (`P001–P297`)** for full historical auditability. For the authoritative 303-study counts (`v1.3.1-avn-corpus-2026` 62-protocol ledger over the `v1.3.0` 303-study baseline), `D01–D22` metadata corrections, `core_52_protocols_evidence.csv`, and `A47–A52` (`P298–P303`) additions, always use the machine-readable CSV/JSON/BibTeX/Markdown exports above.

### 1. Master Evidence Base (`master_evidence_base/`)
- **[`AVN_Evidence_Base_3Rounds_P001_P297_ZH.docx`](./master_evidence_base/AVN_Evidence_Base_3Rounds_P001_P297_ZH.docx)** — Original 3-round evidence database (`P001–P297`) covering modules `M0–M6` and Appendices I–IV (90 deep-read cards, 6-layer taxonomy, 66 cross-paper contradictions `C-01..C-66`, 45 research gaps `G-01..G-45`, 60 synthesis cards `MC-01..MC-60`).
- **[`AVN_Literature_Catalog_Cutoff_20261125_ZH.docx`](./master_evidence_base/AVN_Literature_Catalog_Cutoff_20261125_ZH.docx)** — Original 297-paper thematic catalog (`A–F`), `G01–G62` entries, and `H.1–H.6` rubric with 893 embedded OOXML official links.

### 2. Round-by-Round Original Digests (`round_by_round_digests/`)
Preserved for complete auditability of the initial three-pass reading workflow (sanitized of local workstation paths):
- [`Round1_AVN_Literature_Digest_ZH.docx`](./round_by_round_digests/Round1_AVN_Literature_Digest_ZH.docx) — Round 1 (`P001–P100`: Category A 46 + Category B 40 + Category C first 14).
- [`Round2_AVN_Literature_Digest_ZH.docx`](./round_by_round_digests/Round2_AVN_Literature_Digest_ZH.docx) — Round 2 (`P101–P200`: Category C remaining 49 + Category D first 51).
- [`Round3_AVN_Literature_Digest_ZH.docx`](./round_by_round_digests/Round3_AVN_Literature_Digest_ZH.docx) — Round 3 (`P201–P297`: Category D remaining 32 + Category E 47 + Category F 18).
