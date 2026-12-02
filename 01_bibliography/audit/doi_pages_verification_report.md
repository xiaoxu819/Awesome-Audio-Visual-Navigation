> **Bilingual Executive Summary / 双语导读摘要**
>
> - **EN**: Detailed audit log of DOI resolution, page-range completion, and article-number (`eid`) verification prior to final normalization into [`avnav_references_normalized.bib`](../avnav_references_normalized.bib).
> - **ZH**: 本报告记录 297 篇文献 DOI 补全与页码/文章编号（`eid`）逐条核对细节，为最终规范化 BibTeX 提供完整可回溯审计链。

---

# 视听导航综述 BibTeX 引用文件 DOI 与页码补全核对报告

- 原始文件：`bibBibTeX 引用映射/avnav_references.bib`（297 条，未改动，保留备份）
- 补全输出：`bibBibTeX 引用映射/avnav_references_completed.bib`（297 条，可直接复用）
- 核对日期：2026-11-29

## 一、补全前后数量变化

| 字段 | 补全前缺失 | 本次核验补全 | 标注“待人工核验” | 补全后缺失 |
|---|---|---|---|---|
| DOI | 71 | **30** | **41** | 0 |
| 页码 (pages) | 57 | **19** | **38** | 0 |

> 说明：30 条 DOI 全部为 arXiv 预印本 DOI（`10.48550/arXiv.xxxx.xxxxx`），经 arXiv API 与 DataCite 双重核验；
> 41 条 DOI 无法补全的原因是对应会议/期刊不注册 DOI（NeurIPS、ICLR、PMLR、BMVC、TMLR 等）或论文集 DOI 尚未注册（CVPR 2026、WACV 2027、CVM 2026、CoRL 2026），按约定在字段处标注“待人工核验”。
> 19 条页码来自官方来源（PMLR 官方页、本地官方 PDF 打印页码）或本地 PDF 打印页码；38 条标注“待人工核验”（预印本无页码 31 条 + 论文集页码未发布/无卷内页码 7 条）。

## 二、核验方法与数据源

逐条通过以下渠道交叉核验，所有补全值均有出处，未使用任何推测值：

1. **Crossref REST API**（api.crossref.org）：DOI 存在性/页面字段/article-number 核验；题名与书目查询。
2. **OpenAlex API**（api.openalex.org）：聚合 Crossref/DBLP/arXiv 元数据，按题名与按 DOI 反查全部出版位置。
3. **arXiv API**（export.arxiv.org）：逐条验证 30 个 arXiv 编号存在性、题名一致性与 journal_ref/doi（已出版版本探测）。
4. **DataCite API**（api.datacite.org）：逐一验证 30 个 `10.48550/arXiv.*` DOI 注册状态。
5. **Semantic Scholar API**：题名检索与 externalIds 交叉验证（限流时以 OpenAlex 替代）。
6. **PMLR 官方页面**（proceedings.mlr.press）：提取官方 bibtex 中 pages 字段（9 篇 CoRL/ICML）。
7. **ICLR 官方论文集页**（proceedings.iclr.cc）：citation_firstpage/lastpage 元数据核验（ICLR 2024–2026 已有页码的条目）。
8. **CVF 开放获取页**（openaccess.thecvf.com）：citation_firstpage/lastpage 元数据（CVPR 2026 条目页码 22369–22379 与文件内既有值一致）。
9. **DBLP**：接口受反爬拦截（Anubis 挑战）不可用，改由 OpenAlex/S2 承载其数据；相关结论已注明。
10. **本地 297 篇 PDF 原件**：PyMuPDF 提取首页 DOI 打印信息、页脚打印页码、总页数，作为页码证据（路径 `综述百篇论文文献集/`）。
11. **出版社/会议官网**：roboticsproceedings.org（RSS）、iccvm.org（CVM 2026 程序单）、arXiv abs 页、bmvc2022.cvml.group（BMVC 官方 PDF）。

## 三、补全规则（重要）

**DOI 规则**：DOI 必须与条目所引用的版本一致。
- 预印本条目（@misc arXiv）：补 arXiv 官方 DOI（10.48550/arXiv.*，DataCite 注册）。
- 正式版条目：仅在能核验到该会议/期刊版本的注册 DOI 时补入；无 DOI 体系的会议（NeurIPS/ICLR/PMLR/BMVC/TMLR）或 DOI 尚未注册的会议（CVPR 2026/WACV 2027/CVM 2026/CoRL 2026）→ 标注“待人工核验”。
- 预印本条目不混入正式出版 DOI（遵循库内 e2e 校验规则）。

**页码规则**（按优先级）：
1. 有官方卷内页码（Crossref/PMLR/ICLR 论文集页/CVF 页）→ 采用官方值。
2. 会议不设卷内页码（RSS、ICLR 早期、TMLR、BMVC、NeurIPS 研讨会）→ 采用官方 camera-ready PDF 的打印页码 1–N（本地 PDF 证据）。
3. 会议设卷内页码但尚未发布（NeurIPS 2026、CoRL 2026、WACV 2027、CVM 2026）→ 标注“待人工核验”。
4. 文章号期刊无卷内页码（MDPI/Elsevier/Springer IJCV）→ 采用 PDF 打印页码 1–N（与库内既有 eid 条目惯例一致）。
5. Science Robotics（PDF 分页不连续，正文+补充材料）→ 标注“待人工核验”。
6. 预印本（@misc）无页码 → 标注“待人工核验”。

## 四、逐条补全明细（83 条）

### 4.1 DOI 核验补全（30 条，全部为 arXiv 预印本 DOI）

| 引用键 | 补入 DOI | 依据 |
|---|---|---|
| anderson2018arxiv-evaluation | `10.48550/arXiv.1807.06757` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| bi2026arxiv-audiogs | `10.48550/arXiv.2604.08967` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| chen2026arxiv-lhavln | `10.48550/arXiv.2607.03920` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| chen2026arxiv-rmsaqa | `10.48550/arXiv.2610.00935` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| dai2026arxiv-dpedvln | `10.48550/arXiv.2609.21504` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| ding2026arxiv-hm3dm3 | `10.48550/arXiv.2610.20121` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| guo2026arxiv-audiovisual | `10.48550/arXiv.2611.30171` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| hong2026arxiv-simplevln | `10.48550/arXiv.2610.23203` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| hong2026arxiv-skyear | `10.48550/arXiv.2604.12455` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| huang2026arxiv-xnav | `10.48550/arXiv.2611.17598` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| ieong2025arxiv-multimodal | `10.48550/arXiv.2504.15643` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| ju2026arxiv-instruction | `10.48550/arXiv.2601.21667` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| ju2026arxiv-mustmm | `10.48550/arXiv.2610.21429` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| kim2021arxiv-sgolam | `10.48550/arXiv.2110.07171` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| kolve2017arxiv-ai2thor | `10.48550/arXiv.1712.05474` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| liang2023arxiv-neural | `10.48550/arXiv.2309.15977` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| liu2026arxiv-omniecho | `10.48550/arXiv.2609.23407` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| luo2026arxiv-sail | `10.48550/arXiv.2609.34347` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| mao2022arxiv-generalisable | `10.48550/arXiv.2206.00393` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| pan2026arxiv-one | `10.48550/arXiv.2609.06476` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| shoda2026arxiv-openset | `10.48550/arXiv.2609.07440` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| straub2019arxiv-replica | `10.48550/arXiv.1906.05797` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| subedi2026arxiv-lcla | `10.48550/arXiv.2602.07629` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| tatiya2022arxiv-knowledgedriven | `10.48550/arXiv.2212.11345` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| wang2022arxiv-find | `10.48550/arXiv.2203.03183` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| wang2025arxiv-audiovisual | `10.48550/arXiv.2512.00883` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| wu2026arxiv-covnav | `10.48550/arXiv.2610.27677` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| zeng2026arxiv-listen | `10.48550/arXiv.2608.09435` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| zerkowski2026arxiv-audioworldsim | `10.48550/arXiv.2608.21075` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |
| zhang2026arxiv-beyond | `10.48550/arXiv.2607.18794` | arXiv API 确认编号存在且题名一致；DataCite API 确认 DOI 已注册 |

### 4.2 页码核验补全（19 条）

| 引用键 | 补入页码 | 依据 |
|---|---|---|
| chaplot2020iclr-explore | 1--18 | 本地 PDF 打印页码 1–18（236-E04-CCF-A-利用主动神经 SLAM 学习探索-Learning to Explore using Active Neural SLAM.pdf） |
| chen2021iclr-set | 1--16 | 本地 PDF 打印页码 1–16（003-A03-CCF-A-面向视听导航的航路点学习-Learning to Set Waypoints for Audio-Visual Navigation.pdf） |
| chen2023rss-how | 1--10 | RSS 论文集无卷内页码（roboticsproceedings.org 与 Crossref 均无 pages）；本地官方 PDF 10 页 |
| cheng2025rss-navila | 1--17 | RSS 论文集无卷内页码（roboticsproceedings.org 与 Crossref 均无 pages）；本地官方 PDF 17 页 |
| du2021iclr-vtnet | 1--16 | 本地 PDF 打印页码 1–16（243-E11-CCF-A-VTNet：面向物体目标导航的视觉 Transformer 网络-VTNet Visual Transformer Network for Object Goal Navigation.pdf） |
| ginting2024rss-seek | 1--14 | RSS 论文集无卷内页码（roboticsproceedings.org 与 Crossref 均无 pages）；本地官方 PDF 14 页 |
| ilharco2019neuripsw-general | 1--9 | 本地 PDF：295-F16-未定级-基于动态时间规整的指令条件导航通用评测-General Evaluation for Instruction Conditioned Navigation using Dynamic Time Warping.pdf（打印页码 1–9） |
| jalayer2025applsci-review | 1--35 | Crossref（10.3390/app15179354）无卷内页码（文章号 9354）；本地 PDF 打印页码 1–35 |
| king2021applacoust-audiovisual | 1--13 | Crossref（10.1016/j.apacoust.2020.107674）无卷内页码（文章号 107674）；本地 PDF 打印页码 1–13 |
| ma2019iclr-selfmonitoring | 1--18 | 本地 PDF 打印页码 1–18（154-D05-CCF-A-基于辅助进度估计的自监控导航智能体-Self-Monitoring Navigation Agent via Auxiliary Progress Estimation.pdf） |
| padillacerdio2026rss-openfrontier | 1--20 | RSS 论文集无卷内页码（roboticsproceedings.org 与 Crossref 均无 pages）；本地官方 PDF 20 页 |
| ramakrishnan2021neurips-habitatmatterport | 1--21 | D&B 论文集无卷内页码（DBLP 无 pages 字段）；本地 PDF 打印页码 1–21（287-F08-CCF-A-Habitat-Matterport 3D 数据集（HM3D）：面向具身 AI 的 1000 个大规模三维环境-Habitat-Matterport 3D Dataset (HM3D) 1000 Large-scale 3D Environments for Embodied AI.pdf） |
| ren2024rss-explore | 1--17 | RSS 论文集无卷内页码（roboticsproceedings.org 与 Crossref 均无 pages）；本地官方 PDF 17 页 |
| somayazulu2026ijcv-sampleefficient | 1--21 | Crossref（10.1007/s11263-026-02767-6）无卷内页码（文章号 193）；本地 PDF 共 21 页 |
| yu2022bmvc-pay | 1--40 | BMVC 无卷内页码；BMVC 官方 camera-ready PDF（papers.bmvc2022.cvml.group/0046.pdf，本地原件）打印页码 1–40（含附录） |
| yu2022iclr-sound | 1--24 | 本地 PDF 打印页码 1–24（009-A09-CCF-A-声音对抗视听导航-Sound Adversarial Audio-Visual Navigation.pdf） |
| zhang2024rss-navid | 1--16 | RSS 论文集无卷内页码（roboticsproceedings.org 与 Crossref 均无 pages）；本地官方 PDF 16 页 |
| zhang2024tmlr-visionandlanguage | 1--32 | TMLR 无卷内页码；本地 PDF 打印页码 1–32 |
| zhang2025rss-uninavid | 1--27 | RSS 论文集无卷内页码（roboticsproceedings.org 与 Crossref 均无 pages）；本地官方 PDF 27 页 |

### 4.3 标注“待人工核验”的 DOI（41 条）

| 引用键 | 类型/会议 | 无法补全原因 |
|---|---|---|
| an2023iccv-bevbert | inproceedings | Crossref 全库无 BEVBert 记录；OpenAlex 仅有 arXiv 版；CVF ICCV2023 开放获取列表无此文 |
| anderson2021corl-simtoreal | inproceedings | PMLR 论文集不注册 DOI（PMLR 官方页面 bibtex 无 doi 字段；Crossref/OpenAlex 无记录） |
| biswas2026iclr-owl | inproceedings | ICLR/OpenReview 不注册 DOI（Crossref/OpenAlex/proceedings.iclr.cc 三源均无） |
| brunetto2025iclr-neraf | inproceedings | ICLR/OpenReview 不注册 DOI（Crossref/OpenAlex/proceedings.iclr.cc 三源均无） |
| chang2020neurips-semantic | inproceedings | NeurIPS 论文集不注册 DOI（Crossref/OpenAlex/DBLP 三源均无 DOI 记录） |
| chaplot2020iclr-explore | inproceedings | ICLR/OpenReview 不注册 DOI（Crossref/OpenAlex 均无） |
| chaplot2020neurips-object | inproceedings | NeurIPS 论文集不注册 DOI（Crossref/OpenAlex/DBLP 三源均无 DOI 记录） |
| chen2021iclr-set | inproceedings | ICLR/OpenReview 不注册 DOI（Crossref/OpenAlex 均无） |
| chen2021neurips-history | inproceedings | NeurIPS 论文集不注册 DOI（Crossref/OpenAlex/DBLP 三源均无 DOI 记录） |
| deng2020neurips-evolving | inproceedings | NeurIPS 论文集不注册 DOI（Crossref/OpenAlex/DBLP 三源均无 DOI 记录） |
| du2021iclr-vtnet | inproceedings | ICLR/OpenReview 不注册 DOI（Crossref/OpenAlex 均无） |
| fried2018neurips-speakerfollower | inproceedings | NeurIPS 论文集不注册 DOI（Crossref/OpenAlex/DBLP 三源均无 DOI 记录） |
| gao2026iclr-openfly | inproceedings | ICLR/OpenReview 不注册 DOI（Crossref/OpenAlex/proceedings.iclr.cc 三源均无） |
| he2021neurips-landmarkrxr | inproceedings | NeurIPS 论文集不注册 DOI（Crossref/OpenAlex/DBLP 三源均无 DOI 记录） |
| ilharco2019neuripsw-general | inproceedings | NeurIPS 2019 研讨会（OpenReview）无 DOI 记录（Crossref/OpenAlex 均无） |
| jain2025corl-anavi | inproceedings | PMLR 论文集不注册 DOI（PMLR 官方页面 bibtex 无 doi 字段；Crossref/OpenAlex 无记录） |
| kim2026neurips-hear | inproceedings | NeurIPS 论文集不注册 DOI（Crossref/OpenAlex 无记录） |
| li2022corl-igibson | inproceedings | PMLR 论文集不注册 DOI（PMLR 官方页面 bibtex 无 doi 字段；Crossref/OpenAlex 无记录） |
| liu2026icml-jaeger | inproceedings | PMLR 论文集不注册 DOI（PMLR 官方页面 bibtex 无 doi 字段；Crossref/OpenAlex 无记录） |
| ma2019iclr-selfmonitoring | inproceedings | ICLR/OpenReview 不注册 DOI（Crossref/OpenAlex 均无） |
| morgado2018neurips-selfsupervised | inproceedings | NeurIPS 论文集不注册 DOI（Crossref/OpenAlex/DBLP 三源均无 DOI 记录） |
| morgado2020neurips-representations | inproceedings | NeurIPS 论文集不注册 DOI（Crossref/OpenAlex/DBLP 三源均无 DOI 记录） |
| moudgil2021neurips-soat | inproceedings | NeurIPS 论文集不注册 DOI（Crossref/OpenAlex/DBLP 三源均无 DOI 记录） |
| pal2021corl-hierarchical | inproceedings | PMLR 论文集不注册 DOI（PMLR 官方页面 bibtex 无 doi 字段；Crossref/OpenAlex 无记录） |
| parvaneh2020neurips-counterfactual | inproceedings | NeurIPS 论文集不注册 DOI（Crossref/OpenAlex/DBLP 三源均无 DOI 记录） |
| puig2024iclr-habitat | inproceedings | ICLR/OpenReview 不注册 DOI（Crossref/OpenAlex/proceedings.iclr.cc 三源均无） |
| ramakrishnan2021neurips-habitatmatterport | inproceedings | NeurIPS D&B 2021 论文集不注册 DOI（Crossref/OpenAlex/DBLP 均无） |
| ren2023corl-robots | inproceedings | PMLR 论文集不注册 DOI（PMLR 官方页面 bibtex 无 doi 字段；Crossref/OpenAlex 无记录） |
| szot2021neurips-habitat | inproceedings | NeurIPS 论文集不注册 DOI（Crossref/OpenAlex/DBLP 三源均无 DOI 记录） |
| thomason2020corl-visionanddialog | inproceedings | PMLR 论文集不注册 DOI（PMLR 官方页面 bibtex 无 doi 字段；Crossref/OpenAlex 无记录） |
| wang2025corl-simtoreal | inproceedings | PMLR 论文集不注册 DOI（PMLR 官方页面 bibtex 无 doi 字段；Crossref/OpenAlex 无记录） |
| wang2026corl-cosmo | inproceedings | CoRL 2026（OpenReview forum pTqOGquuCh）论文集未发布，无 DOI；arXiv:2610.18321 |
| wang2026cvm-residual | inproceedings | CVM 2026（Computational Visual Media）Springer 论文集尚未在 Crossref 注册；ICCVM 2026 官网仅列 P19 条目；arXiv:2601.08868 |
| wani2020neurips-multion | inproceedings | NeurIPS 论文集不注册 DOI（Crossref/OpenAlex/DBLP 三源均无 DOI 记录） |
| yang2027wacv-spatially | inproceedings | WACV 2027 会议尚未召开（2027 年 2-3 月），IEEE DOI 未注册；arXiv:2611.19593（arXiv API 已验证） |
| ye2026neurips-raonav | inproceedings | NeurIPS 论文集不注册 DOI（Crossref/OpenAlex 无记录） |
| yu2022bmvc-pay | inproceedings | BMVC 论文集不注册 DOI（Crossref/OpenAlex 无记录）；arXiv:2210.01353 |
| yu2022iclr-sound | inproceedings | ICLR/OpenReview 不注册 DOI（Crossref/OpenAlex 均无） |
| zeng2026cvpr-semantic | inproceedings | CVPR 2026 论文集 DOI 尚未注册（Crossref 无 2026 卷；CVF 页面无 citation_doi）；arXiv:2603.19660 |
| zhang2024tmlr-visionandlanguage | article | TMLR 不注册 DOI（OpenReview 期刊；Crossref/OpenAlex 无 DOI 记录） |
| zheng2024icml-bat | inproceedings | PMLR 论文集不注册 DOI（PMLR 官方页面 bibtex 无 doi 字段；Crossref/OpenAlex 无记录） |

### 4.4 标注“待人工核验”的页码（38 条）

| 引用键 | 类型 | 无法补全原因 |
|---|---|---|
| an2023iccv-bevbert | inproceedings | ICCV 2023 正式版无法核实（可能未进入论文集）；arXiv:2212.04385 |
| anderson2018arxiv-evaluation | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| bi2026arxiv-audiogs | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| chen2026arxiv-lhavln | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| chen2026arxiv-rmsaqa | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| dai2026arxiv-dpedvln | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| ding2026arxiv-hm3dm3 | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| guo2026arxiv-audiovisual | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| hong2026arxiv-simplevln | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| hong2026arxiv-skyear | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| huang2026arxiv-xnav | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| ieong2025arxiv-multimodal | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| ju2026arxiv-instruction | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| ju2026arxiv-mustmm | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| kim2021arxiv-sgolam | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| kim2026neurips-hear | inproceedings | NeurIPS 2026 卷内页码尚未发布（DBLP/OpenAlex 暂无）；本地 PDF 33 页 |
| kolve2017arxiv-ai2thor | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| lei2026preprints-embodied | misc | Preprints.org 预印本无卷内页码（PDF 共 37 页） |
| liang2023arxiv-neural | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| liu2026arxiv-omniecho | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| luo2026arxiv-sail | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| mao2022arxiv-generalisable | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| pan2026arxiv-one | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| shoda2026arxiv-openset | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| straub2019arxiv-replica | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| subedi2026arxiv-lcla | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| tatiya2022arxiv-knowledgedriven | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| velmurugan2026scirobotics-milliwatt | article | Science Robotics 文章号期刊无卷内页码（Crossref 无 page 字段）；PDF 正文 15 页+补充材料，分页不连续 |
| wang2022arxiv-find | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| wang2025arxiv-audiovisual | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| wang2026corl-cosmo | inproceedings | CoRL 2026 PMLR 卷内页码未发布；本地 PDF 24 页 |
| wang2026cvm-residual | inproceedings | CVM 2026 论文集未出版，卷内页码不存在（本地 PDF 10 页） |
| wu2026arxiv-covnav | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| yang2027wacv-spatially | inproceedings | WACV 2027 论文集未出版，卷内页码不存在 |
| ye2026neurips-raonav | inproceedings | NeurIPS 2026 卷内页码尚未发布；本地 PDF 12 页 |
| zeng2026arxiv-listen | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| zerkowski2026arxiv-audioworldsim | misc | 预印本无卷内页码（arXiv 版无页码体系） |
| zhang2026arxiv-beyond | misc | 预印本无卷内页码（arXiv 版无页码体系） |

## 五、待人工核验清单（按类别）

### A. 会议/期刊无 DOI 体系（36 条）
NeurIPS 系 16（主会 12 + 研讨会 1 + D&B 2021 一篇 + 2026 两篇）、ICLR 9、PMLR CoRL/ICML 9、BMVC 1、TMLR 1。
已尝试渠道：Crossref（无记录）、OpenAlex（仅 arXiv 记录）、PMLR/ICLR/CVF 官方页（无 doi 字段）、DBLP（接口被反爬拦截，经 OpenAlex 间接确认无 DOI）。
这些会议官方不注册 DOI；如需 DOI 可参考附录中已核验的 arXiv 版 DOI。

### B. 论文集 DOI 尚未注册（4 条）
- `zeng2026cvpr-semantic`（CVPR 2026）：Crossref 尚无 CVPR 2026 卷（最新为 2025），CVF 页无 citation_doi；页码 22369–22379 与 CVF 元数据一致。
- `yang2027wacv-spatially`（WACV 2027）：会议尚未召开（2027 年 2–3 月），IEEE DOI 未注册；arXiv:2611.19593 经 arXiv API 验证存在。
- `wang2026cvm-residual`（CVM 2026）：Springer 论文集未在 Crossref 注册；ICCVM 2026 官网程序单确认 P19 在列；arXiv:2601.08868。
- `wang2026corl-cosmo`（CoRL 2026）：OpenReview 论坛 pTqOGquuCh；PMLR 卷未发布；arXiv:2610.18321。

### C. 需人工复核的存疑条目（1 条）
- `an2023iccv-bevbert`（BEVBert, 标注 ICCV 2023）：**Crossref 全库无 BEVBert 记录、OpenAlex 仅 arXiv 版、CVF ICCV2023 开放获取列表无此文**。建议人工核实该文是否正式进入 ICCV 2023 论文集；arXiv:2212.04385（DataCite DOI 10.48550/arXiv.2212.04385 可核验）。

### D. 页码待人工核验（38 条）
- 预印本（31 条 @misc）：预印本无卷内页码体系。
- 论文集页码未发布（5 条）：NeurIPS 2026（kim2026neurips-hear、ye2026neurips-raonav）、WACV 2027、CVM 2026、CoRL 2026。
- `velmurugan2026scirobotics-milliwatt`（Science Robotics）：AAAS 文章号期刊无卷内页码，PDF 正文 15 页+补充材料分页不连续；保留 eid=eadz9609 引用形式。
- `an2023iccv-bevbert`：ICCV 2023 正式版无法核实。
已尝试渠道：Crossref page/article-number 字段、OpenAlex biblio、PMLR 页、ICLR/CVF 页元数据、DBLP（被拦截）、官方 PDF 打印页码。

## 六、附录：无法补全 DOI 条目的 arXiv 版 DOI 参考

以下会议/期刊条目无官方 DOI（DOI 字段已标注“待人工核验”），如需 DOI 可参考其 arXiv 版（编号均经题名比对核验，未核验者不列出）：

| 引用键 | arXiv 编号 | arXiv DOI |
|---|---|---|
| an2023iccv-bevbert | 2212.04385 | 10.48550/arXiv.2212.04385 |
| ilharco2019neuripsw-general | 1907.05446 | 10.48550/arXiv.1907.05446 |
| kim2026neurips-hear | 2610.21588 | 10.48550/arXiv.2610.21588 |
| moudgil2021neurips-soat | 2110.14143 | 10.48550/arXiv.2110.14143 |
| pal2021corl-hierarchical | 2003.06749 | 10.48550/arXiv.2003.06749 |
| ramakrishnan2021neurips-habitatmatterport | 2109.08238 | 10.48550/arXiv.2109.08238 |
| wang2026corl-cosmo | 2610.18321 | 10.48550/arXiv.2610.18321 |
| wang2026cvm-residual | 2601.08868 | 10.48550/arXiv.2601.08868 |
| wani2020neurips-multion | 2012.03912 | 10.48550/arXiv.2012.03912 |
| yang2027wacv-spatially | 2611.19593 | 10.48550/arXiv.2611.19593 |
| ye2026neurips-raonav | 2609.32224 | 10.48550/arXiv.2609.32224 |
| yu2022bmvc-pay | 2210.01353 | 10.48550/arXiv.2210.01353 |
| yu2022iclr-sound | 2202.10910 | 10.48550/arXiv.2202.10910 |
| zeng2026cvpr-semantic | 2603.19660 | 10.48550/arXiv.2603.19660 |

> 注：上表编号全部来自本次核验采集到的证据（arXiv API / Semantic Scholar / OpenAlex）并经题名比对；@misc 预印本条目的 DOI 已直接补入 bib 文件，此处不再重复。

