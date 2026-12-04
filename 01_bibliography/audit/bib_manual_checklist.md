> **Bilingual Executive Summary / 双语导读摘要**
>
> - **EN**: Initial 297-PDF-to-BibTeX alignment, 4-tier deduplication (SHA-256 / arXiv / DOI / title; `0` duplicates, `0` unverified entries), and manual verification checklist. All local workstation file paths have been sanitized to repository-relative paths.
> - **ZH**: 本报告记录 297 份 PDF 原件与 BibTeX 条目的初始一对一映射、四层去重及人工复核清单；原报告中的本机绝对路径均已脱敏替换为仓库相对路径。

---

# 视听导航综述 BibTeX 引用映射核对报告与待人工校验清单

- **生成时间 (UTC)**: `2026-11-27T13:28:39Z`
- **文献源**: 本地核验 297 篇锁定语料（`P001–P297`，公开仓库仅托管元数据与 BibTeX）
- **合并 BibTeX 文件**: `01_bibliography/avnav_references_normalized.bib (initial build)`
- **核对报告文件**: `01_bibliography/audit/bib_manual_checklist.md`

## 1. 语料扫描与去重总览

| 统计指标 | 数值 | 说明 |
|---|---:|---|
| 递归扫描文件总数 | 299 | 源目录及其全部子目录文件总数 |
| 识别 PDF 文件总数 | 297 | 全部已纳入映射与核验流水线 |
| 排除非 PDF 伴随文件 | 2 | 见下表（仅作辅助线索或说明文档） |
| 去重后独立文献数 | 297 | 100% 一一对应生成 BibTeX 条目 |
| 去除重复 PDF 数 | 0 | SHA-256 / arXiv ID / DOI / 标题四层聚类去重 |
| 最终输出 BibTeX 条目数 | 297 | `0` 条 `unverified` 未核验条目 |

### 1.1 排除的非 PDF 文件清单

| 文件名 | 扩展名 | 大小 (bytes) | 处理方式 |
|---|---|---:|---|
| `下载清单_视听导航综述297篇.csv` | `.csv` | 113,947 | 已排除出文献条目；CSV 仅作非权威 hint |
| `下载说明_结果汇总.md` | `.md` | 3,533 | 已排除出文献条目；CSV 仅作非权威 hint |

### 1.2 去重聚类分布

- **聚类类型统计**: `singleton`: 297
- **重复文件记录**: 全部独立簇均为 `singleton`，源文献集中共检测到 `0` 个重复 PDF 文件。

## 2. 分批处理统计表

全部独立文献按每批不超过 50 篇的确定性分批顺序处理（`batch_1`–`batch_6`），批内与全局累计统计如下：

| 批次 | 本批条目数 | 累计条目数 | `@inproceedings` | `@article` | `@misc` | 其他类型 | `published` | `preprint` | `accepted_forthcoming` | `unverified` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `batch_1` | 50 | 50 | 37 | 5 | 8 | 0 | 40 | 8 | 2 | 0 |
| `batch_2` | 50 | 100 | 24 | 23 | 3 | 0 | 47 | 3 | 0 | 0 |
| `batch_3` | 50 | 150 | 38 | 6 | 6 | 0 | 42 | 6 | 2 | 0 |
| `batch_4` | 50 | 200 | 45 | 0 | 5 | 0 | 44 | 5 | 1 | 0 |
| `batch_5` | 50 | 250 | 43 | 5 | 2 | 0 | 48 | 2 | 0 | 0 |
| `batch_6` | 47 | 297 | 39 | 1 | 7 | 0 | 39 | 7 | 1 | 0 |
| **合计** | **297** | **297** | **226** | **40** | **31** | **0** | **260** | **31** | **6** | **0** |

## 3. 条目类型、出版状态与会议/期刊缩写说明

### 3.1 条目类型与出版状态分布

| 维度 | 分类 | 篇数 | 占比 |
|---|---|---:|---:|
| 条目类型 | `@article` | 40 | 13.5% |
| 条目类型 | `@inproceedings` | 226 | 76.1% |
| 条目类型 | `@misc` | 31 | 10.4% |
| 出版状态 | `accepted_forthcoming` | 6 | 2.0% |
| 出版状态 | `preprint` | 31 | 10.4% |
| 出版状态 | `published` | 260 | 87.5% |

### 3.2 会议与期刊缩写注册表（全集共使用 `73` 个缩写，其中 `22` 个为 M2–M4 新增注册）

所有缩写均受 `src/keygen.py` 单一封闭词表 `CLOSED_VENUE_ABBRS` 严格校验（未知缩写直接抛出异常）。

#### 3.2.1 相对 `PROJECT.md` 初始词表新增的 22 个会议/期刊缩写

| 缩写 (`venue_abbr`) | 本语料出现次数 | 全称 / 批次来源说明 |
|---|---:|---|
| `aclw` | 1 | ACL Workshops (M3, e.g. 175-D26) |
| `advrob` | 1 | Advanced Robotics (M2, e.g. 051-B05) |
| `ccdc` | 1 | Chinese Control And Decision Conference (M2, e.g. 064-B18) |
| `cvm` | 1 | Computational Visual Media (M2, e.g. 027-A27) |
| `ecai` | 1 | European Conference on Artificial Intelligence (M2, e.g. 017-A17) |
| `ecmr` | 1 | European Conference on Mobile Robots (M4, e.g. 269-E37) |
| `eurasipjasmp` | 1 | EURASIP Journal on Audio, Speech, and Music Processing (M2, e.g. 093-C07) |
| `eusipco` | 2 | European Signal Processing Conference (M2/M3, e.g. 090-C04, 149-C63) |
| `icvrv` | 1 | International Conference on Virtual Reality and Visualization (M2, e.g. 016-A16) |
| `iecon` | 1 | IEEE IECON (M2, e.g. 052-B06) |
| `ijcnlp` | 1 | International Joint Conference on Natural Language Processing (M3, e.g. 133-C47) |
| `iser` | 1 | International Symposium on Experimental Robotics (M2, e.g. 033-A33) |
| `jirs` | 1 | Journal of Intelligent & Robotic Systems (M2, e.g. 062-B16) |
| `jrm` | 1 | Journal of Robotics and Mechatronics (M2, e.g. 058-B12) |
| `jrsj` | 1 | Journal of the Robotics Society of Japan (M2, e.g. 047-B01) |
| `jsen` | 1 | IEEE Sensors Journal (M2, e.g. 086-B40) |
| `mtap` | 1 | Multimedia Tools and Applications (M2, e.g. 091-C05) |
| `neuripsw` | 1 | NeurIPS Workshops (M4, e.g. 295-F16) |
| `petra` | 1 | ACM PETRA (M2, e.g. 032-A32) |
| `robotica` | 1 | Robotica (M2, e.g. 053-B07) |
| `roman` | 1 | IEEE RO-MAN (M2, e.g. 037-A37) |
| `waspaa` | 1 | IEEE WASPAA (M2, e.g. 096-C10) |

#### 3.2.2 全集实际使用的全部会议/期刊缩写汇总

| `venue_abbr` | 篇数 | 词表来源 | 代表性出版物名称 (`venue_full`) |
|---|---:|---|---|
| `3dv` | 1 | PROJECT.md 原表 | 2017 International Conference on 3D Vision (3DV) |
| `aaai` | 7 | PROJECT.md 原表 | Proceedings of the AAAI Conference on Artificial Intelligence |
| `aamas` | 1 | PROJECT.md 原表 | Proceedings of the 22nd International Conference on Autonomous Agents and Multiagent Systems (AAMAS) |
| `aas` | 1 | PROJECT.md 原表 | Acta Automatica Sinica |
| `access` | 1 | PROJECT.md 原表 | IEEE Access |
| `acl` | 6 | PROJECT.md 原表 | Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics |
| `aclw` | 1 | M2–M4 新增 | Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics: Student Research Workshop |
| `acmmm` | 2 | PROJECT.md 原表 | Proceedings of the 34th ACM International Conference on Multimedia |
| `advrob` | 1 | M2–M4 新增 | Advanced Robotics |
| `applacoust` | 1 | PROJECT.md 原表 | Applied Acoustics |
| `applsci` | 3 | PROJECT.md 原表 | Applied Sciences |
| `arxiv` | 30 | PROJECT.md 原表 | arXiv preprint |
| `bmvc` | 1 | PROJECT.md 原表 | Proceedings of the 33rd British Machine Vision Conference (BMVC) |
| `caaitis` | 1 | PROJECT.md 原表 | CAAI Transactions on Intelligent Systems |
| `ccdc` | 1 | M2–M4 新增 | 2020 Chinese Control And Decision Conference (CCDC) |
| `corl` | 8 | PROJECT.md 原表 | Conference on Robot Learning |
| `cvm` | 1 | M2–M4 新增 | 14th International Conference on Computational Visual Media (CVM) |
| `cvpr` | 43 | PROJECT.md 原表 | 2021 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) |
| `eacl` | 1 | PROJECT.md 原表 | Findings of the Association for Computational Linguistics: EACL 2024 |
| `ecai` | 1 | M2–M4 新增 | ECAI 2025 |
| `eccv` | 9 | PROJECT.md 原表 | Computer Vision -- ECCV 2020 |
| `ecmr` | 1 | M2–M4 新增 | 2025 European Conference on Mobile Robots (ECMR) |
| `electronics` | 1 | PROJECT.md 原表 | Electronics |
| `emnlp` | 7 | PROJECT.md 原表 | Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP) |
| `eurasipjasmp` | 1 | M2–M4 新增 | EURASIP Journal on Audio, Speech, and Music Processing |
| `eusipco` | 2 | M2–M4 新增 | 2020 28th European Signal Processing Conference (EUSIPCO) |
| `icassp` | 5 | PROJECT.md 原表 | 2016 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP) |
| `iccv` | 26 | PROJECT.md 原表 | 2023 IEEE/CVF International Conference on Computer Vision (ICCV) |
| `iclr` | 9 | PROJECT.md 原表 | International Conference on Learning Representations (ICLR) |
| `icml` | 2 | PROJECT.md 原表 | International Conference on Machine Learning |
| `iconip` | 2 | PROJECT.md 原表 | Neural Information Processing |
| `icpr` | 1 | PROJECT.md 原表 | Pattern Recognition: 27th International Conference, ICPR 2024, Kolkata, India, December 1--5, 2024, Proceedings, Part XXX |
| `icra` | 9 | PROJECT.md 原表 | 2020 IEEE International Conference on Robotics and Automation (ICRA) |
| `icvrv` | 1 | M2–M4 新增 | 2025 International Conference on Virtual Reality and Visualization (ICVRV) |
| `iecon` | 1 | M2–M4 新增 | IECON 2010 - 36th Annual Conference on IEEE Industrial Electronics Society |
| `ijcai` | 1 | PROJECT.md 原表 | Proceedings of the Twenty-Ninth International Joint Conference on Artificial Intelligence |
| `ijcnlp` | 1 | M2–M4 新增 | Proceedings of the 14th International Joint Conference on Natural Language Processing and the 4th Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics |
| `ijcnn` | 4 | PROJECT.md 原表 | 2026 International Joint Conference on Neural Networks (IJCNN) |
| `ijcv` | 2 | PROJECT.md 原表 | International Journal of Computer Vision |
| `interspeech` | 4 | PROJECT.md 原表 | Interspeech 2026 |
| `iros` | 12 | PROJECT.md 原表 | 2023 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS) |
| `iser` | 1 | M2–M4 新增 | Experimental Robotics |
| `jasael` | 1 | PROJECT.md 原表 | The Journal of the Acoustical Society of America |
| `jdap` | 1 | PROJECT.md 原表 | Journal of Data Acquisition and Processing |
| `jirs` | 1 | M2–M4 新增 | Journal of Intelligent & Robotic Systems |
| `jos` | 1 | PROJECT.md 原表 | Journal of Software |
| `jrm` | 1 | M2–M4 新增 | Journal of Robotics and Mechatronics |
| `jrsj` | 1 | M2–M4 新增 | Journal of the Robotics Society of Japan |
| `jsen` | 1 | M2–M4 新增 | IEEE Sensors Journal |
| `jstsp` | 2 | PROJECT.md 原表 | IEEE Journal of Selected Topics in Signal Processing |
| `mmsys` | 1 | PROJECT.md 原表 | Multimedia Systems |
| `mtap` | 1 | M2–M4 新增 | Multimedia Tools and Applications |
| `naacl` | 3 | PROJECT.md 原表 | Proceedings of the 2021 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies |
| `neurips` | 32 | PROJECT.md 原表 | Advances in Neural Information Processing Systems 35 |
| `neuripsw` | 1 | M2–M4 新增 | NeurIPS 2019 Visually Grounded Interaction and Language (ViGIL) Workshop |
| `petra` | 1 | M2–M4 新增 | Proceedings of the 16th International Conference on PErvasive Technologies Related to Assistive Environments |
| `preprints` | 1 | PROJECT.md 原表 | Preprints.org |
| `ral` | 4 | PROJECT.md 原表 | IEEE Robotics and Automation Letters |
| `robotica` | 1 | M2–M4 新增 | Robotica |
| `roman` | 1 | M2–M4 新增 | 2026 IEEE 35th International Conference on Robot and Human Interactive Communication (RO-MAN) |
| `rss` | 7 | PROJECT.md 原表 | Robotics: Science and Systems XX |
| `scirobotics` | 1 | PROJECT.md 原表 | Science Robotics |
| `sensors` | 1 | PROJECT.md 原表 | Sensors |
| `smc` | 5 | PROJECT.md 原表 | 2025 IEEE International Conference on Systems, Man, and Cybernetics (SMC) |
| `taslp` | 4 | PROJECT.md 原表 | IEEE Transactions on Audio, Speech and Language Processing |
| `tim` | 1 | PROJECT.md 原表 | IEEE Transactions on Instrumentation and Measurement |
| `tits` | 1 | PROJECT.md 原表 | IEEE Transactions on Intelligent Transportation Systems |
| `tmlr` | 1 | PROJECT.md 原表 | Transactions on Machine Learning Research |
| `tpami` | 1 | PROJECT.md 原表 | IEEE Transactions on Pattern Analysis and Machine Intelligence |
| `tro` | 1 | PROJECT.md 原表 | IEEE Transactions on Robotics |
| `tvcg` | 1 | PROJECT.md 原表 | IEEE Transactions on Visualization and Computer Graphics |
| `wacv` | 3 | PROJECT.md 原表 | 2024 IEEE/CVF Winter Conference on Applications of Computer Vision (WACV) |
| `waspaa` | 1 | M2–M4 新增 | 2021 IEEE Workshop on Applications of Signal Processing to Audio and Acoustics (WASPAA) |

## 4. 引用键规范、碰撞消歧与同作者同年同会议聚类

- **命名格式**: `{第一作者姓}{四位年份}{会议或期刊缩写}-{标题第1个有意义词}`，严格匹配正则 `^[a-z]+[0-9]{4}[a-z0-9]+-[a-z0-9]+(-[a-z])?$`。
- **虚词与 `learning` 策略**: **全局跳过 `learning`**，冻结虚词表为 `a`, `an`, `and`, `as`, `at`, `by`, `for`, `from`, `in`, `into`, `learning`, `of`, `on`, `or`, `over`, `the`, `to`, `toward`, `towards`, `under`, `upon`, `via`, `with`。
- **字符规范化与符号折叠**: 全量执行 `NFKD` + 组合音标剥离及特殊字母转写（`ø→o`, `ł→l`, `ß→ss`, `æ→ae`, `œ→oe`, `đ→d`, `ð→d`, `þ→th`）；姓氏移除空格/连字符（如 `Al-Halah → alhalah`, `Diaz-Guerra → diazguerra`, `Di Carlo → dicarlo`）；标题关键词折叠内部连字符及数学/符号标记（如 `Audio–Visual → audiovisual`, `3D-Aware → 3daware`, `NaVLA$^2$ → navla2`, `VLN↻BERT → vlnbert`）。
- **全虚词回退触发次数**: `0` 篇。

### 4.1 精确碰撞与 `-a`/`-b` 消歧结果

全集 `297` 篇文献的基础引用键均天然唯一（**精确基础键碰撞 `0` 组**）；`-a`/`-b`/`-c` 消歧器与“重复键已消歧”标注逻辑已在 `src/keygen.py` 实现并通过单元测试。

### 4.2 同姓氏 + 同年份 + 同会议/期刊聚类（共 `7` 组 / `14` 篇）

以下分组共享相同的 `{第一作者姓}{年份}{会议缩写}` 前缀，当前均已通过不同的标题首关键词自然区分；若后续新增或修改引用，请优先关注完全同第一作者的聚类：

| 聚类 `(姓, 年份, 会议)` | 完全同第一作者 | Work ID | 最终引用键 | 第一作者 | 标题 |
|---|---|---|---|---|---|
| `(chen, 2021, cvpr)` | 否（同姓不同人） | `004-A04` | `chen2021cvpr-semantic` | Chen, Changan | Semantic Audio-Visual Navigation |
| `(chen, 2021, cvpr)` | 否（同姓不同人） | `181-D32` | `chen2021cvpr-topological` | Chen, Kevin | Topological Planning with Transformers for Vision-and-Language Navigation |
| `(chen, 2022, cvpr)` | 否（同姓不同人） | `099-C13` | `chen2022cvpr-visual` | Chen, Changan | Visual Acoustic Matching |
| `(chen, 2022, cvpr)` | 否（同姓不同人） | `177-D28` | `chen2022cvpr-think` | Chen, Shizhe | Think Global, Act Local: Dual-scale Graph Transformer for Vision-and-Language Navigation |
| `(chen, 2022, neurips)` | 否（同姓不同人） | `005-A05` | `chen2022neurips-soundspaces` | Chen, Changan | SoundSpaces 2.0: A Simulation Platform for Visual-Acoustic Learning |
| `(chen, 2022, neurips)` | 否（同姓不同人） | `245-E13` | `chen2022neurips-active` | Chen, Peihao | Learning Active Camera for Multi-Object Navigation |
| `(chen, 2026, arxiv)` | 否（同姓不同人） | `038-A38` | `chen2026arxiv-lhavln` | Chen, Rufeng | LH-AVLN: A Benchmark for Long-Horizon Audio-Visual-Language Navigation |
| `(chen, 2026, arxiv)` | 否（同姓不同人） | `142-C56` | `chen2026arxiv-rmsaqa` | Chen, Peihao | RMS-AQA: A Two-Stage Spatial Audio Question Answering Benchmark for Real-World Domestic Environments |
| `(hong, 2026, arxiv)` | 否（同姓不同人） | `081-B35` | `hong2026arxiv-skyear` | Hong, Yi | Sky-Ear: An Unmanned Aerial Vehicle-Enabled Victim Sound Detection and Localization System |
| `(hong, 2026, arxiv)` | 否（同姓不同人） | `200-D51` | `hong2026arxiv-simplevln` | Hong, Lingyi | SimpleVLN: Towards Simple and Frontier Vision-Language Navigation |
| `(ju, 2026, arxiv)` | 是（需重点关注） | `044-A44` | `ju2026arxiv-instruction` | Ju, Hao | From Instruction to Event: Sound-Triggered Mobile Manipulation |
| `(ju, 2026, arxiv)` | 是（需重点关注） | `045-A45` | `ju2026arxiv-mustmm` | Ju, Hao | MuSTMM: Learning Sound-Triggered Mobile Manipulation across Multiple Scenes |
| `(wang, 2023, iccv)` | 否（同姓不同人） | `188-D39` | `wang2023iccv-gridmm` | Wang, Zihan | GridMM: Grid Memory Map for Vision-and-Language Navigation |
| `(wang, 2023, iccv)` | 否（同姓不同人） | `191-D42` | `wang2023iccv-scaling` | Wang, Zun | Scaling Data Generation in Vision-and-Language Navigation |

## 5. 待人工校验清单

### 5.1 待校验分类汇总

| 校验类别 | 篇数 | 说明与建议人工复核动作 |
|---|---:|---|
| 已被接收但待出版/页码未分配 (`accepted_forthcoming`) | 6 | 后续会议正式论文集发布后补充 `pages`/`doi`/`volume` |
| 预印本条目 (`preprint`, `@misc`) | 31 | 关注后续是否被正式会议/期刊接收发表（含 arXiv 与 Preprints.org） |
| 正式会议/期刊缺失 `doi` | 41 | 主要为 ACL Anthology / PMLR / NeurIPS / CVF 无 Crossref DOI 或未分配 DOI 条目 |
| 正式会议/期刊同时缺失 `pages` 与 `eid` | 21 | 含 ICLR / NeurIPS / Workshop / 待出版条目；严格保持留空未编造 |
| 仅有 `eid` 无连续 `pages` | 5 | 已按规范写入 `eid` 与 `note = {Art. no. ...}` |
| 同时具备 `eid` 与相对 `pages` | 6 | 已同时写入 `eid`、`pages` 与 `note = {Art. no. ...}` |
| `@article` 缺失 `volume` / 缺失 `number` | 1 / 7 | TMLR 无卷期；部分 IEEE/Springer 期刊采用连续出版无 `number` |
| 存在推断字段 (`inferred_fields` 非空) | 0 | 本语料全部关键元数据均来自 PDF 原件或官方 API，无猜测推断字段 |
| 携带 `checklist_reasons` 标记总篇数 | 91 | 完整明细见 5.7 节 |

### 5.2 已被接收但待出版条目 (`accepted_forthcoming`, 共 6 篇)

| Work ID | 引用键 | 年份 | 会议缩写 | 标题 | 核对原因 | PDF 文件名 |
|---|---|---:|---|---|---|---|
| `027-A27` | `wang2026cvm-residual` | 2026 | `cvm` | Residual Cross-Modal Fusion Networks for Audio-Visual Navigation | `accepted_proceedings_forthcoming_no_pages_or_doi; missing_doi; missing_pages_and_eid` | `027-A27-未定级-面向视听导航的残差跨模态融合网络-Residual Cross-Modal Fusion Networks for Audio-Visual Navigation.pdf` |
| `041-A41` | `ye2026neurips-raonav` | 2026 | `neurips` | RAO-Nav: Probing Omni-Language Models for Zero-shot Semantic Audio-Visual Navigation | `accepted_proceedings_forthcoming_no_pages_or_doi; missing_doi; missing_pages_and_eid` | `041-A41-CCF-A-RAO-Nav：探测全模态语言模型的零样本语义视听导航-RAO-Nav Probing Omni-Language Models for Zero-shot Semantic Audio-Visual Navigation.pdf` |
| `137-C51` | `kim2026neurips-hear` | 2026 | `neurips` | Hear, Localize, and Reason: Spatially Aware Scene Understanding for Audio-Visual LLMs | `accepted_proceedings_forthcoming_no_pages_or_doi; missing_doi; missing_pages_and_eid; openreview_korean_author_name_order_corrected` | `137-C51-CCF-A-听见、定位与推理：视听大模型的空间感知场景理解-Hear, Localize, and Reason Spatially Aware Scene Understanding for Audio-Visual LLMs.pdf` |
| `139-C53` | `yang2027wacv-spatially` | 2027 | `wacv` | Learning Spatially Aware Audio-Visual Features from Videos with Mono Audio | `accepted_proceedings_forthcoming_no_pages_or_doi; missing_doi; missing_pages_and_eid` | `139-C53-CCF-C-从单声道音频视频中学习空间感知视听特征-Learning Spatially Aware Audio-Visual Features from Videos with Mono Audio.pdf` |
| `187-D38` | `an2023iccv-bevbert` | 2023 | `iccv` | BEVBert: Multimodal Map Pre-training for Language-guided Navigation | `accepted_iccv2023_absent_from_cvf_openaccess_and_crossref; missing_doi; missing_pages_and_eid` | `187-D38-未定级-BEVBert：面向语言引导导航的多模态地图预训练-BEVBert Multimodal Map Pre-training for Language-guided Navigation.pdf` |
| `279-E47` | `wang2026corl-cosmo` | 2026 | `corl` | CoSMO: Conformal Semantic Mapping for Open-World Safe Robot Navigation | `accepted_proceedings_forthcoming_no_pages_or_doi; missing_doi; missing_pages_and_eid` | `279-E47-未定级-CoSMO：开放世界安全机器人导航的共形语义建图-CoSMO Conformal Semantic Mapping for Open-World Safe Robot Navigation.pdf` |

### 5.3 预印本条目 (`preprint`, 共 31 篇)

| Work ID | 引用键 | 平台 | `eprint` / `doi` | 年份 | 标题 | 核对备注 | PDF 文件名 |
|---|---|---|---|---:|---|---|---|
| `007-A07` | `tatiya2022arxiv-knowledgedriven` | `arxiv` | `2212.11345` | 2022 | Knowledge-driven Scene Priors for Semantic Audio-Visual Embodied Navigation | `缺 DOI` | `007-A07-未定级-面向语义视听具身导航的知识驱动场景先验-Knowledge-driven Scene Priors for Semantic Audio-Visual Embodied Navigation.pdf` |
| `010-A10` | `mao2022arxiv-generalisable` | `arxiv` | `2206.00393` | 2022 | Towards Generalisable Audio Representations for Audio-Visual Navigation | `缺 DOI; non_archival_cvpr2022_embodied_ai_workshop_preprint` | `010-A10-未定级-面向视听导航的可泛化音频表征-Towards Generalisable Audio Representations for Audio-Visual Navigation.pdf` |
| `038-A38` | `chen2026arxiv-lhavln` | `arxiv` | `2607.03920` | 2026 | LH-AVLN: A Benchmark for Long-Horizon Audio-Visual-Language Navigation | `缺 DOI` | `038-A38-未定级-LH-AVLN：长程视听语言导航基准-LH-AVLN A Benchmark for Long-Horizon Audio-Visual-Language Navigation.pdf` |
| `040-A40` | `liu2026arxiv-omniecho` | `arxiv` | `2609.23407` | 2026 | OmniEcho: Audio-Visual Spatial Understanding for Omni-Modal Embodied Agents | `缺 DOI` | `040-A40-未定级-OmniEcho：面向全模态具身智能体的视听空间理解-OmniEcho Audio-Visual Spatial Understanding for Omni-Modal Embodied Agents.pdf` |
| `043-A43` | `wang2025arxiv-audiovisual` | `arxiv` | `2512.00883` | 2025 | Audio-Visual World Models: Learning Physically Grounded Multisensory Dynamics | `缺 DOI` | `043-A43-未定级-视听世界模型：学习物理落地的多感官动力学-Audio-Visual World Models Learning Physically Grounded Multisensory Dynamics.pdf` |
| `044-A44` | `ju2026arxiv-instruction` | `arxiv` | `2601.21667` | 2026 | From Instruction to Event: Sound-Triggered Mobile Manipulation | `缺 DOI` | `044-A44-未定级-从指令到事件：声音触发的移动操作-From Instruction to Event Sound-Triggered Mobile Manipulation.pdf` |
| `045-A45` | `ju2026arxiv-mustmm` | `arxiv` | `2610.21429` | 2026 | MuSTMM: Learning Sound-Triggered Mobile Manipulation across Multiple Scenes | `缺 DOI` | `045-A45-未定级-MuSTMM：跨场景声音触发移动操作学习-MuSTMM Learning Sound-Triggered Mobile Manipulation across Multiple Scenes.pdf` |
| `046-A46` | `guo2026arxiv-audiovisual` | `arxiv` | `2611.30171` | 2026 | Audio-Visual Rearrangement | `缺 DOI` | `046-A46-未定级-视听重排任务-Audio-Visual Rearrangement.pdf` |
| `080-B34` | `lei2026preprints-embodied` | `preprints` | `10.20944/preprints202607.2237.v2` | 2026 | Embodied Audio Intelligence: Foundations, Capabilities, and Opportunities | `preprint_only_posted_content_on_preprints_org_not_peer_reviewed` | `080-B34-未定级-具身听觉智能：基础、能力与机遇-Embodied Audio Intelligence Foundations, Capabilities, and Opportunities.pdf` |
| `081-B35` | `hong2026arxiv-skyear` | `arxiv` | `2604.12455` | 2026 | Sky-Ear: An Unmanned Aerial Vehicle-Enabled Victim Sound Detection and Localization System | `缺 DOI` | `081-B35-未定级-Sky-Ear：无人机赋能的受困者声音检测与定位系统-Sky-Ear An Unmanned Aerial Vehicle-Enabled Victim Sound Detection and Localization System.pdf` |
| `084-B38` | `shoda2026arxiv-openset` | `arxiv` | `2609.07440` | 2026 | Open-Set Ego-Noise Separation for Legged-Robot Audition via Annotation-Free Adaptation and Pretrained-Model Transfer | `缺 DOI` | `084-B38-未定级-基于无标注自适应与预训练模型迁移的足式机器人开放集自噪声分离-Open-Set Ego-Noise Separation for Legged-Robot Audition via Annotation-Free Adaptation and Pretrained-Model Transfer.pdf` |
| `101-C15` | `liang2023arxiv-neural` | `arxiv` | `2309.15977` | 2023 | Neural Acoustic Context Field: Rendering Realistic Room Impulse Response With Neural Fields | `缺 DOI; non_archival_iccv2023_av4d_workshop_preprint` | `101-C15-未定级-神经声学上下文场：用神经场渲染真实房间脉冲响应-Neural Acoustic Context Field Rendering Realistic Room Impulse Response With Neural Fields.pdf` |
| `140-C54` | `zeng2026arxiv-listen` | `arxiv` | `2608.09435` | 2026 | Listen, See and Track: Spatio-Temporal Audio-Visual Sound Event Reasoning for Omni-Modal Language Models | `缺 DOI` | `140-C54-未定级-听、看与追踪：面向全模态语言模型的时空视听声事件推理-Listen, See and Track Spatio-Temporal Audio-Visual Sound Event Reasoning for Omni-Modal Language Models.pdf` |
| `142-C56` | `chen2026arxiv-rmsaqa` | `arxiv` | `2610.00935` | 2026 | RMS-AQA: A Two-Stage Spatial Audio Question Answering Benchmark for Real-World Domestic Environments | `缺 DOI; icassp2027_grand_challenge_benchmark_preprint` | `142-C56-未定级-RMS-AQA：面向真实家庭环境的两阶段空间音频问答基准-RMS-AQA A Two-Stage Spatial Audio Question Answering Benchmark for Real-World Domestic Environments.pdf` |
| `146-C60` | `bi2026arxiv-audiogs` | `arxiv` | `2604.08967` | 2026 | AudioGS: Spectrogram-Based Audio Gaussian Splatting for Sound Field Reconstruction | `缺 DOI` | `146-C60-未定级-AudioGS：基于频谱图的声场重建音频高斯泼溅-AudioGS Spectrogram-Based Audio Gaussian Splatting for Sound Field Reconstruction.pdf` |
| `147-C61` | `zerkowski2026arxiv-audioworldsim` | `arxiv` | `2608.21075` | 2026 | AudioWorldSim: Realistic Binaural Audio Datasets For World Models | `缺 DOI` | `147-C61-未定级-AudioWorldSim：面向世界模型的真实双耳音频数据集-AudioWorldSim Realistic Binaural Audio Datasets For World Models.pdf` |
| `148-C62` | `luo2026arxiv-sail` | `arxiv` | `2609.34347` | 2026 | SAIL: Spatial Audio Intelligence with Large Language Models via Disentangled Acoustic-Spatial Encoding and Dual-Stream Q-Former | `缺 DOI` | `148-C62-未定级-SAIL：基于解耦声学-空间编码与双流 Q-Former 的大语言模型空间音频智能-SAIL Spatial Audio Intelligence with Large Language Models via Disentangled Acoustic-Spatial Encoding and Dual-Stream Q-Former.pdf` |
| `184-D35` | `wang2022arxiv-find` | `arxiv` | `2203.03183` | 2022 | Find a Way Forward: a Language-Guided Semantic Map Navigator | `缺 DOI` | `184-D35-未定级-寻找前行之路：语言引导的语义地图导航器-Find a Way Forward a Language-Guided Semantic Map Navigator.pdf` |
| `197-D48` | `dai2026arxiv-dpedvln` | `arxiv` | `2609.21504` | 2026 | DPed-VLN: A Benchmark for Socially Compliant Vision-and-Language Navigation in Dynamic Pedestrian Environments | `缺 DOI` | `197-D48-未定级-DPed-VLN：动态行人环境中社会合规视觉语言导航基准-DPed-VLN A Benchmark for Socially Compliant Vision-and-Language Navigation in Dynamic Pedestrian Environments.pdf` |
| `198-D49` | `subedi2026arxiv-lcla` | `arxiv` | `2602.07629` | 2026 | LCLA: Language-Conditioned Latent Alignment for Vision-Language Navigation | `缺 DOI` | `198-D49-未定级-LCLA：面向视觉语言导航的语言条件潜空间对齐-LCLA Language-Conditioned Latent Alignment for Vision-Language Navigation.pdf` |
| `199-D50` | `pan2026arxiv-one` | `arxiv` | `2609.06476` | 2026 | One MLLM, One Call: Efficient Zero-Shot Vision-and-Language Navigation via Spatial-Aware Waypoints | `缺 DOI` | `199-D50-未定级-一次调用一个多模态大模型：基于空间感知航路点的高效零样本视觉语言导航-One MLLM, One Call Efficient Zero-Shot Vision-and-Language Navigation via Spatial-Aware Waypoints.pdf` |
| `200-D51` | `hong2026arxiv-simplevln` | `arxiv` | `2610.23203` | 2026 | SimpleVLN: Towards Simple and Frontier Vision-Language Navigation | `缺 DOI` | `200-D51-未定级-SimpleVLN：走向简洁的前沿视觉语言导航-SimpleVLN Towards Simple and Frontier Vision-Language Navigation.pdf` |
| `201-D52` | `huang2026arxiv-xnav` | `arxiv` | `2611.17598` | 2026 | X-Nav Technical Report: Real-World Long-Horizon Indoor-to-Outdoor Navigation on a Humanoid Robot | `缺 DOI` | `201-D52-未定级-X-Nav 技术报告：人形机器人室内到室外真实长程导航-X-Nav Technical Report Real-World Long-Horizon Indoor-to-Outdoor Navigation on a Humanoid Robot.pdf` |
| `242-E10` | `kim2021arxiv-sgolam` | `arxiv` | `2110.07171` | 2021 | SGoLAM: Simultaneous Goal Localization and Mapping for Multi-Object Goal Navigation | `缺 DOI; arxiv_meta_author_typo_donsu_fixed_to_dongsu_per_pdf_p1` | `242-E10-未定级-SGoLAM：面向多物体目标导航的目标定位与建图同步方法-SGoLAM Simultaneous Goal Localization and Mapping for Multi-Object Goal Navigation.pdf` |
| `272-E40` | `zhang2026arxiv-beyond` | `arxiv` | `2607.18794` | 2026 | Beyond Transformers: Linear Attention Policy for Open-Vocabulary Object Goal Navigation | `缺 DOI` | `272-E40-未定级-超越 Transformer：面向开放词汇物体目标导航的线性注意力策略-Beyond Transformers Linear Attention Policy for Open-Vocabulary Object Goal Navigation.pdf` |
| `273-E41` | `wu2026arxiv-covnav` | `arxiv` | `2610.27677` | 2026 | CovNav: Conformal Prediction-Guided Adaptive Inference for Object Goal Navigation | `缺 DOI` | `273-E41-未定级-CovNav：共形预测引导的物体目标导航自适应推理-CovNav Conformal Prediction-Guided Adaptive Inference for Object Goal Navigation.pdf` |
| `274-E42` | `ding2026arxiv-hm3dm3` | `arxiv` | `2610.20121` | 2026 | HM3D-M3: A Benchmark for Multi-Agent, Multi-Modal, Multi-Object Goal Navigation | `缺 DOI` | `274-E42-未定级-HM3D-M3：多智能体、多模态、多物体目标导航基准-HM3D-M3 A Benchmark for Multi-Agent, Multi-Modal, Multi-Object Goal Navigation.pdf` |
| `280-F01` | `kolve2017arxiv-ai2thor` | `arxiv` | `1712.05474` | 2017 | AI2-THOR: An Interactive 3D Environment for Visual AI | `缺 DOI` | `280-F01-未定级-AI2-THOR：面向视觉 AI 的交互式三维环境-AI2-THOR An Interactive 3D Environment for Visual AI.pdf` |
| `284-F05` | `straub2019arxiv-replica` | `arxiv` | `1906.05797` | 2019 | The Replica Dataset: A Digital Replica of Indoor Spaces | `缺 DOI` | `284-F05-未定级-Replica 数据集：室内空间的数字副本-The Replica Dataset A Digital Replica of Indoor Spaces.pdf` |
| `294-F15` | `anderson2018arxiv-evaluation` | `arxiv` | `1807.06757` | 2018 | On Evaluation of Embodied Navigation Agents | `缺 DOI` | `294-F15-未定级-关于具身导航智能体的评测-On Evaluation of Embodied Navigation Agents.pdf` |
| `297-F18` | `ieong2025arxiv-multimodal` | `arxiv` | `2504.15643` | 2025 | Multimodal Perception for Goal-oriented Navigation: A Survey | `缺 DOI` | `297-F18-未定级-面向目标导向导航的多模态感知综述-Multimodal Perception for Goal-oriented Navigation A Survey.pdf` |

### 5.4 正式会议/期刊缺失 DOI 条目 (共 41 篇)

| Work ID | 引用键 | 类型 | 会议/期刊 | 年份 | URL | 核对原因 |
|---|---|---|---|---:|---|---|
| `003-A03` | `chen2021iclr-set` | `@inproceedings` | `iclr` | 2021 | `https://openreview.net/forum?id=dAN3vy4Qtb` | `missing_doi; missing_pages_and_eid` |
| `006-A06` | `zeng2026cvpr-semantic` | `@inproceedings` | `cvpr` | 2026 | `https://openaccess.thecvf.com/content/CVPR2026/html/Zeng_Semantic_Audio-Visual_Navigation_in_Continuous_Environments_CVPR_2026_paper.html` | `missing_doi` |
| `008-A08` | `yu2022bmvc-pay` | `@inproceedings` | `bmvc` | 2022 | `https://papers.bmvc2022.cvml.group/0046.pdf` | `missing_doi; bmvc_2022_eid_only_no_continuous_pages` |
| `009-A09` | `yu2022iclr-sound` | `@inproceedings` | `iclr` | 2022 | `https://openreview.net/forum?id=NkZq4OEYN-` | `missing_doi; missing_pages_and_eid` |
| `027-A27` | `wang2026cvm-residual` | `@inproceedings` | `cvm` | 2026 | `https://iccvm.org/2026/program.htm` | `accepted_proceedings_forthcoming_no_pages_or_doi; missing_doi; missing_pages_and_eid` |
| `041-A41` | `ye2026neurips-raonav` | `@inproceedings` | `neurips` | 2026 | `https://openreview.net/forum?id=aGH4iWBX36` | `accepted_proceedings_forthcoming_no_pages_or_doi; missing_doi; missing_pages_and_eid` |
| `078-B32` | `jain2025corl-anavi` | `@inproceedings` | `corl` | 2025 | `https://proceedings.mlr.press/v270/jain25a.html` | `missing_doi` |
| `089-C03` | `morgado2018neurips-selfsupervised` | `@inproceedings` | `neurips` | 2018 | `https://proceedings.neurips.cc/paper_files/paper/2018/hash/01161aaa0b6d1345dd8fe4e481144d84-Abstract.html` | `missing_doi` |
| `111-C25` | `brunetto2025iclr-neraf` | `@inproceedings` | `iclr` | 2025 | `https://proceedings.iclr.cc/paper_files/paper/2025/hash/e84aaafaf35a7e2b4389dfa22b0889c4-Abstract-Conference.html` | `missing_doi` |
| `114-C28` | `morgado2020neurips-representations` | `@inproceedings` | `neurips` | 2020 | `https://proceedings.neurips.cc/paper_files/paper/2020/hash/328e5d4c166bb340b314d457a208dc83-Abstract.html` | `missing_doi` |
| `132-C46` | `zheng2024icml-bat` | `@inproceedings` | `icml` | 2024 | `https://proceedings.mlr.press/v235/zheng24i.html` | `missing_doi` |
| `137-C51` | `kim2026neurips-hear` | `@inproceedings` | `neurips` | 2026 | `https://openreview.net/forum?id=AK3Ucj8EpF` | `accepted_proceedings_forthcoming_no_pages_or_doi; missing_doi; missing_pages_and_eid; openreview_korean_author_name_order_corrected` |
| `138-C52` | `liu2026icml-jaeger` | `@inproceedings` | `icml` | 2026 | `https://proceedings.mlr.press/v306/liu26ea.html` | `missing_doi` |
| `139-C53` | `yang2027wacv-spatially` | `@inproceedings` | `wacv` | 2027 | `https://arxiv.org/abs/2611.19593` | `accepted_proceedings_forthcoming_no_pages_or_doi; missing_doi; missing_pages_and_eid` |
| `141-C55` | `biswas2026iclr-owl` | `@inproceedings` | `iclr` | 2026 | `https://proceedings.iclr.cc/paper_files/paper/2026/hash/22f5d8e689d2a011cd8ead552ed59052-Abstract-Conference.html` | `missing_doi; pdf_author_typo_hosssain_corrected_to_hossain` |
| `150-D01` | `fried2018neurips-speakerfollower` | `@inproceedings` | `neurips` | 2018 | `https://proceedings.neurips.cc/paper_files/paper/2018/hash/6a81681a7af700c6385d36577ebec359-Abstract.html` | `missing_doi` |
| `154-D05` | `ma2019iclr-selfmonitoring` | `@inproceedings` | `iclr` | 2019 | `https://openreview.net/forum?id=r1GAsjC5Fm` | `missing_doi; missing_pages_and_eid` |
| `158-D09` | `parvaneh2020neurips-counterfactual` | `@inproceedings` | `neurips` | 2020 | `https://proceedings.neurips.cc/paper_files/paper/2020/hash/39016cfe079db1bfb359ca72fcba3fd8-Abstract.html` | `missing_doi` |
| `160-D11` | `deng2020neurips-evolving` | `@inproceedings` | `neurips` | 2020 | `https://proceedings.neurips.cc/paper_files/paper/2020/hash/eddb904a6db773755d2857aacadb1cb0-Abstract.html` | `missing_doi` |
| `165-D16` | `chen2021neurips-history` | `@inproceedings` | `neurips` | 2021 | `https://proceedings.neurips.cc/paper_files/paper/2021/hash/2e5c2cb8d13e8fba78d95211440ba326-Abstract.html` | `missing_doi` |
| `167-D18` | `moudgil2021neurips-soat` | `@inproceedings` | `neurips` | 2021 | `https://proceedings.neurips.cc/paper_files/paper/2021/hash/3c8a49145944fed2bbcaade178a426c4-Abstract.html` | `missing_doi` |
| `179-D30` | `anderson2021corl-simtoreal` | `@inproceedings` | `corl` | 2021 | `https://proceedings.mlr.press/v155/anderson21a.html` | `missing_doi` |
| `187-D38` | `an2023iccv-bevbert` | `@inproceedings` | `iccv` | 2023 | `https://arxiv.org/abs/2212.04385` | `accepted_iccv2023_absent_from_cvf_openaccess_and_crossref; missing_doi; missing_pages_and_eid` |
| `194-D45` | `wang2025corl-simtoreal` | `@inproceedings` | `corl` | 2025 | `https://proceedings.mlr.press/v270/wang25i.html` | `missing_doi` |
| `202-D53` | `thomason2020corl-visionanddialog` | `@inproceedings` | `corl` | 2020 | `https://proceedings.mlr.press/v100/thomason20a.html` | `missing_doi; corl_2019_published_in_pmlr_v100_2020` |
| `208-D59` | `he2021neurips-landmarkrxr` | `@inproceedings` | `neurips` | 2021 | `https://proceedings.neurips.cc/paper_files/paper/2021/hash/0602940f23884f782058efac46f64b0f-Abstract.html` | `missing_doi` |
| `227-D78` | `zhang2024tmlr-visionandlanguage` | `@article` | `tmlr` | 2024 | `https://openreview.net/forum?id=yiqeh2ZYUh` | `tmlr_openreview_journal_no_volume_issue_pages_or_doi; missing_doi; missing_pages_and_eid; missing_volume; missing_number` |
| `230-D81` | `gao2026iclr-openfly` | `@inproceedings` | `iclr` | 2026 | `https://proceedings.iclr.cc/paper_files/paper/2026/hash/a6fcfd15cd01e4a550808c3e01f5583d-Abstract-Conference.html` | `missing_doi; iclr_2026_title_case_and_authors_fixed_per_pdf_p1` |
| `232-D83` | `ren2023corl-robots` | `@inproceedings` | `corl` | 2023 | `https://proceedings.mlr.press/v229/ren23a.html` | `missing_doi` |
| `235-E03` | `pal2021corl-hierarchical` | `@inproceedings` | `corl` | 2021 | `https://proceedings.mlr.press/v155/pal21a.html` | `missing_doi` |
| `236-E04` | `chaplot2020iclr-explore` | `@inproceedings` | `iclr` | 2020 | `https://openreview.net/forum?id=Q-7MneCwYcn` | `missing_doi; missing_pages_and_eid` |
| `237-E05` | `wani2020neurips-multion` | `@inproceedings` | `neurips` | 2020 | `https://proceedings.neurips.cc/paper_files/paper/2020/hash/6e01383fd96a17ae51cc3e15447e7533-Abstract.html` | `missing_doi` |
| `238-E06` | `chaplot2020neurips-object` | `@inproceedings` | `neurips` | 2020 | `https://proceedings.neurips.cc/paper_files/paper/2020/hash/2c75cf2681788adaca63aa95ae028b22-Abstract.html` | `missing_doi` |
| `239-E07` | `chang2020neurips-semantic` | `@inproceedings` | `neurips` | 2020 | `https://proceedings.neurips.cc/paper_files/paper/2020/hash/2cd4e8a2ce081c3d7c32c3cde4312ef7-Abstract.html` | `missing_doi` |
| `243-E11` | `du2021iclr-vtnet` | `@inproceedings` | `iclr` | 2021 | `https://openreview.net/forum?id=dPZ1qluJ16` | `missing_doi; missing_pages_and_eid` |
| `279-E47` | `wang2026corl-cosmo` | `@inproceedings` | `corl` | 2026 | `https://openreview.net/forum?id=pTqOGquuCh` | `accepted_proceedings_forthcoming_no_pages_or_doi; missing_doi; missing_pages_and_eid` |
| `286-F07` | `szot2021neurips-habitat` | `@inproceedings` | `neurips` | 2021 | `https://proceedings.neurips.cc/paper_files/paper/2021/hash/021bbc7ee20b71134d53e20206bd6feb-Abstract.html` | `missing_doi` |
| `287-F08` | `ramakrishnan2021neurips-habitatmatterport` | `@inproceedings` | `neurips` | 2021 | `https://datasets-benchmarks-proceedings.neurips.cc/paper/2021/hash/34173cb38f07f89ddbebc2ac9128303f-Abstract-round2.html` | `missing_doi; missing_pages_and_eid` |
| `288-F09` | `li2022corl-igibson` | `@inproceedings` | `corl` | 2022 | `https://proceedings.mlr.press/v164/li22b.html` | `missing_doi` |
| `292-F13` | `puig2024iclr-habitat` | `@inproceedings` | `iclr` | 2024 | `https://proceedings.iclr.cc/paper_files/paper/2024/hash/430894999584d0bd358611e2ecf00b15-Abstract-Conference.html` | `missing_doi` |
| `295-F16` | `ilharco2019neuripsw-general` | `@inproceedings` | `neuripsw` | 2019 | `https://openreview.net/forum?id=Nea7xeOh8E` | `missing_doi; missing_pages_and_eid; workshop_proceedings_no_doi_or_pages` |

### 5.5 缺失页码/EID、仅有 EID 及期刊缺失卷期条目

#### 5.5.1 同时缺失 `pages` 与 `eid` 的正式条目 (共 21 篇)

| Work ID | 引用键 | 类型 | 会议/期刊 | 年份 | 状态 | 核对原因 |
|---|---|---|---|---:|---|---|
| `003-A03` | `chen2021iclr-set` | `@inproceedings` | `iclr` | 2021 | `published` | `missing_doi; missing_pages_and_eid` |
| `009-A09` | `yu2022iclr-sound` | `@inproceedings` | `iclr` | 2022 | `published` | `missing_doi; missing_pages_and_eid` |
| `027-A27` | `wang2026cvm-residual` | `@inproceedings` | `cvm` | 2026 | `accepted_forthcoming` | `accepted_proceedings_forthcoming_no_pages_or_doi; missing_doi; missing_pages_and_eid` |
| `041-A41` | `ye2026neurips-raonav` | `@inproceedings` | `neurips` | 2026 | `accepted_forthcoming` | `accepted_proceedings_forthcoming_no_pages_or_doi; missing_doi; missing_pages_and_eid` |
| `137-C51` | `kim2026neurips-hear` | `@inproceedings` | `neurips` | 2026 | `accepted_forthcoming` | `accepted_proceedings_forthcoming_no_pages_or_doi; missing_doi; missing_pages_and_eid; openreview_korean_author_name_order_corrected` |
| `139-C53` | `yang2027wacv-spatially` | `@inproceedings` | `wacv` | 2027 | `accepted_forthcoming` | `accepted_proceedings_forthcoming_no_pages_or_doi; missing_doi; missing_pages_and_eid` |
| `154-D05` | `ma2019iclr-selfmonitoring` | `@inproceedings` | `iclr` | 2019 | `published` | `missing_doi; missing_pages_and_eid` |
| `187-D38` | `an2023iccv-bevbert` | `@inproceedings` | `iccv` | 2023 | `accepted_forthcoming` | `accepted_iccv2023_absent_from_cvf_openaccess_and_crossref; missing_doi; missing_pages_and_eid` |
| `192-D43` | `zhang2024rss-navid` | `@inproceedings` | `rss` | 2024 | `published` | `missing_pages_and_eid` |
| `193-D44` | `cheng2025rss-navila` | `@inproceedings` | `rss` | 2025 | `published` | `missing_pages_and_eid` |
| `227-D78` | `zhang2024tmlr-visionandlanguage` | `@article` | `tmlr` | 2024 | `published` | `tmlr_openreview_journal_no_volume_issue_pages_or_doi; missing_doi; missing_pages_and_eid; missing_volume; missing_number` |
| `229-D80` | `zhang2025rss-uninavid` | `@inproceedings` | `rss` | 2025 | `published` | `missing_pages_and_eid` |
| `236-E04` | `chaplot2020iclr-explore` | `@inproceedings` | `iclr` | 2020 | `published` | `missing_doi; missing_pages_and_eid` |
| `243-E11` | `du2021iclr-vtnet` | `@inproceedings` | `iclr` | 2021 | `published` | `missing_doi; missing_pages_and_eid` |
| `259-E27` | `chen2023rss-how` | `@inproceedings` | `rss` | 2023 | `published` | `missing_pages_and_eid` |
| `265-E33` | `ginting2024rss-seek` | `@inproceedings` | `rss` | 2024 | `published` | `missing_pages_and_eid` |
| `275-E43` | `padillacerdio2026rss-openfrontier` | `@inproceedings` | `rss` | 2026 | `published` | `missing_pages_and_eid` |
| `277-E45` | `ren2024rss-explore` | `@inproceedings` | `rss` | 2024 | `published` | `missing_pages_and_eid` |
| `279-E47` | `wang2026corl-cosmo` | `@inproceedings` | `corl` | 2026 | `accepted_forthcoming` | `accepted_proceedings_forthcoming_no_pages_or_doi; missing_doi; missing_pages_and_eid` |
| `287-F08` | `ramakrishnan2021neurips-habitatmatterport` | `@inproceedings` | `neurips` | 2021 | `published` | `missing_doi; missing_pages_and_eid` |
| `295-F16` | `ilharco2019neuripsw-general` | `@inproceedings` | `neuripsw` | 2019 | `published` | `missing_doi; missing_pages_and_eid; workshop_proceedings_no_doi_or_pages` |

#### 5.5.2 仅有 `eid` 无连续页码条目 (共 5 篇)

| Work ID | 引用键 | 类型 | 会议/期刊 | 年份 | `eid` | `note` |
|---|---|---|---|---:|---|---|
| `008-A08` | `yu2022bmvc-pay` | `@inproceedings` | `bmvc` | 2022 | `0046` | `Art. no. 0046` |
| `072-B26` | `king2021applacoust-audiovisual` | `@article` | `applacoust` | 2021 | `107674` | `Art. no. 107674` |
| `079-B33` | `jalayer2025applsci-review` | `@article` | `applsci` | 2025 | `9354` | `Art. no. 9354` |
| `083-B37` | `velmurugan2026scirobotics-milliwatt` | `@article` | `scirobotics` | 2026 | `eadz9609` | `Art. no. eadz9609` |
| `113-C27` | `somayazulu2026ijcv-sampleefficient` | `@article` | `ijcv` | 2026 | `193` | `Art. no. 193` |

#### 5.5.3 `@article` 缺失卷号 (`volume`: 1 篇) / 期号 (`number`: 7 篇)

| Work ID | 引用键 | 期刊 | 年份 | `volume` | `number` | 核对原因 |
|---|---|---|---:|---|---|---|
| `030-A30` | `li2026taslp-twostage` | `taslp` | 2026 | `34` | `NULL` | `missing_number` |
| `068-B22` | `wang2023tim-multiple` | `tim` | 2023 | `72` | `NULL` | `eid_conflict_with_csv_hint; missing_number` |
| `072-B26` | `king2021applacoust-audiovisual` | `applacoust` | 2021 | `171` | `NULL` | `year_conflict_pdf_vs_online; missing_number` |
| `074-B28` | `evers2020taslp-locata` | `taslp` | 2020 | `28` | `NULL` | `missing_number` |
| `121-C35` | `fonseca2022taslp-fsd50k` | `taslp` | 2022 | `30` | `NULL` | `missing_number` |
| `128-C42` | `santos2024access-w2vseld` | `access` | 2024 | `12` | `NULL` | `missing_number` |
| `227-D78` | `zhang2024tmlr-visionandlanguage` | `tmlr` | 2024 | `NULL` | `NULL` | `tmlr_openreview_journal_no_volume_issue_pages_or_doi; missing_doi; missing_pages_and_eid; missing_volume; missing_number` |

#### 5.5.4 同时具备 `eid` 与相对页码条目 (共 6 篇)

| Work ID | 引用键 | 类型 | 会议/期刊 | 年份 | `eid` | 相对 `pages` | `note` |
|---|---|---|---|---:|---|---|---|
| `024-A24` | `li2026mmsys-dssnav` | `@article` | `mmsys` | 2026 | `302` | `1--15` | `Art. no. 302` |
| `068-B22` | `wang2023tim-multiple` | `@article` | `tim` | 2023 | `7505316` | `1--16` | `Art. no. 7505316` |
| `076-B30` | `shi2023applsci-audiovisual` | `@article` | `applsci` | 2023 | `6056` | `1--14` | `Art. no. 6056` |
| `077-B31` | `dalmas2024electronics-review` | `@article` | `electronics` | 2024 | `4858` | `1--28` | `Art. no. 4858` |
| `093-C07` | `dicarlo2021eurasipjasmp-dechorate` | `@article` | `eurasipjasmp` | 2021 | `39` | `1--15` | `Art. no. 39` |
| `231-D82` | `wu2026applsci-visionandlanguage` | `@article` | `applsci` | 2026 | `8050` | `1--32` | `Art. no. 8050` |

### 5.6 推断字段条目 (`inferred_fields`, 共 0 篇)

- 当前语料中 `inferred_fields` 非空条目为 `0` 篇（渲染器仍完整支持 `% [Inferred: ...] % inferred` 注释输出）。

### 5.7 全部待人工校验条目明细（`checklist_reasons` 非空，共 91 篇）

| 批次 | Work ID | 引用键 | 类型 | 状态 | 缺失字段 | 核对原因 (`checklist_reasons`) | PDF 文件名 |
|---|---|---|---|---|---|---|---|
| `B1` | `003-A03` | `chen2021iclr-set` | `@inproceedings` | `published` | `doi, pages/eid` | `missing_doi; missing_pages_and_eid` | `003-A03-CCF-A-面向视听导航的航路点学习-Learning to Set Waypoints for Audio-Visual Navigation.pdf` |
| `B1` | `006-A06` | `zeng2026cvpr-semantic` | `@inproceedings` | `published` | `doi` | `missing_doi` | `006-A06-CCF-A-连续环境中的语义视听导航-Semantic Audio-Visual Navigation in Continuous Environments.pdf` |
| `B1` | `008-A08` | `yu2022bmvc-pay` | `@inproceedings` | `published` | `doi, continuous_pages(eid_only)` | `missing_doi; bmvc_2022_eid_only_no_continuous_pages` | `008-A08-CCF-C-让自注意力服务于视听导航-Pay Self-Attention to Audio-Visual Navigation.pdf` |
| `B1` | `009-A09` | `yu2022iclr-sound` | `@inproceedings` | `published` | `doi, pages/eid` | `missing_doi; missing_pages_and_eid` | `009-A09-CCF-A-声音对抗视听导航-Sound Adversarial Audio-Visual Navigation.pdf` |
| `B1` | `010-A10` | `mao2022arxiv-generalisable` | `@misc` | `preprint` | `-` | `non_archival_cvpr2022_embodied_ai_workshop_preprint` | `010-A10-未定级-面向视听导航的可泛化音频表征-Towards Generalisable Audio Representations for Audio-Visual Navigation.pdf` |
| `B1` | `015-A15` | `zhang2026iconip-advancing` | `@inproceedings` | `published` | `-` | `cross_year_online_vs_print_used_print_year` | `015-A15-CCF-C-通过三维多智能体协作推进视听导航-Advancing Audio-Visual Navigation Through Multi-Agent Collaboration in 3D Environments.pdf` |
| `B1` | `027-A27` | `wang2026cvm-residual` | `@inproceedings` | `accepted_forthcoming` | `doi, pages/eid` | `accepted_proceedings_forthcoming_no_pages_or_doi; missing_doi; missing_pages_and_eid` | `027-A27-未定级-面向视听导航的残差跨模态融合网络-Residual Cross-Modal Fusion Networks for Audio-Visual Navigation.pdf` |
| `B1` | `030-A30` | `li2026taslp-twostage` | `@article` | `published` | `number` | `missing_number` | `030-A30-CCF-B-动态视听导航的两阶段多模态学习：从物理对齐到场景聚合-Two-Stage Multi-Modal Learning for Dynamic Audio-Visual Navigation From Physical Alignment to Scene Aggregation.pdf` |
| `B1` | `035-A35` | `yang2024cvpr-rila` | `@inproceedings` | `published` | `-` | `cvf_authors_preferred_over_crossref_mismatch` | `035-A35-CCF-A-RILA：面向零样本语义视听导航的反思与想象语言智能体-RILA Reflective and Imaginative Language Agent for Zero-Shot Semantic Audio-Visual Navigation.pdf` |
| `B1` | `041-A41` | `ye2026neurips-raonav` | `@inproceedings` | `accepted_forthcoming` | `doi, pages/eid` | `accepted_proceedings_forthcoming_no_pages_or_doi; missing_doi; missing_pages_and_eid` | `041-A41-CCF-A-RAO-Nav：探测全模态语言模型的零样本语义视听导航-RAO-Nav Probing Omni-Language Models for Zero-shot Semantic Audio-Visual Navigation.pdf` |
| `B2` | `051-B05` | `nakadai2010advrob-design` | `@article` | `published` | `-` | `cross_year_online_vs_print_used_print_year; year_conflict_pdf_vs_online` | `051-B05-未定级-机器人听觉系统 HARK 的设计与实现：面向三位并发说话人的开源软件-Design and implementation of robot audition system 'HARK' - Open source software for listening to three simultaneous speakers.pdf` |
| `B2` | `056-B10` | `evers2016icassp-acoustic` | `@inproceedings` | `published` | `-` | `year_conflict_pdf_vs_online` | `056-B10-CCF-B-移动麦克风阵列与周围声源的声学同步定位与建图-Acoustic simultaneous localization and mapping (A-SLAM) of a moving microphone array and its surrounding speakers.pdf` |
| `B2` | `058-B12` | `odo2017jrm-active` | `@article` | `published` | `-` | `year_conflict_pdf_vs_online` | `058-B12-未定级-基于递归贝叶斯估计的仿耳廓主动声源定位-Active Sound Source Localization by Pinnae with Recursive Bayesian Estimation.pdf` |
| `B2` | `062-B16` | `gala2019jirs-realtime` | `@article` | `published` | `-` | `cross_year_online_vs_print_used_print_year` | `062-B16-未定级-基于自旋转双麦克风阵列的无人地面机器人实时主动声源定位-Real-Time Active Sound Source Localization for Unmanned Ground Robots Using a Self-Rotational Bi-Microphone Array.pdf` |
| `B2` | `064-B18` | `jin2020ccdc-endtoend` | `@inproceedings` | `published` | `-` | `corrupted_font_encoding_p1_authors_verified_visually_on_pdf_p1; crossref_chinese_author_name_order_corrected` | `064-B18-未定级-室内移动机器人端到端声源导航方法-An end-to-end sound source navigation method of indoor mobile robot.pdf` |
| `B2` | `068-B22` | `wang2023tim-multiple` | `@article` | `published` | `number` | `eid_conflict_with_csv_hint; missing_number` | `068-B22-未定级-利用机器人运动与趋近控制的多声源定位-Multiple Sound Source Localization Exploiting Robot Motion and Approaching Control.pdf` |
| `B2` | `069-B23` | `li2012caaitis-survey` | `@article` | `published` | `-` | `chinese_paper_doi_10.3969_not_indexed_in_crossref_openalex_404; verified_via_pdf_p1_masthead_and_tis_hrbeu` | `069-B23-未定级-机器人听觉声源定位研究综述.pdf` |
| `B2` | `072-B26` | `king2021applacoust-audiovisual` | `@article` | `published` | `continuous_pages(eid_only), number` | `year_conflict_pdf_vs_online; missing_number` | `072-B26-未定级-基于视听信息的非视距声源定位可行性研究-Audio-visual based non-line-of-sight sound source localization A feasibility study.pdf` |
| `B2` | `074-B28` | `evers2020taslp-locata` | `@article` | `published` | `number` | `missing_number` | `074-B28-CCF-B-LOCATA 挑战赛：声源定位与跟踪-The LOCATA Challenge Acoustic Source Localization and Tracking.pdf` |
| `B2` | `078-B32` | `jain2025corl-anavi` | `@inproceedings` | `published` | `doi` | `missing_doi` | `078-B32-未定级-ANAVI：利用室内视觉信息的音频噪声感知导航-ANAVI Audio Noise Awareness using Visual of Indoor environments for NAVIgation.pdf` |
| `B2` | `079-B33` | `jalayer2025applsci-review` | `@article` | `published` | `continuous_pages(eid_only)` | `mdpi_relative_pages_unconfirmed_from_local_arxiv_pdf` | `079-B33-未定级-机器人声源定位综述：聚焦深度学习方法-A Review on Sound Source Localization in Robotics Focusing on Deep Learning Methods.pdf` |
| `B2` | `080-B34` | `lei2026preprints-embodied` | `@misc` | `preprint` | `-` | `preprint_only_posted_content_on_preprints_org_not_peer_reviewed` | `080-B34-未定级-具身听觉智能：基础、能力与机遇-Embodied Audio Intelligence Foundations, Capabilities, and Opportunities.pdf` |
| `B2` | `082-B36` | `chen2026jdap-sound` | `@article` | `published` | `-` | `chinese_paper_doi_10.16337_not_indexed_in_crossref_openalex_404; verified_via_pdf_p1_p26_and_nuaa_journal_url` | `082-B36-未定级-基于深度学习的声源定位与跟踪综述.pdf` |
| `B2` | `089-C03` | `morgado2018neurips-selfsupervised` | `@inproceedings` | `published` | `doi` | `missing_doi` | `089-C03-CCF-A-面向 360 度视频的空间音频自监督生成-Self-Supervised Generation of Spatial Audio for 360° Video.pdf` |
| `B2` | `090-C04` | `cmejla2021eusipco-mirage` | `@inproceedings` | `published` | `-` | `eusipco_2020_proceedings_issued_2021_title_shortened` | `090-C04-未定级-MIRaGe：在高分辨率立方网格上实测的多通道房间脉冲响应数据库-MIRaGe Multichannel Database of Room Impulse Responses Measured on High-Resolution Cube-Shaped Grid.pdf` |
| `B2` | `091-C05` | `diazguerra2021mtap-gpurir` | `@article` | `published` | `-` | `cross_year_online_vs_print_used_print_year` | `091-C05-CCF-C-gpuRIR：GPU 加速的房间脉冲响应仿真 Python 库-gpuRIR A python library for room impulse response simulation with GPU acceleration.pdf` |
| `B2` | `092-C06` | `purushwalkam2021iccv-audiovisual` | `@inproceedings` | `published` | `-` | `cvf_authors_preferred_over_crossref_mismatch` | `092-C06-CCF-A-视听平面图重建-Audio-Visual Floorplan Reconstruction.pdf` |
| `B2` | `095-C09` | `rachavarapu2021iccv-localize` | `@inproceedings` | `published` | `-` | `cvf_authors_preferred_over_crossref_mismatch` | `095-C09-CCF-A-先定位再双耳化：由视觉声源定位实现音频空间化-Localize to Binauralize Audio Spatialization From Visual Sound Source Localization.pdf` |
| `B2` | `098-C12` | `luo2022neurips-neural` | `@inproceedings` | `published` | `-` | `year_conflict_pdf_vs_online` | `098-C12-CCF-A-学习神经声场-Learning Neural Acoustic Fields.pdf` |
| `B3` | `101-C15` | `liang2023arxiv-neural` | `@misc` | `preprint` | `-` | `non_archival_iccv2023_av4d_workshop_preprint` | `101-C15-未定级-神经声学上下文场：用神经场渲染真实房间脉冲响应-Neural Acoustic Context Field Rendering Realistic Room Impulse Response With Neural Fields.pdf` |
| `B3` | `110-C24` | `tong2025tvcg-multimodal` | `@article` | `published` | `-` | `crossref_first_author_typo_corrected_per_pdf_p1` | `110-C24-CCF-A-面向沉浸式混合现实的多模态神经声场-Multimodal Neural Acoustic Fields for Immersive Mixed Reality.pdf` |
| `B3` | `111-C25` | `brunetto2025iclr-neraf` | `@inproceedings` | `published` | `doi` | `missing_doi` | `111-C25-CCF-A-NeRAF：融合三维场景的神经辐射与声场-NeRAF 3D Scene Infused Neural Radiance and Acoustic Fields.pdf` |
| `B3` | `114-C28` | `morgado2020neurips-representations` | `@inproceedings` | `published` | `doi` | `missing_doi` | `114-C28-CCF-A-从视听空间对齐中学习表征-Learning Representations from Audio-Visual Spatial Alignment.pdf` |
| `B3` | `121-C35` | `fonseca2022taslp-fsd50k` | `@article` | `published` | `number` | `missing_number` | `121-C35-CCF-B-FSD50K：人工标注声音事件开放数据集-FSD50K An Open Dataset of Human-Labeled Sound Events.pdf` |
| `B3` | `128-C42` | `santos2024access-w2vseld` | `@article` | `published` | `number` | `missing_number` | `128-C42-未定级-w2v-SELD：面向自监督空间音频预训练的声事件定位与检测框架-w2v-SELD A Sound Event Localization and Detection Framework for Self-Supervised Spatial Audio Pre-Training.pdf` |
| `B3` | `132-C46` | `zheng2024icml-bat` | `@inproceedings` | `published` | `doi` | `missing_doi` | `132-C46-CCF-A-BAT：用大语言模型学习空间声音推理-BAT Learning to Reason about Spatial Sounds with Large Language Models.pdf` |
| `B3` | `137-C51` | `kim2026neurips-hear` | `@inproceedings` | `accepted_forthcoming` | `doi, pages/eid` | `accepted_proceedings_forthcoming_no_pages_or_doi; missing_doi; missing_pages_and_eid; openreview_korean_author_name_order_corrected` | `137-C51-CCF-A-听见、定位与推理：视听大模型的空间感知场景理解-Hear, Localize, and Reason Spatially Aware Scene Understanding for Audio-Visual LLMs.pdf` |
| `B3` | `138-C52` | `liu2026icml-jaeger` | `@inproceedings` | `published` | `doi` | `missing_doi` | `138-C52-CCF-A-JAEGER：仿真物理环境中的联合三维视听定位与推理-JAEGER Joint 3D Audio-Visual Grounding and Reasoning in Simulated Physical Environments.pdf` |
| `B3` | `139-C53` | `yang2027wacv-spatially` | `@inproceedings` | `accepted_forthcoming` | `doi, pages/eid` | `accepted_proceedings_forthcoming_no_pages_or_doi; missing_doi; missing_pages_and_eid` | `139-C53-CCF-C-从单声道音频视频中学习空间感知视听特征-Learning Spatially Aware Audio-Visual Features from Videos with Mono Audio.pdf` |
| `B3` | `141-C55` | `biswas2026iclr-owl` | `@inproceedings` | `published` | `doi` | `missing_doi; pdf_author_typo_hosssain_corrected_to_hossain` | `141-C55-CCF-A-OWL：音频大语言模型的几何感知空间推理-OWL Geometry-Aware Spatial Reasoning for Audio Large Language Models.pdf` |
| `B3` | `142-C56` | `chen2026arxiv-rmsaqa` | `@misc` | `preprint` | `-` | `icassp2027_grand_challenge_benchmark_preprint` | `142-C56-未定级-RMS-AQA：面向真实家庭环境的两阶段空间音频问答基准-RMS-AQA A Two-Stage Spatial Audio Question Answering Benchmark for Real-World Domestic Environments.pdf` |
| `B3` | `143-C57` | `xuan2026aas-survey` | `@article` | `published` | `-` | `chinese_paper_doi_10.16383_not_indexed_in_crossref_openalex_404; verified_via_pdf_p1_masthead_and_aas_net_cn` | `143-C57-未定级-视听多模态学习综述.pdf` |
| `B3` | `150-D01` | `fried2018neurips-speakerfollower` | `@inproceedings` | `published` | `doi` | `missing_doi` | `150-D01-CCF-A-视觉语言导航的说话人-跟随者模型-Speaker-Follower Models for Vision-and-Language Navigation.pdf` |
| `B4` | `154-D05` | `ma2019iclr-selfmonitoring` | `@inproceedings` | `published` | `doi, pages/eid` | `missing_doi; missing_pages_and_eid` | `154-D05-CCF-A-基于辅助进度估计的自监控导航智能体-Self-Monitoring Navigation Agent via Auxiliary Progress Estimation.pdf` |
| `B4` | `158-D09` | `parvaneh2020neurips-counterfactual` | `@inproceedings` | `published` | `doi` | `missing_doi` | `158-D09-CCF-A-反事实视觉语言导航：揭示未见环境问题-Counterfactual Vision-and-Language Navigation Unravelling the Unseen.pdf` |
| `B4` | `159-D10` | `zhang2020ijcai-diagnosing` | `@inproceedings` | `published` | `-` | `year_conflict_pdf_vs_online` | `159-D10-CCF-A-诊断视觉语言导航中的环境偏置-Diagnosing the Environment Bias in Vision-and-Language Navigation.pdf` |
| `B4` | `160-D11` | `deng2020neurips-evolving` | `@inproceedings` | `published` | `doi` | `missing_doi` | `160-D11-CCF-A-演化图规划器：视觉语言导航的上下文全局规划-Evolving Graphical Planner Contextual Global Planning for Vision-and-Language Navigation.pdf` |
| `B4` | `165-D16` | `chen2021neurips-history` | `@inproceedings` | `published` | `doi` | `missing_doi` | `165-D16-CCF-A-面向视觉语言导航的历史感知多模态 Transformer-History Aware Multimodal Transformer for Vision-and-Language Navigation.pdf` |
| `B4` | `167-D18` | `moudgil2021neurips-soat` | `@inproceedings` | `published` | `doi` | `missing_doi` | `167-D18-CCF-A-SOAT：面向视觉语言导航的场景与物体感知 Transformer-SOAT A Scene- and Object-Aware Transformer for Vision-and-Language Navigation.pdf` |
| `B4` | `179-D30` | `anderson2021corl-simtoreal` | `@inproceedings` | `published` | `doi` | `missing_doi` | `179-D30-未定级-视觉语言导航的仿真到现实迁移-Sim-to-Real Transfer for Vision-and-Language Navigation.pdf` |
| `B4` | `187-D38` | `an2023iccv-bevbert` | `@inproceedings` | `accepted_forthcoming` | `doi, pages/eid` | `accepted_iccv2023_absent_from_cvf_openaccess_and_crossref; missing_doi; missing_pages_and_eid` | `187-D38-未定级-BEVBert：面向语言引导导航的多模态地图预训练-BEVBert Multimodal Map Pre-training for Language-guided Navigation.pdf` |
| `B4` | `192-D43` | `zhang2024rss-navid` | `@inproceedings` | `published` | `pages/eid` | `missing_pages_and_eid` | `192-D43-CCF-B-NaVid：基于视频的视觉语言模型为视觉语言导航规划下一步-NaVid Video-based VLM Plans the Next Step for Vision-and-Language Navigation.pdf` |
| `B4` | `193-D44` | `cheng2025rss-navila` | `@inproceedings` | `published` | `pages/eid` | `missing_pages_and_eid` | `193-D44-CCF-B-NaVILA：面向导航的足式机器人视觉-语言-动作模型-NaVILA Legged Robot Vision-Language-Action Model for Navigation.pdf` |
| `B4` | `194-D45` | `wang2025corl-simtoreal` | `@inproceedings` | `published` | `doi` | `missing_doi` | `194-D45-未定级-基于三维特征场的视觉语言导航仿真到现实迁移-Sim-to-Real Transfer via 3D Feature Fields for Vision-and-Language Navigation.pdf` |
| `B5` | `202-D53` | `thomason2020corl-visionanddialog` | `@inproceedings` | `published` | `doi` | `missing_doi; corl_2019_published_in_pmlr_v100_2020` | `202-D53-未定级-视觉与对话导航-Vision-and-Dialog Navigation.pdf` |
| `B5` | `206-D57` | `vasudevan2021ijcv-talk2nav` | `@article` | `published` | `-` | `cross_year_online_vs_print_used_print_year; year_conflict_pdf_vs_online` | `206-D57-CCF-A-Talk2Nav：融合双重注意力与空间记忆的远程视觉语言导航-Talk2Nav Long-Range Vision-and-Language Navigation with Dual Attention and Spatial Memory.pdf` |
| `B5` | `208-D59` | `he2021neurips-landmarkrxr` | `@inproceedings` | `published` | `doi` | `missing_doi` | `208-D59-CCF-A-Landmark-RxR：以细粒度对齐监督求解视觉语言导航-Landmark-RxR Solving Vision-and-Language Navigation with Fine-Grained Alignment Supervision.pdf` |
| `B5` | `211-D62` | `ilyevsky2021iros-talk` | `@inproceedings` | `published` | `-` | `crossref_ieee_middle_names_in_family_field_corrected_per_pdf_p1` | `211-D62-CCF-C-言行一致：未知室内环境中的对话驱动导航-Talk the talk and walk the walk Dialogue-driven navigation in unknown indoor environments.pdf` |
| `B5` | `215-D66` | `shrivastava2022acl-visitron` | `@inproceedings` | `published` | `-` | `year_conflict_pdf_vs_online` | `215-D66-未定级-VISITRON：视觉语义对齐的交互式训练物体导航器-VISITRON Visual Semantics-Aligned Interactively Trained Object-Navigator.pdf` |
| `B5` | `220-D71` | `gu2022acl-visionandlanguage` | `@inproceedings` | `published` | `-` | `year_conflict_pdf_vs_online` | `220-D71-CCF-A-视觉语言导航：任务、方法与未来方向综述-Vision-and-Language Navigation A Survey of Tasks, Methods, and Future Directions.pdf` |
| `B5` | `221-D72` | `hahn2023aamas-which` | `@inproceedings` | `published` | `-` | `aamas_2023_extended_abstract_venue_and_publisher_corrected_per_ifaamas_pdf` | `221-D72-CCF-B-“右边”是哪边：揭示视觉语言导航模型的局限-Which way is ‘right' Uncovering limitations of Vision-and-Language Navigation models.pdf` |
| `B5` | `222-D73` | `qiao2025eccv-llm` | `@inproceedings` | `published` | `-` | `cross_year_online_vs_print_used_print_year` | `222-D73-CCF-B-以 LLM 为副驾的粗粒度视觉语言导航-LLM as Copilot for Coarse-grained Vision-and-Language Navigation.pdf` |
| `B5` | `223-D74` | `zhou2025eccv-navgpt2` | `@inproceedings` | `published` | `-` | `cross_year_online_vs_print_used_print_year` | `223-D74-CCF-B-NavGPT-2：释放大视觉语言模型的导航推理能力-NavGPT-2 Unleashing Navigational Reasoning Capability for Large Vision-Language Models.pdf` |
| `B5` | `227-D78` | `zhang2024tmlr-visionandlanguage` | `@article` | `published` | `doi, pages/eid, volume, number` | `tmlr_openreview_journal_no_volume_issue_pages_or_doi; missing_doi; missing_pages_and_eid; missing_volume; missing_number` | `227-D78-未定级-视觉语言导航的今天与明天：基础模型时代的综述-Vision-and-Language Navigation Today and Tomorrow A Survey in the Era of Foundation Models.pdf` |
| `B5` | `229-D80` | `zhang2025rss-uninavid` | `@inproceedings` | `published` | `pages/eid` | `missing_pages_and_eid` | `229-D80-CCF-B-Uni-NaVid：统一具身导航任务的视频式视觉-语言-动作模型-Uni-NaVid A Video-based Vision-Language-Action Model for Unifying Embodied Navigation Tasks.pdf` |
| `B5` | `230-D81` | `gao2026iclr-openfly` | `@inproceedings` | `published` | `doi` | `missing_doi; iclr_2026_title_case_and_authors_fixed_per_pdf_p1` | `230-D81-CCF-A-OpenFly：空中视觉语言导航综合平台-OpenFly A Comprehensive Platform for Aerial Vision-Language Navigation.pdf` |
| `B5` | `232-D83` | `ren2023corl-robots` | `@inproceedings` | `published` | `doi` | `missing_doi` | `232-D83-未定级-会求助的机器人：大语言模型规划器的不确定性对齐-Robots That Ask For Help Uncertainty Alignment for Large Language Model Planners.pdf` |
| `B5` | `235-E03` | `pal2021corl-hierarchical` | `@inproceedings` | `published` | `doi` | `missing_doi` | `235-E03-未定级-学习面向物体目标导航的层次关系-Learning hierarchical relationships for object-goal navigation.pdf` |
| `B5` | `236-E04` | `chaplot2020iclr-explore` | `@inproceedings` | `published` | `doi, pages/eid` | `missing_doi; missing_pages_and_eid` | `236-E04-CCF-A-利用主动神经 SLAM 学习探索-Learning to Explore using Active Neural SLAM.pdf` |
| `B5` | `237-E05` | `wani2020neurips-multion` | `@inproceedings` | `published` | `doi` | `missing_doi` | `237-E05-CCF-A-MultiON：以多物体导航评测语义地图记忆-MultiON Benchmarking Semantic Map Memory using Multi-Object Navigation.pdf` |
| `B5` | `238-E06` | `chaplot2020neurips-object` | `@inproceedings` | `published` | `doi` | `missing_doi` | `238-E06-CCF-A-基于目标导向语义探索的物体目标导航-Object Goal Navigation using Goal-Oriented Semantic Exploration.pdf` |
| `B5` | `239-E07` | `chang2020neurips-semantic` | `@inproceedings` | `published` | `doi` | `missing_doi` | `239-E07-CCF-A-通过观看 YouTube 视频学习语义视觉导航-Semantic Visual Navigation by Watching YouTube Videos.pdf` |
| `B5` | `242-E10` | `kim2021arxiv-sgolam` | `@misc` | `preprint` | `-` | `arxiv_meta_author_typo_donsu_fixed_to_dongsu_per_pdf_p1` | `242-E10-未定级-SGoLAM：面向多物体目标导航的目标定位与建图同步方法-SGoLAM Simultaneous Goal Localization and Mapping for Multi-Object Goal Navigation.pdf` |
| `B5` | `243-E11` | `du2021iclr-vtnet` | `@inproceedings` | `published` | `doi, pages/eid` | `missing_doi; missing_pages_and_eid` | `243-E11-CCF-A-VTNet：面向物体目标导航的视觉 Transformer 网络-VTNet Visual Transformer Network for Object Goal Navigation.pdf` |
| `B6` | `251-E19` | `krantz2023iccv-navigating` | `@inproceedings` | `published` | `-` | `arxiv_title_renamed_for_iccv2023_and_authors_expanded_5_to_10` | `251-E19-未定级-实例特定图像目标导航：训练具身智能体寻找物体实例-Instance-Specific Image Goal Navigation Training Embodied Agents to Find Object Instances.pdf` |
| `B6` | `257-E25` | `majumdar2022neurips-zson` | `@inproceedings` | `published` | `-` | `year_conflict_pdf_vs_online` | `257-E25-CCF-A-ZSON：基于多模态目标嵌入的零样本物体目标导航-ZSON Zero-Shot Object-Goal Navigation using Multimodal Goal Embeddings.pdf` |
| `B6` | `259-E27` | `chen2023rss-how` | `@inproceedings` | `published` | `pages/eid` | `missing_pages_and_eid` | `259-E27-CCF-B-如何不训练你的龙：基于语义前沿的免训练具身物体目标导航-How To Not Train Your Dragon Training-free Embodied Object Goal Navigation with Semantic Frontiers.pdf` |
| `B6` | `262-E30` | `yuan2025icpr-exploring` | `@inproceedings` | `published` | `-` | `cross_year_online_vs_print_used_print_year` | `262-E30-CCF-C-零样本物体目标导航中基础模型前沿选择可靠性探究-Exploring the Reliability of Foundation Model-Based Frontier Selection in Zero-Shot Object Goal Navigation.pdf` |
| `B6` | `265-E33` | `ginting2024rss-seek` | `@inproceedings` | `published` | `pages/eid` | `missing_pages_and_eid` | `265-E33-CCF-B-SEEK：真实世界巡检任务中物体目标导航的语义推理-SEEK Semantic Reasoning for Object Goal Navigation in Real World Inspection Tasks.pdf` |
| `B6` | `271-E39` | `chen2025jos-survey` | `@article` | `published` | `-` | `chinese_paper_doi_10.13328_not_indexed_in_crossref_openalex_404; verified_via_pdf_p1_and_jos_org_cn` | `271-E39-未定级-面向具身人工智能的物体目标导航综述.pdf` |
| `B6` | `275-E43` | `padillacerdio2026rss-openfrontier` | `@inproceedings` | `published` | `pages/eid` | `missing_pages_and_eid` | `275-E43-CCF-B-OpenFrontier：视觉语言落地前沿的通用导航-OpenFrontier General Navigation with Visual-Language Grounded Frontiers.pdf` |
| `B6` | `277-E45` | `ren2024rss-explore` | `@inproceedings` | `published` | `pages/eid` | `missing_pages_and_eid` | `277-E45-CCF-B-探索至确信：具身问答的高效探索-Explore until Confident Efficient Exploration for Embodied Question Answering.pdf` |
| `B6` | `279-E47` | `wang2026corl-cosmo` | `@inproceedings` | `accepted_forthcoming` | `doi, pages/eid` | `accepted_proceedings_forthcoming_no_pages_or_doi; missing_doi; missing_pages_and_eid` | `279-E47-未定级-CoSMO：开放世界安全机器人导航的共形语义建图-CoSMO Conformal Semantic Mapping for Open-World Safe Robot Navigation.pdf` |
| `B6` | `286-F07` | `szot2021neurips-habitat` | `@inproceedings` | `published` | `doi` | `missing_doi` | `286-F07-CCF-A-Habitat 2.0：训练家庭助手整理其居所-Habitat 2.0 Training Home Assistants to Rearrange their Habitat.pdf` |
| `B6` | `287-F08` | `ramakrishnan2021neurips-habitatmatterport` | `@inproceedings` | `published` | `doi, pages/eid` | `missing_doi; missing_pages_and_eid` | `287-F08-CCF-A-Habitat-Matterport 3D 数据集（HM3D）：面向具身 AI 的 1000 个大规模三维环境-Habitat-Matterport 3D Dataset (HM3D) 1000 Large-scale 3D Environments for Embodied AI.pdf` |
| `B6` | `288-F09` | `li2022corl-igibson` | `@inproceedings` | `published` | `doi` | `missing_doi` | `288-F09-未定级-iGibson 2.0：面向机器人学习日常家务的物体中心仿真-iGibson 2.0 Object-Centric Simulation for Robot Learning of Everyday Household Tasks.pdf` |
| `B6` | `289-F10` | `grauman2022cvpr-ego4d` | `@inproceedings` | `published` | `-` | `cvf_authors_preferred_over_crossref_mismatch` | `289-F10-CCF-A-Ego4D：环游世界 3000 小时第一视角视频-Ego4D Around the World in 3,000 Hours of Egocentric Video.pdf` |
| `B6` | `290-F11` | `deitke2022neurips-procthor` | `@inproceedings` | `published` | `-` | `neurips_html_meta_and_crossref_omitted_9th_author_ali_farhadi_and_misspelled_vanderbilt_restored_per_neurips_pdf` | `290-F11-CCF-A-ProcTHOR：利用程序化生成的大规模具身 AI-ProcTHOR Large-Scale Embodied AI Using Procedural Generation.pdf` |
| `B6` | `291-F12` | `yadav2023cvpr-habitatmatterport` | `@inproceedings` | `published` | `-` | `year_conflict_pdf_vs_online` | `291-F12-CCF-A-Habitat-Matterport 3D 语义数据集-Habitat-Matterport 3D Semantics Dataset.pdf` |
| `B6` | `292-F13` | `puig2024iclr-habitat` | `@inproceedings` | `published` | `doi` | `missing_doi` | `292-F13-CCF-A-Habitat 3.0：人类、化身与机器人的共生环境-Habitat 3.0 A Co-Habitat for Humans, Avatars, and Robots.pdf` |
| `B6` | `295-F16` | `ilharco2019neuripsw-general` | `@inproceedings` | `published` | `doi, pages/eid` | `missing_doi; missing_pages_and_eid; workshop_proceedings_no_doi_or_pages` | `295-F16-未定级-基于动态时间规整的指令条件导航通用评测-General Evaluation for Instruction Conditioned Navigation using Dynamic Time Warping.pdf` |

### 5.8 重点特殊条目与排版兼容处理说明

- **`068-B22` (`wang2023tim-multiple`)**: IEEE TIM 2023 文章同时存在 IEEE EID `7505316` 与相对页码 `1--16`，与 CSV hint 存在冲突；已按 IEEE 官方元数据保留 `eid`/`pages`/`note = {Art. no. 7505316}` 并列入待核对清单。
- **`064-B18` (`jin2020ccdc-endtoend`)**: CCDC 2020 论文首页字体编码损坏，作者列表已逐字对照 PDF 首页视觉核验并修正 Crossref 中文姓名顺序。
- **`080-B34` (`lei2026preprints-embodied`)**: 仅在 Preprints.org 公开发布，未经过同行评审；渲染为 `@misc` 并保留 `howpublished = {Preprints.org}` 与 DOI。
- **`083-B37` (`velmurugan2026scirobotics-milliwatt`)**: Science Robotics 2026 文章采用 Article Number `eadz9609` 且无连续页码，已按优先级写入 `eid` 与 `note = {Art. no. eadz9609}`。
- **`227-D78` (`zhang2024tmlr-visionandlanguage`)**: TMLR 期刊官方不分配 `volume`/`number`/`pages`/`doi`，已全部留空未编造并记录于核对清单。
- **`242-E10` (`kim2021arxiv-sgolam`)**: arXiv 元数据存在第一作者拼写错误 `Donsu`，已依据 PDF 首页核正为 `Dongsu`。
- **`271-E39` (`chen2025jos-survey`)**: 中文期刊《软件学报》CNKI DOI `10.13328/j.cnki.jos.007250` 在 Crossref/OpenAlex 返回 404，已依据 PDF 首页与官网页面完成核验。
- **`290-F11` (`deitke2022neurips-procthor`)**: NeurIPS 官方 HTML/Crossref 遗漏第 9 作者 `Ali Farhadi` 及拼写问题，已依据 NeurIPS 官方 PDF 首页补全。
- **`039-A39` (`fan2026aaai-navla2`)**: 标题含行内数学 `NaVLA$^2$`，`bib_renderer.py` 已保留数学模式使引用键生成 `navla2` 且 LaTeX 编译无误。
- **`089-C03` (`morgado2018neurips-selfsupervised`)**: 标题含度数符号 `360°`，已转义为 `$^{\circ}$` 确保 BibTeX/pdflatex 安全编译。
- **`170-D21` (`hong2021cvpr-vlnbert`)**: 标题含 Unicode 符号 `↻` (`VLN↻BERT`)，已使用 e-TeX 兼容宏 `{\ifdefined\circlearrowright$\circlearrowright$\else$\leftrightarrow$\fi}` 处理，无需强制加载 `amssymb` 即可通过 `pdflatex` 编译；引用键折叠为 `vlnbert`。

## 6. 质量红线与交付物校验结论

- **全集覆盖率**: 源目录扫描 PDF `297` 篇，去重后独立文献 `297` 篇，最终 `.bib` 收录 `297` 条，覆盖率 `100%`。
- **引用键合规与唯一性**: `297` 个引用键全部匹配 `^[a-z]+[0-9]{4}[a-z0-9]+-[a-z0-9]+(-[a-z])?$`，无重复键。
- **格式与注释红线**: 全部条目 `title` 均采用双花括号 `{{...}}` 保护大小写；所有 `% [PDF: ...]`、`% [Topics: ...]` 等注释均严格置于 `@type{key,` 上方；`@inproceedings` 在存在 `volume` 时自动抑制 `number` 以消除 BibTeX 0.99e 警告。
- **诚实性红线**: 全部未能从 PDF 原件或官方可验证页面确认的 `doi`、`pages`、`eid`、`volume`、`number` 均保持留空（`null`），零编造字段。
