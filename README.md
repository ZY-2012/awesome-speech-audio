# Awesome Speech & Audio

**端侧语音与音频模型选型库**：按任务整理开源工程、模型权重、公开指标及 AXERA 适配状态。

覆盖 8 类任务，重点记录中文能力、流式特性、参数规模、质量指标和推理速度。主表收录 2019 年以来项目；更早的经典模型单独归档。

**使用方式：** 先按任务进入专栏，再对比模型指标与流式能力，最后查看上游工程、模型卡及 AXERA 适配依据。

**文档入口：** [8 类模型专栏](#类别导航) · [维护协议](docs/maintenance.md) · [更新记录](CHANGELOG.md) · [适配候选队列](BACKLOG.md)

![Last updated](https://img.shields.io/badge/last--updated-2026--12--08-blue)
![Entries](https://img.shields.io/badge/entries-87-informational)
![Categories](https://img.shields.io/badge/categories-8-blueviolet)
![License](https://img.shields.io/badge/license-not%20specified-lightgrey)

## 类别导航

| 类别 | 收录数 | 🟢已适配 | ⚪待核实 | 本月新增 | 优先级 | 跳转 |
|---|---:|---:|---:|---:|:---:|---|
| 🗣️ [语音合成](topics/tts.md) | 28 | 13 | 14 | 0 | ★★★ | [查看](topics/tts.md) |
| 🎧 [语音识别](topics/asr.md) | 14 | 7 | 6 | 0 | ★★★ | [查看](topics/asr.md) |
| 🤖 [语音对话助手](topics/assistant.md) | 11 | 3 | 6 | 0 | ★★ | [查看](topics/assistant.md) |
| 🧹 [降噪与语音增强](topics/denoise.md) | 7 | 4 | 3 | 0 | ★ | [查看](topics/denoise.md) |
| 🔊 [音频超分](topics/sr.md) | 6 | 3 | 1 | 0 | ★ | [查看](topics/sr.md) |
| 📊 [语音活动检测](topics/vad.md) | 5 | 3 | 2 | 0 | ★ | [查看](topics/vad.md) |
| 🆔 [声纹与说话人标注](topics/speaker.md) | 6 | 2 | 2 | 0 | ★ | [查看](topics/speaker.md) |
| 🧠 [Qwen 语言主干](topics/qwen.md) | 10 | 5 | 5 | 0 | ★ | [查看](topics/qwen.md) |

**状态图例：** 🟢 官方工程/包 · 🟡 同系列已有适配 · 🔵 社区适配 · ⚪ 待核实

## AXERA 适配状态

| 标记 | 定义 | 判定依据 |
|---|---|---|
| 🟢 | 官方工程/包 | AXERA-TECH GitHub 或 Hugging Face 中出现对应模型/工程 |
| 🟡 | 同系列已有适配 | 官方已适配同系列，但具体型号/版本尚未确认 |
| 🔵 | 社区适配 | 社区或个人提供移植、权重或板端实测 |
| ⚪ | 待核实 | 尚未找到足以确认适配状态的官方证据 |

核实入口：[AXERA-TECH GitHub](https://github.com/AXERA-TECH) · [AXERA-TECH Hugging Face](https://huggingface.co/AXERA-TECH)。状态应附对应代码、模型卡或提交链接；不能仅凭模型名称相似判定官方适配。

## 下一步关注清单 Top 10

| 方向 / 候选 | 关注理由 | 适配难度预估 |
|---|---|---|
| 轻量流式 TTS | 优先改善首块 PCM 延迟、中文自然度与长文本稳定性 | 中–高 |
| 蒸馏型 TTS | 有机会降低参数量与端侧推理成本 | 中 |
| 中文流式 ASR | 提升稳定 partial 延迟与持续识别实时率 | 中–高 |
| 小型 Conformer / Emformer ASR | 适合作为低内存流式识别对照 | 中 |
| 端到端语音助手 | 减少 ASR→LLM→TTS 级联时延与模块协同成本 | 高 |
| 轻量全双工语音模型 | 关注打断、边听边说及状态管理能力 | 高 |
| 轻量语音增强网络 | 适合实时前处理，需兼顾语音失真和算法延迟 | 中 |
| 8/16→48 kHz 音频超分 | 重点验证高频重建、块边界和端到端速度 | 高 |
| 低延迟 VAD | 直接影响端点检测、首响和误切体验 | 低–中 |
| 小型声纹模型 | 适合本地身份验证及说话人分段前处理 | 中 |

> 难度为端侧适配工作量的初步估计，不代表模型精度或性能结论；具体以芯片算子支持、内存、量化和实测为准。

## 维护协议

- 每条记录必须提供可打开的 GitHub 仓库；有公开模型卡时同步提供 Hugging Face 链接。
- 收录门槛至少满足三项中的两项：GitHub stars ≥10、近 12 个月有提交、有 README 或模型卡。
- 参数量、质量指标和速度只记录上游可追溯数据；未披露统一写“—”。
- 每 2–4 周复查上游 release、模型卡更新时间及 AXERA 官方适配入口。
- 详细流程、字段定义和更新模板见[维护说明](docs/maintenance.md)。

## 更新记录

- **2026-12-08**：启动 README 与 8 个类别页的统一结构重构；保留原有条目与锚点。
- **2026-12-08**：建立 8 类任务目录及端侧评测关注维度。
- **2026-12-08**：整理 AXERA 官方、同系列、社区及待核实四级状态标记。

完整记录见 [CHANGELOG.md](CHANGELOG.md)。
