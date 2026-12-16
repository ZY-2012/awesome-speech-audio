# 2026-12-17 · 人工核实清单

[首页](../README.md) · [检索日志](search-log-2026-12-17.md) · [适配队列](../BACKLOG.md)

## 当期重点

| 项目 | 已确认 | 待完成 |
|---|---|---|
| [Hojo 新 V2](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2) 🟡 | 157M 主体、12.5Hz；旧 40M 非同检查点 | 新 V2 具体运行入口、ONNX 复现、完整参数与板端首 PCM |
| [Euphon VAD-R](https://huggingface.co/tetiai/euphon-vad-r) ⚪ | FP32/INT8 ONNX 实际文件；HF 推理包 Apache-2.0 | Pulsar2 算子、中文打断/附和、误停与 EOT |
| [FastEnhancer Students](https://github.com/hernan-lc/fastenhancer-students) 🟡 | 48k v1.4 ONNX；原 FastEnhancer AX 官方包 | 精确学生图、状态、质量和板端 RTF |
| [Paradee-zh.AXERA](https://github.com/ZY-2012/paradee-zh.AXERA) 🔵 | [社区权重](https://huggingface.co/HY-2012/paradee-zh.AXERA) 确有 head_h512/h1024 NPU3/NPU1 和 CPU ONNX | 实际首 PCM、中文听感、内存和并发；不标官方 |
| [Cohere Nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) ⚪ | 社区编码器 ONNX + WebGPU decoder | 完整 ORT decoder、流式真实支持、中文 CER |
| [Voice Isolator CPU](https://huggingface.co/Scicom-intl/voice-isolator-cpu) ⚪ | 10M/22M ONNX；16k 帧级隔离 | 主人声误锁、LSTM 状态、端侧速度 |
| [Phonon](https://github.com/gradium-ai/xn-ptts) ⚪ | 小型模型及 ONNX 社区转换；仅英语 | 全 codec 参数、许可、中文不适用 |
| [RWKV7 L2](https://github.com/Nice0o0/RWKV-Full-Duplex) ⚪ | W8A16/BF16 和 SenseVoice ONNX；外接 TTS | 全链路内存、NPU recurrence、真实双工交互 |
| [HarmoChrono](https://github.com/vovanphuc/HarmoChrono) ⚪ | v1.2 因果图；预训练权重 NC-SA | 研究评测、中文与板端性能；不作商业 demo |
| [Pravega](https://huggingface.co/dheeyantra/pravega-streaming-asr-v1) ⚪ | 298M，双模式，AISHELL-1 流式 CER 14.7% | 暂次级，比较现有 Paraformer/Zipformer |

## 全库待核与同系列（118 ⚪ + 9 🟡）

由当前主表逐项生成。历史上游/状态继承原证据，不表示本轮逐一重测；点击名称直达上游，点击详情查看现有测量。全部精确状态见八类主表。

<details>
<summary>TTS · 31 项</summary>

| 模型 / 工程 | 上游入口 | 状态 / 证据 |
|---|---|---|
| [VoxCPM 0.5B](https://github.com/OpenBMB/VoxCPM) · [详情](../topics/tts.md#tts-24) | [代码](https://github.com/OpenBMB/VoxCPM) · [模型卡](https://huggingface.co/openbmb/VoxCPM-0.5B) | 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/VoxCPM) |
| [Hojo-TTS-Light V2](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2) · [详情](../topics/tts.md#tts-hojo-v2) | [旧系列代码；新 V2 入口待核](https://github.com/HojoAI/Hojo-TTS-Light) · [模型卡](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2) | 🟡 系列已有 [AX 40M 旧版](https://huggingface.co/AXERA-TECH/Hojo-TTS-Light) |
| [Phonon（4.5M–31M 英语系列）](https://github.com/gradium-ai/xn-ptts) · [详情](../topics/tts.md#tts-phonon) | [代码](https://github.com/gradium-ai/xn-ptts) · [模型卡](https://huggingface.co/gradium/phonon-4.5m-en-9voices) | ⚪ 待核实 |
| [Ming-3.0-tts-0.5B](https://github.com/inclusionAI/Ming-3.0-tts) · [详情](../topics/tts.md#tts-ming3-05b) | [代码](https://github.com/inclusionAI/Ming-3.0-tts) · [模型卡](https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B) | ⚪ 待核实 |
| [VoXtream3](https://github.com/herimor/voxtream) · [详情](../topics/tts.md#tts-voxtream3) | [代码](https://github.com/herimor/voxtream) · [模型卡](https://huggingface.co/herimor/voxtream3) | ⚪ 待核实 |
| [Breeze TTS 2](https://huggingface.co/BreezeBlue/Breeze-TTS-2) · [详情](../topics/tts.md#tts-27) | [模型卡](https://huggingface.co/BreezeBlue/Breeze-TTS-2) | ⚪ 待核实 |
| [Supertonic 3](https://github.com/supertone-oss-archive/supertonic) · [详情](../topics/tts.md#tts-20) | [代码](https://github.com/supertone-oss-archive/supertonic) · [模型卡](https://huggingface.co/Supertone/supertonic-3) | ⚪ 待核实 |
| [Soprano 1.1](https://github.com/ekwek1/soprano) · [详情](../topics/tts.md#tts-17) | [代码](https://github.com/ekwek1/soprano) · [模型卡](https://huggingface.co/ekwek/Soprano-1.1-80M) | ⚪ 待核实 |
| [Pocket TTS](https://github.com/kyutai-labs/pocket-tts) · [详情](../topics/tts.md#tts-16) | [代码](https://github.com/kyutai-labs/pocket-tts) · [模型卡](https://huggingface.co/kyutai/pocket-tts) | ⚪ 待核实 |
| [Chatterbox Turbo](https://github.com/resemble-ai/chatterbox) · [详情](../topics/tts.md#tts-21) | [代码](https://github.com/resemble-ai/chatterbox) · [模型卡](https://huggingface.co/ResembleAI/chatterbox-turbo) | ⚪ 待核实 |
| [NeuTTS Air](https://github.com/neuphonic/neutts) · [详情](../topics/tts.md#tts-19) | [代码](https://github.com/neuphonic/neutts) · [模型卡](https://huggingface.co/neuphonic/neutts-air) | ⚪ 待核实 |
| [KittenTTS Nano](https://github.com/KittenML/KittenTTS) · [详情](../topics/tts.md#tts-18) | [代码](https://github.com/KittenML/KittenTTS) · [模型卡](https://huggingface.co/KittenML/kitten-tts-nano-0.1) | ⚪ 待核实 |
| [Spark-TTS](https://github.com/SparkAudio/Spark-TTS) · [详情](../topics/tts.md#tts-26) | [代码](https://github.com/SparkAudio/Spark-TTS) · [模型卡](https://huggingface.co/SparkAudio/Spark-TTS-0.5B) | ⚪ 待核实 |
| [F5-TTS](https://github.com/SWivid/F5-TTS) · [详情](../topics/tts.md#tts-13) | [代码](https://github.com/SWivid/F5-TTS) · [模型卡](https://huggingface.co/SWivid/F5-TTS) | ⚪ 待核实 |
| [Vocos](https://github.com/gemelo-ai/vocos) · [详情](../topics/tts.md#tts-12) | [代码](https://github.com/gemelo-ai/vocos) · [模型卡](https://huggingface.co/charactr/vocos-mel-24khz) | ⚪ 待核实 |
| [VITS](https://github.com/jaywalnut310/vits) · [详情](../topics/tts.md#tts-14) | [代码](https://github.com/jaywalnut310/vits) | ⚪ 待核实 |
| [FastSpeech 2](https://github.com/ming024/FastSpeech2) · [详情](../topics/tts.md#tts-15) | [代码](https://github.com/ming024/FastSpeech2) | ⚪ 待核实 |
| [Parallel WaveGAN（2019）](https://github.com/kan-bayashi/ParallelWaveGAN) · [详情](../topics/tts.md#tts-23) | [代码](https://github.com/kan-bayashi/ParallelWaveGAN) | ⚪ 待核实 |
| [MelGAN（2019）](https://github.com/descriptinc/melgan-neurips) · [详情](../topics/tts.md#tts-22) | [代码](https://github.com/descriptinc/melgan-neurips) | ⚪ 待核实 |
| **[GPT-SoVITS](https://github.com/RVC-Boss/GPT-SoVITS)** | [上游](https://github.com/RVC-Boss/GPT-SoVITS) · [原链接](https://github.com/bilibili/GPT-SoVITS) · [模型卡](https://huggingface.co/lj1995/GPT-SoVITS) | ⚪ 待核实 |
| **[ChatTTS](https://github.com/2noise/ChatTTS)** | [代码](https://github.com/2noise/ChatTTS) · [模型卡](https://huggingface.co/2Noise/ChatTTS) | ⚪ 待核实 |
| **[OpenVoice V2](https://github.com/myshell-ai/OpenVoice)** | [代码](https://github.com/myshell-ai/OpenVoice) · [模型卡](https://huggingface.co/myshell-ai/OpenVoiceV2) | ⚪ 待核实 |
| **[IndexTTS-2](https://github.com/index-tts/index-tts)** | [代码](https://github.com/index-tts/index-tts) · [模型卡](https://huggingface.co/IndexTeam/IndexTTS-2) | ⚪ 待核实 |
| **[OmniVoice](https://github.com/k2-fsa/OmniVoice)** | [代码](https://github.com/k2-fsa/OmniVoice) · [模型卡](https://huggingface.co/k2-fsa/OmniVoice) | ⚪ 待核实 |
| **[ZONOS3-Mini](https://github.com/Zyphra/ZONOS3-Mini)** | [代码](https://github.com/Zyphra/ZONOS3-Mini) · [模型卡](https://huggingface.co/Zyphra/ZONOS3-Mini) | ⚪ 待核实 |
| **[Irodori-TTS v5 Small](https://github.com/Aratako/Irodori-TTS)** | [代码](https://github.com/Aratako/Irodori-TTS) · [模型卡](https://huggingface.co/Aratako/Irodori-TTS-v5-Small) | ⚪ 待核实 |
| [StyleTTS2](https://github.com/yl4579/StyleTTS2) · [详情](../topics/tts.md#tts-classic-styletts2) | [代码](https://github.com/yl4579/StyleTTS2) | ⚪ 待核实 |
| [OpenVoice V1](https://github.com/myshell-ai/OpenVoice) · [详情](../topics/tts.md#tts-classic-openvoice-v1) | [代码](https://github.com/myshell-ai/OpenVoice) | ⚪ 待核实 |
| [XTTS-v2](https://github.com/coqui-ai/TTS) · [详情](../topics/tts.md#tts-classic-xtts-v2) | [代码](https://github.com/coqui-ai/TTS) · [模型卡](https://huggingface.co/coqui/XTTS-v2) | ⚪ 待核实 |
| [Matcha-TTS](https://github.com/shivammehta25/Matcha-TTS) · [详情](../topics/tts.md#tts-classic-matcha) | [代码](https://github.com/shivammehta25/Matcha-TTS) | ⚪ 待核实 |
| [Parler-TTS Mini v1](https://github.com/huggingface/parler-tts) · [详情](../topics/tts.md#tts-classic-parler) | [代码](https://github.com/huggingface/parler-tts) · [模型卡](https://huggingface.co/parler-tts/parler-tts-mini-v1) | ⚪ 待核实 |

</details>

<details>
<summary>ASR · 22 项</summary>

| 模型 / 工程 | 上游入口 | 状态 / 证据 |
|---|---|---|
| [Whisper](https://github.com/openai/whisper) · [详情](../topics/asr.md#asr-08) | [代码](https://github.com/openai/whisper) · [模型卡](https://huggingface.co/openai/whisper-small) | 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Whisper) |
| [Pravega Streaming ASR v1](https://huggingface.co/dheeyantra/pravega-streaming-asr-v1) · [详情](../topics/asr.md#asr-pravega) | [模型卡](https://huggingface.co/dheeyantra/pravega-streaming-asr-v1) | ⚪ 待核实 |
| [Cohere Transcribe 2 Nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) · [详情](../topics/asr.md#asr-cohere-transcribe2-nano) | [推理工程](https://github.com/SoundsGoodAI/fast-gpu-asr) · [模型卡](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) | ⚪ 待核实 |
| [Moonshine Streaming Tiny](https://github.com/moonshine-ai/moonshine) · [详情](../topics/asr.md#asr-11) | [代码](https://github.com/moonshine-ai/moonshine) · [模型卡](https://huggingface.co/moonshine-ai/moonshine-streaming-tiny) | ⚪ 待核实 |
| [Moonshine](https://github.com/moonshine-ai/moonshine) · [详情](../topics/asr.md#asr-04) | [代码](https://github.com/moonshine-ai/moonshine) · [模型卡](https://huggingface.co/moonshine-ai/moonshine-tiny) | ⚪ 待核实 |
| [Whisper.cpp](https://github.com/ggml-org/whisper.cpp) · [详情](../topics/asr.md#asr-12) | [代码](https://github.com/ggml-org/whisper.cpp) · [模型卡](https://huggingface.co/ggerganov/whisper.cpp) | ⚪ 待核实 |
| [Conv-Emformer Transducer](https://github.com/k2-fsa/icefall) · [详情](../topics/asr.md#asr-13) | [代码](https://github.com/k2-fsa/icefall) · [模型卡](https://huggingface.co/csukuangfj/icefall-asr-wenetspeech-conv-emformer-transducer-stateless-small-2022-12-08) | ⚪ 待核实 |
| [WeNet / U2](https://github.com/wenet-e2e/wenet) · [详情](../topics/asr.md#asr-03) | [代码](https://github.com/wenet-e2e/wenet) | ⚪ 待核实 |
| **[faster-whisper / small](https://github.com/SYSTRAN/faster-whisper)** | [代码](https://github.com/SYSTRAN/faster-whisper) · [模型卡](https://huggingface.co/Systran/faster-whisper-small) | ⚪ 待核实 |
| **[WhisperX](https://github.com/m-bain/whisperX)** | [代码](https://github.com/m-bain/whisperX) | ⚪ 待核实 |
| **[Vosk API](https://github.com/alphacep/vosk-api)** | [代码](https://github.com/alphacep/vosk-api) | ⚪ 待核实 |
| **[Distil-Whisper large-v3](https://github.com/huggingface/distil-whisper)** | [代码](https://github.com/huggingface/distil-whisper) · [模型卡](https://huggingface.co/distil-whisper/distil-large-v3) | ⚪ 待核实 |
| **[Sherpa-NCNN / 双语小型 Zipformer](https://github.com/k2-fsa/sherpa-ncnn)** | [代码](https://github.com/k2-fsa/sherpa-ncnn) · [模型卡](https://huggingface.co/csukuangfj/sherpa-ncnn-streaming-zipformer-small-bilingual-zh-en-2023-02-16) | ⚪ 待核实 |
| **[Nemotron 3.5 ASR Streaming 0.6B](https://github.com/NVIDIA/NeMo-Speech.cpp)** | [代码](https://github.com/NVIDIA/NeMo-Speech.cpp) · [模型卡](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b) | ⚪ 待核实 |
| **[FireRedASR2-AED](https://github.com/FireRedTeam/FireRedASR2S)** | [代码](https://github.com/FireRedTeam/FireRedASR2S) · [模型卡](https://huggingface.co/FireRedTeam/FireRedASR2-AED) | ⚪ 待核实 |
| **[Granite Speech 5.0 TurboCTC](https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc)** | [代码](https://github.com/handy-computer/transcribe.cpp) · [模型卡](https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc) | ⚪ 待核实 |
| [wav2vec 2.0 Base 960h](https://github.com/facebookresearch/fairseq) · [详情](../topics/asr.md#asr-classic-wav2vec2) | [代码](https://github.com/facebookresearch/fairseq) · [模型卡](https://huggingface.co/facebook/wav2vec2-base-960h) | ⚪ 待核实 |
| [HuBERT Large LS960 FT](https://github.com/facebookresearch/fairseq) · [详情](../topics/asr.md#asr-classic-hubert) | [代码](https://github.com/facebookresearch/fairseq) · [模型卡](https://huggingface.co/facebook/hubert-large-ls960-ft) | ⚪ 待核实 |
| [MMS-1B-All](https://github.com/facebookresearch/fairseq) · [详情](../topics/asr.md#asr-classic-mms) | [代码](https://github.com/facebookresearch/fairseq) · [模型卡](https://huggingface.co/facebook/mms-1b-all) | ⚪ 待核实 |
| [SeamlessStreaming](https://github.com/facebookresearch/seamless_communication) · [详情](../topics/asr.md#asr-classic-seamless) | [代码](https://github.com/facebookresearch/seamless_communication) · [模型卡](https://huggingface.co/facebook/seamless-streaming) | ⚪ 待核实 |
| [WavLM Large](https://github.com/microsoft/unilm) · [详情](../topics/asr.md#asr-classic-wavlm) | [代码](https://github.com/microsoft/unilm) · [模型卡](https://huggingface.co/microsoft/wavlm-large) | ⚪ 待核实 |
| [NeMo Conformer-CTC Small (en-US)](https://github.com/NVIDIA-NeMo/Speech) · [详情](../topics/asr.md#asr-classic-conformer) | [代码](https://github.com/NVIDIA-NeMo/Speech) · [模型卡](https://huggingface.co/nvidia/stt_en_conformer_ctc_small) | ⚪ 待核实 |

</details>

<details>
<summary>ASSISTANT · 20 项</summary>

| 模型 / 工程 | 上游入口 | 状态 / 证据 |
|---|---|---|
| [Qwen2.5-Omni-7B](https://github.com/QwenLM/Qwen2.5-Omni) · [详情](../topics/assistant.md#assistant-classic-omni7b) | [代码](https://github.com/QwenLM/Qwen2.5-Omni) · [模型卡](https://huggingface.co/Qwen/Qwen2.5-Omni-7B) | 🟡 同系列已有适配 [3B 官方包](https://huggingface.co/AXERA-TECH/Qwen2.5-Omni-3B) |
| [RWKV7-G1n-2.9B L2 FullDuplex](https://github.com/Nice0o0/RWKV-Full-Duplex) · [详情](../topics/assistant.md#assistant-rwkv-l2) | [代码](https://github.com/Nice0o0/RWKV-Full-Duplex) · [模型卡](https://huggingface.co/Nice0o0/RWKV7-G1n-2.9B-L2-FullDuplex) | ⚪ 待核实 |
| [Ming-3.0-audio-tiny](https://github.com/inclusionAI/Ming-3.0-audio-flash) · [详情](../topics/assistant.md#assistant-ming3-tiny) | [代码](https://github.com/inclusionAI/Ming-3.0-audio-flash) · [模型卡](https://huggingface.co/inclusionAI/Ming-3.0-audio-tiny) | ⚪ 待核实 |
| [Rush-0.8B](https://github.com/Shiyao-Huang/rush) · [详情](../topics/assistant.md#assistant-10) | [代码](https://github.com/Shiyao-Huang/rush) · [模型卡](https://huggingface.co/swmt/Rush-0.8B) | ⚪ 待核实 |
| [LFM3-Omni-2B](https://huggingface.co/LiquidAI/LFM3-Omni-2B) · [详情](../topics/assistant.md#assistant-04) | [模型卡](https://huggingface.co/LiquidAI/LFM3-Omni-2B) | ⚪ 待核实 |
| [EdgeIn-v1](https://huggingface.co/chenjz24/EdgeIn-v1) · [详情](../topics/assistant.md#assistant-11) | [模型卡](https://huggingface.co/chenjz24/EdgeIn-v1) | ⚪ 待核实 |
| [Audio-Interaction](https://github.com/xzf-thu/Audio-Interaction) · [详情](../topics/assistant.md#assistant-06) | [代码](https://github.com/xzf-thu/Audio-Interaction) · [模型卡](https://huggingface.co/zhifeixie/AudioInteraction) | ⚪ 待核实 |
| [Eureka-Audio-Instruct](https://github.com/Alittleegg/Eureka-Audio) · [详情](../topics/assistant.md#assistant-05) | [代码](https://github.com/Alittleegg/Eureka-Audio) · [模型卡](https://huggingface.co/cslys1999/Eureka-Audio-Instruct) | ⚪ 待核实 |
| [LLaMA-Omni 2 Bilingual](https://github.com/ictnlp/LLaMA-Omni2) · [详情](../topics/assistant.md#assistant-07) | [代码](https://github.com/ictnlp/LLaMA-Omni2) · [模型卡](https://huggingface.co/ICTNLP/LLaMA-Omni2-1.5B-Bilingual) | ⚪ 待核实 |
| **[LLaMA-Omni](https://github.com/ictnlp/LLaMA-Omni)** | [代码](https://github.com/ictnlp/LLaMA-Omni) · [模型卡](https://huggingface.co/ICTNLP/Llama-3.1-8B-Omni) | ⚪ 待核实 |
| **[Freeze-Omni](https://github.com/VITA-MLLM/Freeze-Omni)** | [代码](https://github.com/VITA-MLLM/Freeze-Omni) · [模型卡](https://huggingface.co/VITA-MLLM/Freeze-Omni) | ⚪ 待核实 |
| **[MooER-omni-v1](https://github.com/MooreThreads/MooER)** | [代码](https://github.com/MooreThreads/MooER) | ⚪ 待核实 |
| **[MOSS-Speech](https://github.com/OpenMOSS/MOSS-Speech)** | [代码](https://github.com/OpenMOSS/MOSS-Speech) · [模型卡](https://huggingface.co/OpenMOSS-Team/MOSS-Speech) | ⚪ 待核实 |
| **[SpeechGPT 2.0 Preview](https://github.com/OpenMOSS/SpeechGPT-2.0-preview)** | [代码](https://github.com/OpenMOSS/SpeechGPT-2.0-preview) · [模型卡](https://huggingface.co/OpenMOSS-Team/SpeechGPT-2.0-preview-7B) | ⚪ 待核实 |
| **[LFM3-Audio-2B](https://huggingface.co/LiquidAI/LFM3-Audio-2B)** | [代码](https://github.com/0xShug0/audio.cpp) · [模型卡](https://huggingface.co/LiquidAI/LFM3-Audio-2B) | ⚪ 待核实 |
| **[Qwen-Audio-3.1-Jev-Tiny](https://github.com/QwenAudio/Qwen-Audio-Jev)** | [代码](https://github.com/QwenAudio/Qwen-Audio-Jev) · [模型卡](https://huggingface.co/FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny) | ⚪ 待核实 |
| **[Ultravox 0.5 Llama-3.2-1B](https://github.com/fixie-ai/ultravox)** | [代码](https://github.com/fixie-ai/ultravox) · [模型卡](https://huggingface.co/fixie-ai/ultravox-v0_5-llama-3_2-1b) | ⚪ 待核实 |
| [Moshi](https://github.com/kyutai-labs/moshi) · [详情](../topics/assistant.md#assistant-classic-moshi) | [代码](https://github.com/kyutai-labs/moshi) · [模型卡](https://huggingface.co/kyutai/moshika-pytorch-bf16) | ⚪ 待核实 |
| [Mini-Omni](https://github.com/gpt-omni/mini-omni) · [详情](../topics/assistant.md#assistant-classic-mini-omni) | [代码](https://github.com/gpt-omni/mini-omni) · [模型卡](https://huggingface.co/gpt-omni/mini-omni) | ⚪ 待核实 |
| [FunAudioLLM-APP](https://github.com/QwenAudio/FunAudioLLM-APP) · [详情](../topics/assistant.md#assistant-classic-funaudiollm) | [代码](https://github.com/QwenAudio/FunAudioLLM-APP) | ⚪ 待核实 |

</details>

<details>
<summary>DENOISE · 17 项</summary>

| 模型 / 工程 | 上游入口 | 状态 / 证据 |
|---|---|---|
| [FastEnhancer Students](https://github.com/hernan-lc/fastenhancer-students) · [详情](../topics/denoise.md#denoise-fast-students) | [代码](https://github.com/hernan-lc/fastenhancer-students) · [模型卡](https://huggingface.co/melser/fastenhancer-students-onnx) | 🟡 同系列 [FastEnhancer AX 官方包](https://huggingface.co/AXERA-TECH/fastenhancer.axera) |
| [HarmoChrono v1.2](https://github.com/vovanphuc/HarmoChrono) · [详情](../topics/denoise.md#denoise-harmochrono) | [代码](https://github.com/vovanphuc/HarmoChrono) · [模型卡](https://huggingface.co/VoVanPhuc/HarmoChrono) | ⚪ 待核实 |
| [Voice Isolator CPU](https://huggingface.co/Scicom-intl/voice-isolator-cpu) · [详情](../topics/denoise.md#denoise-voice-isolator-cpu) | [模型卡](https://huggingface.co/Scicom-intl/voice-isolator-cpu) | ⚪ 待核实 |
| [DeepFilterNet](https://github.com/Rikorose/DeepFilterNet) · [详情](../topics/denoise.md#denoise-04) | [代码](https://github.com/Rikorose/DeepFilterNet) | ⚪ 待核实 |
| [FullSubNet](https://github.com/Audio-WestlakeU/FullSubNet) · [详情](../topics/denoise.md#denoise-05) | [代码](https://github.com/Audio-WestlakeU/FullSubNet) | ⚪ 待核实 |
| [DNS Challenge](https://github.com/microsoft/DNS-Challenge) · [详情](../topics/denoise.md#denoise-06) | [代码](https://github.com/microsoft/DNS-Challenge) | ⚪ 待核实 |
| **[ClearerVoice-Studio](https://github.com/modelscope/ClearerVoice-Studio)** | [代码](https://github.com/modelscope/ClearerVoice-Studio) | ⚪ 待核实 |
| **[SepFormer WHAM 16k](https://github.com/speechbrain/speechbrain)** | [代码](https://github.com/speechbrain/speechbrain) · [模型卡](https://huggingface.co/speechbrain/sepformer-wham16k-enhancement) | ⚪ 待核实 |
| **[SGMSE](https://github.com/sp-uhh/sgmse)** | [代码](https://github.com/sp-uhh/sgmse) · [模型卡](https://huggingface.co/sp-uhh/speech-enhancement-sgmse) | ⚪ 待核实 |
| **[MP-SENet](https://github.com/yxlu-0102/MP-SENet)** | [代码](https://github.com/yxlu-0102/MP-SENet) | ⚪ 待核实 |
| **[DPDFNet](https://github.com/ceva-ip/DPDFNet)** | [代码](https://github.com/ceva-ip/DPDFNet) · [模型卡](https://huggingface.co/Ceva-IP/DPDFNet) | ⚪ 待核实 |
| **[Stream.FM](https://github.com/sp-uhh/streamfm)** | [代码](https://github.com/sp-uhh/streamfm) | ⚪ 待核实 |
| **[Real-time RE-USE](https://huggingface.co/nvidia/Real-time_RE-USE)** | [代码](https://github.com/altunenes/re-use-rs) · [模型卡](https://huggingface.co/nvidia/Real-time_RE-USE) | ⚪ 待核实 |
| **[SE-AGCNet](https://github.com/Jinming00/SE-AGCNet)** | [代码](https://github.com/Jinming00/SE-AGCNet) | ⚪ 待核实 |
| [DCCRN](https://github.com/huyanxin/DeepComplexCRN) · [详情](../topics/denoise.md#denoise-classic-dccrn) | [代码](https://github.com/huyanxin/DeepComplexCRN) · [社区实现](https://github.com/wangtianrui/DCCRN) | ⚪ 待核实 |
| [Demucs / denoiser](https://github.com/facebookresearch/denoiser) · [详情](../topics/denoise.md#denoise-classic-denoiser) | [代码](https://github.com/facebookresearch/denoiser) | ⚪ 待核实 |
| [MossFormer2_SE_48K](https://github.com/modelscope/ClearerVoice-Studio) · [详情](../topics/denoise.md#denoise-classic-mossformer2) | [代码](https://github.com/modelscope/ClearerVoice-Studio) · [模型卡](https://huggingface.co/alibabasglab/MossFormer2_SE_48K) | ⚪ 待核实 |

</details>

<details>
<summary>SR · 8 项</summary>

| 模型 / 工程 | 上游入口 | 状态 / 证据 |
|---|---|---|
| [NU-Wave 2](https://github.com/maum-ai/nuwave2) · [详情](../topics/sr.md#sr-04) | [代码](https://github.com/maum-ai/nuwave2) | ⚪ 待核实 |
| **[AERO](https://github.com/slp-rl/aero)** | [代码](https://github.com/slp-rl/aero) | ⚪ 待核实 |
| **[FlashSR（KAIST）](https://github.com/jakeoneijk/FlashSR_Inference)** | [代码](https://github.com/jakeoneijk/FlashSR_Inference) · [模型卡](https://huggingface.co/laion/FlashSR_One-step_Versatile_Audio_Super-resolution) | ⚪ 待核实 |
| **[VoiceFixer](https://github.com/haoheliu/voicefixer)** | [代码](https://github.com/haoheliu/voicefixer) | ⚪ 待核实 |
| **[NU-Wave](https://github.com/maum-ai/nuwave)** | [代码](https://github.com/maum-ai/nuwave) | ⚪ 待核实 |
| **[FlashSR（YatharthS）](https://github.com/ysharma3501/FlashSR)** | [代码](https://github.com/ysharma3501/FlashSR) · [模型卡](https://huggingface.co/YatharthS/FlashSR) | ⚪ 待核实 |
| **[AudioSR OpenVINO](https://github.com/intel/openvino-plugins-ai-audacity)** | [代码](https://github.com/intel/openvino-plugins-ai-audacity) · [模型卡](https://huggingface.co/BOGDANIMAL/versatile_audio_super_resolution_openvino) | ⚪ 待核实 |
| [NVSR](https://github.com/haoheliu/ssr_eval) · [详情](../topics/sr.md#sr-classic-nvsr) | [代码](https://github.com/haoheliu/ssr_eval) | ⚪ 待核实 |

</details>

<details>
<summary>VAD · 9 项</summary>

| 模型 / 工程 | 上游入口 | 状态 / 证据 |
|---|---|---|
| [Euphon VAD-R](https://huggingface.co/tetiai/euphon-vad-r) · [详情](../topics/vad.md#vad-euphon) | [模型卡](https://huggingface.co/tetiai/euphon-vad-r) | ⚪ 待核实 |
| [FireRedVAD](https://github.com/FireRedTeam/FireRedVAD) · [详情](../topics/vad.md#vad-05) | [代码](https://github.com/FireRedTeam/FireRedVAD) · [模型卡](https://huggingface.co/FireRedTeam/FireRedVAD) | ⚪ 待核实 |
| [MarbleNet](https://github.com/NVIDIA-NeMo/Speech) · [详情](../topics/vad.md#vad-04) | [代码](https://github.com/NVIDIA-NeMo/Speech) · [模型卡](https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0) | ⚪ 待核实 |
| **[pyannote VAD](https://github.com/pyannote/pyannote-audio)** | [代码](https://github.com/pyannote/pyannote-audio) · [模型卡](https://huggingface.co/pyannote/voice-activity-detection) | ⚪ 待核实 |
| **[ricky0123/vad](https://github.com/ricky0123/vad)** | [代码](https://github.com/ricky0123/vad) | ⚪ 待核实 |
| **[Earshot](https://github.com/pykeio/earshot)** | [代码](https://github.com/pykeio/earshot) | ⚪ 待核实 |
| **[rVADfast](https://github.com/zhenghuatan/rVADfast)** | [代码](https://github.com/zhenghuatan/rVADfast) | ⚪ 待核实 |
| **[SpeechBrain CRDNN VAD](https://github.com/speechbrain/speechbrain)** | [代码](https://github.com/speechbrain/speechbrain) · [模型卡](https://huggingface.co/speechbrain/vad-crdnn-libriparty) | ⚪ 待核实 |
| **[FlashVAD v0.1](https://github.com/codingstark-dev/flashvad)** | [代码](https://github.com/codingstark-dev/flashvad) · [模型卡](https://huggingface.co/oss-codes/flashvad) | ⚪ 待核实 |

</details>

<details>
<summary>SPEAKER · 14 项</summary>

| 模型 / 工程 | 上游入口 | 状态 / 证据 |
|---|---|---|
| [Sortformer](https://github.com/NVIDIA-NeMo/Speech) · [详情](../topics/speaker.md#speaker-05) | [代码](https://github.com/NVIDIA-NeMo/Speech) · [模型卡](https://huggingface.co/nvidia/diar_sortformer_4spk-v1) | 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Nemotron-3-Diarization.AXERA) |
| [pyannote.audio](https://github.com/pyannote/pyannote-audio) · [详情](../topics/speaker.md#speaker-04) | [代码](https://github.com/pyannote/pyannote-audio) · [模型卡](https://huggingface.co/pyannote/speaker-diarization-3.1) | 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/pyannote-speaker-diarization.axera) |
| [ERes2Net-base](https://github.com/modelscope/3D-Speaker) · [详情](../topics/speaker.md#speaker-classic-eres2net) | [代码](https://github.com/modelscope/3D-Speaker) | 🟡 同系列已有适配 [V2 官方工程](https://github.com/AXERA-TECH/3D-Speaker.axera) |
| [ECAPA-TDNN](https://github.com/speechbrain/speechbrain) · [详情](../topics/speaker.md#speaker-03) | [代码](https://github.com/speechbrain/speechbrain) · [模型卡](https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb) | ⚪ 待核实 |
| [WavLM speaker verification](https://github.com/microsoft/unilm) · [详情](../topics/speaker.md#speaker-06) | [代码](https://github.com/microsoft/unilm) · [模型卡](https://huggingface.co/microsoft/wavlm-base-plus-sv) | ⚪ 待核实 |
| **[WeSpeaker / ResNet34-LM](https://github.com/wenet-e2e/wespeaker)** | [代码](https://github.com/wenet-e2e/wespeaker) · [模型卡](https://huggingface.co/pyannote/wespeaker-voxceleb-resnet34-LM) | ⚪ 待核实 |
| **[VoxCeleb trainer](https://github.com/clovaai/voxceleb_trainer)** | [代码](https://github.com/clovaai/voxceleb_trainer) | ⚪ 待核实 |
| **[VoiceprintRecognition-Pytorch](https://github.com/yeyupiaoling/VoiceprintRecognition-Pytorch)** | [代码](https://github.com/yeyupiaoling/VoiceprintRecognition-Pytorch) | ⚪ 待核实 |
| **[SSLSV](https://github.com/theolepage/sslsv)** | [代码](https://github.com/theolepage/sslsv) | ⚪ 待核实 |
| **[Diart](https://github.com/juanmc2005/diart)** | [代码](https://github.com/juanmc2005/diart) | ⚪ 待核实 |
| **[pyannote community-1](https://huggingface.co/pyannote/speaker-diarization-community-1)** | [代码](https://github.com/pyannote/pyannote-audio) · [模型卡](https://huggingface.co/pyannote/speaker-diarization-community-1) | ⚪ 待核实 |
| **[SEED](https://github.com/kaistmm/seed-pytorch)** | [代码](https://github.com/kaistmm/seed-pytorch) | ⚪ 待核实 |
| [Res2Net（3D-Speaker）](https://github.com/modelscope/3D-Speaker) · [详情](../topics/speaker.md#speaker-classic-res2net) | [代码](https://github.com/modelscope/3D-Speaker) | ⚪ 待核实 |
| [EEND](https://github.com/hitachi-speech/EEND) · [详情](../topics/speaker.md#speaker-classic-eend) | [代码](https://github.com/hitachi-speech/EEND) | ⚪ 待核实 |

</details>

<details>
<summary>QWEN · 6 项</summary>

| 模型 / 工程 | 上游入口 | 状态 / 证据 |
|---|---|---|
| **[Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)** | [代码](https://github.com/QwenLM/Qwen3) · [模型卡](https://huggingface.co/Qwen/Qwen3-8B) | 🟡 [同系列](https://huggingface.co/AXERA-TECH/Qwen3-4B) |
| [Qwen3 Base](https://huggingface.co/Qwen/Qwen3-1.7B-Base) · [详情](../topics/qwen.md#qwen-09) | [代码](https://github.com/QwenLM/Qwen3) · [模型卡](https://huggingface.co/Qwen/Qwen3-1.7B-Base) | ⚪ 待核实 |
| [Qwen2.5 Base](https://huggingface.co/Qwen/Qwen2.5-0.5B) · [详情](../topics/qwen.md#qwen-08) | [代码](https://github.com/QwenLM/Qwen2.5) · [模型卡](https://huggingface.co/Qwen/Qwen2.5-0.5B) | ⚪ 待核实 |
| [Qwen2](https://huggingface.co/Qwen/Qwen2-0.5B-Instruct) · [详情](../topics/qwen.md#qwen-02) | [代码](https://github.com/QwenLM/Qwen2) · [模型卡](https://huggingface.co/Qwen/Qwen2-0.5B-Instruct) | ⚪ 待核实 |
| [Qwen 1.5](https://huggingface.co/Qwen/Qwen1.5-0.5B-Chat) · [详情](../topics/qwen.md#qwen-01) | [代码](https://github.com/QwenLM/Qwen1.5) · [模型卡](https://huggingface.co/Qwen/Qwen1.5-0.5B-Chat) | ⚪ 待核实 |
| [Qwen（2023）](https://huggingface.co/Qwen/Qwen-1_8B) · [详情](../topics/qwen.md#qwen-07) | [代码](https://github.com/QwenLM/Qwen) · [模型卡](https://huggingface.co/Qwen/Qwen-1_8B) | ⚪ 待核实 |

</details>
