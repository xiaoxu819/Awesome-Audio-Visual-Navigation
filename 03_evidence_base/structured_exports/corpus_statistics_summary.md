# Corpus Statistics & Evidence Hierarchy Summary (303 Papers, 1997–2026) / 全库统计分布与五级真机证据总览

> [🏠 Archive Home](../../README.md) · [🧭 8×7 Core AVN Matrix](./core_avn_mechanism_failure_matrix.md)

All figures in this browser-readable summary are directly verified from the **303-paper final analysis corpus** (frozen cutoff: **`2026-11-25`**, decomposed as **Baseline `297`** + **Independent Bounded F01 Supplemental Screening `+6`** = **`303`**), the normalized BibTeX library (`avnav_references_normalized.bib`), `papers_master_index.{csv,json}`, `core_52_protocols_evidence.csv`, and `scripts/reproduce_corpus_stats.py` / `scripts/reproduce_core_strict_criteria.py`. **No third-party copyrighted PDFs are hosted in this archive; all entries provide official DOI/arXiv/publisher links.**

本页汇总的所有定量统计均直接提取自截至 **`2026-11-25`** 锁定的 **303 篇**最终分析语料（严格分列为 **原始基线 `297`** + **F01 独立有界补筛 `+6`** = **`303`**）、规范化 BibTeX、全量索引表 `papers_master_index.csv`、全核心协议证据表 `core_52_protocols_evidence.csv` 及校验脚本。**本归档不托管任何第三方受版权保护论文原文 PDF。**

---

## 1. Screening Funnel & Bounded Supplemental Screening / 原始基线漏斗与 F01 独立有界补筛

| Screening Stage / 筛选阶段 | Record Count / 数量 | Protocol & Transparency Notes / 口径与透明度说明 |
|---|---:|---|
| Baseline Identification (Historical Multi-Source Retrieval) / 基线初始多源检索 | **3,239** | Cross-database retrieval & snowballing (cutoff: `2026-11-25`; aggregate tally preserved without claiming replayable raw Stage 1–3 query logs) |
| Baseline Deduplicated Candidate Pool / 基线去重候选池 | **2,198** | Consolidated deduplication and title/abstract exclusion (`3,239 - 1,041 = 2,198`) |
| Baseline Initial Inclusions + Targeted Additions / 基线初选与增补 | **304** | `2,198 - 1,909 = 289` initial inclusions + `1` STARSS23 + `14` frontier works = `304` |
| Baseline Excluded: Full-Text Unretrievable / 基线剔除：无全文原件 | **-7** | Logged in [`pdf_alignment_and_exclusions.md`](../screening_and_alignment/pdf_alignment_and_exclusions.md) (pre-renum IDs: `A15, A18, A19, A20, A30, B22, D82`) |
| **Original Screening Baseline / 原始筛选基线** | **297** | `P001–P297`: `46` Block I + `103` Block II + `130` Block III + `18` Block IV |
| **F01 Independent Bounded Supplemental Screening / F01 独立有界补筛** | **+6** | `181` non-baseline records audited (`<= 2026-11-25`) in [`f01_supplemental_screening_ledger.csv`](../screening_and_alignment/f01_supplemental_screening_ledger.csv) (`175` excluded/deduped; **`+6`** Block I inclusions: `P298–P303` / `A47–A52`) |
| **Final Analysis Corpus / 最终分析全库** | **303** | 1-to-1 aligned across `papers_master_index.{csv,json}`, `avnav_references_normalized.bib`, and `corpus_303_manifest.csv` (`P001–P303`) |
| Companion Non-Paper Resource Entries / 配套数据与平台资源入口 | **62** | Curated in `G01–G62` (1-to-1 with SM Table S3 `R1–R62`; [`datasets_simulators_code_G01_G62.md`](../../02_catalogs_and_code/datasets_simulators_code_G01_G62.md)), covering 73 official links |

## 2. Six-Category Thematic Distribution & Four-Block Partition / 六大专题（A–F）与四大板块分布

| Category / 专题 | Macro Block / 所属板块 | ID Range | Papers / 篇数 | Share / 占比 | Verified Code/Project / 有开源资源 | Browse Table / 在线浏览 |
|:---:|---|---|---:|---:|---:|:---:|
| **A** | Block I · Core AVN | `A01–A52` | **52** | 17.2% | 21 (40.4%) | [View](../../02_catalogs_and_code/papers_by_category/A_core_audio_visual_navigation.md) |
| **B** | Block II · Audition & Spatial Audio (103, 34.0%) | `B01–B40` | **40** | 13.2% | 11 (27.5%) | [View](../../02_catalogs_and_code/papers_by_category/B_robot_audition_active_localization.md) |
| **C** | Block II · Audition & Spatial Audio (103, 34.0%) | `C01–C63` | **63** | 20.8% | 39 (61.9%) | [View](../../02_catalogs_and_code/papers_by_category/C_spatial_audio_av_representation.md) |
| **D** | Block III · Visual/VLN Control Group (130, 42.9%) | `D01–D83` | **83** | 27.4% | 55 (66.3%) | [View](../../02_catalogs_and_code/papers_by_category/D_vision_language_navigation_interaction.md) |
| **E** | Block III · Visual/VLN Control Group (130, 42.9%) | `E01–E47` | **47** | 15.5% | 25 (53.2%) | [View](../../02_catalogs_and_code/papers_by_category/E_visual_open_vocab_navigation.md) |
| **F** | Block IV · Simulators & Evaluation | `F01–F18` | **18** | 5.9% | 13 (72.2%) | [View](../../02_catalogs_and_code/papers_by_category/F_simulators_scenes_evaluation.md) |
| **Total** | **4 Macro Blocks / 四大板块 (`52+103+130+18`)** | **`A01–F18` (`P001–P303`)** | **303** | **100.0%** | **164 (54.1%)** | [Master CSV](../../02_catalogs_and_code/papers_master_index.csv) |

## 3. CCF Tier, Publication Status & Evidence Levels / CCF 评级、出版状态与证据等级

### 3.1 CCF Tier Breakdown / CCF 等级统计

| CCF Tier / 评级 | Count / 篇数 | Share / 占比 | Notes / 说明 |
|---|---:|---:|---|
| **CCF-A** | **131** | 43.2% | Flagship venues (CVPR, ICCV, NeurIPS, ICLR, ICML, AAAI, ACL, IJCAI, ACM MM, IEEE T-PAMI, IJCV, IJRR, etc.) |
| **CCF-B** | **49** | 16.2% | Core venues (ECCV, ICRA, RSS, CoRL, IEEE RA-L, IEEE/ACM TASLP, EMNLP, ICASSP, etc.) |
| **CCF-C** | **30** | 9.9% | Specialized venues (IROS, BMVC, WACV, INTERSPEECH, IJCNN, IEEE RO-MAN, etc.) |
| **Unranked / Preprints / Domain Journals / 未定级** | **93** | 30.7% | 2026 frontier arXiv preprints, acoustics/robotics journals (JASA, JRSJ, Chinese Tier-1 journals), workshops & technical reports |

### 3.2 BibTeX Entry Types & Publication Status / BibTeX 类型与出版状态分布

| Dimension / 统计维度 | Category / 类别 | Count / 条数 | Share / 占比 |
|---|---|---:|---:|
| BibTeX Type | `@inproceedings` (Conference Proceedings / 会议论文) | **229** | 75.6% |
| BibTeX Type | `@article` (Peer-Reviewed Journal Articles / 期刊论文) | **41** | 13.5% |
| BibTeX Type | `@misc` (Preprints & Technical Reports / 预印本与技术报告) | **33** | 10.9% |
| Publication Status | `published` (Formally published / 正式出版) | **264** | 87.1% |
| Publication Status | `preprint` (Unreviewed E3a preprints / 未经同行评审预印本) | **33** | 10.9% |
| Publication Status | `accepted (forth.)` (Accepted forthcoming E3b / 已录用待刊) | **6** | 2.0% |

### 3.3 Orthogonal Evidence-Level Grading (`E1–E3b`) / 正交证据等级分布

| Evidence Level / 证据等级 | Count / 篇数 | Share / 占比 | Definition / 判定口径 |
|---|---:|---:|---|
| **E1** | **159** | 52.5% | Formally published and verified against full text, page numbers, tables, and protocols (incl. all 41 published Block I studies) |
| **E2** | **105** | 34.7% | Formally published corpus/SM baseline verified against bibliography, abstract, or repository metadata |
| **E3a** | **33** | 10.9% | Unreviewed preprints / technical reports (frontier trend reference only) |
| **E3b** | **6** | 2.0% | Peer-reviewed accepted forthcoming manuscripts lacking final volume/issue pagination at cutoff (`A27`, `A41`, `C51`, `C53`, `D38`, `E47`) |

## 4. Temporal Distribution (1997–2026) / 年度发表时间分布

| Year / 年份 | Count / 篇数 | Category Breakdown (A/B/C/D/E/F) | Visual Bar |
|:---:|---:|---|---|
| **1997** | 1 | `B:1` | `█` |
| **2002** | 1 | `B:1` | `█` |
| **2003** | 1 | `B:1` | `█` |
| **2004** | 1 | `B:1` | `█` |
| **2010** | 3 | `B:3` | `██` |
| **2011** | 1 | `B:1` | `█` |
| **2012** | 1 | `B:1` | `█` |
| **2014** | 1 | `B:1` | `█` |
| **2016** | 2 | `B:2` | `█` |
| **2017** | 4 | `B:1 E:1 F:2` | `██` |
| **2018** | 10 | `B:4 C:2 D:2 F:2` | `█████` |
| **2019** | 13 | `B:2 C:1 D:6 E:1 F:3` | `██████` |
| **2020** | 25 | `A:2 B:4 C:3 D:11 E:4 F:1` | `████████████` |
| **2021** | 36 | `A:2 B:2 C:9 D:16 E:4 F:3` | `██████████████████` |
| **2022** | 43 | `A:7 B:1 C:8 D:16 E:8 F:3` | `██████████████████████` |
| **2023** | 36 | `A:6 B:4 C:9 D:9 E:7 F:1` | `██████████████████` |
| **2024** | 34 | `A:5 B:1 C:10 D:7 E:9 F:2` | `█████████████████` |
| **2025** | 33 | `A:7 B:3 C:7 D:9 E:6 F:1` | `█████████████████` |
| **2026** | 56 | `A:23 B:6 C:13 D:7 E:7` | `████████████████████████████` |
| **2027** | 1 | `C:1` | `█` |

> **Note on `2027` (`C53`) / 关于 `2027` 条目说明**: `C53` (`yang2027wacv-spatially`) was publicly released on arXiv (`2611.19593`) prior to the `2026-11-25` cutoff and officially accepted to **WACV 2027**; its normalized BibTeX year reflects the formal conference proceedings year (`2027`), while in publication-year reconciliation it joins the `2026*` posting cohort (`57` studies).

## 5. Audio / Speech Modality Boundary (`M0-2`) / 声学与语音边界精确统计

| Modality Scope / 声学边界口径 | Coverage / 覆盖范围 | Count / 篇数 | Share / 占比 |
|---|---|---:|---:|
| Core acoustic / audio / echo / spatial-audio & cross-modal papers (mainstream scope) / 核心声学与交叉涉音文献（主流口径） | `A+B+C` (155) + `D/E/F` (6: `P211, P218, P248, P280, P289, P297`) | **161** | 53.1% |
| Extended scope including qualitative voice-command demo / 含定性语音演示扩展口径 | Above 161 + `P193` (NaVILA §III-D Fig. 7a qualitative ASR demo) | **162** | 53.5% |
| Strict zero-audio vision / language / platform control papers / 严格零音频纯视觉与语言对照阵营 | `D01–D83`, `E01–E47`, `F01–F18` excluding audio-involved items | **141** | 46.5% |

## 6. Five-Tier Physical Robot Deployment Evidence Hierarchy / 物理真机部署五级证据分层

| Evidence Tier / 证据分级 | Count / 篇数 | Share / 占比 | Core Findings & Sim-to-Real Scissor Gap / 核心发现与剪刀差说明 |
|---|---:|---:|---|
| **Tier 1 (`T1`)** · Multi-episode autonomous closed-loop quantitative real-robot evaluation / 多回合自主闭环定量真机评测 | **35** | 11.6% | Only **6** papers in Block I (`A`, 11.5%: `A32, A33, A36, A37, A47, A50`, all wheeled; `1/52` [1.9%] strict four-criterion [`A36` rule-based stop], `0/52` confirmed learned `Stop`); **9** in Block II (`B`); **20** in Blocks III–IV (`19` in Block III `D/E` + `1` in Block IV `F`, `13.5%` of 148, covering quadrupeds, humanoids, drones, manipulators) |
| **Tier 2 (`T2`)** · Single/dual-shot, scripted trajectory, or servo benchtop quantitative hardware validation / 单双次或台架定量硬件验证 | **6** | 2.0% | `P047, P058, P066, P071, P201, P265` (**41** quantitative hardware-validated papers total across Tier 1 + Tier 2, `13.5%`; **35** non-core quantitative hardware studies in Table S4b: `13` Block II + `22` Blocks III–IV [`22/148 = 14.9%`]; dual-implementation two-sided Fisher exact Block I vs. Blocks III–IV: `p = 0.647` all T1+T2 [`6/52` vs. `22/148`], `p = 0.814` T1-only [`6/52` vs. `20/148`], `p = 0.795` published-only E1+E2 T1+T2 [`6/41` vs. `17/131`], `p = 1.000` excl. E3a only [`6/43` vs. `18/133`]) |
| **Tier 3 (`T3`)** · Simulation/offline primary evaluation + qualitative real-robot demo / teleoperated recording / 仿真主评 + 真机定性演示 | **16** | 5.3% | **1** in Block I (`P040` OmniEcho virtual replay + App. Fig. 20 qualitative robot demo) + **6** in Block II (`P050, P052, P062, P067, P078, P084`) + **9** in Block III (`P200, P218, P233, P236, P261, P263, P267, P273, P274`, `6.1%` of Blocks III–IV) |
| **Tier 4 (`T4`)** · Measured real-world RIR / offline real audio-visual playback only / 仅实测 RIR 或真实音视频离线重放 | **54** | 17.8% | **1** in Block I (`P005` SoundSpaces 2.0) + **52** in Block II (`7` in `B` + `45` in `C`) + **1** in Block IV (`P289` Ego4D) |
| **Tier 5 (`T5`)** · Pure simulation, synthetic acoustics, static assets, or survey / 纯仿真、合成声场、静态资产或综述 | **192** | 63.4% | **44** in Block I (including `P019` BeDAViN/ENMuS³ using dry clips in modified synthetic SoundSpaces, plus `A48, A49, A51, A52`) + **32** in Block II + **116** in Blocks III–IV (`Tier 4 + Tier 5 = 246`, `81.2%`) |
| **Total (Mutually Exclusive) / 互斥合计** | **303** | **100.0%** | `35 + 6 + 16 + 54 + 192 = 303` |

## 7. Local Full-Text Verification & Edition Audit / 本地全文核验与版本实印记录

*Note: Full-text verification was conducted locally during screening; third-party PDF files are excluded from distribution in this archive.*

| Audit Metric / 核查维度 | Round 1 (`P001–P100`) | Round 2 (`P101–P200`) | Round 3 (`P201–P297`) | F01 Supplemental (`P298–P303`) | Full Corpus (`P001–P303`) |
|---|---:|---:|---:|---:|---:|
| Verified Readable Source PDFs (Local Audit) / 本地校验可读全文 | 100 | 100 | 97 | 6 | **303** |
| Special CMap / OCR Recovery Notes / 特殊版面核查记录 | `P064` CMap corrupted (verified via PNG render); `P047/P048` OCR | `P122` image table; 12 `D` ablation tables checked | `P249/P281` sparse/image pages verified | All 6 primary PDFs parsed & cross-checked via Crossref/arXiv | Single CMap issue (`P064`) fully verified via raster rendering |
