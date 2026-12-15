# Core Audio-Visual Navigation (A01–A52): 8×7 Primary Mechanism × Primary Failure Diagnosis Matrix / 核心视听导航（52 篇）主机制 × 首要失败诊断 8×7 精确矩阵

> [🏠 Archive Home](../../README.md) · [📊 Full Corpus Statistics](./corpus_statistics_summary.md) · [📚 Browse Category A Papers](../../02_catalogs_and_code/papers_by_category/A_core_audio_visual_navigation.md)

Derived directly from the structured per-entry primary tags (`primary_mechanism` × `primary_diagnosis`) of all **52 Core Audio-Visual Navigation studies (`A01–A52`: `46` Baseline `A01–A46` + `6` F01 bounded supplemental inclusions `A47–A52` / `P298–P303`)** in `02_catalogs_and_code/papers_master_index.json` and `03_evidence_base/core_52_protocols_evidence.csv` (cutoff `2026-11-25`). Each study is assigned **exactly one** primary mechanism and **exactly one** primary failure diagnostic focus so row sums and column sums both strictly equal **52**. A `0` cell indicates an empty primary-tag intersection in the current corpus.

本矩阵直接导出自截至 **`2026-11-25`** 的全部 **52 篇核心视听导航文献（`A01–A52`：`46` 篇原始基线 `A01–A46` + `6` 篇 F01 独立补筛纳入 `A47–A52` / `P298–P303`）**的逐篇主键标签（`主机制` × `首要失败诊断`）。每篇文献仅计入 1 个主机制与 1 个首要失败诊断，行总计与列总计均严格等于 **52**；格内 `0` 表示当前语料池在该主键组合下尚无代表研究。

## 1. Exact 8×7 Cross-Tabulation Matrix (Counts & Paper IDs) / 8×7 精确交叉矩阵（篇数与文献编号）

| Primary Mechanism / 主机制 | Protocol & Generalization<br><sub>协议与泛化</sub> | Trajectory & Termination<br><sub>路径与验收</sub> | Source Identity & Interference<br><sub>身份与干扰</sub> | Silence & Sporadicity<br><sub>静音与时效</sub> | Cross-Modal Mismatch<br><sub>模态失配</sub> | Sim-to-Real Deployment Gap<br><sub>部署域差</sub> | Bearing Ambiguity<br><sub>方位歧义</sub> | Row Total / 行计 |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Multimodal Fusion & Calibration**<br><sub>融合与校准</sub> | **3**<br><sub>`A16, A25, A30`</sub> | 0 | 0 | **1**<br><sub>`A18`</sub> | **7**<br><sub>`A08, A17, A21, A22, A24, A26, A27`</sub> | 0 | **1**<br><sub>`A28`</sub> | **12** |
| **Planning & Control**<br><sub>规划与控制</sub> | 0 | **7**<br><sub>`A03, A13, A15, A29, A38, A44, A52`</sub> | 0 | **2**<br><sub>`A32, A48`</sub> | 0 | **3**<br><sub>`A36, A37, A50`</sub> | 0 | **12** |
| **Interaction & Prediction**<br><sub>交互与预测</sub> | **3**<br><sub>`A35, A41, A51`</sub> | **1**<br><sub>`A43`</sub> | **4**<br><sub>`A33, A34, A39, A46`</sub> | **1**<br><sub>`A31`</sub> | 0 | 0 | 0 | **9** |
| **Spatial-Acoustic Memory**<br><sub>记忆</sub> | **1**<br><sub>`A20`</sub> | **1**<br><sub>`A45`</sub> | **1**<br><sub>`A19`</sub> | **4**<br><sub>`A04, A06, A23, A42`</sub> | 0 | 0 | 0 | **7** |
| **Benchmarks & Evaluation**<br><sub>基准与评测</sub> | **1**<br><sub>`A02`</sub> | 0 | **1**<br><sub>`A09`</sub> | 0 | 0 | **3**<br><sub>`A05, A40, A47`</sub> | 0 | **5** |
| **Acoustic Semantics**<br><sub>声学语义</sub> | **3**<br><sub>`A10, A12, A49`</sub> | 0 | **1**<br><sub>`A07`</sub> | 0 | 0 | 0 | 0 | **4** |
| **Acoustic Localization**<br><sub>声学定位</sub> | 0 | 0 | **1**<br><sub>`A11`</sub> | 0 | 0 | 0 | **1**<br><sub>`A01`</sub> | **2** |
| **Active Sensing**<br><sub>主动感知</sub> | 0 | **1**<br><sub>`A14`</sub> | 0 | 0 | 0 | 0 | 0 | **1** |
| **Column Total / 列计** | **11** | **10** | **8** | **8** | **7** | **6** | **2** | **52** |

## 2. Primary Task Type Breakdown (A01–A52) / A 类首要任务类型分布

| Primary Task Type (EN / 中文) | Papers / 篇数 | Share / 占比 | Paper IDs |
|---|---:|---:|---|
| **Static Sound Goal (AudioGoal)** / 静态声目标 | **23** | 44.2% | `A01, A02, A03, A10, A12, A14, A15, A16, A17, A18, A20, A21, A22, A23, A24, A25, A26, A27, A28, A29, A36, A37, A52` |
| **Intermittent / Sporadic Semantic AudioGoal** / 间歇语义目标 | **14** | 26.9% | `A04, A06, A07, A31, A32, A34, A35, A41, A42, A47, A48, A49, A50, A51` |
| **Moving Sound Source Navigation** / 移动声目标 | **3** | 5.8% | `A08, A11, A30` |
| **Heterogeneous Prompts / Language-Audio Interaction** / 异构提示或交互 | **3** | 5.8% | `A33, A39, A40` |
| **Event-Triggered Navigation & Mobile Manipulation** / 事件触发 | **3** | 5.8% | `A44, A45, A46` |
| **Acoustic Simulation Platform / Field Prediction** / 平台或预测 | **2** | 3.8% | `A05, A43` |
| **Target + Acoustic Distractor / Noisy Scenes** / 目标加干扰 | **2** | 3.8% | `A09, A19` |
| **Multi-Goal / Long-Horizon Audio-Visual Navigation** / 多目标或长程 | **2** | 3.8% | `A13, A38` |

## 3. Experimental Modality & Evidence Grade Breakdown (A01–A52) / A 类实验形态与证据等级分布

| Experimental Modality Tag | Papers / 篇数 | Paper IDs |
|---|---:|---|
| `仿` | **42** | `A01–A04, A06–A18, A20–A31, A34, A35, A38, A39, A41–A46, A48, A51, A52` |
| `仿、实录` | **3** | `A05, A19, A49` *(Note: `A05` is Tier 4 with FRL measured RIRs; `A19` BeDAViN records dry clips for modified synthetic SoundSpaces rendering -> Tier 5; `A49` DAF uses RealImpact for offline static prediction alongside TDW closed-loop sim -> Tier 5)* |
| `仿、闭环` | **4** | `A33, A37, A47, A50` |
| `闭环` | **1** | `A32` |
| `仿、实测RIR、闭环` | **1** | `A36` |
| `实录、重放` | **1** | `A40` *(Tier 3: offline FOA virtual replay + App. Fig. 20 qualitative robot demo)* |

- **Orthogonal Evidence Grade Distribution (`A01–A52`)**: `E1` (formally published, full-text & protocol verified): **41** · `E3a` (unreviewed preprints): **9** (`A07, A10, A38, A40, A43, A44, A45, A46, A52`) · `E3b` (accepted forthcoming manuscripts): **2** (`A27, A41`).
