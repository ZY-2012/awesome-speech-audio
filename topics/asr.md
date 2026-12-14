<!-- FILE: topics/asr.md -->
## 语音识别 ASR

> 中文 CER、稳定 partial 延迟、final 延迟与实时率。


[首页](../README.md) · [适配队列](../BACKLOG.md) · [测试口径](../docs/maintenance.md) · [上一类：语音合成](tts.md) · [下一类：语音对话助手](assistant.md)

模型名称链接直达上游 GitHub 工程或对应 Hugging Face 模型卡；「详情」为本站参数与评测，AXERA 链接为板端适配证据。

### 已适配区

[Paraformer-zh-streaming](https://github.com/modelscope/FunASR) 🟢 · [Paraformer-zh（非流式）](https://github.com/modelscope/FunASR) 🟢 · [MOSS-Transcribe-Diarize](https://github.com/OpenMOSS/MOSS-Transcribe-Diarize) 🟢 · [Qwen3-ASR-0.6B](https://github.com/QwenLM/Qwen3-ASR) 🟢 · [Fun-ASR](https://github.com/QwenAudio/Fun-ASR) 🟢 · [FireRedASR AED-L](https://github.com/FireRedTeam/FireRedASR) 🟢 · [SenseVoiceSmall](https://github.com/QwenAudio/SenseVoice) 🟢 · [Zipformer / streaming transducer](https://github.com/k2-fsa/icefall) 🟢 · [Sherpa-ONNX](https://github.com/k2-fsa/sherpa-onnx) 🟢 · [Whisper](https://github.com/openai/whisper) 🟡

> 既有标记沿用历史证据；2026-12-14 新证据见完整表和检索日志。

### 待关注候选区

- **[Cohere Transcribe 2 Nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano)**：450M 多语离线与时间戳候选；普通话精度需与 Paraformer 同集对比。
- **[Nemotron 3.5 ASR Streaming 0.6B](https://github.com/NVIDIA/NeMo-Speech.cpp)**：缓存真流式与批量双模式。
- **[FireRedASR2-AED](https://github.com/FireRedTeam/FireRedASR2S)**：中文离线AED；社区CTC不是此检查点。
- **[Granite Speech 5.0 TurboCTC](https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc)**：紧凑CTC；中文不支持，流式待核。

- **[faster-whisper / small](https://github.com/SYSTRAN/faster-whisper)**：离线模型；切块工程流式。
- **[WhisperX](https://github.com/m-bain/whisperX)**：非流式。
- **[Vosk API](https://github.com/alphacep/vosk-api)**：流式。
- **[Distil-Whisper large-v3](https://github.com/huggingface/distil-whisper)**：离线；非中文。
- **[Sherpa-NCNN / 双语小型 Zipformer](https://github.com/k2-fsa/sherpa-ncnn)**：流式；非独立新架构。

**新补录推理模式：** Nemotron 3.5（缓存真流式/批量）、FireRedASR2-AED（离线）、TurboCTC（流式待核）； 流式：Vosk、Sherpa-NCNN · 非流式：faster-whisper、WhisperX、Distil-Whisper；faster-whisper 的滚动切块另计。

双模式在正文标注，主表只计一次。

### 按推理模式选模型

流式以话音结束前可获得中间文本为准。各条目注明增量推理、滚动窗口或部署包提供的能力。双模式在两处列出，总数按条目去重。

**流式**

[Qwen3-ASR-0.6B](https://github.com/QwenLM/Qwen3-ASR) · [Moonshine Streaming Tiny](https://github.com/moonshine-ai/moonshine) · [Fun-ASR](https://github.com/QwenAudio/Fun-ASR) · [SenseVoiceSmall](https://github.com/QwenAudio/SenseVoice) · [Paraformer-streaming](https://github.com/modelscope/FunASR) · [Zipformer / streaming transducer](https://github.com/k2-fsa/icefall) · [Whisper.cpp](https://github.com/ggml-org/whisper.cpp) · [Sherpa-ONNX](https://github.com/k2-fsa/sherpa-onnx) · [Conv-Emformer Transducer](https://github.com/k2-fsa/icefall) · [WeNet / U2](https://github.com/wenet-e2e/wenet)

**非流式**

[Cohere Transcribe 2 Nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) · [MOSS-Transcribe-Diarize](https://github.com/OpenMOSS/MOSS-Transcribe-Diarize) · [Qwen3-ASR-0.6B](https://github.com/QwenLM/Qwen3-ASR) · [Paraformer-zh（非流式）](https://github.com/modelscope/FunASR) · [Fun-ASR](https://github.com/QwenAudio/Fun-ASR) · [FireRedASR AED-L](https://github.com/FireRedTeam/FireRedASR) · [Moonshine](https://github.com/moonshine-ai/moonshine) · [SenseVoiceSmall](https://github.com/QwenAudio/SenseVoice) · [Whisper.cpp](https://github.com/ggml-org/whisper.cpp) · [Sherpa-ONNX](https://github.com/k2-fsa/sherpa-onnx) · [Whisper](https://github.com/openai/whisper) · [WeNet / U2](https://github.com/wenet-e2e/wenet)


**经典补录：** SeamlessStreaming（流式）；wav2vec 2.0、HuBERT、MMS、Conformer-CTC Small（整段基线）；WavLM 为语音表征组件，非独立识别器。

### 完整收录表

| 模型/工程 | 发布时间 | GitHub | HuggingFace | 参数量 | 精度/指标 | 速度 | 语言 | AXERA 状态 |
|---|---|---|---|---|---|---|---|---|
| [MOSS-Transcribe-Diarize](https://github.com/OpenMOSS/MOSS-Transcribe-Diarize)<br>[详情](#asr-10)<br><sub>约 0.9B；识别并做说话人归属。 · 来源：OpenMOSS/MOSS-Transcribe-Diarize</sub> | [2026-07-09](https://github.com/OpenMOSS/MOSS-Transcribe-Diarize) · 版本发布 | [代码](https://github.com/OpenMOSS/MOSS-Transcribe-Diarize) | [模型卡](https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize) | HF 张量统计 908.5M。 | 0.9B，单次录音最长 90 分钟，支持 50+ 语言。 | AX650，30 s 输入，encoder 588 ms、TTFT 1.93 s（476 token），W8A16 6.33 tok/s，CMM 3.3 GiB。；AX8860 58 s 音频总耗时 3.32 s、TTFT 1.04 s、158.3 tok/s（C++） | — | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/MOSS-Transcribe-Diarize-0.9B) · [AX8860 官方包](https://huggingface.co/AXERA-TECH/MOSS-Transcribe-Diarize-0.9B-AX8860-llama.cpp) |
| [Qwen3-ASR-0.6B](https://github.com/QwenLM/Qwen3-ASR)<br>[详情](#asr-07)<br><sub>支持流式推理的多语种 ASR，需独立验证板端增量接口。 · 来源：QwenLM/Qwen3-ASR</sub> | [2026-01-29](https://github.com/QwenLM/Qwen3-ASR) · 版本发布 | [代码](https://github.com/QwenLM/Qwen3-ASR) | [模型卡](https://huggingface.co/Qwen/Qwen3-ASR-0.6B) | HF 张量统计 938.0M。 | 上游公共集：AISHELL-2 3.15%，WenetSpeech net / meeting 5.97% / 6.88%；LibriSpeech clean / other WER 2.11% / 4.55%。 | AX650；另有 AX8860。 | — | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3-ASR-0.6B-AX650-C64-P448-CTX2047) |
| [Fun-ASR](https://github.com/QwenAudio/Fun-ASR)<br>[详情](#asr-09)<br><sub>中文语音识别；按变体区分流式与整句。 · 来源：QwenAudio/Fun-ASR</sub> | [2025-12-15](https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512) · HF 权重建仓 | [代码](https://github.com/QwenAudio/Fun-ASR) | [模型卡](https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512) | — | Nano-2512 800M；AISHELL-1 / 2 错误率 1.80% / 2.75%。 | 见板端工程。 | 中文 | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Fun-ASR.AXERA) |
| [FireRedASR AED-L](https://github.com/FireRedTeam/FireRedASR)<br>[详情](#asr-06)<br><sub>中文离线精度基线；AED-L。 · 来源：FireRedTeam/FireRedASR</sub> | [2025-01-24](https://github.com/FireRedTeam/FireRedASR) · 版本发布 | [代码](https://github.com/FireRedTeam/FireRedASR) | [模型卡](https://huggingface.co/FireRedTeam/FireRedASR-AED-L) | — | 1.1B；AISHELL-1 / AISHELL-2 CER 0.55% / 2.52%；WenetSpeech net / meeting 4.88% / 4.76%；LibriSpeech clean / other WER 1.93% / 4.44%。 | AX650N；4 条音频 C++ RTF 0.225。 | 中文 | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/FireRedASR-AED) |
| [SenseVoiceSmall](https://github.com/QwenAudio/SenseVoice)<br>[详情](#asr-05)<br><sub>中英文等；VAD 分段识别可作低延迟基线。 · 来源：QwenAudio/SenseVoice</sub> | [2024-07](https://arxiv.org/abs/2407.04051) · 技术报告 | [代码](https://github.com/QwenAudio/SenseVoice) | [模型卡](https://huggingface.co/FunAudioLLM/SenseVoiceSmall) | — | — | AX650N Pulsar2 7.0：工程流式 RTF 0.11，非流式 0.014；另支持 AX630C/AX620Q。 | 中/英 | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/ax_asr_api) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/SenseVoice) |
| [Zipformer / streaming transducer](https://github.com/k2-fsa/icefall)<br>[详情](#asr-01)<br><sub>中文流式 transducer；维护 encoder cac · 来源：k2-fsa/icefall</sub> | [2023-06-15](https://huggingface.co/pkufool/icefall-asr-zipformer-streaming-wenetspeech-20230615) · HF 权重建仓 | [代码](https://github.com/k2-fsa/icefall) | [模型卡](https://huggingface.co/pkufool/icefall-asr-zipformer-streaming-wenetspeech-20230615) | — | — | AX650N C++ RTF 0.039，Python 0.173。 | 中文 | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/zipformer.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/Zipformer.axera) |
| [Sherpa-ONNX](https://github.com/k2-fsa/sherpa-onnx)<br>[详情](#asr-14)<br><sub>运行框架；包含 online/offline ASR，板端支 · 来源：k2-fsa/sherpa-onnx</sub> | [2023-02-16](https://github.com/k2-fsa/sherpa-onnx) · 中英流式模型版本 | [代码](https://github.com/k2-fsa/sherpa-onnx) | — | — | 中文流式 Zipformer 示例提供 14M 权重；框架本身无统一参数量。 | — | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Sherpa-onnx.axera) |
| [Paraformer-streaming](https://github.com/modelscope/FunASR)<br>[详情](#asr-02)<br><sub>缓存增量识别 · 来源：funasr/paraformer-zh-streaming</sub> | [2024-02-01](https://huggingface.co/funasr/paraformer-zh-streaming) · HF 权重建仓 | [代码](https://github.com/modelscope/FunASR) | [模型卡](https://huggingface.co/funasr/paraformer-zh-streaming) | 220M（模型卡） | [同系列 online 基准](https://github.com/modelscope/FunASR/blob/main/benchmarks/benchmark_pipeline_cer.md) CER：AISHELL-1 test 3.34%；WenetSpeech meeting/net 10.64%/7.78%；AX test50 C++ CER 3.35% / 3.58% | AX650N / AX8860 C++ RTF 0.066 / 0.054；首字计算均 0.06 s（不含采音）；600 ms chunk | 中/英 | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/paraformer-zh.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/paraformer-zh.AXERA) |
| [Paraformer-zh（非流式）](https://github.com/modelscope/FunASR)<br>[详情](#asr-paraformer-offline)<br><sub>非自回归并行整段识别 · 来源：funasr/paraformer-zh</sub> | [2024-02-01](https://huggingface.co/funasr/paraformer-zh) · HF 权重建仓；[2022 论文](https://arxiv.org/abs/2206.08317) | [代码](https://github.com/modelscope/FunASR) | [模型卡](https://huggingface.co/funasr/paraformer-zh) | 220M（模型卡） | [同系列 offline 基准](https://github.com/modelscope/FunASR/blob/main/benchmarks/benchmark_pipeline_cer.md) CER：AISHELL-1 test 1.94%；WenetSpeech meeting/net 7.01%/6.66%；AX test50 C++ CER 2.34% / 2.47% | AX650N / AX8860 C++ RTF 0.023 / 0.014；平均整段 90 / 54 ms；模型卡 GPU 120× 实时（设备/批量未披露） | 中/英 | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/paraformer-zh.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/paraformer-zh.AXERA) |
| [Whisper](https://github.com/openai/whisper)<br>[详情](#asr-08)<br><sub>多语种；tiny 到 large 系列，固定窗口与重叠切块需 · 来源：openai/whisper</sub> | [2022-09-26](https://huggingface.co/openai/whisper-small) · HF 权重建仓 | [代码](https://github.com/openai/whisper) | [模型卡](https://huggingface.co/openai/whisper-small) | HF 张量统计 241.7M。 | 上游 multilingual tiny / base / small 为 39M / 74M / 244M；单窗口 30 s。 | 官方包变体见链接。 | — | 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Whisper) |
| [Cohere Transcribe 2 Nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano)<br>[详情](#asr-cohere-transcribe2-nano)<br><sub>多语转写及时间戳、强制对齐 · 来源：CohereLabs/cohere-transcribe-2.0-nano</sub> | [2026-12-04](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) · HF 权重建仓 | [推理工程](https://github.com/SoundsGoodAI/fast-gpu-asr) | [模型卡](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) | 450M（作者口径） | FLEURS 14 语平均错误率 4.51%；普通话 CER 8.83%；英文 WER 3.95% | H100 vLLM 长音频并发 128：8120 RTFx（时间戳 6115 RTFx）；非单流延迟 | 14 语（含普通话） | ⚪ 待核实 |
| [Moonshine Streaming Tiny](https://github.com/moonshine-ai/moonshine)<br>[详情](#asr-11)<br><sub>34M；原生流式，英文端侧基线。 · 来源：moonshine-ai/moonshine</sub> | [2026-01-06](https://huggingface.co/moonshine-ai/moonshine-streaming-tiny) · HF 权重建仓 | [代码](https://github.com/moonshine-ai/moonshine) | [模型卡](https://huggingface.co/moonshine-ai/moonshine-streaming-tiny) | HF 张量统计 44.1M。 | — | LibriSpeech clean/other WER 4.49%/12.09%。 | — | ⚪ 待核实 |
| [Moonshine](https://github.com/moonshine-ai/moonshine)<br>[详情](#asr-04)<br><sub>短语音低延迟参照；按具体 checkpoint 核对语言。 · 来源：moonshine-ai/moonshine</sub> | [2024-10-21](https://petewarden.com/2024/10/21/introducing-moonshine-the-new-state-of-the-art-for-speech-to-text/) · 作者公告 | [代码](https://github.com/moonshine-ai/moonshine) | [模型卡](https://huggingface.co/moonshine-ai/moonshine-tiny) | HF 张量统计 27.1M。 | — | — | — | ⚪ 待核实 |
| [Whisper.cpp](https://github.com/ggml-org/whisper.cpp)<br>[详情](#asr-12)<br><sub>C/C++ 量化推理后端；比较 CPU 回退与分窗策略。 · 来源：ggml-org/whisper.cpp</sub> | [2023-03-22](https://huggingface.co/ggerganov/whisper.cpp) · HF 权重建仓 | [代码](https://github.com/ggml-org/whisper.cpp) | [模型卡](https://huggingface.co/ggerganov/whisper.cpp) | — | 默认格式 tiny / base / small 的磁盘占用 75 / 142 / 466 MiB，运行内存约 273 / 388 / 852 MB。 | — | — | ⚪ 待核实 |
| [Conv-Emformer Transducer](https://github.com/k2-fsa/icefall)<br>[详情](#asr-13)<br><sub>中文 WenetSpeech 小型流式候选，与 Zipfor · 来源：k2-fsa/icefall</sub> | [2022-12-08](https://huggingface.co/csukuangfj/icefall-asr-wenetspeech-conv-emformer-transducer-stateless-small-2022-12-08) · HF 权重建仓 | [代码](https://github.com/k2-fsa/icefall) | [模型卡](https://huggingface.co/csukuangfj/icefall-asr-wenetspeech-conv-emformer-transducer-stateless-small-2022-12-08) | — | — | — | 中文 | ⚪ 待核实 |
| [WeNet / U2](https://github.com/wenet-e2e/wenet)<br>[详情](#asr-03)<br><sub>共享流式/离线编码器；中文训练和部署框架。 · 来源：wenet-e2e/wenet</sub> | [2021](https://github.com/wenet-e2e/wenet) · WeNet 论文 | [代码](https://github.com/wenet-e2e/wenet) | — | — | — | — | 中文 | ⚪ 待核实 |
| **[faster-whisper / small](https://github.com/SYSTRAN/faster-whisper)**<br><sub>CTranslate2 加速 Whisper · 离线模型；切块工程流式<br>来源：SYSTRAN/faster-whisper / Systran/faster-whisper-small</sub> | 2023-11-23 · HF 建仓 | [代码](https://github.com/SYSTRAN/faster-whisper) | [模型卡](https://huggingface.co/Systran/faster-whisper-small) | — | — | — | 中/英等 | ⚪ 待核实 |
| **[WhisperX](https://github.com/m-bain/whisperX)**<br><sub>批量转写、词级对齐与分说话人 · 非流式<br>来源：m-bain/whisperX</sub> | 2023 · 论文 | [代码](https://github.com/m-bain/whisperX) | — | — | — | — | 多语种（对齐依模型） | ⚪ 待核实 |
| **[Vosk API](https://github.com/alphacep/vosk-api)**<br><sub>轻量离线端侧连续识别 · 流式<br>来源：alphacep/vosk-api</sub> | 2019-09-03 · 建仓 | [代码](https://github.com/alphacep/vosk-api) | — | — | — | — | 中/英等 20+ | ⚪ 待核实 |
| **[Distil-Whisper large-v3](https://github.com/huggingface/distil-whisper)**<br><sub>蒸馏 Whisper 英文识别 · 离线；非中文<br>来源：huggingface/distil-whisper / distil-whisper/distil-large-v3</sub> | 2024-03-21 · HF 建仓 | [代码](https://github.com/huggingface/distil-whisper) | [模型卡](https://huggingface.co/distil-whisper/distil-large-v3) | 756M | 短段 WER 9.7%；长段 sequential 10.8% | 相对加速 6.3×（模型卡） | 英语 | ⚪ 待核实 |
| **[Sherpa-NCNN / 双语小型 Zipformer](https://github.com/k2-fsa/sherpa-ncnn)**<br><sub>NCNN 端侧流式识别实现 · 流式；非独立新架构<br>来源：k2-fsa/sherpa-ncnn / csukuangfj/sherpa-ncnn-streaming-zipformer-small-bilingual-zh-en-2023-02-16</sub> | 2023-02-16 · HF 建仓 | [代码](https://github.com/k2-fsa/sherpa-ncnn) | [模型卡](https://huggingface.co/csukuangfj/sherpa-ncnn-streaming-zipformer-small-bilingual-zh-en-2023-02-16) | — | — | — | 中/英 | ⚪ 待核实 |
| **[Nemotron 3.5 ASR Streaming 0.6B](https://github.com/NVIDIA/NeMo-Speech.cpp)**<br><sub>缓存真流式与批量双模式<br>来源：NVIDIA/NeMo-Speech.cpp / nvidia/nemotron-3.5-asr-streaming-0.6b</sub> | 2026-06-04 · 模型卡发布 | [代码](https://github.com/NVIDIA/NeMo-Speech.cpp) | [模型卡](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b) | 600M；HF 张量638M | — | 80/160/320/560/1120 ms 可配置块长（不等于实测延迟） | 普通话及多语 | ⚪ 待核实 |
| **[FireRedASR2-AED](https://github.com/FireRedTeam/FireRedASR2S)**<br><sub>中文离线AED；社区CTC不是此检查点<br>来源：FireRedTeam/FireRedASR2S / FireRedTeam/FireRedASR2-AED</sub> | 2026-02-12 · 发布 | [代码](https://github.com/FireRedTeam/FireRedASR2S) | [模型卡](https://huggingface.co/FireRedTeam/FireRedASR2-AED) | — | 4普通话集平均CER 3.05%；19方言集11.67% | H20 TensorRT-LLM 相对 PyTorch 12.7×（AISHELL-1） | 中/英/方言 | ⚪ 待核实 |
| **[Granite Speech 5.0 TurboCTC](https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc)**<br><sub>紧凑CTC；中文不支持，流式待核<br>来源：handy-computer/transcribe.cpp / ibm-granite/granite-speech-5.0-470m-turboctc</sub> | 2026-10-21 · 多语版本 | [代码](https://github.com/handy-computer/transcribe.cpp) | [模型卡](https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc) | 470M | 英文九集平均WER 5.51% | — | 英/法/德/西/葡/意/日 | ⚪ 待核实 |
| [wav2vec 2.0 Base 960h](https://github.com/facebookresearch/fairseq)<br>[详情](#asr-classic-wav2vec2)<br><sub>预训练编码器＋CTC 英语识别 · 来源：facebookresearch/fairseq / facebook/wav2vec2-base-960h</sub> | [2020-06](https://arxiv.org/abs/2006.11477) · 论文首发 | [代码](https://github.com/facebookresearch/fairseq) | [模型卡](https://huggingface.co/facebook/wav2vec2-base-960h) | 94.4M（HF 张量） | — | — | 英语 | ⚪ 待核实 |
| [HuBERT Large LS960 FT](https://github.com/facebookresearch/fairseq)<br>[详情](#asr-classic-hubert)<br><sub>自监督语音表征，微调后用于 ASR · 来源：facebookresearch/fairseq / facebook/hubert-large-ls960-ft</sub> | [2021-06](https://arxiv.org/abs/2106.07447) · 论文首发 | [代码](https://github.com/facebookresearch/fairseq) | [模型卡](https://huggingface.co/facebook/hubert-large-ls960-ft) | — | — | — | 英语 | ⚪ 待核实 |
| [MMS-1B-All](https://github.com/facebookresearch/fairseq)<br>[详情](#asr-classic-mms)<br><sub>多语种 CTC；按语言加载 adapter · 来源：facebookresearch/fairseq / facebook/mms-1b-all</sub> | [2023-05-27](https://huggingface.co/facebook/mms-1b-all) · HF 建仓 | [代码](https://github.com/facebookresearch/fairseq) | [模型卡](https://huggingface.co/facebook/mms-1b-all) | 约 1B（模型卡） | — | — | 1162 语，含中文 | ⚪ 待核实 |
| [SeamlessStreaming](https://github.com/facebookresearch/seamless_communication)<br>[详情](#asr-classic-seamless)<br><sub>增量识别及翻译，多语流式对照 · 来源：facebookresearch/seamless_communication / facebook/seamless-streaming</sub> | [2023-11-29](https://huggingface.co/facebook/seamless-streaming) · HF 建仓 | [代码](https://github.com/facebookresearch/seamless_communication) | [模型卡](https://huggingface.co/facebook/seamless-streaming) | 2.5B（模型卡） | — | — | 多语，含中文 | ⚪ 待核实 |
| [WavLM Large](https://github.com/microsoft/unilm)<br>[详情](#asr-classic-wavlm)<br><sub>预训练语音表征，需接 ASR 任务头 · 来源：microsoft/unilm / microsoft/wavlm-large</sub> | [2021-10](https://arxiv.org/abs/2110.13900) · 论文首发 | [代码](https://github.com/microsoft/unilm) | [模型卡](https://huggingface.co/microsoft/wavlm-large) | — | — | — | 英语预训练 | ⚪ 待核实 |
| [NeMo Conformer-CTC Small (en-US)](https://github.com/NVIDIA-NeMo/Speech)<br>[详情](#asr-classic-conformer)<br><sub>小型非自回归 CTC 英语识别 · 来源：NVIDIA-NeMo/Speech / nvidia/stt_en_conformer_ctc_small</sub> | [2023-06-12](https://huggingface.co/nvidia/stt_en_conformer_ctc_small) · HF 建仓 | [代码](https://github.com/NVIDIA-NeMo/Speech) | [模型卡](https://huggingface.co/nvidia/stt_en_conformer_ctc_small) | 约 13M | v1.6.0 greedy：LibriSpeech clean/other WER 3.7%/8.1% | — | 英语 | ⚪ 待核实 |

**状态图例：** 🟢 ![官方工程](https://img.shields.io/badge/AXERA-官方-brightgreen) · 🟡 ![同系列](https://img.shields.io/badge/AXERA-同系列-yellow) · 🔵 ![社区](https://img.shields.io/badge/AXERA-社区-blue) · ⚪ ![待核实](https://img.shields.io/badge/AXERA-待核实-lightgrey)

> “—”表示来源未披露或尚未核实；历史数据沿用已有来源，不与本轮重新核验混同。指标列保留原始口径（可能包含多项数据）。

<details>
<summary>选型建议</summary>

- **中文轻量流式：** 中文轻量流式对比 Zipformer、Paraformer、Vosk 与 Sherpa-NCNN。
- **通用离线：** Paraformer-zh 作为中文非自回归基线，faster-whisper、WhisperX 用作长音频对照。
- **研究对比：** Distil-Whisper large-v3 为英文蒸馏基线，不作为中文候选。

</details>

<details>
<summary>补充说明与收录口径</summary>

- 2019 年至今；工程与模型分别计数，同一模型不同部署实现明确标明。旧条目指标和锚点保留于下方历史资料，模型名称改为直达上游。
- 第 2 轮每类新增 5 条。全部候选 GitHub README 已读取，HF 有可用对应卡则附；不以其他任务权重代替当前模型权重。
- 数据不可横向直接比较，速度需记录芯片、精度、输入范围；具体见[维护协议](../CONTRIBUTING.md)及[本轮检索日志](../docs/search-log-round2.md)。
- [待人工核实清单](../docs/manual-review-round2.md)

</details>

### 历史版本、指标与参数评测

[首页](../README.md)　/　语音识别　·　[适配队列](../BACKLOG.md)　·　[测试口径](../docs/benchmarking.md)

[版本索引](#版本索引) · [指标速览](#指标速览) · [参数与评测](#参数与评测)

> **本栏关注**　中文错字率、首个稳定文本、右视野与尾延迟。记录 chunk、右视野、历史缓存及尾静音，分别报首个 partial、稳定文本延迟、final 延迟。普通话报 CER、英语报 WER；保留数据集、标点/数字归一化规则。

#### 版本索引

历史版本索引（含 Paraformer 与 Cohere 补录）。点击日期查看出处，点击模型名称进入上游工程或模型卡；点击「详情」查看本站参数、质量和速度。权重建仓日期仅表示该仓的创建时间。

| 模型 / 工程 | 时间及依据 | 上游入口 | AXERA 适配 |
|---|---|---|---|
| [Cohere Transcribe 2 Nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) · [详情](#asr-cohere-transcribe2-nano) | [2026-12-04](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) · HF 权重建仓 | [推理工程](https://github.com/SoundsGoodAI/fast-gpu-asr) · [模型卡](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) | ⚪ 待核实 |
| [MOSS-Transcribe-Diarize](https://github.com/OpenMOSS/MOSS-Transcribe-Diarize) · [详情](#asr-10) | [2026-07-09](https://github.com/OpenMOSS/MOSS-Transcribe-Diarize) · 版本发布 | [代码](https://github.com/OpenMOSS/MOSS-Transcribe-Diarize) · [模型卡](https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/MOSS-Transcribe-Diarize-0.9B) · [AX8860 官方包](https://huggingface.co/AXERA-TECH/MOSS-Transcribe-Diarize-0.9B-AX8860-llama.cpp) |
| [Qwen3-ASR-0.6B](https://github.com/QwenLM/Qwen3-ASR) · [详情](#asr-07) | [2026-01-29](https://github.com/QwenLM/Qwen3-ASR) · 版本发布 | [代码](https://github.com/QwenLM/Qwen3-ASR) · [模型卡](https://huggingface.co/Qwen/Qwen3-ASR-0.6B) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3-ASR-0.6B-AX650-C64-P448-CTX2047) |
| [Moonshine Streaming Tiny](https://github.com/moonshine-ai/moonshine) · [详情](#asr-11) | [2026-01-06](https://huggingface.co/moonshine-ai/moonshine-streaming-tiny) · HF 权重建仓 | [代码](https://github.com/moonshine-ai/moonshine) · [模型卡](https://huggingface.co/moonshine-ai/moonshine-streaming-tiny) | ⚪ 待核实 |
| [Fun-ASR](https://github.com/QwenAudio/Fun-ASR) · [详情](#asr-09) | [2025-12-15](https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512) · HF 权重建仓 | [代码](https://github.com/QwenAudio/Fun-ASR) · [模型卡](https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Fun-ASR.AXERA) |
| [FireRedASR AED-L](https://github.com/FireRedTeam/FireRedASR) · [详情](#asr-06) | [2025-01-24](https://github.com/FireRedTeam/FireRedASR) · 版本发布 | [代码](https://github.com/FireRedTeam/FireRedASR) · [模型卡](https://huggingface.co/FireRedTeam/FireRedASR-AED-L) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/FireRedASR-AED) |
| [Moonshine](https://github.com/moonshine-ai/moonshine) · [详情](#asr-04) | [2024-10-21](https://petewarden.com/2024/10/21/introducing-moonshine-the-new-state-of-the-art-for-speech-to-text/) · 作者公告 | [代码](https://github.com/moonshine-ai/moonshine) · [模型卡](https://huggingface.co/moonshine-ai/moonshine-tiny) | ⚪ 待核实 |
| [SenseVoiceSmall](https://github.com/QwenAudio/SenseVoice) · [详情](#asr-05) | [2024-07](https://arxiv.org/abs/2407.04051) · 技术报告 | [代码](https://github.com/QwenAudio/SenseVoice) · [模型卡](https://huggingface.co/FunAudioLLM/SenseVoiceSmall) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/ax_asr_api) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/SenseVoice) |
| [Paraformer-streaming](https://github.com/modelscope/FunASR) · [详情](#asr-02) | [2024-02-01](https://huggingface.co/funasr/paraformer-zh-streaming) · HF 权重建仓 | [代码](https://github.com/modelscope/FunASR) · [模型卡](https://huggingface.co/funasr/paraformer-zh-streaming) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/paraformer-zh.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/paraformer-zh.AXERA) |
| [Paraformer-zh（非流式）](https://github.com/modelscope/FunASR) · [详情](#asr-paraformer-offline) | [2024-02-01](https://huggingface.co/funasr/paraformer-zh) · HF 权重建仓 | [代码](https://github.com/modelscope/FunASR) · [模型卡](https://huggingface.co/funasr/paraformer-zh) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/paraformer-zh.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/paraformer-zh.AXERA) |
| [Zipformer / streaming transducer](https://github.com/k2-fsa/icefall) · [详情](#asr-01) | [2023-06-15](https://huggingface.co/pkufool/icefall-asr-zipformer-streaming-wenetspeech-20230615) · HF 权重建仓 | [代码](https://github.com/k2-fsa/icefall) · [模型卡](https://huggingface.co/pkufool/icefall-asr-zipformer-streaming-wenetspeech-20230615) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/zipformer.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/Zipformer.axera) |
| [Whisper.cpp](https://github.com/ggml-org/whisper.cpp) · [详情](#asr-12) | [2023-03-22](https://huggingface.co/ggerganov/whisper.cpp) · HF 权重建仓 | [代码](https://github.com/ggml-org/whisper.cpp) · [模型卡](https://huggingface.co/ggerganov/whisper.cpp) | ⚪ 待核实 |
| [Sherpa-ONNX](https://github.com/k2-fsa/sherpa-onnx) · [详情](#asr-14) | [2023-02-16](https://github.com/k2-fsa/sherpa-onnx) · 中英流式模型版本 | [代码](https://github.com/k2-fsa/sherpa-onnx) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Sherpa-onnx.axera) |
| [Conv-Emformer Transducer](https://github.com/k2-fsa/icefall) · [详情](#asr-13) | [2022-12-08](https://huggingface.co/csukuangfj/icefall-asr-wenetspeech-conv-emformer-transducer-stateless-small-2022-12-08) · HF 权重建仓 | [代码](https://github.com/k2-fsa/icefall) · [模型卡](https://huggingface.co/csukuangfj/icefall-asr-wenetspeech-conv-emformer-transducer-stateless-small-2022-12-08) | ⚪ 待核实 |
| [Whisper](https://github.com/openai/whisper) · [详情](#asr-08) | [2022-09-26](https://huggingface.co/openai/whisper-small) · HF 权重建仓 | [代码](https://github.com/openai/whisper) · [模型卡](https://huggingface.co/openai/whisper-small) | 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Whisper) |
| [WeNet / U2](https://github.com/wenet-e2e/wenet) · [详情](#asr-03) | [2021](https://github.com/wenet-e2e/wenet) · WeNet 论文 | [代码](https://github.com/wenet-e2e/wenet) | ⚪ 待核实 |
| [wav2vec 2.0 Base 960h](https://github.com/facebookresearch/fairseq) · [详情](#asr-classic-wav2vec2) | [2020-06](https://arxiv.org/abs/2006.11477) · 论文首发 | [代码](https://github.com/facebookresearch/fairseq) · [模型卡](https://huggingface.co/facebook/wav2vec2-base-960h) | ⚪ 待核实 |
| [HuBERT Large LS960 FT](https://github.com/facebookresearch/fairseq) · [详情](#asr-classic-hubert) | [2021-06](https://arxiv.org/abs/2106.07447) · 论文首发 | [代码](https://github.com/facebookresearch/fairseq) · [模型卡](https://huggingface.co/facebook/hubert-large-ls960-ft) | ⚪ 待核实 |
| [MMS-1B-All](https://github.com/facebookresearch/fairseq) · [详情](#asr-classic-mms) | [2023-05-27](https://huggingface.co/facebook/mms-1b-all) · HF 建仓 | [代码](https://github.com/facebookresearch/fairseq) · [模型卡](https://huggingface.co/facebook/mms-1b-all) | ⚪ 待核实 |
| [SeamlessStreaming](https://github.com/facebookresearch/seamless_communication) · [详情](#asr-classic-seamless) | [2023-11-29](https://huggingface.co/facebook/seamless-streaming) · HF 建仓 | [代码](https://github.com/facebookresearch/seamless_communication) · [模型卡](https://huggingface.co/facebook/seamless-streaming) | ⚪ 待核实 |
| [WavLM Large](https://github.com/microsoft/unilm) · [详情](#asr-classic-wavlm) | [2021-10](https://arxiv.org/abs/2110.13900) · 论文首发 | [代码](https://github.com/microsoft/unilm) · [模型卡](https://huggingface.co/microsoft/wavlm-large) | ⚪ 待核实 |
| [NeMo Conformer-CTC Small (en-US)](https://github.com/NVIDIA-NeMo/Speech) · [详情](#asr-classic-conformer) | [2023-06-12](https://huggingface.co/nvidia/stt_en_conformer_ctc_small) · HF 建仓 | [代码](https://github.com/NVIDIA-NeMo/Speech) · [模型卡](https://huggingface.co/nvidia/stt_en_conformer_ctc_small) | ⚪ 待核实 |

#### 指标速览

##### AX650N / AX8860 识别速度

| 模型 | 实现或模式 | RTF ↓ | 适用条件 |
|---|---|---:|---|
| [Paraformer-zh](https://github.com/modelscope/FunASR) | AX650N / AX8860 C++（非流式） | 0.023 / 0.014 | test50 |
| [Paraformer-streaming](https://github.com/modelscope/FunASR) | AX650N / AX8860 C++（流式） | 0.066 / 0.054 | test50；600 ms chunk |
| [Zipformer](https://github.com/k2-fsa/icefall) | C++ / Python | 0.039 / 0.173 | 16 kHz 单声道 |
| [SenseVoiceSmall](https://github.com/QwenAudio/SenseVoice) | 工程流式 / 非流式 | 0.11 / 0.014 | Pulsar2 7.0 |
| [FireRedASR AED-L](https://github.com/FireRedTeam/FireRedASR) | C++ | 0.225 | 4 条音频 |

RTF 衡量处理一秒输入所需的时间。首个稳定文本何时出现，还要看分块、右视野和端点策略。

#### 参数与评测

HF 张量统计可能只覆盖一个组件。质量指标随数据集和版本变化；板端延迟受芯片、核数、缓存与输入长度影响。

<a id="asr-cohere-transcribe2-nano"></a>

##### Cohere Transcribe 2 Nano

**推理模式**　非流式分段转写；服务吞吐不代表实时缓存流式。

- **参数 / 语言**　450M（作者口径）；14 语（含普通话）。
- **公开指标**　FLEURS 14 语平均错误率 4.51%；普通话 CER 8.83%；英文 WER 3.95%。
- **速度 / 适配**　H100 vLLM 长音频并发 128：8120 RTFx（时间戳 6115 RTFx）；非单流延迟。Apache-2.0 权重；作者模型卡推荐上述 GPU 批推理工程。优先验证中文 CER、动态长度、强制对齐与峰值内存。
- **来源**　[推理工程](https://github.com/SoundsGoodAI/fast-gpu-asr) · [模型卡](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) · ⚪ 待核实

<a id="asr-10"></a>

##### MOSS-Transcribe-Diarize

**推理模式**　非流式。整段录音输入，联合生成转写和说话人时间戳。 **AXERA**　整段录音（AX650 / AX8860）。

约 0.9B；识别并做说话人归属。

- **权重规模**　HF 张量统计 908.5M。
- **公开指标**　0.9B，单次录音最长 90 分钟，支持 50+ 语言。
- **部署与评测记录**　AX650，30 s 输入，encoder 588 ms、TTFT 1.93 s（476 token），W8A16 6.33 tok/s，CMM 3.3 GiB。
- **来源**　[代码](https://github.com/OpenMOSS/MOSS-Transcribe-Diarize) · [模型卡](https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize) · 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/MOSS-Transcribe-Diarize-0.9B)

- **2026-12-09 AX8860 新包**　NPU4、FP8 文本及 BF16 音频；30 s encoder 约 126 ms；58 s 输入 C++ server 总 3.32 s、TTFT 1.04 s、decode 158.3 tok/s。仍是整段识别与说话人归属，不是原生流式 ASR。[AX8860 官方包](https://huggingface.co/AXERA-TECH/MOSS-Transcribe-Diarize-0.9B-AX8860-llama.cpp)。

<a id="asr-07"></a>

##### Qwen3-ASR-0.6B

**推理模式**　流式＋非流式。同一检查点提供离线转写和 vLLM 流式接口。 **AXERA**　该版本的板端模式待核实。

支持流式推理的多语种 ASR，需独立验证板端增量接口。

- **权重规模**　HF 张量统计 938.0M。
- **公开指标**　上游公共集：AISHELL-2 3.15%，WenetSpeech net / meeting 5.97% / 6.88%；LibriSpeech clean / other WER 2.11% / 4.55%。
- **部署与评测记录**　AX650；另有 AX8860。
- **来源**　[代码](https://github.com/QwenLM/Qwen3-ASR) · [模型卡](https://huggingface.co/Qwen/Qwen3-ASR-0.6B) · 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3-ASR-0.6B-AX650-C64-P448-CTX2047)

<a id="asr-11"></a>

##### Moonshine Streaming Tiny

**推理模式**　流式。流式检查点；中间结果依赖实时运行库，具体后端单列。 **AXERA**　待核实。

34M；原生流式，英文端侧基线。

- **权重规模**　HF 张量统计 44.1M。
- **部署与评测记录**　LibriSpeech clean/other WER 4.49%/12.09%。
- **来源**　[代码](https://github.com/moonshine-ai/moonshine) · [模型卡](https://huggingface.co/moonshine-ai/moonshine-streaming-tiny)

<a id="asr-09"></a>

##### Fun-ASR

**推理模式**　流式＋非流式。Nano-2512 有离线批处理和 vLLM 流式 SDK，示例 chunk 为 720 ms。 **AXERA**　该版本的板端模式待核实。

中文语音识别；按变体区分流式与整句。

- **公开指标**　Nano-2512 800M；AISHELL-1 / 2 错误率 1.80% / 2.75%。
- **部署与评测记录**　见板端工程。
- **来源**　[代码](https://github.com/QwenAudio/Fun-ASR) · [模型卡](https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Fun-ASR.AXERA)

<a id="asr-06"></a>

##### FireRedASR AED-L

**推理模式**　非流式。AED-L 批量识别完整音频。 **AXERA**　整句（AX650N）。

中文离线精度基线；AED-L。

- **公开指标**　1.1B；AISHELL-1 / AISHELL-2 CER 0.55% / 2.52%；WenetSpeech net / meeting 4.88% / 4.76%；LibriSpeech clean / other WER 1.93% / 4.44%。
- **部署与评测记录**　AX650N；4 条音频 C++ RTF 0.225。
- **来源**　[代码](https://github.com/FireRedTeam/FireRedASR) · [模型卡](https://huggingface.co/FireRedTeam/FireRedASR-AED-L) · 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/FireRedASR-AED)

<a id="asr-04"></a>

##### Moonshine

**推理模式**　非流式。初代 Tiny 从完整输入特征生成转写。 **AXERA**　待核实。

短语音低延迟参照；按具体 checkpoint 核对语言。

- **权重规模**　HF 张量统计 27.1M。
- **评测数据**　初代 Tiny 27.1M，LibriSpeech clean / other WER 4.52% / 11.71%，八项平均 12.66%。[论文表 1、3](https://arxiv.org/html/2410.15608v2)
- **来源**　[代码](https://github.com/moonshine-ai/moonshine) · [模型卡](https://huggingface.co/moonshine-ai/moonshine-tiny)

<a id="asr-05"></a>

##### SenseVoiceSmall

**推理模式**　整句（上游）／增量（AX 工程）。上游以整句或 VAD 分段识别；增量结果见 AX 部署包。 **AXERA**　部署包双模式；另一个 AX 代码仓仅整句。

中英文等；VAD 分段识别可作低延迟基线。

- **部署与评测记录**　AX650N Pulsar2 7.0：工程流式 RTF 0.11，非流式 0.014；另支持 AX630C/AX620Q。
- **来源**　[代码](https://github.com/QwenAudio/SenseVoice) · [模型卡](https://huggingface.co/FunAudioLLM/SenseVoiceSmall) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/ax_asr_api) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/SenseVoice)

<a id="asr-02"></a>

##### Paraformer-streaming

**推理模式**　流式。指定 streaming 检查点，按块传入音频并复用 cache。 **AXERA**　🟢 AX650N NPU3 / AX8860 NPU4。

中文增量识别；记录 chunk、右视野、partial/final 延迟。

- **参数 / 语言**　220M；中英；16 kHz（模型卡）。
- **公开指标**　示例配置 [0,10,5]：每单位 60 ms，chunk 600 ms、右视野 300 ms；非板端实测延迟。[上游同系列 online CER 基准](https://github.com/modelscope/FunASR/blob/main/benchmarks/benchmark_pipeline_cer.md)：AISHELL-1 test 3.34%、WenetSpeech meeting/net 10.64%/7.78%。
- **来源**　[代码](https://github.com/modelscope/FunASR) · [模型卡](https://huggingface.co/funasr/paraformer-zh-streaming) · [AXERA 检索记录](../docs/search-log-2026-12-09-paraformer.md)。

- **2026-12-09 官方适配**　AX650N NPU3 / AX8860 NPU4；test50 C++ CER 3.35% / 3.58%，RTF 0.066 / 0.054，首字计算均为 60 ms（不含 600 ms 采音及右视野）。Python RTF 0.257 / 0.094。增量 encoder cache、decoder cache，5 组 encoder + decoder 图。🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/paraformer-zh.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/paraformer-zh.AXERA)。

<a id="asr-paraformer-offline"></a>

##### Paraformer-zh（非流式）

**推理模式**　非流式权重；与 streaming 检查点区分。**AXERA**　🟢 AX650N NPU3 / AX8860 NPU4。

- **参数 / 语言**　220M；中英；16 kHz；训练 60,000+ 小时（模型卡）。
- **公开指标**　[同系列 Paraformer-large offline 基准](https://github.com/modelscope/FunASR/blob/main/benchmarks/benchmark_pipeline_cer.md)：AISHELL-1 test CER 1.94%、WenetSpeech meeting/net 7.01%/6.66%。尚未独立确认与 HF 权重逐文件一致。
- **速度**　模型卡称 GPU 120× 实时，未注明芯片或批量；原权重支持 ONNX 导出。AXERA 已发布对应非流式预编译包；仍需回归 CIF、动态长度和量化误差。
- **来源**　[代码](https://github.com/modelscope/FunASR) · [模型卡](https://huggingface.co/funasr/paraformer-zh) · [论文](https://arxiv.org/abs/2206.08317) · [人工核实](../docs/manual-review-2026-12-09-paraformer.md)。

- **2026-12-09 官方适配**　AX650N NPU3 / AX8860 NPU4；test50 C++ CER 2.34% / 2.47%，RTF 0.023 / 0.014，平均整段耗时 90 / 54 ms；Python RTF 0.039 / 0.029。官方离线包单段 ≤18 s。🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/paraformer-zh.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/paraformer-zh.AXERA)。前一轮待核记录为历史，不代表当前状态。

<a id="asr-01"></a>

##### Zipformer / streaming transducer

**推理模式**　流式。WenetSpeech 流式 transducer，编码器按块更新。 **AXERA**　流式（AX650N）。

中文流式 transducer；维护 encoder cache 与 predictor 状态。

- **部署与评测记录**　AX650N C++ RTF 0.039，Python 0.173。
- **来源**　[代码](https://github.com/k2-fsa/icefall) · [模型卡](https://huggingface.co/pkufool/icefall-asr-zipformer-streaming-wenetspeech-20230615) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/zipformer.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/Zipformer.axera)

<a id="asr-12"></a>

##### Whisper.cpp

**推理模式**　流式＋非流式。工程支持文件转写和麦克风周期性重算窗口；流式项为工程级滚动识别。 **AXERA**　待核实。

C/C++ 量化推理后端；比较 CPU 回退与分窗策略。

- **公开指标**　默认格式 tiny / base / small 的磁盘占用 75 / 142 / 466 MiB，运行内存约 273 / 388 / 852 MB。
- **来源**　[代码](https://github.com/ggml-org/whisper.cpp) · [模型卡](https://huggingface.co/ggerganov/whisper.cpp)

<a id="asr-14"></a>

##### Sherpa-ONNX

**推理模式**　流式＋非流式（框架级）。运行框架含 online/offline 两类模型，具体检查点分别选取。 **AXERA**　按模型与可执行程序核对。

运行框架；包含 online/offline ASR，板端支持模型以适配仓为准。

- **公开指标**　中文流式 Zipformer 示例提供 14M 权重；框架本身无统一参数量。
- **来源**　[代码](https://github.com/k2-fsa/sherpa-onnx) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Sherpa-onnx.axera)

<a id="asr-13"></a>

##### Conv-Emformer Transducer

**推理模式**　流式。中文 Conv-Emformer transducer 的流式配方。 **AXERA**　待核实。

中文 WenetSpeech 小型流式候选，与 Zipformer 同音频对比 CER、尾延迟。

- **评测数据**　当前版本的质量与速度数值待核实。
- **来源**　[代码](https://github.com/k2-fsa/icefall) · [模型卡](https://huggingface.co/csukuangfj/icefall-asr-wenetspeech-conv-emformer-transducer-stateless-small-2022-12-08)

<a id="asr-08"></a>

##### Whisper

**推理模式**　非流式。原版按音频窗口解码；长录音逐窗转写。 **AXERA**　整段文件示例。

多语种；tiny 到 large 系列，固定窗口与重叠切块需单测。

- **权重规模**　HF 张量统计 241.7M。
- **公开指标**　上游 multilingual tiny / base / small 为 39M / 74M / 244M；单窗口 30 s。
- **部署与评测记录**　官方包变体见链接。
- **来源**　[代码](https://github.com/openai/whisper) · [模型卡](https://huggingface.co/openai/whisper-small) · 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Whisper)

<a id="asr-03"></a>

##### WeNet / U2

**推理模式**　流式＋非流式。U2 共享编码器，可配置流式分块或整句上下文。 **AXERA**　待核实。

共享流式/离线编码器；中文训练和部署框架。

- **评测数据**　U2++ 变体在 AISHELL-1 上非流式 CER 4.63%，320 ms 延迟流式配置 CER 5.05%。[U2++ 论文](https://arxiv.org/abs/2106.05642)
- **来源**　[代码](https://github.com/wenet-e2e/wenet)

[↑ 返回版本索引](#版本索引)　·　[全部专栏](../README.md)


<a id="asr-classic-wav2vec2"></a>

##### wav2vec 2.0 Base 960h

预训练编码器＋CTC 英语识别。

- **时间及依据**　[2020-06](https://arxiv.org/abs/2006.11477) · 论文首发。
- **上游入口**　[代码](https://github.com/facebookresearch/fairseq) · [模型卡](https://huggingface.co/facebook/wav2vec2-base-960h)。
- **参数与评测**　参数：94.4M（HF 张量）；质量：—；速度：—。
- **AXERA 适配**　⚪ 待核实。

<a id="asr-classic-hubert"></a>

##### HuBERT Large LS960 FT

自监督语音表征，微调后用于 ASR。

- **时间及依据**　[2021-06](https://arxiv.org/abs/2106.07447) · 论文首发。
- **上游入口**　[代码](https://github.com/facebookresearch/fairseq) · [模型卡](https://huggingface.co/facebook/hubert-large-ls960-ft)。
- **参数与评测**　参数：—；质量：—；速度：—。
- **AXERA 适配**　⚪ 待核实。

<a id="asr-classic-mms"></a>

##### MMS-1B-All

多语种 CTC；按语言加载 adapter。

- **时间及依据**　[2023-05-27](https://huggingface.co/facebook/mms-1b-all) · HF 建仓。
- **上游入口**　[代码](https://github.com/facebookresearch/fairseq) · [模型卡](https://huggingface.co/facebook/mms-1b-all)。
- **参数与评测**　参数：约 1B（模型卡）；质量：—；速度：—。
- **AXERA 适配**　⚪ 待核实。

<a id="asr-classic-seamless"></a>

##### SeamlessStreaming

增量识别及翻译，多语流式对照。

- **时间及依据**　[2023-11-29](https://huggingface.co/facebook/seamless-streaming) · HF 建仓。
- **上游入口**　[代码](https://github.com/facebookresearch/seamless_communication) · [模型卡](https://huggingface.co/facebook/seamless-streaming)。
- **参数与评测**　参数：2.5B（模型卡）；质量：—；速度：—。
- **AXERA 适配**　⚪ 待核实。

<a id="asr-classic-wavlm"></a>

##### WavLM Large

预训练语音表征，需接 ASR 任务头。

- **时间及依据**　[2021-10](https://arxiv.org/abs/2110.13900) · 论文首发。
- **上游入口**　[代码](https://github.com/microsoft/unilm) · [模型卡](https://huggingface.co/microsoft/wavlm-large)。
- **参数与评测**　参数：—；质量：—；速度：—。
- **AXERA 适配**　⚪ 待核实。

<a id="asr-classic-conformer"></a>

##### NeMo Conformer-CTC Small (en-US)

小型非自回归 CTC 英语识别。

- **时间及依据**　[2023-06-12](https://huggingface.co/nvidia/stt_en_conformer_ctc_small) · HF 建仓。
- **上游入口**　[代码](https://github.com/NVIDIA-NeMo/Speech) · [模型卡](https://huggingface.co/nvidia/stt_en_conformer_ctc_small)。
- **参数与评测**　参数：约 13M；质量：v1.6.0 greedy：LibriSpeech clean/other WER 3.7%/8.1%；速度：—。
- **AXERA 适配**　⚪ 待核实。


