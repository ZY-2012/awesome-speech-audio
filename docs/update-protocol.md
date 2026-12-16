<!-- FILE: docs/update-protocol.md -->
# 更新协议

## 查询映射

| 类别 | HF pipeline_tag / 关键词 | GitHub topic（分别检索） |
|---|---|---|
| [tts](../topics/tts.md) | text-to-speech | text-to-speech |
| [asr](../topics/asr.md) | automatic-speech-recognition | speech-recognition, asr |
| [assistant](../topics/assistant.md) | audio-text-to-text | voice-assistant, speech-to-speech |
| [denoise](../topics/denoise.md) | audio-source-separation | speech-enhancement, noise-suppression |
| [sr](../topics/sr.md) | audio-to-audio / audio super resolution | audio-super-resolution |
| [vad](../topics/vad.md) | 无标准 tag / voice activity detection | voice-activity-detection, vad |
| [speaker](../topics/speaker.md) | audio-classification | speaker-verification, speaker-recognition |
| [qwen](../topics/qwen.md) | text-generation / qwen | qwen, llm |

HF 按 [downloads](https://huggingface.co/models?sort=downloads) 与 [lastModified](https://huggingface.co/models?sort=lastModified) 检索；标签缺失或结果不足时补关键词。GH 查询模板：`topic:{topic} created:>=2019-01-01 stars:>=10 pushed:>=2025-01-01 archived:false sort:stars-desc`（后续例行更新将 pushed 下限滚动至过去 12 个月）。每个 topic 独立查询，再合并去重。

## 提交方式

常规更新直接提交 `main`，无需例行创建 pull request；以最新主干为基线，审计通过后非强制快进，提交后核实远程内容。若发现并发提交，先复核并保留最新变更；用户明确要求或主干保护限制时才走 PR。

## 每月更新流程

1. HF 模型清单：`https://huggingface.co/models?pipeline_tag={TASK}&sort=lastModified`；VAD/SR 补 `search={关键词}`，Qwen 加 `search=qwen`。机器接口使用 `https://huggingface.co/api/models`；下载排序用于热门回补。
2. GitHub：`https://api.github.com/search/repositories?q=topic:{topic}+created:>=2019-01-01+stars:>=10&sort=stars&per_page=100`；多 topic 分开，定期增量另加滚动 pushed 日期与 archived:false。
3. AXERA 对账：[GitHub](https://github.com/AXERA-TECH) · [HF](https://huggingface.co/AXERA-TECH)；检查具体模型与版本证据后再升级状态，不能靠名称自动标绿。
4. 每月 1 日扫描生成 `docs/scan-report-YYYY-MM.md`；人工核实后再按贡献协议入主表、同步速览计数、CHANGELOG。
5. 关注上游 Releases / Watch 与 HF 组织页。搜索窗口并非全量，报告必须记录返回数量、错误与窗口限制。

## 条目模板

| 模型/工程 | 发布时间 | GitHub | HuggingFace | 参数量 | 精度/指标 | 速度 | 语言 | AXERA 状态 |
|---|---|---|---|---|---|---|---|---|
| `[模型名](已核实上游URL)`<br>`[详情](#稳定锚点)`<br><sub>简介；来源：仓库名 / 模型 ID</sub> | 具体发布日或建仓/论文 | 代码 | 模型卡或 — | — | 数据集/指标 | 芯片/精度/RTF | 中/英等 | ⚪ 待核实 |

- TTS/ASR 额外在简介中写流式、非流式、双模式、工程切块或待核；不将分块输出误作真流式输入。
- 核实 🟢 官方、🟡 同系列、🔵 社区、⚪ 待核实；每次附直接证据。
- 原始数、返回窗口、去重数、按门槛剔除数（可得到时）、最终数逐项记录。元数据缺失不得估计。
- 模型名直达可打开的上游工程（若无独立代码或代码仅为第三方/系列入口，则使用准确模型卡）；详情单独使用明确的站内锚点。已核实的详情锚点不得藏在默认折叠区内；无详情的条目不创建空锚点。
- 发布前检查所有模型名的上游地址、表格列数、旧模型锚点、README 汇总及新增数一致；有重定向时核对是否仍为对应模型版本。

## 发布

- 基于最新 main 非强制提交；无有效增量不提交。先核对全部旧条目及详情锚点，再核对链接、计数和差异。提交后复读 main。
- 历史报告作为当期证据保存；新增记录创建新日期文件，不把旧结论覆盖为新状态。

## 当前与历史记录

- **2026-12-17**：[检索日志](search-log-2026-12-17.md) · [人工核实](manual-review-2026-12-17.md)
- **2026-12-14**：[检索日志](search-log-2026-12-14.md) · [人工核实](manual-review-2026-12-14.md) · [链接审计](link-audit-2026-12-14.md)
- **2026-12-09**：[Paraformer 检索](search-log-2026-12-09-paraformer.md) · [人工核实](manual-review-2026-12-09-paraformer.md)

- [热门工程检索日志](search-log-round2.md)
- [人工核实清单](manual-review-round2.md)

- [近期模型检索日志（第 3 轮）](search-log-round3.md)
- [全量人工核实（第 3 轮）](manual-review-round3.md)

- [经典工程补录检索记录](search-log-classic.md)
- [经典工程人工核实清单](manual-review-classic.md)
