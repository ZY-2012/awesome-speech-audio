# 轻量与流式 TTS

[返回首页](../README.md) · [适配候选](../BACKLOG.md)

分开记录文本是否可增量输入、声学模型是否缓存状态、波形是否可分块输出。首包从提交首段文本计至首块可播放 PCM，另记参考音色缓存、包长和长文本稳定性。

| 项目 / 版本 | 功能及流式口径 | HF 张量统计 | 公开质量 / 速度 / 板型 | GitHub · Hugging Face | AXERA 状态及证据 |
|---|---|---:|---|---|---|
| **CuteTTS-distill** | 流式声学生成；中英文。优先对比 main 与 cutetts-lite 同核表现 | — | AX650；参考音色命中 TTFA 0.48 s；单核 Lite 对照另见模型卡 | [代码](https://github.com/OPPO-Mente-Lab/CuteTTS) · [模型卡](https://huggingface.co/OPPOer/CuteTTS-distill) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/CuteTTS.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/CuteTTS.AXERA) |
| **M5-TTS 50M** | 50M 语音克隆主模型，另需 tokenizer；流式播放 | 149.9M | C++ 3–9 s 句 RTF 0.55–0.66；缓存命中 TTFA 0.41 s（平台包支持 AX650N/AX8850） | [代码](https://github.com/ASLP-lab/M5-TTS) · [模型卡](https://huggingface.co/ASLP-lab/M5-TTS-50M-VoiceClone) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/M5-TTS.AXERA) |
| **Hojo-TTS-Light** | 40M；中英文 24 kHz；按标点切段的上层链路单列 | — | AX650 NPU3；decoder_sq 全链路 RTF 约 0.43 | [代码](https://github.com/HojoAI/Hojo-TTS-Light) · [模型卡](https://huggingface.co/HojoAI/Hojo-TTS-Light-40M) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Hojo-TTS-Light) |
| **Inflect-Micro-v2-zh** | 中文适配；6.7M 声学模型，vocoder 另计 | — | AX650 CPU+NPU RTF 0.15–0.19 | [代码](https://github.com/ml-inory/Inflect-Micro-v2-zh) · [模型卡](https://huggingface.co/owensong/Inflect-Micro-v2) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Inflect-Micro-v2-zh) |
| **MOSS-TTS-Nano** | 小型 TTS；建议比较板端默认质量路径与量化分支 | — | AX650；见部署包 | [代码](https://github.com/OpenMOSS/MOSS-TTS-Nano) · [模型卡](https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano-100M) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Moss-TTS-Nano.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/MOSS-TTS-Nano.AXERA) |
| **CosyVoice 2** | 0.5B 系列，支持流式合成与音色克隆 | — | AX650 | [代码](https://github.com/QwenAudio/CosyVoice) · [模型卡](https://huggingface.co/FunAudioLLM/CosyVoice2-0.5B) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Cosyvoice2.Axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/CosyVoice2) |
| **CosyVoice 3** | 0.5B 系列，流式零样本 TTS | — | AX650；另有 AX8860 权重 | [代码](https://github.com/QwenAudio/CosyVoice) · [模型卡](https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/CosyVoice3.Axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/CosyVoice3) |
| **Qwen3-TTS 0.6B** | 12 Hz 语音码；Base 支持音色克隆 | 914.6M | AX650；另有 AX8860 | [代码](https://github.com/QwenLM/Qwen3-TTS) · [模型卡](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Qwen3-TTS.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3-TTS-12Hz-0.6B-Base-AX650) |
| **Kokoro** | 82M；短句/分段合成基线 | — | AX650N | [代码](https://github.com/hexgrad/kokoro) · [模型卡](https://huggingface.co/hexgrad/Kokoro-82M) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/kokoro.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/kokoro.axera) |
| **ZipVoice** | 少步流匹配，含蒸馏方案；分句播放和原生增量分别验证 | — | AX650、AX630C，详细 RTF 按平台/句长见适配表 | [代码](https://github.com/k2-fsa/ZipVoice) · [模型卡](https://huggingface.co/k2-fsa/ZipVoice) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/ZipVoice.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/ZipVoice.AXERA) |
| **MeloTTS** | 中文多说话人基线；适合句级合成 | — | 见板端卡 | [代码](https://github.com/myshell-ai/MeloTTS) · [模型卡](https://huggingface.co/myshell-ai/MeloTTS-Chinese) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/MeloTTS) |
| **Vocos** | 24 kHz 神经声码器；用于替换/比较 TTS 后端 | — | — | [代码](https://github.com/gemelo-ai/vocos) · [模型卡](https://huggingface.co/charactr/vocos-mel-24khz) | ⚪ 待核实  |
| **F5-TTS** | 流匹配零样本 TTS，作质量对照 | — | — | [代码](https://github.com/SWivid/F5-TTS) · [模型卡](https://huggingface.co/SWivid/F5-TTS) | ⚪ 待核实  |
| **VITS** | 2021；端到端变分模型，整句合成基线 | — | — | [代码](https://github.com/jaywalnut310/vits) · — | ⚪ 待核实  |
| **FastSpeech 2** | 2020 模型；此处为社区 PyTorch 实现，非自回归 | — | — | [代码](https://github.com/ming024/FastSpeech2) · — | ⚪ 待核实  |
| **Pocket TTS** | CPU 流式 TTS 对照；中文覆盖按版本核查 | — | — | [代码](https://github.com/kyutai-labs/pocket-tts) · [模型卡](https://huggingface.co/kyutai/pocket-tts) | ⚪ 待核实  |
| **Soprano 1.1** | 约 80M；低延迟生成候选，先验证目标语言 | 79.7M | — | [代码](https://github.com/ekwek1/soprano) · [模型卡](https://huggingface.co/ekwek/Soprano-1.1-80M) | ⚪ 待核实  |
| **KittenTTS Nano** | 轻量 CPU TTS；对照包体和首声 | — | — | [代码](https://github.com/KittenML/KittenTTS) · [模型卡](https://huggingface.co/KittenML/kitten-tts-nano-0.1) | ⚪ 待核实  |
| **NeuTTS Air** | 约 0.75B 权重；流式和克隆端侧参考 | 747.9M | — | [代码](https://github.com/neuphonic/neutts) · [模型卡](https://huggingface.co/neuphonic/neutts-air) | ⚪ 待核实  |
| **Supertonic 3** | 端侧 ONNX 语音合成；按语言和句长核验 | — | — | [代码](https://github.com/supertone-oss-archive/supertonic) · [模型卡](https://huggingface.co/Supertone/supertonic-3) | ⚪ 待核实  |
| **Chatterbox Turbo** | 语音克隆速度/质量对照；Turbo 与多语版分开 | — | — | [代码](https://github.com/resemble-ai/chatterbox) · [模型卡](https://huggingface.co/ResembleAI/chatterbox-turbo) | ⚪ 待核实  |
| **MelGAN（2019）** | GAN 声码器；历史低延迟基线 | — | — | [代码](https://github.com/descriptinc/melgan-neurips) · — | ⚪ 待核实  |
| **Parallel WaveGAN（2019）** | 并行神经声码器；对照实时吞吐及音质 | — | — | [代码](https://github.com/kan-bayashi/ParallelWaveGAN) · — | ⚪ 待核实  |
| **VoxCPM 0.5B** | 无离散 tokenizer 的中英 TTS，流式波形输出 | — | 具体权重版本以官方包为准 | [代码](https://github.com/OpenBMB/VoxCPM) · [模型卡](https://huggingface.co/openbmb/VoxCPM-0.5B) | 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/VoxCPM) |
| **VoxCPM2** | 2B，30 语言，48 kHz，流式质量对照 | 2.29B | 上游 RTX 4090 最低约 RTF 0.3；AX8860 包另列 | [代码](https://github.com/OpenBMB/VoxCPM) · [模型卡](https://huggingface.co/openbmb/VoxCPM2) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/VoxCPM2-AX8860-llama.cpp) |
| **Spark-TTS** | 0.5B 级中英音色克隆；候选，增量出声需核实 | — | — | [代码](https://github.com/SparkAudio/Spark-TTS) · [模型卡](https://huggingface.co/SparkAudio/Spark-TTS-0.5B) | ⚪ 待核实  |
| **Breeze TTS 2** | 中英合成；重点验证普通话听感、流式首包与许可 | 3.47B | — | — · [模型卡](https://huggingface.co/BreezeBlue/Breeze-TTS-2) | ⚪ 待核实  |
| **CuteTTS-Lite** | 蒸馏轻量分支；需切换 [cutetts-lite](https://huggingface.co/AXERA-TECH/CuteTTS.AXERA/tree/cutetts-lite) | — | NPU1 单核串行中文：RTF 0.699、TTFA 1.14 s、teacher/student SIM 0.9842 | [代码](https://github.com/AXERA-TECH/CuteTTS.AXERA) · — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/CuteTTS.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/CuteTTS.AXERA) |

HF 张量统计取对应仓库可读元数据；可能只计单个组件，完整系统还可能依赖声码器、tokenizer 等。— 表示本轮未核实独立入口或指标。板端数字来自行内 AX 文档，上游数字来自行内模型卡或工程。更多对照规则见[维护说明](../MAINTENANCE.md)。
