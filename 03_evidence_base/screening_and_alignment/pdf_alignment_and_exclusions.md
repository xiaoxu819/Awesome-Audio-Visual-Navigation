> **Bilingual Screening & Full-Text Verification Alignment Summary / 全文核验对齐、F01 独立补筛与剔除透明度双语说明**
>
> - **EN**: Enforces the strict **1-to-1 full-text verification rule** across the **303-paper final analysis corpus** (cutoff still frozen at `2026-11-25`), decomposed transparently without retroactively modifying historical screening counts:
>   1. **Original Screening Baseline (`297` papers, `P001–P297`)**: Of the 304 candidates retained after historical screening (`3,239 -> 2,198 -> 289+15 = 304`), **7 papers** without institutional full-text license or public preprint were excluded (Section 3 below), yielding the 297-study baseline (`46 + 103 + 130 + 18`). Note that internal Stage 1–3 database exclusion counts (`1,041` / `1,909`) are preserved only as historical summary tallies and are not claimed as replayable query logs.
>   2. **Independent Bounded Supplemental Screening (`F01`, `+6` net inclusions: `P298–P303` / `A47–A52`)**: Forward citation tracing from 5 core hardware/sim seeds, 4 OpenAlex keyword queries, 2 arXiv API queries, and backward reference checks (all strictly bounded to `<= 2026-11-25`) yielded **181 non-baseline records** logged row-by-row in [`f01_supplemental_screening_ledger.csv`](./f01_supplemental_screening_ledger.csv). Six eligible Block I studies (`Sonicverse`, `Finding Fallen Objects`, `DAF`, `HomeEmergency`, `DescRL`, `ADAPT`) were verified against full-text PDFs and added (`+6`), yielding the final `303`-paper corpus (`52 + 103 + 130 + 18`). Bounded coverage limitations (paywalled closed publishers without OA preprints, non-English papers, and tail hits beyond top-50 OpenAlex relevance in large queries) are explicitly recorded.
>   **In accordance with copyright compliance, no third-party PDF files are hosted in this archive**; only bibliographic metadata, `BibKey` mappings, and official DOI/arXiv/publisher links are distributed in [`02_catalogs_and_code/`](../../02_catalogs_and_code/).
> - **ZH**: 本文件严格分列“**原始筛选基线（`297` 篇，含历史 `+15/-7`）** + **独立有界补筛净变化（`+6` 篇，全套 181 条纳排台账见 [`f01_supplemental_screening_ledger.csv`](./f01_supplemental_screening_ledger.csv)）** = **最终分析集（`303` 篇）**”，绝不将新增文献混入历史 `+15/-7` 或回填未留存的早期检索细节。**为严格遵守第三方版权合规要求，本归档不托管或分发任何第三方论文原文 PDF**。

---

# 具身视听导航综述 参考文献对齐、F01 补筛与口径说明

## 一、总体结果（`297` 基线 + `+6` 独立补筛 = `303` 篇严格一一对应）

- **原始筛选基线（`P001–P297`，297 篇）**：A 类 `46` 篇（`A01–A46`）、B 类 `40` 篇（`B01–B40`）、C 类 `63` 篇（`C01–C63`）、D 类 `83` 篇（`D01–D83`）、E 类 `47` 篇（`E01–E47`）、F 类 `18` 篇（`F01–F18`），全部 297 份 PDF 经 PyMuPDF 逐篇校验可读。
- **F01 独立有界补筛净增（`P298–P303` / `A47–A52`，+6 篇，检索截止日仍冻结为 `2026-11-25`）**：
  - `P298 / A47` (`gao2023icra-sonicverse`): *Sonicverse*, ICRA 2023 (`E1`, `T1`, `Intermittent Semantic Goal`)
  - `P299 / A48` (`gan2022cvpr-finding`): *Finding Fallen Objects*, CVPR 2022 (`E1`, `T5`, `Intermittent Semantic Goal`)
  - `P300 / A49` (`yin2024iros-disentangled`): *Disentangled Acoustic Fields (DAF)*, IROS 2024 (`E1`, `T5`, `Intermittent Semantic Goal`)
  - `P301 / A50` (`mullen2025ral-homeemergency`): *HomeEmergency*, IEEE RA-L 2025 (`E1`, `T1`, `Intermittent Semantic Goal`)
  - `P302 / A51` (`kondoh2025iccv-descrl`): *DescRL*, ICCV 2025 (`E1`, `T5`, `Intermittent Semantic Goal`)
  - `P303 / A52` (`huang2026arxiv-adapt`): *ADAPT*, arXiv:2610.15956 (`E3a`, `T5`, `Static Audio-Goal`)
- **最终分析集（`P001–P303`，303 篇）**：A 类 `52` 篇（`A01–A52`）、B 类 `40` 篇、C 类 `63` 篇、D 类 `83` 篇、E 类 `47` 篇、F 类 `18` 篇，合计 **303 篇**（+ `5` 篇域外奠基文献 = **308** 总书目）。**注意**：`P298–P303` 对应 `A47–A52`，所有脚本均严格按 `cat_id` / `paper_id` 显式关联，不假定 `paper_id` 与 `A` 编号同序。

## 二、历史基线无原件剔除清单（7 篇，原 304 -> 297 基线）

原 304 篇基线目录中以下 7 篇在多路径公开检索及机构订阅核查后仍未取得 PDF 原件，已从 297 基线中透明剔除：

| 原序号 | 原编号 | 标题 | 原评级 | 未获取原因 |
|---|---|---|---|---|
| 15 | A15 | Audio-Visual Navigation with Anti-Backtracking | CCF-C | Springer LNCS 15318 卷无机构全文授权且无公开作者稿 |
| 18 | A18 | Boosting Audio-Visual Navigation Performance with Channel Attention in 3D Environments | 未定级 | Springer LNEE 1501 卷无机构全文授权且无公开作者稿 |
| 19 | A19 | Disentangling Acoustic Ambiguities with Visual Cues for Audio-Visual Navigation | 未定级 | Springer LNEE 1501 卷无机构全文授权且无公开作者稿 |
| 20 | A20 | Dual-Stream Gated Fusion for Audio-Visual Navigation | 未定级 | Springer LNEE 1501 卷无机构全文授权且无公开作者稿 |
| 30 | A30 | Learning to chase: Adaptive audio-visual navigation for moving sounds in complex environments | CCF-C | Elsevier PRL 206 卷 PDF 资源域因出版商全文下载受限且无公开作者稿 |
| 73 | B22 | Moving sound source localization and tracking for an autonomous robot equipped with a self-rotating bi-microphone array | 未定级 | AIP JASA 站点暂停该机构 IP 付费内容访问且无公开稿 |
| 237 | D82 | Vision-and-language navigation: A capability-centric survey | 未定级 | Elsevier PDF 资源域因出版商全文访问受限且其他公开源未归档 |

## 三、初筛快照与书目勘误说明 (Screening Snapshot & Metadata Notes)

- **历史初筛快照口径（`corpus_303_manifest.csv`）**：保持原列结构不变（不增删列），297 基线年份列保留初筛阶段快照（例如 `P066/B20` 在线首发年 `2022`、`P078/B32` 预印本年 `2024`），而 `papers_master_index.{csv,json}` 与 BibTeX 记录正式卷期出版年（`2023` 与 `2025`）。
- **书目勘误、双分页与待刊边界**：
  - `P087/C01`（`szoke2019jstsp-building`）与 `P098/C12`（`luo2022neurips-neural`）arXiv 编号已更正为 `1811.06795` 与 `2204.00628`；`P099/C13`（`chen2022cvpr-visual`）的 `2202.06875` 核实正确并保持不变。
  - `P189/D40`（`lin2023iccv-visionandlanguage`）初筛清单 `DOI` 历史误值 `10.1109/iccv51070.2023.01433` 已更正为 `10.1109/iccv51070.2023.00764`。
  - `P187/D38`（`an2023iccv-bevbert`, BEVBert）保持 `accepted (forth.)` / `E3b`，并在 `master_references_308.bib` 补充 `note` 说明未在 CVF/IEEE ICCV 2023 论文集归档。
  - `P048/B02`（`ICRA：19–23`, `Vol. 1`）与 `P049/B03`（`ICRA：4833–4838`, `Vol. 5`）卷号记入 BibTeX；`P078/B32` 保留预印本题名用词；`P004/A04` 保留官方双分页（CVF `15516–15525` 与 IEEE `15511–15520`）；`P299/A48` 同样保留官方双分页（CVF `10523–10533` 与 IEEE `10513–10523`）。
