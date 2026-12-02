# Corpus Statistics & Evidence Hierarchy Summary (297 Papers, 1997–2026) / 全库统计分布与五级真机证据总览

> [⬅️ Back to Evidence Base](../README.md) · [🏠 Repository Home (EN)](../../README.md) · [🏠 仓库中文主页](../../README_zh.md) · [🧭 8×7 Core AVN Matrix](./core_avn_mechanism_failure_matrix.md)

All figures in this browser-readable summary are directly extracted from the locked 297-paper corpus (cutoff: **`2026-11-25`**), the normalized BibTeX library (`avnav_references_normalized.bib`), and Module `M0` of the 3-Round Master Evidence Base (`AVN_Evidence_Base_3Rounds_P001_P297_ZH.docx`).

本页汇总的所有定量统计均直接提取自截至 **`2026-11-25`** 锁定的 297 篇全库文献原件、规范化 BibTeX 与三轮全库证据总库 `M0` 模块，支持审稿人与研究者在 GitHub 网页端直接核查而无需下载 Word 原件。

---

## 1. PRISMA Screening Funnel / PRISMA 文献检索与筛选漏斗

| Screening Stage / 筛选阶段 | Record Count / 数量 | Protocol & Transparency Notes / 口径与透明度说明 |
|---|---:|---|
| Identification (Initial Multi-Source Retrieval) / 初始多源检索导入 | **3,239** | Cross-database retrieval across IEEE Xplore, CVF, ACL, NeurIPS/ICLR/ICML, Springer, ACM, arXiv & snowballing (cutoff: `2026-11-25`) |
| Full-Text Eligible Candidates / 初筛后全文候选池 | **304** | Deduplicated across 6 thematic categories (`A–F`) after title/abstract & scope screening |
| Excluded: Full-Text Unretrievable / 剔除：无公开或机构全文原件 | **-7** | Transparently logged in [`pdf_alignment_and_exclusions.md`](../screening_and_alignment/pdf_alignment_and_exclusions.md) (`A15, A18, A19, A20, A30, B22, D82` original IDs) |
| **Final Locked Corpus / 最终锁定全库（100% 含可读 PDF）** | **297** | 1-to-1 aligned across PDF archive (`1.68 GB`), `avnav_references_normalized.bib`, and 3-round evidence base (`P001–P297`) |
| Companion Non-Paper Resource Entries / 配套数据与平台资源入口 | **62** | Curated in `G01–G62` ([`datasets_simulators_code_G01_G62.md`](../../02_catalogs_and_code/datasets_simulators_code_G01_G62.md)), covering 73 official links |

## 2. Six-Category Thematic Distribution & Four-Sector Panorama / 六大专题（A–F）与四大板块分布

| Category / 专题 | Macro Sector / 所属板块 | ID Range | Papers / 篇数 | Share / 占比 | Verified Code/Project / 有开源资源 | PDF Archive Size | Browse Table / 在线浏览 |
|:---:|---|---|---:|---:|---:|---:|:---:|
| **A** | Sector I · Core AVN | `A01–A46` | **46** | 15.5% | 19 (41.3%) | 192.9 MB | [View](../../02_catalogs_and_code/papers_by_category/A_core_audio_visual_navigation.md) |
| **B** | Sector II · Audition & Spatial Audio (103, 34.7%) | `B01–B40` | **40** | 13.5% | 11 (27.5%) | 175.7 MB | [View](../../02_catalogs_and_code/papers_by_category/B_robot_audition_active_localization.md) |
| **C** | Sector II · Audition & Spatial Audio (103, 34.7%) | `C01–C63` | **63** | 21.2% | 39 (61.9%) | 319.1 MB | [View](../../02_catalogs_and_code/papers_by_category/C_spatial_audio_av_representation.md) |
| **D** | Sector III · Visual/VLN Control Group (130, 43.8%) | `D01–D83` | **83** | 27.9% | 55 (66.3%) | 593.7 MB | [View](../../02_catalogs_and_code/papers_by_category/D_vision_language_navigation_interaction.md) |
| **E** | Sector III · Visual/VLN Control Group (130, 43.8%) | `E01–E47` | **47** | 15.8% | 25 (53.2%) | 215.7 MB | [View](../../02_catalogs_and_code/papers_by_category/E_visual_open_vocab_navigation.md) |
| **F** | Sector IV · Simulators & Evaluation | `F01–F18` | **18** | 6.1% | 13 (72.2%) | 225.9 MB | [View](../../02_catalogs_and_code/papers_by_category/F_simulators_scenes_evaluation.md) |
| **Total** | **4 Macro Sectors / 四大板块** | **`A01–F18` (`P001–P297`)** | **297** | **100.0%** | **162 (54.5%)** | **1723.0 MB** | [Master CSV](../../02_catalogs_and_code/papers_master_index.csv) |

## 3. CCF Tier & Publication Type Distribution / CCF 评级与出版类型分布

### 3.1 CCF Tier Breakdown / CCF 等级统计

| CCF Tier / 评级 | Count / 篇数 | Share / 占比 | Notes / 说明 |
|---|---:|---:|---|
| **CCF-A** | **129** | 43.4% | Flagship venues (CVPR, ICCV, NeurIPS, ICLR, ICML, AAAI, ACL, IJCAI, ACM MM, IEEE T-PAMI, IJCV, IJRR, etc.) |
| **CCF-B** | **47** | 15.8% | Core venues (ECCV, ICRA, RSS, CoRL, IEEE RA-L, IEEE/ACM TASLP, EMNLP, ICASSP, etc.) |
| **CCF-C** | **29** | 9.8% | Specialized venues (IROS, BMVC, WACV, INTERSPEECH, IJCNN, IEEE RO-MAN, etc.) |
| **Unranked / Preprints / Domain Journals / 未定级** | **92** | 31.0% | 2026 frontier arXiv preprints, acoustics/robotics journals (JASA, JRSJ, Chinese Tier-1 journals), workshops & technical reports |

### 3.2 BibTeX Entry Types (`avnav_references_normalized.bib`) / 规范化 BibTeX 文献类型分布

| BibTeX Entry Type | Count / 条数 | Share / 占比 |
|---|---:|---:|
| `@inproceedings` (Conference Proceedings / 会议论文) | **226** | 76.1% |
| `@article` (Peer-Reviewed Journal Articles / 期刊论文) | **40** | 13.5% |
| `@misc` (Preprints & Technical Reports / 预印本与技术报告) | **31** | 10.4% |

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
| **2022** | 41 | `A:6 B:1 C:8 D:16 E:7 F:3` | `████████████████████` |
| **2023** | 36 | `A:5 B:4 C:9 D:9 E:8 F:1` | `██████████████████` |
| **2024** | 33 | `A:4 B:1 C:10 D:7 E:9 F:2` | `████████████████` |
| **2025** | 31 | `A:5 B:3 C:7 D:9 E:6 F:1` | `████████████████` |
| **2026** | 55 | `A:22 B:6 C:13 D:7 E:7` | `████████████████████████████` |
| **2027** | 1 | `C:1` | `█` |

> **Note on `2027` (`C53`) / 关于 `2027` 条目说明**: `C53` (`yang2027wacv-spatially`) was publicly released on arXiv prior to the `2026-11-25` cutoff and officially accepted to **WACV 2027**; its normalized BibTeX year reflects the formal conference proceedings year (`2027`).

## 5. Audio / Speech Modality Boundary (`M0-2`) / 声学与语音边界精确统计

| Modality Scope / 声学边界口径 | Coverage / 覆盖范围 | Count / 篇数 | Share / 占比 |
|---|---|---:|---:|
| Core acoustic / audio / echo / spatial-audio & cross-modal papers (mainstream scope) / 核心声学与交叉涉音文献（主流口径） | `A+B+C` (149) + `D/E/F` (6: `P211, P218, P248, P280, P289, P297`) | **155** | 52.2% |
| Extended scope including qualitative voice-command demo / 含定性语音演示扩展口径 | Above 155 + `P193` (NaVILA §4.2 qualitative voice demo) | **156** | 52.5% |
| Strict zero-audio vision / language / platform control papers / 严格零音频纯视觉与语言对照阵营 | `D01–D83`, `E01–E47`, `F01–F18` excluding audio-involved items | **141** | 47.5% |

## 6. Five-Tier Physical Robot Deployment Evidence Hierarchy (`M0-3`) / 物理真机部署五级证据分层

| Evidence Tier / 证据分级 | Count / 篇数 | Share / 占比 | Core Findings & Sim-to-Real Scissor Gap / 核心发现与剪刀差说明 |
|---|---:|---:|---|
| **Tier 1** · Multi-episode autonomous closed-loop quantitative real-robot evaluation / 多回合自主闭环定量真机评测 | **35** | 11.8% | Only **4** papers in Core AVN (`A`, 8.7%: `P032, P033, P036, P037`, all low-noise wheeled platforms); **9** in `B`; **22** in `D/E/F` (covering quadrupeds, humanoids, drones, manipulators) |
| **Tier 2** · Single/dual-trial, scripted trajectory, or servo benchtop quantitative hardware validation / 单双次或台架定量硬件验证 | **5** | 1.7% | `P047, P058, P066, P071, P201` (40 quantitative hardware-validated papers total across Tier 1 + Tier 2) |
| **Tier 3** · Simulation primary evaluation + qualitative real-robot demo / teleoperated recording / 仿真主评 + 真机定性演示 | **14** | 4.7% | `7` acoustic (`P050, P052, P062, P067, P078, P084, P218`) + `7` visual/VLN (`P200, P236, P261, P263, P267, P273, P274`) |
| **Tier 4** · Measured real-world RIR / offline real audio-visual playback only / 仅实测 RIR 或真实音视频离线重放 | **55** | 18.5% | `A` (2: `P005, P019`) + `B` (7) + `C` (45) + `F` (1: `P289` Ego4D) |
| **Tier 5** · Pure simulation, synthetic acoustics, static assets, or survey / 纯仿真、合成声场、静态资产或综述 | **188** | 63.3% | Includes **40** pure-simulation primary-eval papers in Core AVN (`A`), highlighting the acute acoustic Sim-to-Real gap |
| **Total (Mutually Exclusive) / 互斥合计** | **297** | **100.0%** | `35 + 5 + 14 + 55 + 188 = 297` |

## 7. PDF Readability & Edition Audit (`M0-4`) / 297 份 PDF 原件可读性与版本实印核查

| Audit Metric / 核查维度 | Round 1 (`P001–P100`) | Round 2 (`P101–P200`) | Round 3 (`P201–P297`) | Full Corpus (`P001–P297`) |
|---|---:|---:|---:|---:|
| Verified Readable PDFs / 已校验可读 PDF | 100 | 100 | 97 | **297** |
| Clean Publisher Version (no arXiv/OA stamp) / 纯净正式出版刊本 | 24 | 17 | 21 | **62** |
| arXiv / Preprint / HAL / OA Stamp on Page 1 / 首页带预印本或 OA 戳 | 70 | 77 | 65 | **212** (214 incl. last-page OA) |
| Special CMap / OCR Recovery Notes / 特殊版面核查记录 | `P064` CMap corrupted (verified via PNG render); `P047/P048` OCR | `P122` image table; 12 `D` ablation tables checked | `P249/P281` sparse/image pages verified | Single CMap issue (`P064`) fully verified via raster rendering |
