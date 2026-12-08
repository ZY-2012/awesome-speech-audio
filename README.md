<!-- FILE: README.md -->
# Awesome Speech & Audio

**端侧语音与音频模型选型库**：按任务整理开源工程、模型权重、公开指标及 AXERA 适配状态。

覆盖 8 类任务，重点记录中文能力、流式特性、参数规模、质量指标和推理速度。主表收录 2019 年以来项目；更早的经典模型单独归档。

**使用方式：** 先按任务进入专栏，再对比模型指标与流式能力，最后查看上游工程、模型卡及 AXERA 适配依据。

**文档入口：** [8 类模型专栏](#类别导航) · [维护协议](docs/maintenance.md) · [更新记录](CHANGELOG.md) · [适配候选队列](BACKLOG.md)

![Last updated](https://img.shields.io/badge/last--updated-2026--12--08-blue)
![Entries](https://img.shields.io/badge/entries-127-informational)
![Categories](https://img.shields.io/badge/categories-8-blueviolet)
![License](https://img.shields.io/badge/license-not%20specified-lightgrey)

[TTS](topics/tts.md) · [ASR](topics/asr.md) · [语音助手](topics/assistant.md) · [降噪](topics/denoise.md) · [超分](topics/sr.md) · [VAD](topics/vad.md) · [声纹](topics/speaker.md) · [Qwen](topics/qwen.md) · [维护协议](CONTRIBUTING.md) · [更新记录](CHANGELOG.md)

## 类别导航

| 类别 | 收录数 | 🟢已适配 | ⚪待核实 | 本月新增 | 优先级 | 跳转 |
|---|---:|---:|---:|---:|:---:|---|
| 🗣️ [语音合成](topics/tts.md) | 33 | 13 | 19 | 5 | ★★★ | [查看](topics/tts.md) |
| 🎧 [语音识别](topics/asr.md) | 19 | 7 | 11 | 5 | ★★★ | [查看](topics/asr.md) |
| 🤖 [语音对话助手](topics/assistant.md) | 16 | 3 | 11 | 5 | ★★ | [查看](topics/assistant.md) |
| 🧹 [降噪与语音增强](topics/denoise.md) | 12 | 4 | 8 | 5 | ★ | [查看](topics/denoise.md) |
| 🔊 [音频超分](topics/sr.md) | 11 | 3 | 6 | 5 | ★ | [查看](topics/sr.md) |
| 📊 [语音活动检测](topics/vad.md) | 10 | 3 | 7 | 5 | ★ | [查看](topics/vad.md) |
| 🆔 [声纹与说话人标注](topics/speaker.md) | 11 | 2 | 7 | 5 | ★ | [查看](topics/speaker.md) |
| 🧠 [Qwen 语言主干](topics/qwen.md) | 15 | 9 | 5 | 5 | ★ | [查看](topics/qwen.md) |

总计 **127** 条：🟢 44 · 🟡 5 · 🔵 4 · ⚪ 74。新增按本轮相对于 87 条初始目录计算。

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
| [CuteTTS-distill](topics/tts.md#tts-01) | 中文流式轻量；对比量化后首 PCM | 中 |
| [M5-TTS 50M](topics/tts.md#tts-02) | 低容量主干和 codec，优化首包 | 中 |
| [OmniVoice](topics/tts.md) | 多语种克隆；验证轻量扩散和 RTF | 中高 |
| [Zipformer](topics/asr.md#asr-01) | 中文真流式 baseline；验证 partial 延迟 | 中 |
| [Vosk](topics/asr.md) | 轻量 CPU 连续识别对照 | 中 |
| [MooER-omni-v1](topics/assistant.md) | 普通话输入与原生对话路径，核实总量 | 高 |
| [DPDFNet](topics/denoise.md) | 16/48k 有状态 ONNX，适合帧级板测 | 中 |
| [FlashSR（YatharthS）](topics/sr.md) | ONNX 轻量 16→48k，与 LavaSR 对比 | 低中 |
| [Earshot](topics/vad.md) | 无需浮点的低延迟中文噪声检测基线 | 低中 |
| [WeSpeaker](topics/speaker.md) | 轻量声纹检查点与中文阈值标定 | 中 |

> 难度为端侧适配工作量的初步估计，不代表模型精度或性能结论；具体以芯片算子支持、内存、量化和实测为准。

## 维护协议

- 每条记录必须提供可打开的 GitHub 仓库；有公开模型卡时同步提供 Hugging Face 链接。
- 收录门槛至少满足三项中的两项：GitHub stars ≥10、近 12 个月有提交、有 README 或模型卡。
- 参数量、质量指标和速度只记录上游可追溯数据；未披露统一写“—”。
- 每 2–4 周复查上游 release、模型卡更新时间及 AXERA 官方适配入口。
- 详细流程见 [CONTRIBUTING](CONTRIBUTING.md) · [更新协议](docs/update-protocol.md) · [评测与旧版维护说明](docs/maintenance.md)。

## 更新记录

- **2026-12-08 · 第 2 轮**：8 类各补 5 条，共 127 条；新增 4 个 AXERA 官方包、1 个同系列线索。 [检索日志](docs/search-log-round2.md) · [人工核实](docs/manual-review-round2.md)

- **2026-12-08**：启动 README 与 8 个类别页的统一结构重构；保留原有条目与锚点。
- **2026-12-08**：建立 8 类任务目录及端侧评测关注维度。
- **2026-12-08**：整理 AXERA 官方、同系列、社区及待核实四级状态标记。

完整记录见 [CHANGELOG.md](CHANGELOG.md)。
