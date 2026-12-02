# Module 04: Interactive Bilingual Deep-Reads of Six Foundational AVN Papers / 模块四：六篇视听导航奠基论文逐句精读与复现分析报告

> [🏠 Repository Home (EN)](../README.md) · [🏠 仓库中文主页](../README_zh.md) · [📑 Category A Core AVN Papers](../02_catalogs_and_code/papers_by_category/A_core_audio_visual_navigation.md) · [📂 Core AVN PDFs](../05_papers_corpus_pdf/A_core_avn/)

---

## Overview / 模块概述

[`index.html`](./index.html) (`6.03 MB`, self-contained single-file interactive bilingual web app) provides a **sentence-by-sentence bilingual reading, mathematical formulation breakdown, architecture visualization, and reproducibility engineering analysis** of **6 milestone papers** spanning the full evolution of Embodied Audio-Visual Navigation — from discrete semantic SoundSpaces to continuous-environment memory, noisy multi-source benchmarks, reliability-aware geometric fusion, and closed-loop real-robot Sim2Real deployment.

[`index.html`](./index.html)（单文件自包含交互式双语网页，约 6.03 MB）面向零基础入门与深入复现需求，对具身视听导航发展脉络中的 **6 篇核心奠基/里程碑论文**进行了中英双语逐句精读、数学公式拆解、交互式架构图解与复现代码工程分析。

---

## The Six Featured Papers / 六篇精读里程碑论文一览

| Stage / 进阶阶段 | Method & Paper | Corpus ID & Venue | Core Breakthrough / 核心突破 | Official Code / Local PDF |
|:---:|---|:---:|---|:---:|
| **Stage 1** | **SAVi** — *Semantic Audio-Visual Navigation* | **`A04`** (`P004`) · CVPR 2021 | Introduces intermittent semantic sound goals (objects stop sounding mid-episode) & transformer-based episodic audio-visual memory. / 定义间歇语义声目标任务与情景视听记忆机制。 | [GitHub](https://github.com/facebookresearch/sound-spaces) · [PDF](../05_papers_corpus_pdf/A_core_avn/004_A04_chen2021cvpr-semantic.pdf) |
| **Stage 2** | **SAVN-CE / MAGNet** — *Semantic Audio-Visual Navigation in Continuous Environments* | **`A06`** (`P006`) · CVPR 2026 | Lifts Semantic AudioGoal from 1 m discrete nav-graphs to continuous 3D motion (0.25 m / 15°) with Memory-Augmented Geometric Network. / 将语义视听导航推进至连续三维空间，提出自轨迹几何记忆网络 MAGNet。 | [GitHub](https://github.com/yichenzeng24/SAVN-CE) · [PDF](../05_papers_corpus_pdf/A_core_avn/006_A06_zeng2026cvpr-semantic.pdf) |
| **Stage 3** | **BeDAViN & ENMuS³** — *Towards Audio-Visual Navigation in Noisy Environments* | **`A19`** (`P019`) · AAAI 2025 | Builds a 33× larger real-recorded noisy multi-source benchmark (BeDAViN) and multi-source separation/filtering navigation policy (ENMuS³). / 构建 33 倍规模多声源噪声实录基准 BeDAViN 与抗干扰导航架构 ENMuS³。 | [GitHub](https://github.com/ZhanboShiAI/ENMuS) · [PDF](../05_papers_corpus_pdf/A_core_avn/019_A19_shi2025aaai-audiovisual.pdf) |
| **Stage 4** | **RAVN** — *Reliability-Aware Geometric Fusion for Robust Audio-Visual Navigation* | **`A26`** (`P026`) · IJCNN 2026 | Models per-modality acoustic/visual reliability uncertainty for dynamic geometric fusion under sensor degradation. / 引入模态可靠性感知的几何融合机制以应对复杂声学退化。 | — · [PDF](../05_papers_corpus_pdf/A_core_avn/026_A26_liu2026ijcnn-reliabilityaware.pdf) |
| **Stage 5** | **FA-AFP** — *Sim2Real Transfer for Audio-Visual Navigation with Frequency-Adaptive Acoustic Field Prediction* | **`A36`** (`P036`) · IROS 2024 | Closes the acoustic Sim-to-Real gap via frequency-adaptive acoustic field prediction and closed-loop real-robot validation. / 提出频率自适应声场预测，实现闭环实体机器人 Sim2Real 迁移。 | [Project](https://vision.cs.utexas.edu/projects/sim2real) · [PDF](../05_papers_corpus_pdf/A_core_avn/036_A36_chen2024iros-sim2real.pdf) |
| **Stage 6** | **BCNav** — *Bearing-Conditioned Depth Policies for Sound Source Navigation* | **`A37`** (`P037`) · IEEE RO-MAN 2026 | Decouples acoustic bearing estimation from depth-conditioned navigation policies for zero-shot real-world 4WD rover deployment. / 将声源方位估计与深度条件导航策略解耦，实现四轮真机零样本部署。 | [GitHub](https://github.com/york1to/bcnav) · [PDF](../05_papers_corpus_pdf/A_core_avn/037_A37_kang2026roman-bcnav.pdf) |

---

## How to Open & Read `index.html` / 如何打开与阅读

GitHub displays raw HTML source code by default instead of rendering interactive JavaScript apps. Choose either option below:

1. **Local Offline Reading (Recommended / 推荐本地离线阅读，秒开无网络依赖)**：
   - Download [`index.html`](./index.html) (click the file -> **Download raw file** button) and double-click to open in Chrome / Edge / Firefox / Safari. All CSS, charts, and interactive bilingual toggles are embedded offline in one file.
2. **Online Browser Preview via GitHub Pages / 开启 GitHub Pages 在线直览**：
   - Once GitHub Pages is enabled on `main` (`Settings -> Pages -> Deploy from a branch: main / (root)`), the interactive report becomes directly accessible at:
     `https://xiaoxu819.github.io/Awesome-Audio-Visual-Navigation/04_foundational_deep_reads/`
   - Alternatively, preview directly via `https://htmlpreview.github.io/?https://github.com/xiaoxu819/Awesome-Audio-Visual-Navigation/blob/main/04_foundational_deep_reads/index.html`.
