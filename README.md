<div align="center">

# Awesome Embodied Audio-Visual Navigation (AVN)

**A Curated, Reproducible, Bilingual (EN/ZH) Literature Metadata Corpus, Normalized BibTeX Library, Open-Source Code & Dataset Index (`G01–G62` / `R1–R62`), Structured Evidence Base, and Reproducibility Suite (`297 Papers`, `1997–2026`)**

<p>
  <strong>🌐 Language / 语言切换：</strong>
  <a href="./README.md"><b>English (Current)</b></a> &nbsp;|&nbsp;
  <a href="./README_zh.md"><b>简体中文</b></a>
</p>

<p>
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="https://github.com/xiaoxu819/Awesome-Audio-Visual-Navigation/releases/tag/v1.2.0-avn-corpus-2026"><img src="https://img.shields.io/badge/Release-v1.2.0--avn--corpus--2026-0550ae?style=flat-square" alt="Release v1.2.0"></a>
  <img src="https://img.shields.io/badge/Papers-297%20Curated%20Metadata-1f6feb?style=flat-square" alt="Papers: 297 Metadata">
  <img src="https://img.shields.io/badge/Code%20%26%20Datasets-162%20Papers%20%2B%2062%20Platforms-2da44e?style=flat-square" alt="Code and Datasets">
  <img src="https://img.shields.io/badge/BibTeX-LaTeX%20%26%20Crossref%20Verified-8250df?style=flat-square" alt="BibTeX Verified">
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

**Awesome-Audio-Visual-Navigation** is an open, versioned, and auditable academic metadata hub for **Embodied Audio-Visual Navigation (AVN)** and its closely coupled research ecosystem—spanning active robot audition, 3D spatial acoustics & room impulse response (RIR) modeling, vision-and-language navigation (VLN), open-vocabulary visual navigation, and embodied simulation/evaluation platforms.

Designed to meet rigorous international journal standards for open research data, bibliographic auditability, and long-term reproducibility, **this repository hosts strictly bibliographic metadata, official publisher DOIs/links, normalized BibTeX, structured evidence exports, and reproducibility scripts (no third-party copyrighted PDFs are hosted or redistributed)**:

1. **Browser-First Bilingual Metadata & Official Links**: Every one of the **297 papers** (`A01–F18`, `P001–P297`), **607 official paper links** (DOI / arXiv / proceedings, 100% paper coverage), **191 verified official open-source code & project URLs** (across 162 papers), and **62 simulators/datasets/benchmarks (`G01–G62`, mapped 1-to-1 to `R1–R62` in companion survey tables, 73 URLs)** can be browsed directly on GitHub in clean Markdown tables or ingested programmatically via CSV/JSON.
2. **Publication-Ready Normalized BibTeX**: [`avnav_references_normalized.bib`](./01_bibliography/avnav_references_normalized.bib) (297 entries) verified across four authoritative sources (Crossref REST API, arXiv API, OpenAlex, dblp), pure-ASCII LaTeX compliant, free of redundant `doi`+`url` duplicates, and verified under TeX Live 2026 standard author-year BibTeX workflows (`0` BibTeX errors; compatible with Elsevier `elsarticle-harv`, `natbib`, and Zotero/JabRef).
3. **Transparent Screening & Structured Evidence Base**: Transparent funnel from `3,239` initial retrieved records -> `2,198` candidates -> `304` full-text-eligible candidates -> **`297` locked full-text-verified studies** (`7` unretrievable records explicitly logged), paired with a 3-round evidence database (`M0–M6`), orthogonal **evidence levels (`E1/E2/E3a/E3b`)**, the **5-tier physical robot execution hierarchy (`35/5/15/54/188`)**, and the exact **8×7 Core AVN Primary Mechanism × Failure Diagnosis matrix**.
4. **Interactive Foundational Deep-Reads**: A self-contained bilingual HTML deep-read and reproducibility handbook covering **6 milestone AVN papers** (`SAVi`, `SAVN-CE/MAGNet`, `BeDAViN/ENMuS³`, `RAVN`, `FA-AFP`, `BCNav`).
5. **Automated Reproducibility Verification (`scripts/reproduce_corpus_stats.py`)**: A standalone Python verification script reproducing all block totals, 5-tier physical counts (`35/5/15/54/188`), evidence-level counts (`154/106/31/6`), BibTeX closure, and `G01–G62` counts in seconds—with lightweight cloning (`< 15 MB` total repository footprint).

---

## 🗺️ Research Landscape Taxonomy

```mermaid
flowchart TD
    Root["Embodied Audio-Visual Navigation Ecosystem (297 Papers + 62 Platforms, 1997-2026)"]
    S1["Block I: Core AVN (46 Papers, 15.5%)"]
    S2["Block II: Audition & Spatial Acoustics (103 Papers, 34.7%)"]
    S3["Block III: Visual & VLN Control Group (130 Papers, 43.8%)"]
    S4["Block IV: Simulators & Benchmarks (18 Papers + 62 Platforms)"]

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

| Module / Category | ID Range | Count | CCF-A / B / C / Other | Verified Code / Project | Quick Access |
|---|:---:|---:|:---:|---:|:---:|
| **A · Core Audio-Visual Navigation** (核心视听导航) | `A01–A46` | **46** | `13 / 6 / 10 / 17` | 19 (41.3%) | [Bilingual Table](./02_catalogs_and_code/papers_by_category/A_core_audio_visual_navigation.md) |
| **B · Robot Audition & Active Localization** (机器人听觉与主动定位) | `B01–B40` | **40** | `5 / 11 / 8 / 16` | 11 (27.5%) | [Bilingual Table](./02_catalogs_and_code/papers_by_category/B_robot_audition_active_localization.md) |
| **C · Spatial Audio & AV Representation** (空间音频与视听表征) | `C01–C63` | **63** | `24 / 10 / 8 / 21` | 39 (61.9%) | [Bilingual Table](./02_catalogs_and_code/papers_by_category/C_spatial_audio_av_representation.md) |
| **D · Vision-and-Language Navigation** (视觉语言导航与交互) | `D01–D83` | **83** | `54 / 12 / 2 / 15` | 55 (66.3%) | [Bilingual Table](./02_catalogs_and_code/papers_by_category/D_vision_language_navigation_interaction.md) |
| **E · Visual & Open-Vocabulary Navigation** (纯视觉与开放目标导航) | `E01–E47` | **47** | `23 / 8 / 1 / 15` | 25 (53.2%) | [Bilingual Table](./02_catalogs_and_code/papers_by_category/E_visual_open_vocab_navigation.md) |
| **F · Simulators, Scenes & Evaluation** (场景模拟与评测方法) | `F01–F18` | **18** | `10 / 0 / 0 / 8` | 13 (72.2%) | [Bilingual Table](./02_catalogs_and_code/papers_by_category/F_simulators_scenes_evaluation.md) |
| **Papers Subtotal (Locked Cutoff `2026-11-25`)** | **`A01–F18`** | **297** | **`129 / 47 / 29 / 92`** | **162 (54.5%)** | [Master CSV](./02_catalogs_and_code/papers_master_index.csv) · [JSON](./02_catalogs_and_code/papers_master_index.json) |
| **G · Datasets, Simulators & Toolkits** (数据集与仿真平台入口) | `G01–G62` | **62** | Non-paper resources | **73 official URLs** | [G01–G62 Table](./02_catalogs_and_code/datasets_simulators_code_G01_G62.md) · [CSV](./02_catalogs_and_code/datasets_simulators_code_G01_G62.csv) |

> **Temporal Coverage Note**: Spans **`1997–2026`** locked at **`2026-11-25`** (including 1 paper, `C53` / `yang2027wacv-spatially`, publicly released on arXiv before cutoff and formally accepted to WACV 2027).

---

## 📁 Repository Architecture

```text
Awesome-Audio-Visual-Navigation/
├── README.md                                  # English flagship portal (this page)
├── README_zh.md                               # Synchronized Simplified Chinese portal
├── LICENSE                                    # CC BY 4.0 (curated docs, BibTeX, catalogs, evidence base)
├── LICENSE-CODE                               # MIT License (utility scripts & code contributions)
├── COPYRIGHT_AND_FAIR_USE.md                  # Bilingual metadata-only policy & attribution statement
├── CITATION.cff                               # GitHub native "Cite this repository" metadata
├── CONTRIBUTING.md                            # Bilingual PR & bibliographic verification guidelines
│
├── scripts/
│   └── reproduce_corpus_stats.py              # Standalone verification script for all R3 corpus counts
│
├── 01_bibliography/                           # [Module 1] Normalized BibTeX & Crossref/arXiv Audit Trail
│   ├── README.md                              # LaTeX (natbib / elsarticle-harv) & Zotero/JabRef usage guide
│   ├── avnav_references_normalized.bib        # Authoritative 297-entry BibTeX (pure ASCII, 0 BibTeX errors)
│   └── audit/                                 # Normalization report, 163-edit CSV, DOI/pages & checklist logs
│
├── 02_catalogs_and_code/                      # [Module 2] Browser-Readable Paper, Link & Code Indexes
│   ├── README.md                              # Catalog overview & link-hygiene methodology
│   ├── papers_master_index.csv                # Full 297-paper machine-readable CSV (incl. E1-E3b & T1-T5)
│   ├── papers_master_index.json               # Structured JSON index for scientometrics & tooling
│   ├── open_source_code_repositories.md       # Dedicated directory: 162 papers / 191 verified code URLs
│   ├── datasets_simulators_code_G01_G62.md    # 62 simulators, datasets, RIR corpora & benchmarks (73 URLs)
│   ├── datasets_simulators_code_G01_G62.csv   # Machine-readable G01–G62 CSV
│   └── papers_by_category/                    # 6 clickable bilingual Markdown tables (A–F)
│
├── 03_evidence_base/                          # [Module 3] 3-Round Structured Evidence Base & Screening Logs
│   ├── README.md                              # M0–M6, E1–E5 & 5-tier physical deployment guide
│   ├── structured_exports/                    # Browser-readable corpus stats & 8x7 Core AVN matrix
│   ├── screening_and_alignment/               # 297-paper manifest CSV & 7-paper exclusion transparency log
│   ├── master_evidence_base/                  # Unified 3-round evidence base & 893-link catalog (.docx)
│   └── round_by_round_digests/                # Original Round 1–3 audit digests (.docx, sanitized)
│
└── 04_foundational_deep_reads/                # [Module 4] 6 Foundational Papers Bilingual Interactive Handbook
    ├── README.md                              # Guide for SAVi, SAVN-CE, ENMuS³, RAVN, FA-AFP, BCNav
    └── index.html                             # Self-contained 6.03 MB interactive bilingual web report
```

---

## 🔬 Reproducibility & Methodological Transparency

### 1. Normalized BibTeX (Standard LaTeX / `natbib` & `elsarticle-harv` Compatible)
```latex
\documentclass{article}
\usepackage[authoryear]{natbib}
\begin{document}
  Recent embodied audio-visual navigation benchmarks progress from discrete
  SoundSpaces~\citep{chen2020eccv-soundspaces} and intermittent semantic
  goals~\citep{chen2021cvpr-semantic} to continuous-space
  navigation~\citep{zeng2026cvpr-semantic} and noisy multi-source
  scenes~\citep{shi2025aaai-audiovisual}.
  \bibliographystyle{plainnat} % or elsarticle-harv / IEEEtranN
  \bibliography{avnav_references_normalized}
\end{document}
```
- **297 entries**: `226` `@inproceedings` · `40` `@article` · `31` `@misc` (`260` published, `31` E3a preprints, `6` E3b accepted forthcoming; dual-timestamp note synced for `bi2026arxiv-audiogs` IEEE ICME 2026 publication).
- **226 / 226 DOIs verified** via Crossref REST API (plus 4 Chinese journal DOIs retained verbatim); pure-ASCII LaTeX escapes and `0` redundant `doi`+`url` duplicates.
- Verified under TeX Live 2026 author-year BibTeX compilation (`\nocite{*}`): **`0` BibTeX errors**, ready for Elsevier `elsarticle-harv`, `natbib`, Zotero, and JabRef.

### 2. Screening Funnel, Evidence Levels & Five-Tier Physical Deployment
- **Four-Stage Screening Funnel**: `3,239` initial records -> `2,198` candidates (`-1,041`) -> `289` initial inclusions (`-1,909`) + `15` targeted additions (`304`) -> **`-7` unretrievable full texts** transparently logged in [`pdf_alignment_and_exclusions.md`](./03_evidence_base/screening_and_alignment/pdf_alignment_and_exclusions.md) -> **`297` locked full-text-verified studies** (`46` Block I + `103` Block II + `130` Block III + `18` Block IV).
- **Physical Real-Robot Deployment Hierarchy (Post-Audit R3 Baseline)**: Across all 297 papers, **`35` (T1, 11.8%) + `5` (T2, 1.7%) + `15` (T3, 5.1%) + `54` (T4, 18.2%) + `188` (T5, 63.3%) = 297** (`Tier 4 + Tier 5 = 242`, `81.5%`). Within Block I (`A01–A46`), only **`4` papers (`8.7%`, all wheeled)** report quantitative hardware trials—yielding `1/46` (`2.2%`, `FA-AFP`, rule-based stopping) under strict four-criterion coding and `0/46` confirmed real-robot cases with a learned `Stop` action (`BeDAViN A19` is `Tier 5`; `OmniEcho A40` is `Tier 3`).
- **Orthogonal Evidence Levels**: `154` `E1` + `106` `E2` + `31` `E3a` + `6` `E3b` = `297` (full-text-verified `A02` = `E1`, accepted forthcoming `A41`/`A27` = `E3b`).
- Full tables are readable online in [`corpus_statistics_summary.md`](./03_evidence_base/structured_exports/corpus_statistics_summary.md) and [`core_avn_mechanism_failure_matrix.md`](./03_evidence_base/structured_exports/core_avn_mechanism_failure_matrix.md).

### 3. One-Command Verification (`< 15 MB` Repository)
Because this repository contains zero third-party PDFs, a standard clone takes seconds (`< 15 MB`):
```bash
git clone https://github.com/xiaoxu819/Awesome-Audio-Visual-Navigation.git
cd Awesome-Audio-Visual-Navigation
python scripts/reproduce_corpus_stats.py
```

### 4. Six Foundational Papers Interactive Deep-Read
Open [`04_foundational_deep_reads/index.html`](./04_foundational_deep_reads/index.html) locally in any browser (or via GitHub Pages once enabled) for sentence-by-sentence bilingual walkthroughs and reproducibility breakdowns of **SAVi (`A04`)**, **SAVN-CE / MAGNet (`A06`)**, **BeDAViN & ENMuS³ (`A19`)**, **RAVN (`A26`)**, **FA-AFP (`A36`)**, and **BCNav (`A37`)**.

---

## ⚖️ License & Metadata-Only Policy

- **Original Curation (`CC BY 4.0`)**: All documentation, bilingual indexes, normalized BibTeX, evidence digests, and deep-read reports are licensed under [Creative Commons Attribution 4.0 International (`LICENSE`)](./LICENSE).
- **Code & Scripts (`MIT`)**: All utility and reproducibility verification scripts (`scripts/reproduce_corpus_stats.py`) are licensed under the [MIT License (`LICENSE-CODE`)](./LICENSE-CODE).
- **No Third-Party PDFs Hosted**: Starting with `v1.1.0-avn-corpus-2026`, no third-party copyrighted PDFs are stored or distributed in this repository. Every entry provides direct official DOI, arXiv, or publisher landing links. See [`COPYRIGHT_AND_FAIR_USE.md`](./COPYRIGHT_AND_FAIR_USE.md) for details.

---

## 📝 Citation

Click **"Cite this repository"** in the right-hand GitHub sidebar (powered by [`CITATION.cff`](./CITATION.cff)), or cite the `v1.2.0-avn-corpus-2026` snapshot:

```bibtex
@misc{avn_corpus_2026,
  author       = {{Awesome-Audio-Visual-Navigation Maintainers (xiaoxu819)}},
  title        = {{Awesome-Audio-Visual-Navigation: A Curated Bilingual Literature Corpus, Normalized BibTeX, Open-Source Code \& Dataset Index, and Structured Evidence Base for Embodied Audio-Visual Navigation (1997--2026)}},
  year         = {2026},
  version      = {v1.2.0-avn-corpus-2026},
  howpublished = {\url{https://github.com/xiaoxu819/Awesome-Audio-Visual-Navigation}},
  note         = {Locked corpus cutoff: 2026-11-25 (297 metadata-indexed studies, 62 platform/dataset entries)}
}
```

> *Note: Corresponding peer-reviewed survey citation details (journal volume, pages, and DOI) will be added here upon formal publication.*

---

## 🤝 Contributing

Corrections, newly published AVN papers (post `2026-11-25`), official code links, and simulator updates are warmly welcomed! Please review [`CONTRIBUTING.md`](./CONTRIBUTING.md) before opening an Issue or Pull Request.
