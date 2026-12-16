# 2026-12-17 · 八类增量检索

[首页](../README.md) · [本轮核实清单](manual-review-2026-12-17.md) · [适配候选](../BACKLOG.md)

## 范围与结果

基线 main `deff81b051a76b9b31b86876a93017137fdc2267`，上一轮 2026-12-14（176 条）。本轮使用 GitHub / HF 连接器，覆盖 12-14 至 12-17 增量窗口；查询是候选发现，不保证全量。未执行板测或模型转换；未逐条重测历史指标。本轮新收录 7 条、一个原条目状态升级、两项既有模型社区导出补充；183 条（🟢51、🟡9、🔵5、⚪118）。

| 类别 | 新增 | 核实结果 |
|---|---:|---|
| TTS | 1 | Phonon 系列（精确 4.5/6.8/13.3/31M；英语，许可区别）；Paradee-zh 🔵；M5 iOS weight-only 为同权重衍生 |
| ASR | 1 | Pravega v1 298M；Cohere Nano 社区 ONNX 为已有权重转换 |
| Assistant | 1 | RWKV-7 2.9B L2，外接 TTS，非一体化语音输出 |
| Denoise | 3 | FastEnhancer Students（🟡 原架构有 AX 包）、Voice Isolator CPU、HarmoChrono v1.2 |
| SR | 0 | 未找到证据充分的新增优质 8/16→48k 实时替代 |
| VAD | 1 | Euphon VAD-R；HF 内含模型/运行时，无独立 GitHub |
| Speaker | 0 | Omko 2MB 英语、需申请/特殊许可证；暂观察 |
| Qwen | 0 | 新官方大模型包与 Qwen 家族/目标 8GB 不混计 |

## 实际查询窗口

HF task/关键词查询：recent 为 lastModified 排序（40）；`-new` 为 createdAt ≥ 2026-12-14 与下载排序（25）；中文、full-duplex、增强/SR/声纹关键词和 AXERA author 别列。返回数量不是全网总数；hasMore 是连接器返回的下一页状态。降噪 task 无结果，补关键词继续查。

<details>
<summary>HF 查询返回记录</summary>

| 查询标识 | 返回 | 有后续页 |
|---|---:|:---:|
| tts-new | 25 | 是 |
| assistant-new | 21 | 否 |
| asr-zh | 40 | 是 |
| assistant | 40 | 是 |
| asr-zh-new | 25 | 是 |
| asr-new | 25 | 是 |
| tts-zh | 40 | 是 |
| tts | 40 | 是 |
| asr | 40 | 是 |
| tts-zh-new | 25 | 是 |
| sr | 40 | 是 |
| sr-new | 25 | 是 |
| speaker | 40 | 是 |
| vad-new | 3 | 否 |
| vad | 40 | 是 |
| denoise-new | 0 | 否 |
| denoise | 0 | 否 |
| speaker-new | 25 | 是 |
| qwen | 40 | 是 |
| qwen-new | 25 | 是 |
| speaker-kw-new | 3 | 否 |
| duplex | 40 | 是 |
| denoise-kw | 40 | 是 |
| duplex-new | 3 | 否 |
| sr-kw-new | 0 | 否 |
| sr-kw | 4 | 否 |
| speaker-kw | 40 | 是 |
| denoise-kw-new | 0 | 否 |
| AXERA | 100 | 是 |

</details>

GitHub 独立 topic：created ≥ 2019、pushed ≥ 2026-12-14、stars ≥ 10、非归档的近期窗口，每项最多 30；AXERA 组织更新另查。以下是实际返回数，未穷尽后续页。

<details>
<summary>GitHub 查询返回记录</summary>

| Topic / 组织 | 返回 |
|---|---:|
| text-to-speech | 30 |
| audio-super-resolution | 0 |
| noise-suppression | 2 |
| speaker-verification | 1 |
| speech-enhancement | 4 |
| vad | 6 |
| voice-activity-detection | 7 |
| voice-assistant | 30 |
| speech-to-speech | 19 |
| asr | 30 |
| speech-recognition | 30 |
| speaker-recognition | 6 |
| AXERA | 7 |
| speaker-diarization | 30 |
| qwen | 30 |
| llm | 30 |

</details>

## 原始证据

- [Paradee-zh AXERA 工程](https://github.com/ZY-2012/paradee-zh.AXERA) · [HF 预编译权重](https://huggingface.co/HY-2012/paradee-zh.AXERA)：核过完整 README 与真实 axmodel/ONNX 文件；2026-12-15 建仓，12-16 更新。
- [Euphon VAD-R](https://huggingface.co/tetiai/euphon-vad-r)：核到 FP32/INT8 ONNX 文件；12-14 建仓，12-16 更新。
- [FastEnhancer Students](https://github.com/hernan-lc/fastenhancer-students) · [ONNX 镜像](https://huggingface.co/melser/fastenhancer-students-onnx)：12-14 建仓；核过 README 和 8 个 ONNX 文件。
- [Voice Isolator CPU](https://huggingface.co/Scicom-intl/voice-isolator-cpu)：10-25 建仓，12-16 更新；核 README 与 10M/22M ONNX。
- [HarmoChrono](https://github.com/vovanphuc/HarmoChrono) · [HF](https://huggingface.co/VoVanPhuc/HarmoChrono)：12-07 建仓，12-16 v1.2 卡更新，代码 Apache-2.0 / 权重 CC-BY-NC-SA。
- [Phonon runtime](https://github.com/gradium-ai/xn-ptts) · [4.5M](https://huggingface.co/gradium/phonon-4.5m-en-9voices) · [6.8M](https://huggingface.co/gradium/phonon-6.8m-en) · [13.3M](https://huggingface.co/gradium/phonon-13.3m-en) · [31M](https://huggingface.co/gradium/phonon-31m-en)。前三个 12-14 建仓；核 31M 文件与社区 6.8M ONNX 卡；前三权重非商用。
- [Pravega](https://huggingface.co/dheeyantra/pravega-streaming-asr-v1) 12-14 建仓；HF 内含运行包，[RWKV L2](https://github.com/Nice0o0/RWKV-Full-Duplex) · [HF](https://huggingface.co/Nice0o0/RWKV7-G1n-2.9B-L2-FullDuplex) 12-16 建仓；核 W8A16/BF16/SenseVoice ONNX 文件。
- [AXERA HF](https://huggingface.co/AXERA-TECH) 检索最近 100 项，加 [AXERA GitHub](https://github.com/AXERA-TECH) 近期 7 项；未发现这些新增轻量检查点的精确官方 AX 包。官方 [Babelfish-30B-A3B AX8860](https://huggingface.co/AXERA-TECH/Babelfish-30B-A3B-AX8860-llama.cpp) 非目标轻量/非 Qwen 主干，记录不入表。
- [Cohere 社区导出镜像](https://huggingface.co/jparedesDS/cohere-transcribe-2-nano-onnx)（12-16）来自 [原导出](https://huggingface.co/rjwittams/cohere-transcribe-2-nano-onnx-q4)；[M5 iOS Lite](https://huggingface.co/watertang/M5-TTS-50M-ONNX-iOS-Lite)（12-14）为 weight-only 转换，不重复计数。

## 筛除与观察

- [RightNow Duplex v0](https://huggingface.co/RightNowAI/duplex-v0) 以 Step-Audio R1.1/Step-Audio2 为底座，英文预览；并非新轻量端到端权重。
- [Realtime1 Nano 社区实验](https://huggingface.co/edwixx/realtime1-nano-0.9b-omni) 单模型声明与可复现语音输出证据不足；[HiepVoice](https://huggingface.co/Hiep3215/HiepVoice-ZV-Duplex) 越南语导向；暂不入表。
- [Omko SpeakerID 2MB](https://huggingface.co/omko-ai/Omko-SpeakerID-2MB-STM32N6-ONNX) 英语、STM32N6、需审核的特殊权重许可；中文型号尚未公开。
- [Kiita Nano GGUF](https://huggingface.co/cattworks/kiita-nano-gguf) 为 Cohere 衍生 ASR，先评估热词及原版，非新原生流式架构。
- 未报告平台全量命中/去重总数：多个查询窗口重叠；实际入表数 7。历史链接审计沿用 12-14 的查询，不将继承状态表示为本轮逐一重核。
