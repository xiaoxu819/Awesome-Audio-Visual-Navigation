<div align="center">

# Awesome Embodied Audio-Visual Navigation (AVN)

**A Curated, Reproducible, Bilingual (EN/ZH) Literature Corpus, Normalized BibTeX Library, Open-Source Code & Dataset Index (`G01–G62`), Structured Evidence Base, and Paper Archive (`297 Papers`, `1997–2026`)**

<p>
  <strong>🌐 Language / 语言切换：</strong>
  <a href="./README.md"><b>English (Current)</b></a> &nbsp;|&nbsp;
  <a href="./README_zh.md"><b>简体中文</b></a>
</p>

<p>
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="https://github.com/xiaoxu819/Awesome-Audio-Visual-Navigation/releases/tag/v1.0.0-avn-corpus-2026"><img src="https://img.shields.io/badge/Release-v1.0.0--avn--corpus--2026-0550ae?style=flat-square" alt="Release v1.0.0"></a>
  <img src="https://img.shields.io/badge/Papers-297%20Verified%20PDFs-1f6feb?style=flat-square" alt="Papers: 297">
  <img src="https://img.shields.io/badge/Code%20%26%20Datasets-162%20Papers%20%2B%2062%20Platforms-2da44e?style=flat-square" alt="Code and Datasets">
  <img src="https://img.shields.io/badge/BibTeX-Springer%20sn--basic%20Verified-8250df?style=flat-square" alt="BibTeX Verified">
  <img src="https://img.shields.io/badge/Coverage-1997--2026%20(Cutoff%202026--11--25)-0969da?style=flat-square" alt="Coverage">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-CC%20BY%204.0%20%2F%20MIT-d97706?style=flat-square" alt="License"></a>
  <a href="./README_zh.md"><img src="https://img.shields.io/badge/Language-EN%20%2F%20%E4%B8%AD%E6%96%87-cf222e?style=flat-square" alt="Bilingual"></a>
</p>

<p>
  <a href="#-repository-architecture">Directory Tree</a> ·
  <a href="./02_catalogs_and_code/README.md">297-Paper Catalog</a> ·
  <a href="./02_catalogs_and_code/open_source_code_repositories.md">Open-Source Code (162)</a> ·
  <a href="./02_catalogs_and_code/datasets_simulators_code_G01_G62.md">Datasets & Simulators (G01–G62)</a> ·
  <a href="./01_bibliography/avnav_references_normalized.bib">Normalized BibTeX</a> ·
  <a href="./03_evidence_base/README.md">Evidence Base</a> ·
  <a href="./04_foundational_deep_reads/README.md">6 Foundational Deep-Reads</a>
</p>

</div>

---

## 🎯 Scope & Open-Science Positioning

**Awesome-Audio-Visual-Navigation** is an open, versioned, and auditable academic resource hub for **Embodied Audio-Visual Navigation (AVN)** and its closely coupled research ecosystem—spanning active robot audition, 3D spatial acoustics & room impulse response (RIR) modeling, vision-and-language navigation (VLN), open-vocabulary visual navigation, and embodied simulation/evaluation platforms.

Designed to meet **Springer Nature / *Artificial Intelligence Review* (AIR)** standards for open data, bibliographic auditability, and long-term reproducibility, this repository provides:

1. **Browser-First Bilingual Navigation**: Every one of the **297 papers** (`A01–F18`, `P001–P297`), **607 official paper links** (DOI / arXiv / proceedings, 100% paper coverage), **191 verified official open-source code & project URLs** (across 162 papers), and **62 simulators/datasets/benchmarks (`G01–G62`, 73 URLs)** can be browsed directly on GitHub in clean Markdown tables or ingested programmatically via CSV/JSON.
2. **Publication-Ready Normalized BibTeX**: [`avnav_references_normalized.bib`](./01_bibliography/avnav_references_normalized.bib) (297 entries) verified across four authoritative sources (Crossref REST API, arXiv API, OpenAlex, dblp), audited with a 163-edit changelog, and compiled with **`0 warnings / 0 errors`** under Springer Nature `sn-basic` (TeX Live 2026).
3. **PRISMA Screening & Structured Evidence Base**: Transparent funnel from `3,239` initial retrieved records -> `304` full-text candidates -> **`297` locked full-text-verified papers** (`7` unretrievable records explicitly logged), paired with a 3-round evidence database (`M0–M6`), a **5-tier physical robot deployment hierarchy**, and the exact **8×7 Core AVN Primary Mechanism × Failure Diagnosis matrix**.
4. **Interactive Foundational Deep-Reads**: A self-contained bilingual HTML deep-read and reproducibility handbook covering **6 milestone AVN papers** (`SAVi`, `SAVN-CE/MAGNet`, `BeDAViN/ENMuS³`, `RAVN`, `FA-AFP`, `BCNav`).
5. **Full-Text PDF Archive with Safe Cross-Platform Naming**: All **297 integrity-verified PDFs** (`1.68 GB`, max single file `43.87 MB`) organized into 6 thematic folders using short ASCII keys `{001..297}_{A01..F18}_{BibKey}.pdf`, plus `git sparse-checkout` instructions for bandwidth-light cloning (`< 15 MB` without PDFs).

---

## 🗺️ Research Landscape Taxonomy

```mermaid
flowchart TD
    Root["Embodied Audio-Visual Navigation Ecosystem (297 Papers + 62 Platforms, 1997-2026)"]
    S1["Sector I: Core AVN (46 Papers, 15.5%)"]
    S2["Sector II: Audition & Spatial Acoustics (103 Papers, 34.7%)"]
    S3["Sector III: Visual & VLN Control Group (130 Papers, 43.8%)"]
    S4["Sector IV: Simulators & Benchmarks (18 Papers + 62 Platforms)"]

    Root --> S1
    Root --> S2
    Root --> S3
    Root --> S4

    S1 --> A["Cat A: Core Audio-Visual Navigation (A01-A46, 46)"]
    S2 --> B["Cat B: Robot Audition & Active Localization (B01-B40, 40)"]
    S2 --> C["Cat C: Spatial Audio & AV Representation (C01-C63, 63)"]
    S3 --> D["Cat D: Vision-and-Language Navigation (D01-D83, 83)"]
    S3 --> E["Cat E: Visual & Open-Vocab Navigation (E01-E47, 47)"]
    S4 --> F["Cat F: Simulators, Scenes & Evaluation (F01-F18, 18)"]
    S4 --> G["G01-G62: Datasets, Acoustic Engines & Benchmarks (62)"]
```

---

## 📊 Corpus Overview (A–F & G01–G62)

| Module / Category | ID Range | Count | CCF-A / B / C / Other | Verified Code / Project | PDF Volume | Quick Access |
|---|:---:|---:|:---:|---:|---:|:---:|
| **A · Core Audio-Visual Navigation** (核心视听导航) | `A01–A46` | **46** | `13 / 6 / 10 / 17` | 19 (41.3%) | 193.0 MB | [Table](./02_catalogs_and_code/papers_by_category/A_core_audio_visual_navigation.md) · [PDFs](./05_papers_corpus_pdf/A_core_avn/) |
| **B · Robot Audition & Active Localization** (机器人听觉与主动定位) | `B01–B40` | **40** | `5 / 11 / 8 / 16` | 11 (27.5%) | 175.7 MB | [Table](./02_catalogs_and_code/papers_by_category/B_robot_audition_active_localization.md) · [PDFs](./05_papers_corpus_pdf/B_robot_audition/) |
| **C · Spatial Audio & AV Representation** (空间音频与视听表征) | `C01–C63` | **63** | `24 / 10 / 8 / 21` | 39 (61.9%) | 319.1 MB | [Table](./02_catalogs_and_code/papers_by_category/C_spatial_audio_av_representation.md) · [PDFs](./05_papers_corpus_pdf/C_spatial_audio_representation/) |
| **D · Vision-and-Language Navigation** (视觉语言导航与交互) | `D01–D83` | **83** | `54 / 12 / 2 / 15` | 55 (66.3%) | 593.7 MB | [Table](./02_catalogs_and_code/papers_by_category/D_vision_language_navigation_interaction.md) · [PDFs](./05_papers_corpus_pdf/D_vision_language_navigation/) |
| **E · Visual & Open-Vocabulary Navigation** (纯视觉与开放目标导航) | `E01–E47` | **47** | `23 / 8 / 1 / 15` | 25 (53.2%) | 215.7 MB | [Table](./02_catalogs_and_code/papers_by_category/E_visual_open_vocab_navigation.md) · [PDFs](./05_papers_corpus_pdf/E_visual_open_vocab_navigation/) |
| **F · Simulators, Scenes & Evaluation** (场景模拟与评测方法) | `F01–F18` | **18** | `10 / 0 / 0 / 8` | 13 (72.2%) | 225.9 MB | [Table](./02_catalogs_and_code/papers_by_category/F_simulators_scenes_evaluation.md) · [PDFs](./05_papers_corpus_pdf/F_simulators_and_evaluation/) |
| **Papers Subtotal (Locked Cutoff `2026-11-25`)** | **`A01–F18`** | **297** | **`129 / 47 / 29 / 92`** | **162 (54.5%)** | **1,723.0 MB** | [Master CSV](./02_catalogs_and_code/papers_master_index.csv) · [JSON](./02_catalogs_and_code/papers_master_index.json) |
| **G · Datasets, Simulators & Toolkits** (数据集与仿真平台入口) | `G01–G62` | **62** | Non-paper resources | **73 official URLs** | — | [G01–G62 Table](./02_catalogs_and_code/datasets_simulators_code_G01_G62.md) · [CSV](./02_catalogs_and_code/datasets_simulators_code_G01_G62.csv) |

> **Temporal Coverage Note**: Spans **`1997–2026`** locked at **`2026-11-25`** (including 1 paper, `C53` / `yang2027wacv-spatially`, publicly released on arXiv before cutoff and formally accepted to WACV 2027).

---

## 📁 Repository Architecture

```text
Awesome-Audio-Visual-Navigation/
├── README.md                                  # English flagship portal (this page)
├── README_zh.md                               # Synchronized Simplified Chinese portal
├── LICENSE                                    # CC BY 4.0 (curated docs, BibTeX, catalogs, evidence base)
├── LICENSE-CODE                               # MIT License (utility scripts & code contributions)
├── COPYRIGHT_AND_FAIR_USE.md                  # Bilingual copyright attribution & Notice-and-Takedown policy
├── CITATION.cff                               # GitHub native "Cite this repository" metadata
├── CONTRIBUTING.md                            # Bilingual PR & bibliographic verification guidelines
│
├── 01_bibliography/                           # [Module 1] Normalized BibTeX & Crossref/arXiv Audit Trail
│   ├── README.md                              # LaTeX (sn-basic) & Zotero/JabRef usage guide
│   ├── avnav_references_normalized.bib        # Authoritative 297-entry BibTeX (0 warnings / 0 errors)
│   └── audit/                                 # Normalization report, 163-edit CSV, DOI/pages & checklist logs
│
├── 02_catalogs_and_code/                      # [Module 2] Browser-Readable Paper, Link & Code Indexes
│   ├── README.md                              # Catalog overview & link-hygiene methodology
│   ├── papers_master_index.csv                # Full 297-paper machine-readable bilingual CSV
│   ├── papers_master_index.json               # Structured JSON index for scientometrics & tooling
│   ├── open_source_code_repositories.md       # Dedicated directory: 162 papers / 191 verified code URLs
│   ├── datasets_simulators_code_G01_G62.md    # 62 simulators, datasets, RIR corpora & benchmarks (73 URLs)
│   ├── datasets_simulators_code_G01_G62.csv   # Machine-readable G01–G62 CSV
│   └── papers_by_category/                    # 6 clickable bilingual Markdown tables (A–F)
│
├── 03_evidence_base/                          # [Module 3] 3-Round Structured Evidence Base & PRISMA Logs
│   ├── README.md                              # M0–M6, E1–E5 & 5-tier physical deployment guide
│   ├── structured_exports/                    # Browser-readable corpus stats & 8x7 Core AVN matrix
│   ├── screening_and_alignment/               # 297-paper manifest CSV & 7-paper exclusion transparency log
│   ├── master_evidence_base/                  # Unified 3-round evidence base & 893-link catalog (.docx)
│   └── round_by_round_digests/                # Original Round 1–3 audit digests (.docx, sanitized)
│
├── 04_foundational_deep_reads/                # [Module 4] 6 Foundational Papers Bilingual Interactive Handbook
│   ├── README.md                              # Guide for SAVi, SAVN-CE, ENMuS³, RAVN, FA-AFP, BCNav
│   └── index.html                             # Self-contained 6.03 MB interactive bilingual web report
│
└── 05_papers_corpus_pdf/                      # [Module 5] 297 Integrity-Verified Reference PDFs (A–F)
    ├── README.md                              # Short-naming rules, copyright notice & sparse-checkout guide
    ├── A_core_avn/                            # A01–A46 (46 PDFs, 193.0 MB)
    ├── B_robot_audition/                      # B01–B40 (40 PDFs, 175.7 MB)
    ├── C_spatial_audio_representation/        # C01–C63 (63 PDFs, 319.1 MB)
    ├── D_vision_language_navigation/          # D01–D83 (83 PDFs, 593.7 MB)
    ├── E_visual_open_vocab_navigation/        # E01–E47 (47 PDFs, 215.7 MB)
    └── F_simulators_and_evaluation/           # F01–F18 (18 PDFs, 225.9 MB)
```

---

## 🔬 Reproducibility & Methodological Transparency

### 1. Normalized BibTeX (`Springer sn-basic` Verified)
```latex
\documentclass[sn-basic]{sn-jnl}
\begin{document}
  Recent embodied audio-visual navigation benchmarks progress from discrete
  SoundSpaces~\cite{chen2020eccv-soundspaces} and intermittent semantic
  goals~\cite{chen2021cvpr-semantic} to continuous-space
  navigation~\cite{zeng2026cvpr-semantic} and noisy multi-source
  scenes~\cite{shi2025aaai-audiovisual}.
  \bibliography{avnav_references_normalized}
\end{document}
```
- **297 entries**: `226` `@inproceedings` · `40` `@article` · `31` `@misc`
- **226 / 226 DOIs verified** via Crossref REST API (plus 4 Chinese journal DOIs retained verbatim); **163 normalization edits** logged in [`01_bibliography/audit/bib_change_log.csv`](./01_bibliography/audit/bib_change_log.csv).
- Verified under TeX Live 2026 (`sn-basic`, `\nocite{*}`): **`0 warnings / 0 errors`**.

### 2. PRISMA Funnel & Five-Tier Physical Deployment Evidence
- **PRISMA Screening Funnel**: `3,239` initial records -> `304` full-text candidates -> **`-7` unretrievable full-texts** transparently documented in [`pdf_alignment_and_exclusions.md`](./03_evidence_base/screening_and_alignment/pdf_alignment_and_exclusions.md) -> **`297` locked papers** with 100% readable PDFs.
- **Physical Real-Robot Deployment Hierarchy (`M0-3`)**: Across all 297 papers, **Tier 1** (multi-episode autonomous closed-loop quantitative real-robot evaluation) accounts for `35` papers (`11.8%`)—of which only **`4` papers (`8.7%`)** belong to Core AVN (`A01–A46`, all low-noise wheeled platforms), while `188` papers (`63.3%`) remain pure simulation/synthetic/static (`Tier 5`). Full breakdowns are readable online in [`corpus_statistics_summary.md`](./03_evidence_base/structured_exports/corpus_statistics_summary.md) and [`core_avn_mechanism_failure_matrix.md`](./03_evidence_base/structured_exports/core_avn_mechanism_failure_matrix.md).

### 3. Six Foundational Papers Interactive Deep-Read
Open [`04_foundational_deep_reads/index.html`](./04_foundational_deep_reads/index.html) locally in any browser (or via GitHub Pages once enabled) for sentence-by-sentence bilingual walkthroughs and reproducibility breakdowns of **SAVi (`A04`)**, **SAVN-CE / MAGNet (`A06`)**, **BeDAViN & ENMuS³ (`A19`)**, **RAVN (`A26`)**, **FA-AFP (`A36`)**, and **BCNav (`A37`)**.

---

## ⚡ Lightweight Selective Cloning (`git sparse-checkout`)

Because `05_papers_corpus_pdf/` contains 297 PDFs (`1.68 GB`), researchers who only need the **BibTeX, CSV/JSON catalogs, code links, evidence base, and interactive deep-reads (`< 15 MB`)** can use Git sparse-checkout:

```bash
# 1. Clone metadata, BibTeX, catalogs, evidence base & HTML deep-reads ONLY (< 15 MB)
git clone --filter=blob:none --no-checkout https://github.com/xiaoxu819/Awesome-Audio-Visual-Navigation.git
cd Awesome-Audio-Visual-Navigation
git sparse-checkout init --cone
git sparse-checkout set 01_bibliography 02_catalogs_and_code 03_evidence_base 04_foundational_deep_reads
git checkout main

# 2. (Optional) Selectively fetch ONLY Category A Core AVN PDFs (~193 MB)
git sparse-checkout add 05_papers_corpus_pdf/A_core_avn
```

---

## ⚖️ License, Copyright & Fair Use

- **Original Curation (`CC BY 4.0`)**: All documentation, bilingual indexes, normalized BibTeX, evidence digests, and deep-read reports are licensed under [Creative Commons Attribution 4.0 International (`LICENSE`)](./LICENSE).
- **Code & Scripts (`MIT`)**: Any accompanying utility scripts or code contributions are licensed under the [MIT License (`LICENSE-CODE`)](./LICENSE-CODE).
- **Third-Party PDFs (`05_papers_corpus_pdf/`)**: All 297 archived paper PDFs remain the **exclusive copyright of their original authors and publishers** and are provided strictly for non-commercial academic research, transparency, and verification. Every entry links directly to its official DOI/arXiv/publisher source. See [`COPYRIGHT_AND_FAIR_USE.md`](./COPYRIGHT_AND_FAIR_USE.md) for our **Notice-and-Takedown procedure**.

---

## 📝 Citation

Click **"Cite this repository"** in the right-hand GitHub sidebar (powered by [`CITATION.cff`](./CITATION.cff)), or cite the locked `2026-11-25` version snapshot (`v1.0.0-avn-corpus-2026`):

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

> *Note: Corresponding peer-reviewed survey citation details (journal volume, pages, and DOI) will be added here upon formal publication.*

---

## 🤝 Contributing

Corrections, newly published AVN papers (post `2026-11-25`), official code links, and simulator updates are warmly welcomed! Please review [`CONTRIBUTING.md`](./CONTRIBUTING.md) before opening an Issue or Pull Request.
