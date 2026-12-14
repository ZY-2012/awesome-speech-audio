<!-- FILE: BACKLOG.md -->
# 下一批适配候选

[返回首页](README.md)　·　[更新记录](CHANGELOG.md)

## 本轮适配优先级

2026-12-14 更新（保留上轮候选）。按“有无可复用板端工程→目标语言→是否真流式→工作量”排先后。

| 优先 | 建议动作 | 对照工程 | 第一项验收 |
|---|---|---|---|
| 1 · TTS 新适配预研 | [Hojo-TTS-Light V2](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2) · [详情](topics/tts.md#tts-hojo-v2)：优先复现公开 ONNX | [旧 40M AX 包](https://huggingface.co/AXERA-TECH/Hojo-TTS-Light)（非同检查点） | 逐模块数值一致性、参考音色 cache、中文 CER/SIM、首 PCM 与持续 RTF |
| 1 · TTS CPU 基线 | [Paradee-zh 8M](https://github.com/green-dalii/paradee-zh) · [详情](topics/tts.md#tts-paradee-zh)：先跑 ARM 纯 Rust/ONNX | Kokoro 固定音色 | 真实中文及混读 CER、主观听感、内存、首 PCM；拆分句级与逐帧 |
| 2 · ASR 回归 | [Paraformer 双模式官方工程](https://github.com/AXERA-TECH/paraformer-zh.AXERA) | AX650N / AX8860 官方 C++ | 同集 CER/RTF、稳定 partial、端点到 final、长时 cache；不重复适配 |
| 1 · TTS 新适配预研 | [Spark-TTS 0.5B](https://huggingface.co/SparkAudio/Spark-TTS-0.5B)：先查 codec 能否增量解码，再决定投入 | [M5-TTS](https://github.com/ASLP-lab/M5-TTS) / [Hojo-TTS-Light](https://github.com/HojoAI/Hojo-TTS-Light/tree/main/Hojo-TTS-Light-40M)（已适配） | 同一中文长句比较首 PCM、峰值内存、边界声；若只支持句级，明确标记 |
| 1 · TTS 性能优化 | [CuteTTS-Lite](https://huggingface.co/AXERA-TECH/CuteTTS.AXERA/tree/cutetts-lite) 已有单核分支，优先复用 | main 与 lite 固定 NPU1、同一音色缓存 | 复核中文 RTF 0.699、TTFA 1.14 s；分别报词错和相似度 |
| 2 · 流式 ASR | [中文小型 Conv-Emformer](https://github.com/k2-fsa/icefall) · [详情](topics/asr.md#asr-13) 对照已适配的 Zipformer | 固定普通话近讲/远讲录音及 chunk | CER、稳定 partial 延迟、final 延迟、持续运行 RTF |
| 3 · 中文助手 | [LFM3-Omni-2B](https://huggingface.co/LiquidAI/LFM3-Omni-2B) 先测语音输入、文本回复；通过后移植 | [AX650 官方级联](https://github.com/AXERA-TECH/asr-llm-tts-chain) 固定同一 TTS | 三轮中文条件纠正、停说至首 PCM、静置/峰值内存 |

[超分专栏：AX650 / AX8850 已适配工程](topics/sr.md)用于量化回归；FastWave 有社区板测但实时性仍待优化。

## 下一批适配候选与验收指标

> 难度为预研估计；以下不代表官方已适配。优先中文、可流式、模型体量与 AX650N/AX8850 内存可行性。

| 优先级 | 候选/入口 | 建议验收指标 | 难度 |
|---|---|---|---|
| P0 | [Hojo-TTS-Light V2](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2) · [旧系列代码；新 V2 入口待核](https://github.com/HojoAI/Hojo-TTS-Light) | ONNX prefill/decode、单步 DiT、增量 VAE；全栈内存、中文 CER/SIM、真实首 PCM | 中高 |
| P0 | [Paradee-zh 8M](https://huggingface.co/greenerdalii/paradee-zh-8m-bilingual) · [GitHub](https://github.com/green-dalii/paradee-zh) | ARM CPU RTF/TTFA、RSS、固定音色实测；确认原生流式后评估 NPU | 低中 |
| P1 | [Cohere Transcribe 2 Nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) · [推理工程](https://github.com/SoundsGoodAI/fast-gpu-asr) | 与 Paraformer 比较同集 CER、流式不可默认；对齐/timestamps、端侧峰值内存 | 中高 |
| P2 · 研究 | [VoXtream3](https://huggingface.co/herimor/voxtream3) · [GitHub](https://github.com/herimor/voxtream) | 真文本增量→PCM、RTX/ARM CPU RTF；权重非商用，不作为商用 demo | 高 |
| P2 · 预研 | [Ming-3.0-audio-tiny](https://huggingface.co/inclusionAI/Ming-3.0-audio-tiny) · [GitHub](https://github.com/inclusionAI/Ming-3.0-audio-flash) | 总 9.3B、激活 2.7B；量化后总内存、中文三轮、多模块首包；不是轻量全双工已证实 | 高 |
| P0 | [XTTS-v2](https://github.com/coqui-ai/TTS) · [HF](https://huggingface.co/coqui/XTTS-v2) | 中文 CER、音色 SIM、TTFA、RTF、峰值内存；权重授权先核 | 高 |
| P0 | [Matcha-TTS](https://github.com/shivammehta25/Matcha-TTS) | ONNX 声学模型＋声码器 RTF；中文需训练或权重验证 | 中 |
| P0 | [SeamlessStreaming](https://github.com/facebookresearch/seamless_communication) · [HF](https://huggingface.co/facebook/seamless-streaming) | 中文 CER、partial/final、chunk 与状态内存；先评估体量 | 高 |
| 已适配 · 回归 | [Paraformer-zh-streaming](https://huggingface.co/funasr/paraformer-zh-streaming) · [非流式](https://huggingface.co/funasr/paraformer-zh) · [AXERA 工程](https://github.com/AXERA-TECH/paraformer-zh.AXERA) | AX650N/AX8860 C++：流式 RTF 0.066/0.054；离线 0.023/0.014；继续优化采音到稳定 partial 与 final | 低中 |
| P1 | [Mini-Omni](https://github.com/gpt-omni/mini-omni) · [HF](https://huggingface.co/gpt-omni/mini-omni) | 英文短问答首 PCM；中文单独核实，非直接中文部署候选 | 高 |
| P1 | [FunAudioLLM-APP](https://github.com/QwenAudio/FunAudioLLM-APP) | 中文三轮任务成功率、首 PCM、打断恢复；与现有级联对比 | 中 |
| P2 | [DCCRN](https://github.com/wangtianrui/DCCRN) | 同测试集 PESQ/STOI、连续块状态误差、RTF | 中 |
| P2 | [NVSR](https://github.com/haoheliu/ssr_eval) | 8/16→44.1 kHz LSD；48k 另测，勿混口径 | 中高 |
| P2 | [ERes2Net-base](https://github.com/modelscope/3D-Speaker) | CNCeleb EER、FAR/FRR、单次 embedding 延迟；比较 V2 官方包 | 低中 |
| P2 | [WebRTC VAD](https://github.com/wiseman/py-webrtcvad/blob/master/README.rst) | 噪声误触发、漏检、起止延迟；CPU 参考，不计主表 | 低 |

[测试口径](docs/maintenance.md) · [本轮人工核实清单](docs/manual-review-2026-12-14.md) · [历史核实清单](docs/manual-review-classic.md)
