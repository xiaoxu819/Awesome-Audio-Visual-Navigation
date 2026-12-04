> **Bilingual Screening & Full-Text Verification Alignment Summary / 全文核验对齐与剔除透明度双语说明**
>
> - **EN**: Documents the strict **1-to-1 full-text verification rule** enforcing that every paper in the 297-paper corpus had a verified, uncorrupted full-text PDF during local screening (`297/297` parsed via PyMuPDF). Of the 304 candidate papers retained after title/abstract screening (from 3,239 initial retrieved records; cutoff `2026-11-25`), **7 papers** without institutional full-text license or public author preprint were transparently excluded (detailed in Section 3 below), yielding the locked 297-paper corpus (`A01–A46`, `B01–B40`, `C01–C63`, `D01–D83`, `E01–E47`, `F01–F18`). **In accordance with copyright compliance (`v1.1.0-avn-corpus-2026`), no third-party PDF files are hosted in this public repository**; only bibliographic metadata, `BibKey` mappings, and official DOI/arXiv/publisher links are published in [`02_catalogs_and_code/`](../../02_catalogs_and_code/).
> - **ZH**: 本文件完整记录“以实有可核验全文原件为唯一准绳”的语料锁定原则，以及原 304 篇候选目录中因无公开或机构全文授权而透明剔除的 **7 篇**文献清单。**为严格遵守第三方版权合规要求（`v1.1.0-avn-corpus-2026`），本公开仓库不托管或分发任何论文原文 PDF**，仅在 [`02_catalogs_and_code/`](../../02_catalogs_and_code/) 公开客观书目元数据、`BibKey` 对齐表及官方 DOI / arXiv / 出版商链接。

---

# 具身视听导航综述 参考文献 PDF 对齐与命名规范说明

## 一、总体结果（297 篇严格一一对应）

- **唯一准绳**：以本目录（`综述百篇论文文献集`）中实际保存且通过完整性核验的 **297 篇** PDF 原件为准，已与《具身视听导航文献集_截至2026-11-25_修订版.docx》（[`AVN_Literature_Catalog_Cutoff_20261125_ZH.docx`](../master_evidence_base/AVN_Literature_Catalog_Cutoff_20261125_ZH.docx)）及规范化 BibTeX 文献库（[`avnav_references_normalized.bib`](../../01_bibliography/avnav_references_normalized.bib)）完成 **100% 严格一一对应**（G 类 62 项为数据集/代码/平台入口，非论文，不适用 PDF 下载）。
- **分类分布（连续无断层）**：A 类 46 篇（`A01–A46`）、B 类 40 篇（`B01–B40`）、C 类 63 篇（`C01–C63`）、D 类 83 篇（`D01–D83`）、E 类 47 篇（`E01–E47`）、F 类 18 篇（`F01–F18`），合计 **297 篇**。
- **评级分布**：CCF-A 129 篇、CCF-B 47 篇、CCF-C 29 篇、未定级 92 篇。
- **文件总量与核验**：合计 **1.68 GB**，全部 297 份文件大小均大于 0 KB，并经 PyMuPDF 逐篇打开验证可正常解析、无损坏。

## 二、统一命名规则

- **英文/中英对照论文（293 篇）**：`三位连续序号-分类编号-评级-中文标题-英文标题.pdf`（示例：`001-A01-CCF-B-看、听与行动：迈向视听具身导航-Look, Listen, and Act Towards Audio-Visual Embodied Navigation.pdf`）。
- **纯中文论文（4 篇：`B23`、`B36`、`C57`、`E39`）**：`三位连续序号-分类编号-评级-中文标题.pdf`（消除标题重复）。
- **编号连续性**：全局序号 `001`–`297` 与文献集分类编号 `A01–A46`、`B01–B40`、`C01–C63`、`D01–D83`、`E01–E47`、`F01–F18` 顺序完全一致、零断层。

## 三、已剔除的无原件文献清单（7 篇）

原 304 篇目录中以下 7 篇在多路径公开检索及机构订阅核查后仍未取得 PDF 原件，已依据“实有 PDF 为唯一准绳”原则从文献集文档及配套索引中同步剔除：

| 原序号 | 原编号 | 标题 | 原评级 | 未获取原因 |
|---|---|---|---|---|
| 15 | A15 | Audio-Visual Navigation with Anti-Backtracking | CCF-C | Springer LNCS 15318 卷无机构全文授权且无公开作者稿 |
| 18 | A18 | Boosting Audio-Visual Navigation Performance with Channel Attention in 3D Environments | 未定级 | Springer LNEE 1501 卷无机构全文授权且无公开作者稿 |
| 19 | A19 | Disentangling Acoustic Ambiguities with Visual Cues for Audio-Visual Navigation | 未定级 | Springer LNEE 1501 卷无机构全文授权且无公开作者稿 |
| 20 | A20 | Dual-Stream Gated Fusion for Audio-Visual Navigation | 未定级 | Springer LNEE 1501 卷无机构全文授权且无公开作者稿 |
| 30 | A30 | Learning to chase: Adaptive audio-visual navigation for moving sounds in complex environments | CCF-C | Elsevier PRL 206 卷 PDF 资源域因出版商全文下载受限且无公开作者稿 |
| 73 | B22 | Moving sound source localization and tracking for an autonomous robot equipped with a self-rotating bi-microphone array | 未定级 | AIP JASA 站点暂停该机构 IP 付费内容访问且无公开稿 |
| 237 | D82 | Vision-and-language navigation: A capability-centric survey | 未定级 | Elsevier PDF 资源域因出版商全文访问受限且其他公开源未归档 |

## 四、目录文件说明

本目录仅保留 **297 个规范化命名的正式 PDF 原件** 与 **2 个配套索引说明文件**（`下载清单_视听导航综述297篇.csv`、`下载说明_结果汇总.md`）；全部过程性临时文件与缓存均已清理完毕。
