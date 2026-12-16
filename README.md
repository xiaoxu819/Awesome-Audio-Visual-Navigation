<div align="center">

# Awesome Embodied Audio-Visual Navigation (AVN)

**A Curated, Reproducible, Bilingual (EN/ZH) Literature Metadata Corpus, Normalized & Closed BibTeX Suite (`303` Corpus / `308` Master), Open-Source Code & Dataset Index (`G01–G62` / `R1–R62`), Core Real-Robot Protocol Ledger (`52` Studies / `62` Protocols), Cross-Taxonomy Ledger, and Offline Verification Suite (`303 Studies`, `1997–2026`)**

<p>
  <strong>🌐 Language / 语言切换：</strong>
  <a href="./README.md"><b>English (Current)</b></a> &nbsp;|&nbsp;
  <a href="./README_zh.md"><b>简体中文</b></a>
</p>

<p>
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="https://github.com/xiaoxu819/Awesome-Audio-Visual-Navigation/releases/tag/v1.3.1-avn-corpus-2026"><img src="https://img.shields.io/badge/Release-v1.3.1--avn--corpus--2026-0550ae?style=flat-square" alt="Release v1.3.1"></a>
  <img src="https://img.shields.io/badge/Papers-303%20Curated%20Metadata%20(297%2B6)-1f6feb?style=flat-square" alt="Papers: 303 Metadata">
  <img src="https://img.shields.io/badge/Code%20%26%20Datasets-164%20Papers%20%2B%2062%20Platforms-2da44e?style=flat-square" alt="Code and Datasets">
  <img src="https://img.shields.io/badge/BibTeX-308%20Master%20%7C%200%20Errors-8250df?style=flat-square" alt="BibTeX Verified">
  <img src="https://img.shields.io/badge/Coverage-1997--2026%20(Cutoff%202026--11--25)-0969da?style=flat-square" alt="Coverage">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-CC%20BY%204.0%20%2F%20MIT-d97706?style=flat-square" alt="License"></a>
  <a href="./README_zh.md"><img src="https://img.shields.io/badge/Language-EN%20%2F%20%E4%B8%AD%E6%96%87-cf222e?style=flat-square" alt="Bilingual"></a>
</p>

<p>
  <a href="#-repository-architecture">Directory Tree</a> ·
  <a href="./02_catalogs_and_code/README.md">303-Paper Catalog</a> ·
  <a href="./02_catalogs_and_code/open_source_code_repositories.md">Open-Source Code (164)</a> ·
  <a href="./02_catalogs_and_code/datasets_simulators_code_G01_G62.md">Datasets & Simulators (G01–G62)</a> ·
  <a href="./01_bibliography/README.md">BibTeX Suite (303 / 308)</a> ·
  <a href="./03_evidence_base/README.md">Evidence & 52-Study Protocols</a> ·
  <a href="./04_tables_and_matrices/cross_taxonomy_12_studies.csv">12-Study Cross-Taxonomy</a> ·
  <a href="./04_foundational_deep_reads/README.md">6 Foundational Deep-Reads</a>
</p>

</div>

---

## 🎯 Scope & Open-Science Positioning (`v1.3.1-avn-corpus-2026`)

**Awesome-Audio-Visual-Navigation** is an open, versioned, and auditable academic metadata hub for **Embodied Audio-Visual Navigation (AVN)** and its closely coupled research ecosystem—spanning active robot audition, 3D spatial acoustics & room impulse response (RIR) modeling, vision-and-language navigation (VLN), open-vocabulary visual navigation, and embodied simulation/evaluation platforms.

Release **`v1.3.1-avn-corpus-2026`** (`2026-12-16`) builds upon the `v1.3.0-avn-corpus-2026` (`2026-12-15`) 303-study baseline (**`303` corpus studies = `297` original screening baseline + `6` independent F01 bounded supplemental Block I inclusions; cutoff frozen `2026-11-25`; `308` master BibTeX entries**) to synchronize `core_52_protocols_evidence.csv` (`61 -> 62` protocols + `c2_evidence_status`, `A32` Table 1 `16–70 m²` / §§4.1–4.4 trial clarification, and `A50` Table V `EDFNR = 0.10` source-limitation note), `f01_supplemental_screening_ledger.csv` (`F01-R032/R097`), and `scripts/reproduce_core_strict_criteria.py` (`--run-counterexamples`) with the final pre-submission survey manuscript. **No third-party copyrighted PDFs are hosted or redistributed**:

1. **Browser-First Bilingual Metadata & Official Links**: Every one of the **303 studies** (`A01–F18`, `P001–P303`), **618 official paper access links** (DOI / arXiv / proceedings, 100% paper coverage), **193 verified official open-source code & project URLs** (across 164 papers), and **62 simulators/datasets/benchmarks (`G01–G62`, mapped 1-to-1 to `R1–R62` in companion survey tables, 73 URLs)** can be browsed directly on GitHub in clean Markdown tables or ingested programmatically via CSV/JSON.
2. **Publication-Ready Normalized & Closed BibTeX Suite**: [`avnav_references_normalized.bib`](./01_bibliography/avnav_references_normalized.bib) (`303` corpus entries: `229` `@inproceedings`, `41` `@article`, `33` `@misc`; `230` verified DOIs) plus [`master_references_308.bib`](./01_bibliography/master_references_308.bib) (`+5` foundational `FND01–FND05` = `308` master entries), [`main_manuscript_192.bib`](./01_bibliography/main_manuscript_192.bib) (`192`), [`supplementary_material_96.bib`](./01_bibliography/supplementary_material_96.bib) (`96`; `80` shared / `208` union), and [`citation_mapping_table_308.csv`](./01_bibliography/citation_mapping_table_308.csv)—pure-ASCII LaTeX compliant, `0` redundant `doi+url` duplicates, and verified under TeX Live 2026 (`elsarticle-harv` / `natbib`, `0` BibTeX errors).
3. **Transparent Screening, Strict `C1–C4` Real-Robot Audit & Cross-Taxonomy Ledger**: Strictly separates the original screening baseline (`297`, after `-7` unretrievable full texts) from the independent bounded F01 supplemental screening (`181` audited candidate records -> `+6` Block I inclusions `P298–P303` / `A47–A52`, cutoff frozen `2026-11-25`). Includes [`core_52_protocols_evidence.csv`](./03_evidence_base/core_52_protocols_evidence.csv) (`52` Core AVN studies / `62` protocols with `c2_evidence_status`), [`cross_taxonomy_12_studies.csv`](./04_tables_and_matrices/cross_taxonomy_12_studies.csv) (fixed `12`-study primary-source audit), orthogonal evidence levels (`159 E1 / 105 E2 / 33 E3a / 6 E3b`), five-tier physical execution hierarchy (`35/6/16/54/192`), and the exact **8×7 Core AVN Primary Mechanism × Failure Diagnosis matrix** (`52` studies).
4. **Three-Script Offline Reproducibility Suite (`scripts/`)**: Pure Python 3.9+ standard library (`0` external dependencies) verifying all corpus totals, dual-implementation exact Fisher tests, dynamic `C1–C4` real-robot strict stopping derivations (without pre-written strict booleans or hardcoded IDs), BibTeX closure, and 9 negative counterexample + 1 positive permutation checks.
5. **Interactive Foundational Deep-Reads**: A self-contained bilingual HTML deep-read and reproducibility handbook covering **6 milestone AVN papers** (`SAVi`, `SAVN-CE/MAGNet`, `BeDAViN/ENMuS³`, `RAVN`, `FA-AFP`, `BCNav`).

---

## 🗺️ Research Landscape Taxonomy

```mermaid
flowchart TD
    Root["Embodied Audio-Visual Navigation Ecosystem (303 Studies = 297 Baseline + 6 F01 + 62 Platforms, 1997-2026)"]
    S1["Block I: Core AVN (52 Studies, 17.2%)"]
    S2["Block II: Audition & Spatial Acoustics (103 Studies, 34.0%)"]
    S3["Block III: Visual & VLN Control Group (130 Studies, 42.9%)"]
    S4["Block IV: Simulators & Benchmarks (18 Studies + 62 Platforms)"]

    Root --> S1
    Root --> S2
    Root --> S3
    Root --> S4

    S1 --> A["Cat A: Core Audio-Visual Navigation (A01-A52, 52)"]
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
| **A · Core Audio-Visual Navigation** (核心视听导航) | `A01–A52` | **52** | `15 / 8 / 11 / 18` | 21 (40.4%) | [Bilingual Table](./02_catalogs_and_code/papers_by_category/A_core_audio_visual_navigation.md) |
| **B · Robot Audition & Active Localization** (机器人听觉与主动定位) | `B01–B40` | **40** | `1 / 9 / 7 / 23` | 11 (27.5%) | [Bilingual Table](./02_catalogs_and_code/papers_by_category/B_robot_audition_active_localization.md) |
| **C · Spatial Audio & AV Representation** (空间音频与视听表征) | `C01–C63` | **63** | `34 / 8 / 6 / 15` | 39 (61.9%) | [Bilingual Table](./02_catalogs_and_code/papers_by_category/C_spatial_audio_av_representation.md) |
| **D · Vision-and-Language Navigation** (视觉语言导航与交互) | `D01–D83` | **83** | `47 / 14 / 2 / 20` | 55 (66.3%) | [Bilingual Table](./02_catalogs_and_code/papers_by_category/D_vision_language_navigation_interaction.md) |
| **E · Visual & Open-Vocabulary Navigation** (纯视觉与开放目标导航) | `E01–E47` | **47** | `23 / 10 / 4 / 10` | 25 (53.2%) | [Bilingual Table](./02_catalogs_and_code/papers_by_category/E_visual_open_vocab_navigation.md) |
| **F · Simulators, Scenes & Evaluation** (场景模拟与评测方法) | `F01–F18` | **18** | `11 / 0 / 0 / 7` | 13 (72.2%) | [Bilingual Table](./02_catalogs_and_code/papers_by_category/F_simulators_scenes_evaluation.md) |
| **Papers Subtotal (Cutoff `2026-11-25`: `297 + 6`)** | **`A01–F18`** | **303** | **`131 / 49 / 30 / 93`** | **164 (54.1%)** | [Master CSV](./02_catalogs_and_code/papers_master_index.csv) · [JSON](./02_catalogs_and_code/papers_master_index.json) |
| **G · Datasets, Simulators & Toolkits** (数据集与仿真平台入口) | `G01–G62` | **62** | Non-paper resources | **73 official URLs** | [G01–G62 Table](./02_catalogs_and_code/datasets_simulators_code_G01_G62.md) · [CSV](./02_catalogs_and_code/datasets_simulators_code_G01_G62.csv) |

> **Temporal Coverage Note**: Spans **`1997–2026`** locked at **`2026-11-25`** (including `C53` / `yang2027wacv-spatially`, publicly released on arXiv before cutoff and formally accepted to WACV 2027).

---

## 📁 Repository Architecture

```text
Awesome-Audio-Visual-Navigation/
├── README.md                                                  # English flagship portal (this page)
├── README_zh.md                                               # Synchronized Simplified Chinese portal
├── LICENSE                                                    # CC BY 4.0 (curated docs, BibTeX, catalogs, evidence base)
├── LICENSE-CODE                                               # MIT License (verification scripts & code)
├── COPYRIGHT_AND_FAIR_USE.md                                  # Bilingual metadata-only policy & attribution statement
├── CITATION.cff                                               # GitHub native "Cite this repository" metadata (v1.3.1)
├── CONTRIBUTING.md                                            # Bilingual PR & bibliographic verification guidelines
│
├── scripts/
│   ├── reproduce_corpus_stats.py                              # 303-study catalog, dual-impl Fisher & BibTeX closure verifier
│   ├── reproduce_core_strict_criteria.py                      # Dynamic 52-study / 62-protocol strict C1-C4 deriver & counterexamples
│   └── reproduce_cross_taxonomy.py                            # 12-study cross-taxonomy & 9-counterexample verifier
│
├── 01_bibliography/                                           # [Module 1] Normalized & Closed BibTeX Libraries (303 / 308)
│   ├── README.md                                              # LaTeX (elsarticle-harv / natbib) & Zotero/JabRef guide
│   ├── avnav_references_normalized.bib                        # 303-study corpus BibTeX (pure ASCII, 0 errors)
│   ├── master_references_308.bib                              # Complete 308-entry master BibTeX (303 corpus + 5 foundational)
│   ├── main_manuscript_192.bib                                # Closed Main manuscript bibliography (192 entries)
│   ├── supplementary_material_96.bib                          # Closed Supplementary Material bibliography (96 entries)
│   ├── citation_mapping_table_308.csv                         # Full 308-entry citation, status & tier mapping table
│   └── audit/                                                 # 171-edit CSV changelog & historical 297-baseline audit logs
│
├── 02_catalogs_and_code/                                      # [Module 2] Browser-Readable Paper, Link & Code Indexes
│   ├── README.md                                              # Catalog overview & link-hygiene methodology
│   ├── papers_master_index.csv                                # Full 303-study machine-readable CSV (incl. E1-E3b & T1-T5)
│   ├── papers_master_index.json                               # Structured JSON index (v1.3.1-avn-corpus-2026)
│   ├── open_source_code_repositories.md                       # Dedicated directory: 164 papers / 193 verified code URLs
│   ├── datasets_simulators_code_G01_G62.md                    # 62 simulators, datasets, RIR corpora & benchmarks (73 URLs)
│   ├── datasets_simulators_code_G01_G62.csv                   # Machine-readable G01–G62 CSV
│   └── papers_by_category/                                    # 6 clickable bilingual Markdown tables (A–F)
│
├── 03_evidence_base/                                          # [Module 3] Structured Evidence Base, Protocols & Screening
│   ├── README.md                                              # Evidence architecture & historical baseline provenance
│   ├── core_52_protocols_evidence.csv                         # Machine-readable 62-protocol C1-C4 & c2_evidence_status ledger (52 Core studies)
│   ├── screening_and_alignment/
│   │   ├── corpus_303_manifest.csv                            # 303-study manifest (Baseline 297 + F01 +6)
│   │   ├── f01_supplemental_screening_ledger.csv              # 181-record F01 bounded supplemental screening ledger
│   │   └── pdf_alignment_and_exclusions.md                    # Baseline 297 (-7) + F01 (+6) = 303 transparency log
│   ├── structured_exports/                                    # 303-study corpus stats & 52-study 8x7 Core AVN matrix
│   ├── master_evidence_base/                                  # Historical P001-P297 3-round evidence archives (.docx)
│   └── round_by_round_digests/                                # Historical Round 1-3 digestion digests (.docx, sanitized)
│
├── 04_tables_and_matrices/                                    # [Module 4a] Cross-Taxonomy Verification Ledger
│   └── cross_taxonomy_12_studies.csv                          # Fixed 12-study cross-taxonomy & strict stopping ledger
│
└── 04_foundational_deep_reads/                                # [Module 4b] 6 Foundational Papers Bilingual Handbook
    ├── README.md                                              # Guide for SAVi, SAVN-CE, ENMuS³, RAVN, FA-AFP, BCNav
    └── index.html                                             # Self-contained 6.03 MB interactive bilingual web report
```

---

## 🔬 One-Command Offline Verification & Methodological Summary

Requires Python 3.9+ (standard library only, zero external packages; lightweight clone `< 15 MB`):

```bash
git clone --branch main --depth 1 https://github.com/xiaoxu819/Awesome-Audio-Visual-Navigation.git
cd Awesome-Audio-Visual-Navigation
python -I -B scripts/reproduce_corpus_stats.py
python -I -B scripts/reproduce_core_strict_criteria.py
python -I -B scripts/reproduce_core_strict_criteria.py --run-counterexamples
python -I -B scripts/reproduce_cross_taxonomy.py
python -I -B scripts/reproduce_cross_taxonomy.py --run-counterexamples
```

### Verified Corpus & Protocol Metrics (`v1.3.1-avn-corpus-2026`, Cutoff `2026-11-25`)
- **Four-block partition (`303` = `297` baseline + `6` F01 bounded supplemental `P298–P303` / `A47–A52`)**: `52` Block I (`A01–A52`) + `103` Block II (`B01–B40, C01–C63`) + `130` Block III (`D01–D83, E01–E47`) + `18` Block IV (`F01–F18`) = `303`.
- **Five-tier physical execution hierarchy**: `35` (`T1`, `11.6%`) + `6` (`T2`, `2.0%`) + `16` (`T3`, `5.3%`) + `54` (`T4`, `17.8%`) + `192` (`T5`, `63.4%`) = `303` (`T1+T2 = 41 [13.5%]`; `T4+T5 = 246 [81.2%]`; Block I `T1` = `6` wheeled studies: `A32, A33, A36, A37, A47, A50`; `A19` BeDAViN = `T5`; `A40` OmniEcho = `T3`; `A05` SoundSpaces 2.0 = `T4`; `E33` SEEK = `T2`; `E01` SCITOS = `T3`).
- **Dual-implementation exact two-sided Fisher exact tests (Block I vs. Blocks III+IV, `math.comb` vs. exact `Fraction` diff `< 1e-12`)**: all `T1+T2` (`6/52` vs `22/148`) **`p = 0.647`** (`0.647441`); `T1`-only (`6/52` vs `20/148`) **`p = 0.814`** (`0.814301`); published-only `E1+E2` (`6/41` vs `17/131`) **`p = 0.795`** (`0.794983`); excluding `E3a` (`6/43` vs `18/133`) **`p = 1.000`** (`1.000000`).
- **Core strict four-criterion dynamic audit (`52` studies, `62` protocols)**: `reproduce_core_strict_criteria.py` dynamically derives from raw `C1–C4`, `c2_evidence_status`, and `stop_type` fields `6/52 (11.5%)` quantitative real-robot (`T1+T2`), narrowing under simultaneous same-protocol `C1–C4` confirmation to **`1/52 (1.9%)`** (`A36` FA-AFP, `Rule-based` peak stopping) and **`0/52 (0.0%)`** confirmed learned `Stop`, plus 4 structural protocol counterexample checks (`--run-counterexamples`).
- **Orthogonal evidence levels & publication status (`0` nulls)**: `159` `E1` + `105` `E2` + `33` `E3a` + `6` `E3b` = `303`; `264` published (`223` conference + `41` journal) + `33` preprints + `6` accepted forthcoming = `303`.
- **BibTeX closure & hygiene**: `303` corpus entries (`229` `@inproceedings`, `41` `@article`, `33` `@misc`; `230` verified DOIs) + `5` foundational (`FND01–FND05`) = `308` master entries (`Main = 192`, `SM = 96`, `Main ∩ SM = 80`, `Main ∪ SM = 208`), pure-ASCII fields, `0` redundant `doi+url` duplicates, `0` BibTeX errors.
- **Cross-taxonomy audit (fixed `12` studies)**: `04_tables_and_matrices/cross_taxonomy_12_studies.csv` and `scripts/reproduce_cross_taxonomy.py` enforce 1-to-1 primary-source identity binding of the 12 audio-goal methods in Table 6 of Ieong & Tang (2025, `P297/F18`, `ieong2025arxiv-multimodal`) to Block I (`3+7+1+1 = 12`, remaining Block I = `52 - 12 = 40`), `10 T5 + 2 T1`, `1/12` `A36` rule-based stop, `0/12` confirmed learned `Stop`, 6 primary-source discrepancies (`[184, 185, 186, 35, 188, 190]`), and 9 negative counterexample + 1 positive permutation checks.

### Bibliographic & Snapshot Provenance Notes
- **Baseline + F01 Supplemental Separation (`corpus_303_manifest.csv` & `f01_supplemental_screening_ledger.csv`)**: The original `297`-study baseline (after `-7` unretrievable exclusions) and the independent bounded F01 supplemental screening (`+6`: `P298–P303` / `A47–A52`, cutoff frozen at `2026-11-25`) are itemized separately without retroactively rewriting historical `+15/-7` figures. Note that `P298–P303` correspond to `A47–A52`; downstream scripts join strictly by `cat_id`/`paper_id` and never assume `paper_id` order matches `cat_id` order.
- **Historical screening snapshot (`corpus_303_manifest.csv`)**: Preserves initial screening-stage years as a historical snapshot (e.g., `P066/B20` early-access `2022` and `P078/B32` preprint `2024`), whereas `papers_master_index.{csv,json}` and BibTeX record final formal publication years (`2023` and `2025`).
- **Metadata corrections & preserved edge cases (`v1.2.0 -> v1.3.0`)**: Resolved all `D01–D22` (31 fields) and `NEW-01..04` historical `v1.2.0` discrepancies—including `P087/C01` (`arXiv:1811.06795`), `P098/C12` (`arXiv:2204.00628`), `P189/D40` manifest DOI (`10.1109/iccv51070.2023.00764`), `P233/E01` (`T3`), `P265/E33` (`T2`), `P251/E19` (`krantz2022arxiv-instancespecific`, `2022`, `misc`, empty DOI, `E3a`), `P297/F18` (`R2+SM`), `G13`/`G43` boundaries, and 16 venue page/volume strings. Added note on `P187/D38` (`an2023iccv-bevbert`, `accepted (forth.) / E3b`, unarchived in CVF/IEEE ICCV 2023 proceedings). Preserved `P099/C13` (`arXiv:2202.06875`), `P004/A04` official dual pagination (`15516–15525` CVF vs. `15511–15520` IEEE/BibTeX), `P299/A48` official dual pagination (`10523–10533` CVF vs. `10513–10523` IEEE/BibTeX), `P048/B02` (`ICRA：19–23`, `Vol. 1` in BibTeX), `P049/B03` (`ICRA：4833–4838`, `Vol. 5` in BibTeX), and `P078/B32` preprint title wording (`Visual` vs. PMLR `Visuals`).
- **Scope & primary-PDF verification boundaries**: `reproduce_corpus_stats.py` and `reproduce_core_strict_criteria.py` deterministically verify the 303-study catalog, block partitions, dual-implementation Fisher exact tests, and 52-study/62-protocol `C1–C4` derivations without claiming to replay unlogged historical Stage 1–3 database screening steps (`3,239 -> 2,198 -> 289+15 -> 297`). The independent F01 bounded supplemental screening (`181` candidate records) is logged in `f01_supplemental_screening_ledger.csv`.
- **`v1.3.1-avn-corpus-2026` protocol-ledger refinement (over `v1.3.0`)**: Relative to the `v1.3.0-avn-corpus-2026` baseline (`2026-12-15`), `v1.3.1-avn-corpus-2026` (`2026-12-16`) adds the closed-set `c2_evidence_status` column (`Confirmed` / `Confirmed_Absent` / `Unconfirmed` for real-robot closed-loop protocols, preserving `F02-A40-REPLAY`), splits `F02-A50-REAL` into `F02-A50-REAL_AG` (AudioGoal, Oracle stop, `C4=True`) and `F02-A50-REAL_ED` (Emergency Detection, LLaVA-1.6 VLM `Rule-based` self-stop, `C4=False`; noting that Table V reports `EDFNR = 0.10`, while the underlying miss count cannot be reconstructed from the stated 15-positive/15-negative split) sharing 30 apartment trials, unifies `F02-A32-REAL` `C3` to `Confirmed` / `Rule-based` (clarifying that Table 1 reports search time and error across five entries spanning `16–70 m²`, while Sections 4.1–4.4 describe four experiments with `3, 2, 3, and 2` repetitions), sets `F02-A47-REAL_AG/APG` (`depth+audio`, 10 reported test trials) to `c2_evidence_status=Unconfirmed`, and adds 4 structural protocol counterexample checks (`--run-counterexamples`).
- **Release Timeline**: `v1.1.0-avn-corpus-2026` (`2026-12-04`, metadata-only 297-study baseline) → `v1.2.0-avn-corpus-2026` (`2026-12-14`, bilingual portal & verification scripts) → `v1.3.0-avn-corpus-2026` (`2026-12-15`, 303-study corpus & 308 BibTeX closure) → `v1.3.1-avn-corpus-2026` (`2026-12-16`, 62-protocol strict `C1–C4` ledger refinement & structural counterexamples).

---

## ⚖️ License & Metadata-Only Policy

- **Original Curation (`CC BY 4.0`)**: All documentation, bilingual indexes, normalized/master BibTeX libraries, structured evidence ledgers, and deep-read reports are licensed under [Creative Commons Attribution 4.0 International (`LICENSE`)](./LICENSE).
- **Code & Scripts (`MIT`)**: All verification scripts (`scripts/reproduce_*.py`) are licensed under the [MIT License (`LICENSE-CODE`)](./LICENSE-CODE).
- **No Third-Party PDFs Hosted**: Starting with `v1.1.0-avn-corpus-2026`, no third-party copyrighted PDFs are stored or distributed in this repository. Every entry provides direct official DOI, arXiv, or publisher landing links. See [`COPYRIGHT_AND_FAIR_USE.md`](./COPYRIGHT_AND_FAIR_USE.md) for details.

---

## 📝 Citation

Click **"Cite this repository"** in the right-hand GitHub sidebar (powered by [`CITATION.cff`](./CITATION.cff)), or cite the **`v1.3.1-avn-corpus-2026`** release:

```bibtex
@misc{avn_corpus_2026,
  author       = {{Awesome-Audio-Visual-Navigation Maintainers (xiaoxu819)}},
  title        = {{Awesome-Audio-Visual-Navigation: A Curated Bilingual Literature Corpus, Normalized BibTeX, Open-Source Code \& Dataset Index, and Structured Evidence Base for Embodied Audio-Visual Navigation (1997--2026)}},
  year         = {2026},
  version      = {v1.3.1-avn-corpus-2026},
  howpublished = {\url{https://github.com/xiaoxu819/Awesome-Audio-Visual-Navigation}},
  note         = {Locked corpus cutoff: 2026-11-25 (303 metadata-indexed studies = 297 baseline + 6 F01 supplemental, 308 master BibTeX entries, 62 platform/dataset entries)}
}
```

> *Note: Corresponding peer-reviewed survey citation details (journal volume, pages, and DOI) will be added here upon formal publication.*

---

## 🤝 Contributing

Corrections, newly published AVN papers (post `2026-11-25`), official code links, and simulator updates are warmly welcomed! Please review [`CONTRIBUTING.md`](./CONTRIBUTING.md) before opening an Issue or Pull Request.
