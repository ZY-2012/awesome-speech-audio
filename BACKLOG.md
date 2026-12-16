# 适配候选与验收

[首页](README.md) · [板端测试口径](docs/benchmarking.md) · [更新记录](CHANGELOG.md)

> 2026-12-17 · AX650/AX650N NPU 可用内存按 8GB 预研；优先中文、真实流式、可复用部署工程。难度为工程估计，未经本次板测。P0 优先验证，P1 预研，P2 观察或研究。

## 本轮适配优先级

| 优先级 | 候选 / 上游 | 对照及第一项验收 | 难度 |
|---|---|---|---|
| P0 | [Hojo-TTS-Light V2](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2) · [详情](topics/tts.md#tts-hojo-v2) | [旧 40M AX 包](https://huggingface.co/AXERA-TECH/Hojo-TTS-Light) 非同检查点；ONNX prefill/decode、单步 DiT、缓存 VAE、中文 CER/SIM/首 PCM/RTF、全链路内存 | 中高 |
| P0 | [Euphon VAD-R](https://huggingface.co/tetiai/euphon-vad-r) · [详情](topics/vad.md#vad-euphon) | TEN-VAD/Silero；AEC 后中文附和与打断、误停率、话轮到首 PCM；先编 FP32/INT8 ONNX | 低中 |
| P0 | [FastEnhancer Students](https://github.com/hernan-lc/fastenhancer-students) · [详情](topics/denoise.md#denoise-fast-students) | [原 AX 工程](https://github.com/AXERA-TECH/fastenhancer.axera)；Tiny/Base 优先，逐帧状态、48k DNSMOS/PESQ/STOI/RTF，Tono9 对照 | 低中 |
| P1 | [Cohere Transcribe 2 Nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) · [社区 ONNX](https://huggingface.co/rjwittams/cohere-transcribe-2-nano-onnx-q4) | Paraformer；同集中文 CER、强制对齐、动态长度、缓存式流式待核、峰值内存 | 中高 |
| P1 | [Voice Isolator CPU](https://huggingface.co/Scicom-intl/voice-isolator-cpu) · [详情](topics/denoise.md#denoise-voice-isolator-cpu) | 10M INT8，中文双人声、目标锁定、远场 CER、VAD 联测 | 中 |
| P1 | [Nemotron 3.5 ASR](https://github.com/NVIDIA/NeMo-Speech.cpp) | Paraformer；普通话缓存流式、partial/final、RTF、并发内存 | 中高 |
| P1 | [中文小型 Conv-Emformer](https://github.com/k2-fsa/icefall) · [详情](topics/asr.md#asr-13) | 已适配 Zipformer；固定近远讲录音、chunk，CER / partial / final / RTF | 中 |
| P1 | [LFM3-Omni-2B](https://huggingface.co/LiquidAI/LFM3-Omni-2B) / [LFM3-Audio-2B](https://huggingface.co/LiquidAI/LFM3-Audio-2B) | [AX650 官方级联](https://github.com/AXERA-TECH/asr-llm-tts-chain)；中文三轮、语音输出/全双工分别测、停说至首 PCM、峰值内存 | 高 |
| P1 | [Spark-TTS 0.5B](https://huggingface.co/SparkAudio/Spark-TTS-0.5B) | M5-TTS / Hojo；先查增量 codec，中文首 PCM、峰值内存、边界声 | 中高 |

## 已适配：回归与性能优化

| 工程 | 当前状态 | 下一项验收 |
|---|---|---|
| [Paradee-zh 8M](https://github.com/ZY-2012/paradee-zh.AXERA) · [AX 权重](https://huggingface.co/HY-2012/paradee-zh.AXERA) · [上游](https://github.com/green-dalii/paradee-zh) | 🔵 AX650N CPU+NPU；作者 C++ RTF 0.055–0.098 | 对照 ARM 纯 CPU；中文混读 CER/听感/首 PCM/内存/并发，区分句级与帧级 |
| [Paraformer 双模式](https://github.com/AXERA-TECH/paraformer-zh.AXERA) · [流式](https://huggingface.co/funasr/paraformer-zh-streaming) · [离线](https://huggingface.co/funasr/paraformer-zh) | 🟢 AX650N/AX8860 C++：流式 RTF 0.066/0.054，离线 0.023/0.014 | 长时 cache、稳定 partial、final、同集 CER；不重复适配 |
| [CuteTTS-Lite](https://huggingface.co/AXERA-TECH/CuteTTS.AXERA/tree/cutetts-lite) / [CuteTTS-distill](https://github.com/OPPO-Mente-Lab/CuteTTS) | 🟢 固定 NPU1、参考音色 cache；Lite RTF 0.699、TTFA 1.14 s | 首 PCM、长句 CER 和音色 SIM 分开复核 |
| [M5-TTS 50M](https://github.com/ASLP-lab/M5-TTS) | 🟢 已有 AX 包；[社区 iOS 权重量化](https://huggingface.co/watertang/M5-TTS-50M-ONNX-iOS-Lite) 不是新检查点 | Backbone/depth_frame/codec 分段性能、首 PCM、权重体积、音质 |
| [超分专栏](topics/sr.md) · [FastWave](https://github.com/Nikait/FastWave) | 多个 AX 官方包与社区实测 | 8/16→48k，LSD、频带、边界声、RTF；FastWave 实时性继续优化 |
| [WeSpeaker](https://github.com/wenet-e2e/wespeaker) | 精确轻量检查点和中文阈值待比 | EER、minDCF、FAR/FRR、embedding 延迟 |

## 下一批适配候选与验收指标

以下是次级预研/研究；不等于具备中文商业部署条件。权重、训练数据及音色许可须分别核验。

| 候选 | 理由 / 验收 | 难度 |
|---|---|---|
| [Phonon](https://github.com/gradium-ai/xn-ptts) · [详情](topics/tts.md#tts-phonon) | 英语真音频增量；4.5/6.8/13.3M 非商用，31M Apache-2.0；蒸馏、完整 codec、首 PCM | 中 |
| [RWKV7 L2](https://github.com/Nice0o0/RWKV-Full-Duplex) · [详情](topics/assistant.md#assistant-rwkv-l2) | 2.9B 控制脑，仍外接 TTS；CUDA 移植、recurrence、内存与中文打断 | 高 |
| [Pravega v1](https://huggingface.co/dheeyantra/pravega-streaming-asr-v1) | 298M 双模式；AISHELL-1 流式 CER 14.7%，暂不优先 | 中 |
| [HarmoChrono v1.2](https://github.com/vovanphuc/HarmoChrono) | 因果增强 / TSE，权重非商用；仅研究对照 | 中 |
| [VoXtream3](https://huggingface.co/herimor/voxtream3) · [代码](https://github.com/herimor/voxtream) | 真文本增量→PCM；RTX/ARM CPU RTF，非商用 | 高 |
| [Ming-3.0-audio-tiny](https://huggingface.co/inclusionAI/Ming-3.0-audio-tiny) · [代码](https://github.com/inclusionAI/Ming-3.0-audio-flash) | 总 9.3B / 激活 2.7B；完整内存、Talker 和中文多轮，非轻量全双工证据 | 高 |
| [XTTS-v2](https://github.com/coqui-ai/TTS) · [HF](https://huggingface.co/coqui/XTTS-v2) | 中文 CER/SIM/TTFA/RTF；权重许可先核 | 高 |
| [Matcha-TTS](https://github.com/shivammehta25/Matcha-TTS) | ONNX 声学模型＋声码器，中文需训练或权重验证 | 中 |
| [SeamlessStreaming](https://github.com/facebookresearch/seamless_communication) · [HF](https://huggingface.co/facebook/seamless-streaming) | 中文 CER、partial/final、chunk 与状态内存；体量先核 | 高 |
| [Mini-Omni](https://github.com/gpt-omni/mini-omni) · [HF](https://huggingface.co/gpt-omni/mini-omni) | 英语短问答首 PCM；中文待核 | 高 |
| [FunAudioLLM-APP](https://github.com/QwenAudio/FunAudioLLM-APP) | 中文三轮、首 PCM、打断恢复；与现有级联对比 | 中 |
| [DCCRN](https://github.com/huyanxin/DeepComplexCRN) | 同集 PESQ/STOI、状态误差、RTF | 中 |
| [NVSR](https://github.com/haoheliu/ssr_eval) | 8/16→44.1 kHz LSD；48k 另测 | 中高 |
| [ERes2Net-base](https://github.com/modelscope/3D-Speaker) | CNCeleb EER、FAR/FRR、embedding 延迟；比较 V2 官方包 | 低中 |
| [WebRTC VAD](https://github.com/wiseman/py-webrtcvad/blob/master/README.rst) | CPU/传统基线；噪声误触发、漏检、起止延迟；不计主表 | 低 |

[本轮检索](docs/search-log-2026-12-17.md) · [本轮人工核实](docs/manual-review-2026-12-17.md) · [历史核实](docs/manual-review-classic.md)
