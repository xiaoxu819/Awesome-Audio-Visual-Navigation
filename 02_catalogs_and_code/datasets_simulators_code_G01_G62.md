# Datasets, Simulators, Acoustic Tools & Benchmarks (G01–G62) / 数据集、仿真平台、声场工具与评测入口总表

> [🏠 Archive Home](../README.md) · [📥 Download CSV](./datasets_simulators_code_G01_G62.csv)

This index provides all **62 verified resource entries (`G01–G62`)** extracted directly from the OOXML hyperlinks of the curated literature catalog (cutoff: `2026-11-25`), covering **73 official entry URLs** across 5 functional groups.

本总表从截至 `2026-11-25` 的基线文献集嵌入式超链接中完整提取全部 **62 项资源入口（`G01–G62`）**，共涵盖 **73 个官方直连地址**，按 5 大功能分组呈现（与 303 篇最终分析集配套的补充材料 `Table S3` `R1–R62` 一一对应）。

## Group Overview / 分组总览

- **G.1 Audio-Visual Navigation Datasets & Benchmarks** / G.1  视听导航数据与评测 — `G01–G20` (**20** entries)
- **G.2 3D Scenes & Simulation Platforms** / G.2  场景与仿真 — `G21–G35` (**15** entries)
- **G.3 Real-World Acoustic Recordings & RIR Corpora** / G.3  录音与声场 — `G36–G47` (**12** entries)
- **G.4 Vision-and-Language & Visual Navigation Baselines** / G.4  语言和视觉基线 — `G48–G57` (**10** entries)
- **G.4b Frontier Differentiable Acoustics, World Models & Real-Robot Calibration (G58–G62)** / G.4b  前沿声场渲染、世界模型与真机校准补遗平台（G58–G62） — `G58–G62` (**5** entries)

## G.1 Audio-Visual Navigation Datasets & Benchmarks / G.1  视听导航数据与评测

| ID | Platform / Resource Name (资源与平台名称) | Core Research Purpose (核心用途) | Access & Licensing Notes (访问方式) | Official Links (官方入口) |
|:---:|---|---|---|---|
| **G01** | **SoundSpaces 视听具身导航门户**<br><sub>SoundSpaces 官方项目门户</sub> | 汇总 AudioGoal、Semantic AudioGoal 任务定义、预计算双耳/Ambisonics RIR 说明及 Matterport3D（85 场景）/Replica（18 场景）资产索引 | 网页公开免登录直连，底层三维网格需分别按场景许可下载 | [SoundSpaces 官方项目门户](https://soundspaces.org/) |
| **G02** | **facebookresearch/sound-spaces**<br><sub>SoundSpaces 1.0/2.0 与 SAVi 官方代码库</sub> | 提供 SoundSpaces 1.0 离散预计算网格、SoundSpaces 2.0 连续空间实时几何声学渲染器及 AV-Nav、AV-WaN、SAVi 训练/评测基线源码 | GitHub 开源直连（注：官方仓库已设为 Public archive 只读归档停止更新，复现须锁定旧版 Habitat-Sim 与 Python/CUDA 依赖） | [SoundSpaces 1.0/2.0 与 SAVi 官方代码库](https://github.com/facebookresearch/sound-spaces) |
| **G03** | **soundspaces-challenge**<br><sub>SoundSpaces Challenge 起步代码库</sub> | 保存历届挑战赛标准任务 YAML 配置、Docker 环境依赖与评测提交脚本，用于对齐历史基准协议 | GitHub 公开只读归档直连 | [SoundSpaces Challenge 起步代码库](https://github.com/facebookresearch/soundspaces-challenge) |
| **G04** | **EvalAI SoundSpaces Challenge 2022（ID 1621）**<br><sub>SoundSpaces 2022 Challenge（EvalAI）</sub> | 查看 2022 届持续发声 AudioGoal（AudioNav）赛道的评测阶段说明与排行榜（注：该赛事不含语义视听导航 SAVN 赛道） | 需启用 JavaScript 的交互式浏览器访问，提交评测需注册 EvalAI 账号 | [SoundSpaces 2022 Challenge（EvalAI）](https://eval.ai/web/challenges/challenge-page/1621) |
| **G05** | **SoundSpaces Challenge 2023 官方说明页**<br><sub>SoundSpaces 2023 挑战赛任务说明</sub> | 查阅 2023 单届挑战赛的任务规则、数据集切分与提交指引（不含 2021/2022 历届正文及排行榜分数） | 网页公开免登录直连 | [SoundSpaces 2023 挑战赛任务说明](https://soundspaces.org/challenge) |
| **G06** | **DAV-Nav（Dynamic Audio-Visual Navigation）**<br><sub>DAV-Nav 移动声源导航基准主页 · GitHub 官方代码</sub> | 提供移动声源轨迹生成、未听声音切分及并发声源/频谱掩码复杂声景（+comp）训练评测代码 | 弗莱堡大学项目页与 GitHub 仓库公开直连，底层依赖 SoundSpaces 1.0 预计算 RIR | [DAV-Nav 移动声源导航基准主页](https://dav-nav.cs.uni-freiburg.de/) · [GitHub 官方代码](https://github.com/robot-learning-freiburg/Dav-Nav) |
| **G07** | **SAVN-CE & MAGNet（CVPR 2026）**<br><sub>SAVN-CE 连续空间语义视听导航仓库</sub> | 基于 SoundSpaces 2.0 提供连续三维空间漫游下的间歇语义声源导航（含初始 [0, 5] s 随机无声窗、干净/干扰双分组）episode 划分、安装说明与 MAGNet 预训练权重 | GitHub 开源直连，Matterport3D 场景网格需另行申请授权 | [SAVN-CE 连续空间语义视听导航仓库](https://github.com/yichenzeng24/SAVN-CE) |
| **G08** | **BeDAViN 数据集与 ENMuS3 模型（AAAI 2025）**<br><sub>BeDAViN 原始声事件音频包（Zenodo） · GitHub ENMuS 代码库</sub> | 多声源与强背景噪声 AVN 研究（完整库含 20 类目标声事件与 4 类背景噪声共 2,258 段音频，Zenodo 公开包提供 135 段自录原始 .wav 与元数据，GitHub 提供 ENMuS 训练与混音导航代码） | Zenodo 与 GitHub 均免登录一键下载 | [BeDAViN 原始声事件音频包（Zenodo）](https://zenodo.org/records/14486235) · [GitHub ENMuS 代码库](https://github.com/ZhanboShiAI/ENMuS) |
| **G09** | **Audio-Visual-Language Maps**<br><sub>AVLMaps 项目页 · GitHub 官方代码</sub> | 构建融合视觉、音频与语言基础模型特征的三维体素地图，支持用声音片段、图像或文本多模态查询地标并消解同义视觉物体歧义 | 项目页与 GitHub 开源直连，附带预建地图示例数据下载脚本 | [AVLMaps 项目页](https://avlmaps.github.io/) · [GitHub 官方代码](https://github.com/avlmaps/AVLMaps) |
| **G10** | **AV-GeN（方法正式名 AFSO）**<br><sub>AV-GeN（AFSO）项目页</sub> | 展示面向未听声音类别泛化的音频特征相似度对比优化与频谱增强方案 | 网页公开直连 | [AV-GeN（AFSO）项目页](https://av-gen.github.io/) |
| **G11** | **Audio-Visual Waypoint Navigation（ICLR 2021）**<br><sub>AV-WaN 动态航路点项目页</sub> | 提供声学记忆图与动态高层航路点规划的论文演示及指向 SoundSpaces 主仓库的实现说明 | 德克萨斯大学奥斯汀分校项目页免登录直连 | [AV-WaN 动态航路点项目页](https://vision.cs.utexas.edu/projects/audio_visual_waypoints/) |
| **G12** | **OmniEcho 与 OmniEchoBench**<br><sub>GitHub OmniEcho 官方仓库 · HuggingFace OmniEchoBench 全量数据</sub> | 评测全模态具身智能体在真实一阶 Ambisonics（FOA）录音下的空间问答（197 场景/2,972 问答）与预录听点虚拟闭环导航（30 真实环境/900 样本） | GitHub 代码与 Hugging Face 全量 208.4 GB 媒体资产（13,890 个 FOA .wav、197 个视频与 60 个 .glb 网格）均已公开直连下载 | [GitHub OmniEcho 官方仓库](https://github.com/PKU-VaLuE-Lab/OmniEcho) · [HuggingFace OmniEchoBench 全量数据](https://huggingface.co/datasets/PKU-VaLuE-Lab/OmniEchoBench) |
| **G13** | **BCNav 方位条件深度连续控制协议（IEEE RO-MAN 2026）**<br><sub>BCNav 论文协议入口（arXiv）</sub> | 参照“带混响噪声 DOA＋深度图 → 10 Hz 8 步速度序列”仿真到真机闭环设计（按进入目标 1 m 范围计到达成功；实机停机机制未单列。下视野最小深度低于 0.2 m 时抑制前进，仍可转向） | arXiv 全文免登录公开阅读（注：论文所印 GitHub 地址 york1to/bcnav 实测返回 404 暂未公开） | [BCNav 论文协议入口（arXiv）](https://arxiv.org/abs/2609.37084) |
| **G14** | **RAO-Nav（NeurIPS 2026）**<br><sub>RAO-Nav 官方代码库</sub> | 全模态大语言模型（Qwen2.5-Omni / Baichuan-Omni）零样本语义视听导航推理、潜空间历史帧检索（LNR）与定位专家权重配置 | GitHub 仓库公开免登录直连 | [RAO-Nav 官方代码库](https://github.com/rikeilong/OmniAV_Nav) |
| **G15** | **Long-Horizon Audio-Visual-Language Navigation（LH-AVLN）**<br><sub>LH-AVLN 预印本任务协议页</sub> | 查阅 2–4 目标有序/无序导航（类别、语言、图像三种目标模态，共 156,550 实例）任务定义及 PAG-Nav / MAV-Nav 基线协议 | arXiv 免登录访问（注：数据集与官方代码暂未开源） | [LH-AVLN 预印本任务协议页](https://arxiv.org/abs/2607.03920) |
| **G16** | **AVLEN 视听语言求助导航（NeurIPS 2022）**<br><sub>AVLEN 补充数据存档（Zenodo） · GitHub AVLEN 代码</sub> | 提供分层强化学习主动求助策略训练/测试源码及预训练权重与辅助指令数据 | Zenodo 与 MERL GitHub 仓库均公开免登录下载 | [AVLEN 补充数据存档（Zenodo）](https://zenodo.org/records/7871765) · [GitHub AVLEN 代码](https://github.com/merlresearch/avlen) |
| **G17** | **Frequency-Adaptive Sim2Real AVN（IROS 2024）**<br><sub>SoundSpaces 频带自适应 Sim2Real 项目页</sub> | 查看仿真与真实房间频带声场域差分析及轮式真机实验演示视频 | 网页公开直连（注：页面源码中代码与数据按钮尚未开放下载） | [SoundSpaces 频带自适应 Sim2Real 项目页](https://vision.cs.utexas.edu/projects/sim2real/) |
| **G18** | **Move2Hear（ICCV 2021）**<br><sub>Move2Hear 主动视听分离项目页</sub> | 主动移动改变听音位姿以分离混合声源的仿真任务与基线，可作“为听清而移动”的主动感知对照 | 项目页公开直连，代码集成于 SoundSpaces 生态 | [Move2Hear 主动视听分离项目页](https://vision.cs.utexas.edu/projects/move2hear/) |
| **G19** | **SAVVY 与 SAVVY-Bench（NeurIPS 2025）**<br><sub>SAVVY 视听空间推理基准页</sub> | 基于第一视角穿戴式多通道录音与视频评测动态三维空间关系问答与轨迹映射（感知推理层基准，不含机器人闭环运动控制） | 项目主页公开直连并提供数据与代码跳转 | [SAVVY 视听空间推理基准页](https://zijuncui.com/SAVVY/) |
| **G20** | **ANAVI（CoRL 2024 / PMLR 2025）**<br><sub>ANAVI 机器人自噪干扰感知导航页</sub> | 预测轮式与四足机器人自身运动噪声在室内传播后对人类位置的响度干扰并规划安静路径 | 项目页公开直连并提供配套声学代价模型代码 | [ANAVI 机器人自噪干扰感知导航页](https://anavi-corl24.github.io/) |

## G.2 3D Scenes & Simulation Platforms / G.2  场景与仿真

| ID | Platform / Resource Name (资源与平台名称) | Core Research Purpose (核心用途) | Access & Licensing Notes (访问方式) | Official Links (官方入口) |
|:---:|---|---|---|---|
| **G21** | **Habitat-Sim**<br><sub>Habitat-Sim 三维高性能仿真引擎</sub> | 提供高速 RGB-D/语义渲染、刚体物理及连续导航网格（NavMesh）底层C++/Python引擎，内嵌 SoundSpaces 2.0 RLRAudioPropagation 声学模块 | GitHub 公开访问（注：官方仓库已只读归档，编译或 Conda 安装须严格匹配 SoundSpaces 对应版本） | [Habitat-Sim 三维高性能仿真引擎](https://github.com/facebookresearch/habitat-sim) |
| **G22** | **Habitat-Lab**<br><sub>Habitat-Lab 具身任务与训练框架</sub> | 定义 PointNav、ObjectNav、Rearrangement 等标准任务循环、DD-PPO 分布式强化学习与 SR/SPL 度量计算 | GitHub 开源直连（注：官方公告自 v0.3.4 起停止维护更新，复现历史基线须锁定对应版本号） | [Habitat-Lab 具身任务与训练框架](https://github.com/facebookresearch/habitat-lab) |
| **G23** | **Matterport3D（MP3D，3DV 2017）**<br><sub>Matterport3D 真实建筑扫描数据集</sub> | 90 栋建筑真实 RGB-D 全景与三维重建网格（R2R 使用全集 90 栋，SoundSpaces 使用 85 栋），为室内 AVN 与 VLN 最核心场景底座 | 项目页公开，下载三维网格须在线填写并签署学术使用协议后等待官方审批发放下载脚本（通常需 3–14 天） | [Matterport3D 真实建筑扫描数据集](https://niessner.github.io/Matterport/) |
| **G24** | **Replica Dataset**<br><sub>Replica 高保真室内重建数据集</sub> | 18 个高精度无破损室内三维网格场景（含精细语义与镜面/玻璃材质标注），是 SoundSpaces 1.0/2.0 快速实验与非视距声学仿真的首选轻量场景集 | GitHub 开源脚本免人工审批直接下载 | [Replica 高保真室内重建数据集](https://github.com/facebookresearch/Replica-Dataset) |
| **G25** | **HM3D（1,000 栋建筑扫描）与 HM3D-Semantics（216 场景密集实例语义标注）**<br><sub>Habitat-Matterport3D（HM3D）几何场景 · HM3D Semantics 语义标注专页</sub> | 大规模跨场景泛化训练、开放词汇 ObjectNav、BCNav 与长程视听语言导航场景底座 | 通过 Matterport 关联账号在 Hugging Face / AI Habitat 在线同意非商业研究条款后用 habitat-sim CLI 下载 | [Habitat-Matterport3D（HM3D）几何场景](https://aihabitat.org/datasets/hm3d/) · [HM3D Semantics 语义标注专页](https://aihabitat.org/datasets/hm3d-semantics/) |
| **G26** | **Habitat Synthetic Scenes Dataset（CVPR 2024）**<br><sub>HSSD-200 合成室内场景集</sub> | 200 个艺术家设计的高质量无破损室内合成场景与 1.8 万个独立三维物体资产，适合无扫描孔洞伪影的声学反射、可交互门窗与移动操作实验 | 项目页与 Hugging Face 开源许可直接下载 | [HSSD-200 合成室内场景集](https://3dlg-hcvc.github.io/hssd/) |
| **G27** | **HM3D-OVON（IROS 2024）**<br><sub>HM3D-OVON 开放词汇物体导航仓库</sub> | 将闭集 6 类 ObjectNav 扩展至数百个自由文本开放词汇物体类别并划分已见/同义/未见三级评测集，适合做无声音语义导航对照 | GitHub 开源仓库免登录直连（原个人域名 naoki.io/ovon 已 404 下线） | [HM3D-OVON 开放词汇物体导航仓库](https://github.com/naokiyokoyama/ovon) |
| **G28** | **AI2-THOR（AllenAI）**<br><sub>AI2-THOR 可交互室内模拟器</sub> | 基于 Unity3D 的高精度可交互家庭环境仿真，支持开关门窗、家电状态切换与机械臂抓取交互 | pip 一键安装与官网开源直连 | [AI2-THOR 可交互室内模拟器](https://ai2thor.allenai.org/) |
| **G29** | **RoboTHOR（CVPR 2020）**<br><sub>RoboTHOR 仿真—真机配对平台</sub> | 提供虚拟场景与真实物理模块化公寓一比一配对的导航基准，用于受控量化 Sim2Real 迁移落差 | 官网与 Python SDK 开源直连 | [RoboTHOR 仿真—真机配对平台](https://ai2thor.allenai.org/robothor/) |
| **G30** | **iGibson 2.0（Stanford SVL）**<br><sub>iGibson 交互式机器人仿真平台</sub> | 支持物体温度、湿度、开关等逻辑状态及连续动力学碰撞的家政任务仿真 | 斯坦福项目官网与 GitHub 开源直连 | [iGibson 交互式机器人仿真平台](https://svl.stanford.edu/igibson/) |
| **G31** | **ProcTHOR（NeurIPS 2022）**<br><sub>ProcTHOR 程序化大规模场景生成器</sub> | 程序化无限生成多房间布局、家具配置与光照材质组合（ProcTHOR-10K），用于大规模训练场景泛化 | 官网与 GitHub 免费开源直连 | [ProcTHOR 程序化大规模场景生成器](https://procthor.allenai.org/) |
| **G32** | **Pyroomacoustics（EPFL LCAV）**<br><sub>pyroomacoustics 房间声学与阵列工具包</sub> | 基于镜像源法（ISM）与射线追踪快速生成多边形房间多通道 RIR，内置 SRP-PHAT、MUSIC、MVDR 等经典阵列测角与波束形成算法 | GitHub 开源与 PyPI（pip install pyroomacoustics）免许可直装 | [pyroomacoustics 房间声学与阵列工具包](https://github.com/LCAV/pyroomacoustics) |
| **G33** | **gpuRIR**<br><sub>gpuRIR GPU 加速房间脉冲响应库</sub> | 利用 CUDA 并行加速大规模镜像源法 RIR 合成与动态移动声源轨迹卷积增强 | GitHub LGPLv3 开源直连 | [gpuRIR GPU 加速房间脉冲响应库](https://github.com/DavidDiazGuerra/gpuRIR) |
| **G34** | **HARK（Honda Research Institute / 东京工业大学）**<br><sub>HARK 机器人听觉开源中间件</sub> | 面向真实移动机器人的实时多通道声源定位（MUSIC/GEVD）、盲源分离（GHDSS）与 ROS/ROS 2 音频流接入中间件 | 官网提供 Ubuntu deb 安装包、源码与硬件传递函数标定工具免登录下载 | [HARK 机器人听觉开源中间件](https://www.hark.jp/) |
| **G35** | **Habitat Challenge 门户**<br><sub>AI Habitat 竞赛入口</sub> | 查阅 Habitat 系列赛事文档与评测标准（注：根链接默认自动跳转至最新 HomeRobot OVMM 赛页，需从页面顶部年份导航栏切换 2019–2023 历届导航赛道） | 网页公开直连 | [AI Habitat 竞赛入口](https://aihabitat.org/challenge/) |

## G.3 Real-World Acoustic Recordings & RIR Corpora / G.3  录音与声场

| ID | Platform / Resource Name (资源与平台名称) | Core Research Purpose (核心用途) | Access & Licensing Notes (访问方式) | Official Links (官方入口) |
|:---:|---|---|---|---|
| **G36** | **Real Acoustic Fields（CVPR 2024）**<br><sub>Real Acoustic Fields（RAF）实测声场库</sub> | 真实房间内高密度机械臂自动采集的成对多视角 RGB 图像、三维网格与六自由度实测 RIR 数据集，用于神经/高斯声场重建与 Sim2Real 声传播校验 | GitHub 开源直连并提供全量数据下载脚本 | [Real Acoustic Fields（RAF）实测声场库](https://github.com/facebookresearch/real-acoustic-fields) |
| **G37** | **dEchorate（EURASIP 2021）**<br><sub>dEchorate 早期反射标定声场库</sub> | 混响暗室内精确标定墙面反射板开闭组合的多通道实测 RIR，附带真实声源与一阶镜像虚源三维坐标标注，适合非视距与镜面反射解耦验证 | GitHub 与 Zenodo 免登录公开下载 | [dEchorate 早期反射标定声场库](https://github.com/Chutlhu/dEchorate) |
| **G38** | **MeshRIR（WASPAA 2021）**<br><sub>MeshRIR 高密度网格实测脉冲响应库</sub> | 三维立方体与二维平面高密度规则网格（数千测点）实测 RIR，用于评估声场空间插值、波场合成与相位一致性 | 项目主页公开直连下载（CC BY 4.0） | [MeshRIR 高密度网格实测脉冲响应库](https://sh01k.github.io/MeshRIR/) |
| **G39** | **BUT ReverbDB（布尔诺理工大学）**<br><sub>BUT Speech@FIT ReverbDB 真实混响库</sub> | 9 类真实办公/会议/走廊房间的多麦克风实测 RIR、真实环境稳态/非稳态背景噪声与重放语音，用于评估跨房间混响退化 | 官网免审批开放下载 | [BUT Speech@FIT ReverbDB 真实混响库](https://speech.fit.vut.cz/software/but-speech-fit-reverb-database) |
| **G40** | **IEEE-AASP LOCATA Corpus**<br><sub>LOCATA 真实多阵列声源定位与跟踪语料</sub> | 配备光学动捕毫米级真值的真实室内单/多说话人、静态/移动声源与移动机器人（Nao 头阵、DICIT 阵、Eigenmike、助听器）实录语料，作为听觉定位跟踪金标准 | 项目页链接至 Zenodo 免登录公开下载（CC BY 4.0） | [LOCATA 真实多阵列声源定位与跟踪语料](https://www.locata.lms.tf.fau.de/corpus/) |
| **G41** | **DCASE 2023 Task 3（真实空间声景声事件定位与检测）**<br><sub>DCASE 2023 SELD（Task 3）评测任务页</sub> | 基于 STARSS23 定义多类重叠声事件联合检测与方位误差评测（注：该链接仅对应 2023 单届协议，2024 年新增三维距离估计 RDE 指标需切换对应年份页，且感知得分不等价于导航成功率） | 网页公开直连 | [DCASE 2023 SELD（Task 3）评测任务页](https://dcase.community/challenge2023/task-sound-event-localization-and-detection-evaluated-in-real-spatial-sound-scenes) |
| **G42** | **Google AudioSet**<br><sub>AudioSet 大规模声音事件本体与索引</sub> | 涵盖 632 个层级化声音事件类别的 200 万条 10 秒片段时间戳标注，是 SAVi、SAVN-CE、BAT 构建目标声与干扰声类别池的上游源 | 官网公开 CSV 标注与特征下载（原始 YouTube 音频受视频下架影响需用 yt-dlp 抓取或复用衍生清洗包） | [AudioSet 大规模声音事件本体与索引](https://research.google.com/audioset/) |
| **G43** | **Freesound Dataset 50K（IEEE/ACM TASLP 2022）**<br><sub>FSD50K 开放人类标注声音事件集</sub> | 51,197 段覆盖 AudioSet 200 个类别的人工标注开放音频，适合构造可复现的未听声音与多源混音负样本（数据集合按 CC BY 4.0 分发，单条音频沿用各自 Freesound 许可，含 CC-BY-NC 与 CC Sampling+；复用或再分发前须逐条核验单剪辑许可） | Zenodo 开放获取一键直下（集合许可 CC BY 4.0；单条音频适用各自 Freesound 许可，含 CC-BY-NC 与 CC Sampling+，复用或再分发前须逐条核验），链接永久固定 | [FSD50K 开放人类标注声音事件集](https://zenodo.org/records/4060432) |
| **G44** | **Dataset for Environmental Sound Classification（ESC-50）**<br><sub>ESC-50 环境声分类基准仓库</sub> | 50 类常见室内外环境声（2,000 段 5 秒干净切片），常用于小样本跨声类泛化与预训练探针测试 | GitHub 仓库内直接托管全量 .wav 文件免登录下载 | [ESC-50 环境声分类基准仓库](https://github.com/karolpiczak/ESC-50) |
| **G45** | **Ego4D（CVPR 2022）**<br><sub>Ego4D 第一视角日常交互大规模数据集</sub> | 超 3,670 小时真实世界第一视角穿戴式视听视频（含视听对话说话人定位 AVD 基准），用于移动观察者自我中心视听对齐预训练 | 官网在线签署学术许可协议后通过 AWS CLI 工具按需分块下载 | [Ego4D 第一视角日常交互大规模数据集](https://ego4d-data.org/) |
| **G46** | **Apple Spatial LibriSpeech（Interspeech 2023）**<br><sub>Spatial LibriSpeech 合成空间语音库</sub> | 超 650 小时带声源方位、距离、DRR 与 T30 标注的合成空间语音，适合预训练三维空间音频编码器 | GitHub 公开元数据与说明（注：公开下载目前仅提供 4 通道一阶 Ambisonics FOA 版本，19 通道原始阵列音频尚未开放托管） | [Spatial LibriSpeech 合成空间语音库](https://github.com/apple-aiml-research/ml-spatial-librispeech) |
| **G47** | **Audio-Visual Quadcopter Dataset（QMUL，IROS 2019）**<br><sub>AVQ 四旋翼强自噪视听数据集</sub> | 固定在地面三脚架上的四旋翼在不同螺旋桨转速强电机自噪下录制的室外移动说话人视听数据，用于强机载自噪下的声增强与定位测试 | 伦敦玛丽女王大学项目页免登录公开下载 | [AVQ 四旋翼强自噪视听数据集](https://cis.eecs.qmul.ac.uk/projects/avq/) |

## G.4 Vision-and-Language & Visual Navigation Baselines / G.4  语言和视觉基线

| ID | Platform / Resource Name (资源与平台名称) | Core Research Purpose (核心用途) | Access & Licensing Notes (访问方式) | Official Links (官方入口) |
|:---:|---|---|---|---|
| **G48** | **Room-to-Room（R2R）& Matterport3DSimulator（CVPR 2018）**<br><sub>R2R 与 Matterport3D Simulator 官方仓库</sub> | 提供 90 栋建筑离散全景视点连通图与 21,567 条人工自然语言路线指令，为离散 VLN 奠基基准 | GitHub 开源直连（R2R 指令 JSON 直接公开，全景图像需 Matterport3D 授权） | [R2R 与 Matterport3D Simulator 官方仓库](https://github.com/peteanderson80/Matterport3DSimulator) |
| **G49** | **Room-Across-Room（EMNLP 2020）**<br><sub>RxR 多语言密集时空对齐导航数据集</sub> | 12.6 万条英语、印地语、泰卢固语长指令及逐词视线/位姿密集时间戳对齐轨迹 | GitHub 公开免登录下载（注：因说话人声纹隐私保护，公开包仅含转写文本与时间对齐位姿，不含原始语音波形文件） | [RxR 多语言密集时空对齐导航数据集](https://github.com/google-research-datasets/RxR) |
| **G50** | **RxR-CE Leaderboard**<br><sub>RxR Habitat 竞赛页 · GitHub VLN-CE RxR 说明</sub> | 参考连续空间多语言指令跟随评测协议与历史基线成绩 | Google 竞赛页依赖前端动态脚本渲染且自动评测通道受限，数据准备与本地评测建议通过右侧 VLN-CE GitHub 仓库获取 | [RxR Habitat 竞赛页](https://ai.google.com/research/rxr/habitat?active_tab=leaderboard) · [GitHub VLN-CE RxR 说明](https://github.com/jacobkrantz/VLN-CE) |
| **G51** | **Vision-and-Language Navigation in Continuous Environments（ECCV 2020）**<br><sub>VLN-CE 连续空间视觉语言导航仓库</sub> | 将 R2R/RxR 图节点跳跃任务映射至 Habitat 连续三维网格与四种离散底层动作（前进 0.25 m、左右转 15°、Stop），直接构成 SAVN-CE 动作协议前身 | GitHub MIT 开源直连 | [VLN-CE 连续空间视觉语言导航仓库](https://github.com/jacobkrantz/VLN-CE) |
| **G52** | **Cooperative Vision-and-Dialog Navigation（CoRL 2019）**<br><sub>CVDN 视觉对话导航官网</sub> | 包含 2,050 段人机双向问答导航对话，为 AVLEN 与 CAVEN 受预算约束主动提问机制提供任务原型 | 官网与关联 GitHub 仓库免登录公开下载 | [CVDN 视觉对话导航官网](https://cvdn.dev/) |
| **G53** | **REVERIE（CVPR 2020）**<br><sub>REVERIE 远程具身视觉指称导航仓库</sub> | 以高层精简指令引导智能体跨房间导航并最终在视野中框选定位目标物体实例，是 LH-AVLN“导航到达＋实例级视觉验收”的直接参照 | GitHub 公开下载标注与评测脚本 | [REVERIE 远程具身视觉指称导航仓库](https://github.com/YuankaiQi/REVERIE) |
| **G54** | **Room-for-Room（R4R）与 Coverage weighted by Length Score（CLS）**<br><sub>GitHub R4R 数据生成与 CLS 指标源码 · ACL 2019 论文页</sub> | 拼接长折返路线检验智能体路径忠实度而非仅看终点直线距离 | Google Research GitHub 开源代码与 ACL Anthology 免费全文直连 | [GitHub R4R 数据生成与 CLS 指标源码](https://github.com/google-research/google-research/tree/master/r4r) · [ACL 2019 论文页](https://aclanthology.org/P19-1181/) |
| **G55** | **Habitat Challenge 2023 官方赛页**<br><sub>Habitat Navigation Challenge 2023（ObjectNav 与实例级 ImageNav）</sub> | 包含 HM3D 开放语义 ObjectNav 与带相机内参变化的实例级 InstanceImageNav 双赛道完整物理半径、视角朝向与 Stop 验收细则 | 网页公开免登录直连 | [Habitat Navigation Challenge 2023（ObjectNav 与实例级 ImageNav）](https://aihabitat.org/challenge/2023/) |
| **G56** | **X-Nav Technical Report（2026-11）**<br><sub>X-Nav 双足人形机器人跨室内外长程导航报告</sub> | 参考双足人形机器人在步态摆动相机抖动、楼梯斜坡与跨室内外长程指令下的分层控制接口与安全约束 | arXiv 全文免登录直连 | [X-Nav 双足人形机器人跨室内外长程导航报告](https://arxiv.org/abs/2611.17598) |
| **G57** | **Visual Language Maps（ICRA 2023）**<br><sub>VLMaps 视觉语言三维地图主页</sub> | 将开放词汇视觉语言特征融入三维几何重建构建无声音语义地图，与 AVLMaps 配对消融可严格隔离空间音频线索消解目标歧义的净增益 | 项目主页与关联 GitHub 代码公开直连 | [VLMaps 视觉语言三维地图主页](https://vlmaps.github.io/) |

## G.4b Frontier Differentiable Acoustics, World Models & Real-Robot Calibration (G58–G62) / G.4b  前沿声场渲染、世界模型与真机校准补遗平台（G58–G62）

| ID | Platform / Resource Name (资源与平台名称) | Core Research Purpose (核心用途) | Access & Licensing Notes (访问方式) | Official Links (官方入口) |
|:---:|---|---|---|---|
| **G58** | **AcoustiX（NeurIPS 2024 Spotlight [C59] 配套平台）**<br><sub>AcoustiX（Sionna-AcoustiX）频域射线声学仿真平台</sub> | 基于可微电磁射线追踪引擎 Sionna 改造的高精度室内脉冲响应（RIR）仿真平台，支持自定义三维网格场景、多径相位传播与神经脉冲响应场训练，可作 SoundSpaces 2.0 的独立声学物理对照 | 宾夕法尼亚大学 GitHub 仓库免费开源直连 | [AcoustiX（Sionna-AcoustiX）频域射线声学仿真平台](https://github.com/penn-waves-lab/AcoustiX) |
| **G59** | **AudioWorldSim（IMPA VISGRAF，[C61] 配套平台）**<br><sub>AudioWorldSim 世界模型双耳数据生成框架</sub> | 修复 SoundSpaces 2.0 连续运动步间音频拼接喀哒伪影与损坏示例脚本，自动化随机漫游轨迹并批量导出对齐每步动作的 STFT/Mel 双耳频谱数据，专供视听世界模型训练 | GitHub 仓库免费开源直连，自带单场景免审批开箱体验脚本 | [AudioWorldSim 世界模型双耳数据生成框架](https://github.com/Luizerko/AudioWorldSim) |
| **G60** | **Audio-Visual Differentiable Room Acoustic Rendering（ICCV 2025 Oral [C21]）**<br><sub>AV-DAR 可微房间声学渲染代码库 · 项目演示页</sub> | 结合多视角图像材质特征与可微声束追踪（beam tracing）端到端反演墙面反射特性并渲染高保真 RIR，支撑非视距镜面反射反演研究（N1） | GitHub 开源代码与预训练检查点免登录直连 | [AV-DAR 可微房间声学渲染代码库](https://github.com/HuMathe/av-dar) · [项目演示页](https://humathe.github.io/avdar/) |
| **G61** | **Stanford Explore-EQA（RSS 2024 [E45]）与 KnowNo（CoRL 2023 [D83]）**<br><sub>Explore-EQA 保形探索停止仓库 · KnowNo 不确定性求助主页</sub> | 提供多步序列保形预测校准置信度以决定“何时停止探索”及“何时最小化提问求助”的完整参考代码与 HM3D-EQA 数据集，支撑综述 P0/N2/N5 实现 | GitHub 与项目页公开免登录直连 | [Explore-EQA 保形探索停止仓库](https://github.com/Stanford-ILIAD/explore-eqa) · [KnowNo 不确定性求助主页](https://robot-help.github.io/) |
| **G62** | **东京大学足式机器人开集自噪分离（[B38]）与南科大麦克风—激光—里程计在线主动外参标定工具包（[B40]）**<br><sub>EgoNoiseSeparation 足式自噪分离仓库 · Multisensor-Calibration 阵列主动外参标定库</sub> | 解决实体四足/双足机器人踏地冲击自噪剥离（含 Hugging Face Transfer-DiT 权重）与多传感器空间外参/异步时钟差在线标定，直接支撑 P3 与 N3 真机部署 | 两座 GitHub 仓库均公开免登录直连 | [EgoNoiseSeparation 足式自噪分离仓库](https://github.com/kokieto/EgoNoiseSeparation) · [Multisensor-Calibration 阵列主动外参标定库](https://github.com/AISLAB-sustech/Multisensor-Calibration) |
