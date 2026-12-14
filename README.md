<!-- FILE: README.md -->
# Awesome Speech & Audio

**端侧语音与音频模型选型库**：按任务整理开源工程、模型权重、公开指标及 AXERA 适配状态。

覆盖 8 类任务，重点记录中文能力、流式特性、参数规模、质量指标和推理速度。主表收录 2019 年以来项目；更早的经典模型单独归档。

**使用方式：** 先按任务进入专栏，再对比模型指标与流式能力，点击模型名称直接进入上游工程或对应模型卡；点击「详情」查看本站评测，AXERA 链接查看适配依据。

**文档入口：** [8 类模型专栏](#类别导航) · [维护协议](docs/maintenance.md) · [更新记录](CHANGELOG.md) · [适配候选队列](BACKLOG.md)

![Last updated](https://img.shields.io/badge/last--updated-2026--12--14-blue)
![Entries](https://img.shields.io/badge/entries-176-informational)
![Categories](https://img.shields.io/badge/categories-8-blueviolet)
![License](https://img.shields.io/badge/license-not%20specified-lightgrey)

- 🗣️ [语音合成](topics/tts.md)
- 🎧 [语音识别](topics/asr.md)
- 🤖 [语音对话助手](topics/assistant.md)
- 🧹 [降噪与语音增强](topics/denoise.md)
- 🔊 [音频超分](topics/sr.md)
- 📊 [语音活动检测](topics/vad.md)
- 🆔 [声纹与说话人标注](topics/speaker.md)
- 🧠 [Qwen 语言主干](topics/qwen.md)

[维护协议](CONTRIBUTING.md) · [更新记录](CHANGELOG.md) · [适配队列](BACKLOG.md)

## 类别导航

| 类别 | 收录数 | 🟢已适配 | ⚪待核实 | 优先级 | 跳转 |
|---|---:|---:|---:|:---:|---|
| 🗣️ [语音合成](topics/tts.md) | 44 | 13 | 29 | ★★★ | [进入专栏](topics/tts.md) |
| 🎧 [语音识别](topics/asr.md) | 30 | 9 | 20 | ★★★ | [进入专栏](topics/asr.md) |
| 🤖 [语音对话助手](topics/assistant.md) | 24 | 3 | 18 | ★★ | [进入专栏](topics/assistant.md) |
| 🧹 [降噪与语音增强](topics/denoise.md) | 18 | 4 | 14 | ★ | [进入专栏](topics/denoise.md) |
| 🔊 [音频超分](topics/sr.md) | 13 | 3 | 8 | ★ | [进入专栏](topics/sr.md) |
| 📊 [语音活动检测](topics/vad.md) | 11 | 3 | 8 | ★ | [进入专栏](topics/vad.md) |
| 🆔 [声纹与说话人标注](topics/speaker.md) | 17 | 3 | 11 | ★ | [进入专栏](topics/speaker.md) |
| 🧠 [Qwen 语言主干](topics/qwen.md) | 19 | 13 | 5 | ★ | [进入专栏](topics/qwen.md) |

总计 **176** 条：🟢 51 · 🟡 8 · 🔵 4 · ⚪ 113。经典参考及未核实的上游线索不计入主表。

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
| [Hojo-TTS-Light V2](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2) · [详情](topics/tts.md#tts-hojo-v2) | 12.5 Hz 新 V2（不同于旧 40M-V2）；157M 主体、增量音频、公开缓存 ONNX；复现中文低首包 | 中高 |
| [Paradee-zh 8M](https://github.com/green-dalii/paradee-zh) · [详情](topics/tts.md#tts-paradee-zh) | 固定音色超轻量；先测 ARM CPU，再判定 NPU 价值及流式能力 | 低中 |
| [CuteTTS-distill](https://github.com/OPPO-Mente-Lab/CuteTTS) · [详情](topics/tts.md#tts-01) | 中文流式轻量；对比量化后首 PCM | 中 |
| [M5-TTS 50M](https://github.com/ASLP-lab/M5-TTS) · [详情](topics/tts.md#tts-02) | 低容量主干和 codec，优化首包 | 中 |
| [Paraformer 双检查点](https://github.com/AXERA-TECH/paraformer-zh.AXERA) · [流式详情](topics/asr.md#asr-02) · [非流式详情](topics/asr.md#asr-paraformer-offline) | 🟢 已适配；用 AX650N/AX8860 实测作为中文流式及离线基线 | 低（回归） |
| [Nemotron 3.5 ASR](https://github.com/NVIDIA/NeMo-Speech.cpp) · [专栏](topics/asr.md) | 普通话缓存流式，80–1120 ms 分块；验证板端 CER 与 partial 延迟 | 中高 |
| [LFM3-Audio-2B](https://huggingface.co/LiquidAI/LFM3-Audio-2B) · [专栏](topics/assistant.md) | 2B 级听说模型；中文 ASR/TTS 与英文语音对话区分，核实全双工证据 | 高 |
| [Real-time RE-USE](https://huggingface.co/nvidia/Real-time_RE-USE) · [专栏](topics/denoise.md) | 多采样率多退化流式恢复；Mamba 算子及权重许可需核查 | 中高 |
| [FlashSR（YatharthS）](https://github.com/ysharma3501/FlashSR) · [专栏](topics/sr.md) | ONNX 轻量 16→48k，与 LavaSR 对比 | 低中 |
| [WeSpeaker](https://github.com/wenet-e2e/wespeaker) · [专栏](topics/speaker.md) | 轻量声纹检查点与中文阈值标定 | 中 |

> 难度为端侧适配工作量的初步估计，不代表模型精度或性能结论；具体以芯片算子支持、内存、量化和实测为准。

## 维护协议

- 每条记录必须提供可打开的 GitHub 仓库；有公开模型卡时同步提供 Hugging Face 链接。
- 收录门槛至少满足三项中的两项：GitHub stars ≥10、近 12 个月有提交、有 README 或模型卡。
- 参数量、质量指标和速度只记录上游可追溯数据；未披露统一写“—”。
- 每 2–4 周复查上游 release、模型卡更新时间及 AXERA 官方适配入口。
- 详细流程见 [CONTRIBUTING](CONTRIBUTING.md) · [更新协议](docs/update-protocol.md) · [评测与旧版维护说明](docs/maintenance.md)。

- 仓库专属维护 Skill：[maintain-awesome-speech-audio](.agents/skills/maintain-awesome-speech-audio/SKILL.md)，用于模型检索、AXERA 对账与更新审计。

## 更新记录

- **2026-12-14 · 全库链接修复**：八类模型名称直达上游，保留独立详情入口；主表 176 条不变。[更新记录](CHANGELOG.md#2026-12-14--全库模型链接修复)。
- **2026-12-14 · 周更与官方对账**：新增 8 条，共 176 条；Paraformer 流式/非流式转 🟢，补全 CAM++、MOSS AX8860，新增 Qwen 官方型号 2 条。[检索日志](docs/search-log-2026-12-14.md) · [人工核实](docs/manual-review-2026-12-14.md)。
- **2026-12-09 · Paraformer 补录**：新增非流式版 1 条，完善流式版；共 168 条。[检索记录](docs/search-log-2026-12-09-paraformer.md) · [人工核实](docs/manual-review-2026-12-09-paraformer.md)。
- **2026-12-08 · 经典工程补录与导航统一**：新增 22 条（含 2 个同系列线索），共 167 条；[检索记录](docs/search-log-classic.md) · [人工核实](docs/manual-review-classic.md)。

- **2026-12-08 · 第 3 轮**：8 类新增 18 条，共 145 条；新增官方包 3 条，待核实 15 条。[检索日志](docs/search-log-round3.md) · [人工核实](docs/manual-review-round3.md)

- **2026-12-08 · 第 2 轮**：8 类各补 5 条，共 127 条；新增 4 个 AXERA 官方包、1 个同系列线索。 [检索日志](docs/search-log-round2.md) · [人工核实](docs/manual-review-round2.md)

完整记录见 [CHANGELOG.md](CHANGELOG.md)。

