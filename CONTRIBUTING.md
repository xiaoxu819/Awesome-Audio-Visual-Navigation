# Contributing to Awesome-Audio-Visual-Navigation / 社区贡献指南

> [🏠 Repository Home (EN)](./README.md) · [🏠 仓库中文主页](./README_zh.md) · [⚖️ Copyright & Fair Use](./COPYRIGHT_AND_FAIR_USE.md)

We welcome community pull requests (PRs) and issues to keep this **Embodied Audio-Visual Navigation (AVN)** resource hub accurate, reproducible, and up to date!

欢迎学界同仁通过 GitHub Issue 与 Pull Request 共同维护本具身视听导航（AVN）开放学术资源库！

---

## What You Can Contribute / 欢迎贡献的内容

1. **New Papers (Post `2026-11-25`) / 新增前沿论文**：Peer-reviewed publications or notable preprints in Core AVN (`A`), Robot Audition (`B`), Spatial Audio & AV Representation (`C`), VLN & Multimodal Interaction (`D`), Visual/Open-Vocabulary Navigation (`E`), or Simulators & Evaluation (`F`).
2. **Official Open-Source Code & Dataset Links / 补充官方开源代码与数据集链接**：Verified GitHub / GitLab / HuggingFace / Zenodo / Project Page links for any paper currently marked `—` in [`02_catalogs_and_code/`](./02_catalogs_and_code/).
3. **Bibliographic Metadata Corrections / BibTeX 与元数据纠错**：Formal conference/journal publication details (DOI, volume, pages) when any of the 33 arXiv preprints in [`01_bibliography/avnav_references_normalized.bib`](./01_bibliography/avnav_references_normalized.bib) is formally published.
4. **New Simulators, Acoustic Engines & Benchmarks (`G63+`) / 新增仿真引擎与基准套件**。

## Quality & Verification Standards / 收录与核验规范

To preserve archival-grade bibliographic rigor:
- **Zero Fabrication / 严禁编造**：Every submitted DOI, arXiv ID, publisher URL, or code repository must be directly verifiable from the paper or official project release.
- **No Unverified Third-Party Forks / 仅收官方仓库**：Only attach official author code/project links to a paper's row (third-party reproductions should be clearly labeled as `Unofficial`).
- **BibTeX Hygiene / BibTeX 规范**：New BibTeX entries should follow the `authorYearVenue-firstword` key convention (e.g., `chen2020eccv-soundspaces`), avoid duplicate `eprint` fields alongside `howpublished`, use normalized publisher names (`IEEE`, `Springer`, etc.), use pure-ASCII LaTeX fields, and compile cleanly under standard LaTeX/BibTeX author-year styles (`elsarticle-harv`, `natbib`, etc.) with `0` errors.
- **Snapshot Integrity / 版本快照隔离**：The locked `2026-11-25` **303-study** final post-audit corpus (`297` original baseline + `6` F01 bounded supplemental Block I inclusions) and 62-protocol strict `C1–C4` ledger are preserved under tag [`v1.3.1-avn-corpus-2026`](https://github.com/xiaoxu819/Awesome-Audio-Visual-Navigation/releases/tag/v1.3.1-avn-corpus-2026) (refining the `v1.3.0-avn-corpus-2026` 303-study baseline and superseding the historical `297`-study tags `v1.2.0-avn-corpus-2026` and `v1.1.0-avn-corpus-2026`). Community additions post `2026-11-25` will be tracked in subsequent releases (`v1.4.0+`) without breaking historical reproducibility.
- **No Copyrighted PDFs / 严禁上传版权原文 PDF**：Do not submit third-party paper PDFs in Pull Requests; contribute only verified bibliographic metadata, official publisher/DOI/arXiv URLs, open-source code links, and structured annotations.

## Pull Request Checklist / 提交检查清单

- [ ] Paper title, year, venue, and authors match Crossref / arXiv / official proceedings.
- [ ] All URLs resolve cleanly and exclude institutional proxy / VPN links.
- [ ] No local workstation file paths or personal information are included.
- [ ] For code/dataset additions, both `papers_master_index.csv` and the corresponding Markdown table in `02_catalogs_and_code/` are updated consistently.
