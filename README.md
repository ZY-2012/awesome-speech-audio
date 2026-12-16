<!-- FILE: README.md -->
# Awesome Speech & Audio

端侧语音与音频模型选型库 · 中文 / 流式 / AXERA

![Last updated](https://img.shields.io/badge/last--updated-2026--12--17-blue)
![Entries](https://img.shields.io/badge/entries-183-informational)
![Categories](https://img.shields.io/badge/categories-8-blueviolet)
![License](https://img.shields.io/badge/license-not%20specified-lightgrey)

[适配候选](BACKLOG.md) · [板端评测](docs/benchmarking.md) · [更新记录](CHANGELOG.md) · [贡献规则](CONTRIBUTING.md)

面向 AX650/AX650N（预研可用 NPU 内存 8GB）、AX8850、AX8860 的八类模型。点击模型名称进入上游代码或精确权重卡；「详情」进入本站评测，AX 链接查看适配证据。

## 类别导航

| 类别 | 收录数 | 🟢已适配 | ⚪待核实 | 优先级 | 跳转 |
|---|---:|---:|---:|:---:|---|
| 🗣️ [语音合成](topics/tts.md) | 45 | 13 | 29 | ★★★ | [进入专栏](topics/tts.md) |
| 🎧 [语音识别](topics/asr.md) | 31 | 9 | 21 | ★★★ | [进入专栏](topics/asr.md) |
| 🤖 [语音对话助手](topics/assistant.md) | 25 | 3 | 19 | ★★ | [进入专栏](topics/assistant.md) |
| 🧹 [降噪与语音增强](topics/denoise.md) | 21 | 4 | 16 | ★ | [进入专栏](topics/denoise.md) |
| 🔊 [音频超分](topics/sr.md) | 13 | 3 | 8 | ★ | [进入专栏](topics/sr.md) |
| 📊 [语音活动检测](topics/vad.md) | 12 | 3 | 9 | ★ | [进入专栏](topics/vad.md) |
| 🆔 [声纹与说话人标注](topics/speaker.md) | 17 | 3 | 11 | ★ | [进入专栏](topics/speaker.md) |
| 🧠 [Qwen 语言主干](topics/qwen.md) | 19 | 13 | 5 | ★ | [进入专栏](topics/qwen.md) |

总计 **183** 条：🟢 51 · 🟡 9 · 🔵 5 · ⚪ 118。经典参考与未核上游线索不计主表。

## AXERA 适配状态

| 状态 | 判定 |
|---|---|
| 🟢 官方 | 精确版本有 AXERA-TECH 工程或权重 |
| 🟡 同系列 | 仅其他版本官方适配 |
| 🔵 社区 | 个人或社区提供公开适配证据 |
| ⚪ 待核实 | 未找到充分适配证据；不等于不可移植 |

[官方 GitHub](https://github.com/AXERA-TECH) · [官方 Hugging Face](https://huggingface.co/AXERA-TECH)

## 下一步关注清单 Top 10

| 优先级 | 模型 / 工程 | 建议动作 |
|---|---|---|
| P0 · TTS | [Hojo-TTS-Light V2](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2) · [详情](topics/tts.md#tts-hojo-v2) | 12.5 Hz 新 V2、非旧 40M-V2；157M 主体，复现增量 PCM |
| P0 · VAD | [Euphon VAD-R](https://huggingface.co/tetiai/euphon-vad-r) · [详情](topics/vad.md#vad-euphon) | 6.52M，20ms 帧，打断、附和、端点与 AEC 联测 |
| P0 · 降噪 | [FastEnhancer Students](https://github.com/hernan-lc/fastenhancer-students) · [详情](topics/denoise.md#denoise-fast-students) | 48k 因果，Tiny/Base 优先复用原 AX 工程 |
| P0 · 回归 | [Paradee-zh 8M](https://github.com/ZY-2012/paradee-zh.AXERA) · [详情](topics/tts.md#tts-paradee-zh) | 🔵 AX650N CPU+NPU 已有包；测首 PCM、中文及并发 |
| P1 · ASR | [Cohere Transcribe 2 Nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) · [详情](topics/asr.md#asr-cohere-transcribe2-nano) | 社区 ONNX 导出线索，与 Paraformer 同集比 CER |
| P1 · 隔离 | [Voice Isolator CPU](https://huggingface.co/Scicom-intl/voice-isolator-cpu) · [详情](topics/denoise.md#denoise-voice-isolator-cpu) | 10M，背景人声抑制、远场 ASR 联测 |
| P1 · ASR | [Nemotron 3.5](https://github.com/NVIDIA/NeMo-Speech.cpp) · [专栏](topics/asr.md) | 缓存流式，普通话 CER 与稳定 partial |
| P1 · 助手 | [LFM3-Audio-2B](https://huggingface.co/LiquidAI/LFM3-Audio-2B) · [专栏](topics/assistant.md) | 中文听说与全双工分别验证 |
| P2 · 研究 | [Phonon](https://github.com/gradium-ai/xn-ptts) · [详情](topics/tts.md#tts-phonon) | 英语极小流式；蒸馏参考，核查权重许可 |
| P2 · 超分 | [FlashSR](https://github.com/ysharma3501/FlashSR) · [专栏](topics/sr.md) | 16→48k 与 LavaSR 同集对比 |

完整新适配、已有包回归和观察清单见 [BACKLOG](BACKLOG.md)。

## 维护协议

[收录标准](CONTRIBUTING.md) · [更新协议](docs/update-protocol.md) · [评测口径](docs/maintenance.md) · [仓库维护 Skill](.agents/skills/maintain-awesome-speech-audio/SKILL.md)

每次更新依据真实版本、指标与状态，未知填 —；中文和流式优先，同模型只计一次。定期扫描仅提供候选，核实后直接提交 main。

## 更新记录

- **2026-12-17 · 候选补录与文档精简**：新增 7 条，Paradee-zh 升为 🔵 社区；补 M5 / Cohere ONNX 线索；八类统一阅读顺序。[检索](docs/search-log-2026-12-17.md) · [待核实](docs/manual-review-2026-12-17.md)。
- **2026-12-14 · 全库链接修复**：八类模型名称直达上游，保留独立详情入口；主表 176 条不变。[更新记录](CHANGELOG.md#2026-12-14--全库模型链接修复)。
- **2026-12-14 · 周更与官方对账**：新增 8 条，共 176 条；Paraformer 流式/非流式转 🟢，补全 CAM++、MOSS AX8860，新增 Qwen 官方型号 2 条。[检索日志](docs/search-log-2026-12-14.md) · [人工核实](docs/manual-review-2026-12-14.md)。
- **2026-12-09 · Paraformer 补录**：新增非流式版 1 条，完善流式版；共 168 条。[检索记录](docs/search-log-2026-12-09-paraformer.md) · [人工核实](docs/manual-review-2026-12-09-paraformer.md)。
- **2026-12-08 · 经典工程补录与导航统一**：新增 22 条（含 2 个同系列线索），共 167 条；[检索记录](docs/search-log-classic.md) · [人工核实](docs/manual-review-classic.md)。

[完整更新记录](CHANGELOG.md)
