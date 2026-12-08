# 轻量与流式 ASR

[返回首页](../README.md) · [适配候选](../BACKLOG.md)

记录 chunk、右视野、历史缓存及尾静音，分别报首个 partial、稳定文本延迟、final 延迟。普通话报 CER、英语报 WER；保留数据集、标点/数字归一化规则。

| 项目 / 版本 | 功能及流式口径 | HF 张量统计 | 公开质量 / 速度 / 板型 | GitHub · Hugging Face | AXERA 状态及证据 |
|---|---|---:|---|---|---|
| **Zipformer / streaming transducer** | 中文流式 transducer；维护 encoder cache 与 predictor 状态 | — | AX650N C++ RTF 0.039，Python 0.173 | [代码](https://github.com/k2-fsa/icefall) · [模型卡](https://huggingface.co/pkufool/icefall-asr-zipformer-streaming-wenetspeech-20230615) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/zipformer.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/Zipformer.axera) |
| **Paraformer-streaming** | 中文增量识别；记录 chunk、右视野、partial/final 延迟 | — | — | [代码](https://github.com/modelscope/FunASR) · [模型卡](https://huggingface.co/funasr/paraformer-zh-streaming) | ⚪ 待核实  |
| **WeNet / U2** | 共享流式/离线编码器；中文训练和部署框架 | — | — | [代码](https://github.com/wenet-e2e/wenet) · — | ⚪ 待核实  |
| **Moonshine** | 短语音低延迟参照；按具体 checkpoint 核对语言 | 27.1M | — | [代码](https://github.com/moonshine-ai/moonshine) · [模型卡](https://huggingface.co/moonshine-ai/moonshine-tiny) | ⚪ 待核实  |
| **SenseVoiceSmall** | 中英文等；VAD 分段识别可作低延迟基线 | — | AX650N Pulsar2 7.0：工程流式 RTF 0.11，非流式 0.014；另支持 AX630C/AX620Q | [代码](https://github.com/QwenAudio/SenseVoice) · [模型卡](https://huggingface.co/FunAudioLLM/SenseVoiceSmall) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/ax_asr_api) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/SenseVoice) |
| **FireRedASR AED-L** | 中文离线精度基线；AED-L | — | AX650N；4 条音频 C++ RTF 0.225 | [代码](https://github.com/FireRedTeam/FireRedASR) · [模型卡](https://huggingface.co/FireRedTeam/FireRedASR-AED-L) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/FireRedASR-AED) |
| **Qwen3-ASR-0.6B** | 支持流式推理的多语种 ASR，需独立验证板端增量接口 | 938.0M | AX650；另有 AX8860 | [代码](https://github.com/QwenLM/Qwen3-ASR) · [模型卡](https://huggingface.co/Qwen/Qwen3-ASR-0.6B) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3-ASR-0.6B-AX650-C64-P448-CTX2047) |
| **Whisper** | 多语种；tiny 到 large 系列，固定窗口与重叠切块需单测 | 241.7M | 官方包变体见链接 | [代码](https://github.com/openai/whisper) · [模型卡](https://huggingface.co/openai/whisper-small) | 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Whisper) |
| **Fun-ASR** | 中文语音识别；按变体区分流式与整句 | — | 见板端工程 | [代码](https://github.com/QwenAudio/Fun-ASR) · [模型卡](https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Fun-ASR.AXERA) |
| **MOSS-Transcribe-Diarize** | 约 0.9B；识别并做说话人归属 | 908.5M | 见板端包 | [代码](https://github.com/OpenMOSS/MOSS-Transcribe-Diarize) · [模型卡](https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/MOSS-Transcribe-Diarize-0.9B) |
| **Moonshine Streaming Tiny** | 34M；原生流式，英文端侧基线 | 44.1M | LibriSpeech clean/other WER 4.49%/12.09% | [代码](https://github.com/moonshine-ai/moonshine) · [模型卡](https://huggingface.co/moonshine-ai/moonshine-streaming-tiny) | ⚪ 待核实  |
| **Whisper.cpp** | C/C++ 量化推理后端；比较 CPU 回退与分窗策略 | — | — | [代码](https://github.com/ggml-org/whisper.cpp) · [模型卡](https://huggingface.co/ggerganov/whisper.cpp) | ⚪ 待核实  |
| **Conv-Emformer Transducer** | 中文 WenetSpeech 小型流式候选，与 Zipformer 同音频对比 CER、尾延迟 | — | — | [代码](https://github.com/k2-fsa/icefall) · [模型卡](https://huggingface.co/csukuangfj/icefall-asr-wenetspeech-conv-emformer-transducer-stateless-small-2022-12-08) | ⚪ 待核实  |
| **Sherpa-ONNX** | 运行框架；包含 online/offline ASR，板端支持模型以适配仓为准 | — | — | [代码](https://github.com/k2-fsa/sherpa-onnx) · — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Sherpa-onnx.axera) |

HF 张量统计取对应仓库可读元数据；可能只计单个组件，完整系统还可能依赖声码器、tokenizer 等。— 表示本轮未核实独立入口或指标。板端数字来自行内 AX 文档，上游数字来自行内模型卡或工程。更多对照规则见[维护说明](../MAINTENANCE.md)。
