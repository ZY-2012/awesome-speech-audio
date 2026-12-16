<!-- FILE: topics/tts.md -->
## 语音合成 TTS

> 首块可播放 PCM、中文可懂度、音色相似度与端到端 RTF。

[首页](../README.md) · [适配队列](../BACKLOG.md) · [测试口径](../docs/maintenance.md) · [上一类：Qwen 语言主干](qwen.md) · [下一类：语音识别](asr.md)

[候选](#待关注候选区) · [完整表](#完整收录表) · [指标](#指标速览) · [模型详情](#参数与评测)

模型名称 → 上游；详情 → 本页；AX 链接 → 适配依据。

### 已适配区

**🟢 13 · 🟡 2 · 🔵 1 · ⚪ 29** · 共 45 条。

完整证据按状态列在[主表](#完整收录表)；🟡 只表示同系列，不能当作本版本已适配。

### 待关注候选区

- [Hojo-TTS-Light V2](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2) · [详情](#tts-hojo-v2)：157M 主体；中文增量音频，优先复现新 ONNX；非旧 40M-V2。
- [Paradee-zh 8M](https://github.com/green-dalii/paradee-zh) · [AX650N 社区包](https://github.com/ZY-2012/paradee-zh.AXERA)：复用现有混合链路，测首 PCM 与并发。
- [Phonon](https://github.com/gradium-ai/xn-ptts) · [详情](#tts-phonon)：英语极小流式模型，蒸馏研究；小型号非商用。

<details>
<summary>其他候选与历史选型线索</summary>

- **[Hojo-TTS-Light V2](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2)**（2026-12 / 12.5 Hz）：优先评估 ONNX、缓存状态、单步扩散及中文首 PCM；V2 精确型号尚未发现 AX 官方包。
- **[Paradee-zh 8M](https://github.com/green-dalii/paradee-zh)**：已有 AX650N 社区混合包；验证首 PCM、混读和 CPU/NPU 分工。
- **[VoXtream3](https://github.com/herimor/voxtream)**：原生文本/音频双向流式；非商用权重，研究对照。
- **[Ming-3.0-tts-0.5B](https://github.com/inclusionAI/Ming-3.0-tts)**：中文质量对照；0.5B 是主干名义值，完整权重约 1.48B 张量，非超轻量。
- **[ZONOS3-Mini](https://github.com/Zyphra/ZONOS3-Mini)**：原生因果波形输出；MoE 轻量算力，非轻量权重。
- **[Irodori-TTS v5 Small](https://github.com/Aratako/Irodori-TTS)**：流匹配音色与风格控制，非中文研究对照。

- **[GPT-SoVITS](https://github.com/RVC-Boss/GPT-SoVITS)**：分块输出能力需区分输入流式。
- **[ChatTTS](https://github.com/2noise/ChatTTS)**：可分块；权重 CC BY-NC 4.0。
- **[OpenVoice V2](https://github.com/myshell-ai/OpenVoice)**：离线为基线。
- **[IndexTTS-2](https://github.com/index-tts/index-tts)**：流式待验证。
- **[OmniVoice](https://github.com/k2-fsa/OmniVoice)**：非流式为基线。

**新补录推理模式：** ZONOS3-Mini（因果波形输出；文本增量待核）、Irodori-TTS（流匹配，真流式待核）； 流式输出候选：ChatTTS（分块） · 非流式：OpenVoice V2、OmniVoice · GPT-SoVITS、IndexTTS-2 的真流式能力待测。

双模式在正文标注，主表只计一次。

</details>

### 按推理模式选模型

音频增量不等于文本增量；分句播放与原生流式分开，双模式只计一条。

<details>
<summary>展开流式、非流式与组件索引</summary>

流式以首块可播放 PCM 为准；文本能否逐步输入，见具体接口。分句合成列入非流式。双模式在两处列出，总数按条目去重。

**流式**

[Phonon](https://github.com/gradium-ai/xn-ptts)（音频增量，英语） · [Hojo-TTS-Light V2](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2)（音频增量） · [VoXtream3](https://github.com/herimor/voxtream)（文本与音频增量） · [CuteTTS-Lite](https://github.com/AXERA-TECH/CuteTTS.AXERA) · [M5-TTS 50M](https://github.com/ASLP-lab/M5-TTS) · [Breeze TTS 2](https://huggingface.co/BreezeBlue/Breeze-TTS-2) · [CuteTTS-distill](https://github.com/OPPO-Mente-Lab/CuteTTS) · [MOSS-TTS-Nano](https://github.com/OpenMOSS/MOSS-TTS-Nano) · [VoxCPM2](https://github.com/OpenBMB/VoxCPM) · [Qwen3-TTS 0.6B](https://github.com/QwenLM/Qwen3-TTS) · [Soprano 1.1](https://github.com/ekwek1/soprano) · [Pocket TTS](https://github.com/kyutai-labs/pocket-tts) · [CosyVoice 3](https://github.com/QwenAudio/CosyVoice) · [NeuTTS Air](https://github.com/neuphonic/neutts) · [VoxCPM 0.5B](https://github.com/OpenBMB/VoxCPM) · [CosyVoice 2](https://github.com/QwenAudio/CosyVoice)

**非流式**

[Paradee-zh 8M](https://github.com/green-dalii/paradee-zh)（原生增量待核） · [Ming-3.0-tts-0.5B](https://github.com/inclusionAI/Ming-3.0-tts)（增量待核） · [M5-TTS 50M](https://github.com/ASLP-lab/M5-TTS) · [Breeze TTS 2](https://huggingface.co/BreezeBlue/Breeze-TTS-2) · [CuteTTS-distill](https://github.com/OPPO-Mente-Lab/CuteTTS) · [Inflect-Micro-v2-zh](https://github.com/ml-inory/Inflect-Micro-v2-zh) · [Hojo-TTS-Light](https://github.com/HojoAI/Hojo-TTS-Light/tree/main/Hojo-TTS-Light-40M) · [Supertonic 3](https://github.com/supertone-oss-archive/supertonic) · [MOSS-TTS-Nano](https://github.com/OpenMOSS/MOSS-TTS-Nano) · [VoxCPM2](https://github.com/OpenBMB/VoxCPM) · [Qwen3-TTS 0.6B](https://github.com/QwenLM/Qwen3-TTS) · [Soprano 1.1](https://github.com/ekwek1/soprano) · [Pocket TTS](https://github.com/kyutai-labs/pocket-tts) · [Chatterbox Turbo](https://github.com/resemble-ai/chatterbox) · [CosyVoice 3](https://github.com/QwenAudio/CosyVoice) · [NeuTTS Air](https://github.com/neuphonic/neutts) · [VoxCPM 0.5B](https://github.com/OpenBMB/VoxCPM) · [KittenTTS Nano](https://github.com/KittenML/KittenTTS) · [ZipVoice](https://github.com/k2-fsa/ZipVoice) · [Spark-TTS](https://github.com/SparkAudio/Spark-TTS) · [Kokoro](https://github.com/hexgrad/kokoro) · [CosyVoice 2](https://github.com/QwenAudio/CosyVoice) · [F5-TTS](https://github.com/SWivid/F5-TTS) · [MeloTTS](https://github.com/myshell-ai/MeloTTS) · [VITS](https://github.com/jaywalnut310/vits) · [FastSpeech 2](https://github.com/ming024/FastSpeech2)

**声码器组件**

[Vocos](https://github.com/gemelo-ai/vocos) · [Parallel WaveGAN（2019）](https://github.com/kan-bayashi/ParallelWaveGAN) · [MelGAN（2019）](https://github.com/descriptinc/melgan-neurips)

**经典补录：** XTTS-v2、Parler-TTS Mini（流式音频输出；文本增量待测）；StyleTTS2、OpenVoice V1、Matcha-TTS（离线基线）。

</details>

### 完整收录表

| 模型/工程 | 发布时间 | GitHub | HuggingFace | 参数量 | 精度/指标 | 速度 | 语言 | AXERA 状态 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [CuteTTS-Lite](https://github.com/AXERA-TECH/CuteTTS.AXERA)<br>[详情](#tts-28)<br><sub>蒸馏轻量分支；需切换 cutetts-lite。</sub> | [2026-12-04](https://github.com/AXERA-TECH/CuteTTS.AXERA/commit/e3dcfa23f9c91eb1329e9779180b337c9da9b92b) · Lite 对照发布 | [代码](https://github.com/AXERA-TECH/CuteTTS.AXERA) | — | — | — | NPU1 单核串行中文：RTF 0.699、TTFA 1.14 s、teacher/student SIM 0.9842。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/CuteTTS.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/CuteTTS.AXERA) |
| [M5-TTS 50M](https://github.com/ASLP-lab/M5-TTS)<br>[详情](#tts-02)<br><sub>50M 语言模型支持语音克隆与流式播放，codec 单计。</sub> | [2026-11-09](https://huggingface.co/ASLP-lab/M5-TTS-50M-VoiceClone) · HF 权重建仓 | [代码](https://github.com/ASLP-lab/M5-TTS) | [模型卡](https://huggingface.co/ASLP-lab/M5-TTS-50M-VoiceClone) | HF 张量统计 149.9M。 | GRPO 版本 Seed-ZH CER 1.37%，Seed-EN WER 2.91%；Xeon 四核热启动首块 225 ms、RTF 0.653。50M 为语言模型，codec 另计。 | C++ 3–9 s 句 RTF 0.55–0.66；缓存命中 TTFA 0.41 s（平台包支持 AX650N/AX8850）。 | — | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/M5-TTS.AXERA) |
| [CuteTTS-distill](https://github.com/OPPO-Mente-Lab/CuteTTS)<br>[详情](#tts-01)<br><sub>流式声学生成；中英文。优先对比 main 与 cutetts</sub> | [2026-08-24](https://huggingface.co/OPPOer/CuteTTS-distill) · HF 权重建仓 | [代码](https://github.com/OPPO-Mente-Lab/CuteTTS) | [模型卡](https://huggingface.co/OPPOer/CuteTTS-distill) | — | 0.2B（论文取整）；Seed-TTS 中 / 英 WER 1.47% / 2.03%，SIM 75.6 / 74.2；LibriSpeech test-clean WER 2.41%，SIM 76.8。RTX 4090 首块约 40 ms、吞吐约 9× 实时。 | AX650；参考音色命中 TTFA 0.48 s；单核 Lite 对照另见模型卡。 | 中/英 | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/CuteTTS.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/CuteTTS.AXERA) |
| [Inflect-Micro-v2-zh](https://github.com/ml-inory/Inflect-Micro-v2-zh)<br>[详情](#tts-04)<br><sub>中文适配；6.7M 声学模型，vocoder 另计。</sub> | [2026-06-25](https://huggingface.co/owensong/Inflect-Micro-v2) · 上游 v2 权重建仓 | [代码](https://github.com/ml-inory/Inflect-Micro-v2-zh) | [模型卡](https://huggingface.co/owensong/Inflect-Micro-v2) | — | — | AX650 CPU+NPU RTF 0.15–0.19。 | 中文 | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Inflect-Micro-v2-zh) |
| [Hojo-TTS-Light](https://github.com/HojoAI/Hojo-TTS-Light/tree/main/Hojo-TTS-Light-40M)<br>[详情](#tts-03)<br><sub>旧 Token-LM 40M（50 Hz）；中英文 24 kHz；按标点切段的上层链路单列。</sub> | [2026-06-24](https://huggingface.co/HojoAI/Hojo-TTS-Light-40M) · HF 权重建仓 | [代码](https://github.com/HojoAI/Hojo-TTS-Light) | [模型卡](https://huggingface.co/HojoAI/Hojo-TTS-Light-40M) | — | 40M 版本的 ONNX decoder 为 30.91M、FP32 文件约 118 MB。 | AX650 NPU3；decoder_sq 全链路 RTF 约 0.43。 | 中/英 | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Hojo-TTS-Light) |
| [MOSS-TTS-Nano](https://github.com/OpenMOSS/MOSS-TTS-Nano)<br>[详情](#tts-05)<br><sub>小型 TTS；建议比较板端默认质量路径与量化分支。</sub> | [2026-04-10](https://github.com/OpenMOSS/MOSS-TTS-Nano) · 版本发布 | [代码](https://github.com/OpenMOSS/MOSS-TTS-Nano) | [模型卡](https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano-100M) | — | M5 作者的同表对照：Seed-ZH CER 3.62%，Seed-EN WER 4.50% [评测](https://github.com/ASLP-lab/M5-TTS)。 | AX650，仓库默认 FP32 路径稳态 RTF 约 1.10–1.13。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Moss-TTS-Nano.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/MOSS-TTS-Nano.AXERA) |
| [VoxCPM2](https://github.com/OpenBMB/VoxCPM)<br>[详情](#tts-25)<br><sub>2B，30 语言，48 kHz，流式质量对照。</sub> | [2026-04](https://github.com/OpenBMB/VoxCPM) · 版本发布 | [代码](https://github.com/OpenBMB/VoxCPM) | [模型卡](https://huggingface.co/openbmb/VoxCPM2) | HF 张量统计 2.29B。 | RTX 4090，标准 / Nano-vLLM 两种后端 RTF 约 0.30 / 0.13。 | AX8860 官方部署包。 | — | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/VoxCPM2-AX8860-llama.cpp) |
| [Qwen3-TTS 0.6B](https://github.com/QwenLM/Qwen3-TTS)<br>[详情](#tts-08)<br><sub>12 Hz 语音码；Base 支持音色克隆。</sub> | [2026-01-22](https://github.com/QwenLM/Qwen3-TTS) · 版本发布 | [代码](https://github.com/QwenLM/Qwen3-TTS) | [模型卡](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base) | HF 张量统计 914.6M。 | 12Hz-0.6B-Base，BF16 零样本 Seed-TTS；中 / 英 WER（作者口径）0.92% / 1.32%。 | AX650；另有 AX8860。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Qwen3-TTS.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3-TTS-12Hz-0.6B-Base-AX650) |
| [CosyVoice 3](https://github.com/QwenAudio/CosyVoice)<br>[详情](#tts-07)<br><sub>0.5B 系列，流式零样本 TTS。</sub> | [2025-12](https://github.com/QwenAudio/CosyVoice) · 版本发布 | [代码](https://github.com/QwenAudio/CosyVoice) | [模型卡](https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512) | — | 2512 基础版：test-zh CER 1.21%、音色相似度 78.0%；test-en WER 2.24%；test-hard CER 6.71%。RL 权重另列于原表。 | AX650，0–128 / 128–256 token 预填充 104 / 160 ms；解码 14 token/s。另有 AX8860 包。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/CosyVoice3.Axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/CosyVoice3) |
| [ZipVoice](https://github.com/k2-fsa/ZipVoice)<br>[详情](#tts-10)<br><sub>少步流匹配，含蒸馏方案；分句播放和原生增量分别验证。</sub> | [2025-06-16](https://github.com/k2-fsa/ZipVoice) · 版本发布 | [代码](https://github.com/k2-fsa/ZipVoice) | [模型卡](https://huggingface.co/k2-fsa/ZipVoice) | — | 声学模型 123M，声码器单计。 | AX650、AX630C，详细 RTF 按平台/句长见适配表。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/ZipVoice.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/ZipVoice.AXERA) |
| [Kokoro](https://github.com/hexgrad/kokoro)<br>[详情](#tts-09)<br><sub>82M；短句/分段合成基线。</sub> | [2024-12-26](https://huggingface.co/hexgrad/Kokoro-82M) · HF 权重建仓 | [代码](https://github.com/hexgrad/kokoro) | [模型卡](https://huggingface.co/hexgrad/Kokoro-82M) | — | AX650N 官方例程报告最低 RTF 约 0.07。 | AX650N。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/kokoro.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/kokoro.axera) |
| [CosyVoice 2](https://github.com/QwenAudio/CosyVoice)<br>[详情](#tts-06)<br><sub>0.5B 系列，支持流式合成与音色克隆。</sub> | [2024-12](https://github.com/QwenAudio/CosyVoice) · 版本发布 | [代码](https://github.com/QwenAudio/CosyVoice) | [模型卡](https://huggingface.co/FunAudioLLM/CosyVoice2-0.5B) | — | 0.5B；test-zh CER 1.45%、音色相似度 75.7%；test-en WER 2.57%；test-hard CER 6.83%。 | AX650，0–128 token 预填充 104 ms，128–256 token 为 234 ms；解码 21.24 token/s。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Cosyvoice2.Axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/CosyVoice2) |
| [MeloTTS](https://github.com/myshell-ai/MeloTTS)<br>[详情](#tts-11)<br><sub>中文多说话人基线；适合句级合成。</sub> | [2024-02-29](https://huggingface.co/myshell-ai/MeloTTS-Chinese) · HF 权重建仓 | [代码](https://github.com/myshell-ai/MeloTTS) | [模型卡](https://huggingface.co/myshell-ai/MeloTTS-Chinese) | — | — | AX650，生成 12 s 耗时 1.5 s，RTF 0.125。 | 中文 | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/MeloTTS) |
| [VoxCPM 0.5B](https://github.com/OpenBMB/VoxCPM)<br>[详情](#tts-24)<br><sub>无离散 tokenizer 的中英 TTS，流式波形输出。</sub> | [2025-09](https://github.com/OpenBMB/VoxCPM) · 版本发布 | [代码](https://github.com/OpenBMB/VoxCPM) | [模型卡](https://huggingface.co/openbmb/VoxCPM-0.5B) | — | test-zh CER 0.93%、SIM 77.2%；test-en WER 1.85%、SIM 72.9%；test-hard CER 8.87%。 | 具体权重版本以官方包为准。 | 中/英 | 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/VoxCPM) |
| [Hojo-TTS-Light V2](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2)<br>[详情](#tts-hojo-v2)<br><sub>2026-12 新架构（12.5 Hz）；零样本克隆、逐帧增量音频；不同于旧 40M-V2（50 Hz）</sub> | [2026-12-11](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2) · HF 权重建仓 | [旧系列代码；新 V2 入口待核](https://github.com/HojoAI/Hojo-TTS-Light) | [模型卡](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2) | LM 86.5M + DiT 70.5M = 157M（不含 codec/编码器） | Seed-ZH CER 1.13%、SIM 0.725；Seed-EN WER 1.86%、SIM 0.688（一步学生） | 作者报告平均 TTFA 11.9 ms、P95 12.3 ms、RTF 0.032；硬件未披露 | 中 / 英 | 🟡 系列已有 [AX 40M 旧版](https://huggingface.co/AXERA-TECH/Hojo-TTS-Light) |
| [Paradee-zh 8M](https://github.com/green-dalii/paradee-zh)<br>[详情](#tts-paradee-zh)<br><sub>固定音色超轻量双语合成</sub> | [2026-12-03](https://huggingface.co/greenerdalii/paradee-zh-8m-bilingual) · HF 权重建仓 | [代码](https://github.com/green-dalii/paradee-zh) | [模型卡](https://huggingface.co/greenerdalii/paradee-zh-8m-bilingual) | 7.885M（作者） | Public-400 Rust：中文 CER 1.64%、英文 WER 0.16%、混读 CER 3.36% | Apple M1 Pro 单线程 76.6× 实时（Accelerate）/ 50.4×（纯 Rust）；冷 TTFA 37.7 ms（stream-pcm）；AX650N 社区 C++ RTF 0.055–0.098（CPU+NPU） | 中 / 英 / 混读 | 🔵 社区适配 [AX 代码](https://github.com/ZY-2012/paradee-zh.AXERA) · [AX 权重](https://huggingface.co/HY-2012/paradee-zh.AXERA) |
| [Phonon（4.5M–31M 英语系列）](https://github.com/gradium-ai/xn-ptts)<br>[详情](#tts-phonon)<br><sub>音频逐帧流式；英语；小模型权重非商用</sub> | [2026-12-14](https://huggingface.co/gradium/phonon-4.5m-en-9voices) · HF 建仓 | [代码](https://github.com/gradium-ai/xn-ptts) | [模型卡](https://huggingface.co/gradium/phonon-4.5m-en-9voices) | 4.5M / 6.8M / 13.3M / 31M（不含音频 tokenizer） | — | 80 ms/latent 帧；非实测 TTFA | 英 | ⚪ 待核实 |
| [Ming-3.0-tts-0.5B](https://github.com/inclusionAI/Ming-3.0-tts)<br>[详情](#tts-ming3-05b)<br><sub>多语克隆、自然语言音色控制</sub> | [2026-09-22](https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B) · HF 权重建仓 | [代码](https://github.com/inclusionAI/Ming-3.0-tts) | [模型卡](https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B) | 0.5B Qwen 主干；HF 全仓张量 1.48B | Seed-TTS 模型卡：中文 WER 0.800%、SIM 0.758；英文 WER 1.584%、SIM 0.691 | RTX 5090 社区 audio.cpp Q8_0 warm RTF 0.167–0.175（官方 Python BF16 0.651–0.675，同作者测试） | 中 / 英 / 德 / 西 / 法 / 韩 / 日；川话、粤语 | ⚪ 待核实 |
| [VoXtream3](https://github.com/herimor/voxtream)<br>[详情](#tts-voxtream3)<br><sub>逐词输入、逐帧语音输出</sub> | [2026-12-06](https://huggingface.co/herimor/voxtream3) · HF 权重建仓 | [代码](https://github.com/herimor/voxtream) | [模型卡](https://huggingface.co/herimor/voxtream3) | HF safetensors 472.7M（仓库张量统计） | Seed-EN WER 1.14%、SIM 0.718、UTMOS 3.96 | 作者报告首包 20 ms；RTX 3090 >10× 实时；Q8_0 单 CPU 核实时 | 80 语（含普通话、粤语） | ⚪ 待核实 |
| [Breeze TTS 2](https://huggingface.co/BreezeBlue/Breeze-TTS-2)<br>[详情](#tts-27)<br><sub>中英合成；重点验证普通话听感、流式首包与许可。</sub> | [2026-08-25](https://huggingface.co/BreezeBlue/Breeze-TTS-2) · HF 权重建仓 | — | [模型卡](https://huggingface.co/BreezeBlue/Breeze-TTS-2) | HF 张量统计 3.47B。 | H100 预热 fast path 首音频 <40 ms、RTF 0.32；eager / 全加速显存约 7.7 / 14.4 GiB。 | — | 中/英 | ⚪ 待核实 |
| [Supertonic 3](https://github.com/supertone-oss-archive/supertonic)<br>[详情](#tts-20)<br><sub>端侧 ONNX 语音合成；按语言和句长核验。</sub> | [2026-04-29](https://github.com/supertone-oss-archive/supertonic) · 版本发布 | [代码](https://github.com/supertone-oss-archive/supertonic) | [模型卡](https://huggingface.co/Supertone/supertonic-3) | — | 公开 ONNX 组件合计约 99M，31 种语言。 | — | — | ⚪ 待核实 |
| [Soprano 1.1](https://github.com/ekwek1/soprano)<br>[详情](#tts-17)<br><sub>约 80M；低延迟生成候选，先验证目标语言。</sub> | [2026-01-14](https://github.com/ekwek1/soprano) · 版本发布 | [代码](https://github.com/ekwek1/soprano) | [模型卡](https://huggingface.co/ekwek/Soprano-1.1-80M) | HF 张量统计 79.7M。 | 80M；作者报告 GPU / CPU 流式延迟 <15 / <250 ms；长输入峰值吞吐最高 2000× / 20× 实时。 | — | — | ⚪ 待核实 |
| [Pocket TTS](https://github.com/kyutai-labs/pocket-tts)<br>[详情](#tts-16)<br><sub>CPU 流式 TTS 对照；中文覆盖按版本核查。</sub> | [2025-12-29](https://huggingface.co/kyutai/pocket-tts) · HF 权重建仓 | [代码](https://github.com/kyutai-labs/pocket-tts) | [模型卡](https://huggingface.co/kyutai/pocket-tts) | — | 100M 版本，2 个 CPU 核，首音频块约 200 ms。 | — | 中文 | ⚪ 待核实 |
| [Chatterbox Turbo](https://github.com/resemble-ai/chatterbox)<br>[详情](#tts-21)<br><sub>语音克隆速度/质量对照；Turbo 与多语版分开。</sub> | [2025-12-02](https://huggingface.co/ResembleAI/chatterbox-turbo) · HF 权重建仓 | [代码](https://github.com/resemble-ai/chatterbox) | [模型卡](https://huggingface.co/ResembleAI/chatterbox-turbo) | — | 350M 英文零样本语音合成。 | — | — | ⚪ 待核实 |
| [NeuTTS Air](https://github.com/neuphonic/neutts)<br>[详情](#tts-19)<br><sub>约 0.75B 权重；流式和克隆端侧参考。</sub> | [2025-09-15](https://huggingface.co/neuphonic/neutts-air) · HF 权重建仓 | [代码](https://github.com/neuphonic/neutts) | [模型卡](https://huggingface.co/neuphonic/neutts-air) | HF 张量统计 747.9M。 | Qwen 0.5B 主干，NeuCodec 权重另计。 | — | — | ⚪ 待核实 |
| [KittenTTS Nano](https://github.com/KittenML/KittenTTS)<br>[详情](#tts-18)<br><sub>轻量 CPU TTS；对照包体和首声。</sub> | [2025-08-05](https://huggingface.co/KittenML/kitten-tts-nano-0.1) · HF 权重建仓 | [代码](https://github.com/KittenML/KittenTTS) | [模型卡](https://huggingface.co/KittenML/kitten-tts-nano-0.1) | — | 0.1 版 15M；权重 <25 MB，CPU 推理。 | — | — | ⚪ 待核实 |
| [Spark-TTS](https://github.com/SparkAudio/Spark-TTS)<br>[详情](#tts-26)<br><sub>0.5B 级中英音色克隆；候选，增量出声需核实。</sub> | [2025-02-27](https://huggingface.co/SparkAudio/Spark-TTS-0.5B) · HF 权重建仓 | [代码](https://github.com/SparkAudio/Spark-TTS) | [模型卡](https://huggingface.co/SparkAudio/Spark-TTS-0.5B) | — | Qwen 团队对照：Seed-TTS 中 / 英 WER 1.20% / 1.98% [评测](https://github.com/QwenLM/Qwen3-TTS#evaluation)。 | — | 中/英 | ⚪ 待核实 |
| [F5-TTS](https://github.com/SWivid/F5-TTS)<br>[详情](#tts-13)<br><sub>流匹配零样本 TTS，作质量对照。</sub> | [2024-10-07](https://huggingface.co/SWivid/F5-TTS) · HF 权重建仓 | [代码](https://github.com/SWivid/F5-TTS) | [模型卡](https://huggingface.co/SWivid/F5-TTS) | — | 单张 L20，16 NFE，26 组输入：并发 2 服务端平均延迟 253 ms、RTF 0.0394；离线 batch 1，PyTorch / TRT-LLM RTF 0.1467 / 0.0402。 | — | — | ⚪ 待核实 |
| [Vocos](https://github.com/gemelo-ai/vocos)<br>[详情](#tts-12)<br><sub>24 kHz 神经声码器；用于替换/比较 TTS 后端。</sub> | [2023-06-11](https://huggingface.co/charactr/vocos-mel-24khz) · HF 权重建仓 | [代码](https://github.com/gemelo-ai/vocos) | [模型卡](https://huggingface.co/charactr/vocos-mel-24khz) | — | 24 kHz mel 声码器 13.5M；仅计波形重建模块。 | — | — | ⚪ 待核实 |
| [VITS](https://github.com/jaywalnut310/vits)<br>[详情](#tts-14)<br><sub>2021；端到端变分模型，整句合成基线。</sub> | [2021-06](https://arxiv.org/abs/2106.06103) · 论文公开 | [代码](https://github.com/jaywalnut310/vits) | — | — | — | — | — | ⚪ 待核实 |
| [FastSpeech 2](https://github.com/ming024/FastSpeech2)<br>[详情](#tts-15)<br><sub>2020 模型；此处为社区 PyTorch 实现，非自回归。</sub> | [2020-06-08](https://arxiv.org/abs/2006.04558) · 论文公开 | [代码](https://github.com/ming024/FastSpeech2) | — | — | 相对 FastSpeech 训练速度约 3×，用于估算训练成本 [论文](https://arxiv.org/abs/2006.04558)。 | — | — | ⚪ 待核实 |
| [Parallel WaveGAN（2019）](https://github.com/kan-bayashi/ParallelWaveGAN)<br>[详情](#tts-23)<br><sub>并行神经声码器；对照实时吞吐及音质。</sub> | [2019-10-25](https://arxiv.org/abs/1910.11480) · 论文公开 | [代码](https://github.com/kan-bayashi/ParallelWaveGAN) | — | — | 1.44M；24 kHz 单 GPU 吞吐 28.68× 实时；与 Transformer TTS 组合的主观 MOS 4.16 [论文](https://arxiv.org/abs/1910.11480)。 | — | — | ⚪ 待核实 |
| [MelGAN（2019）](https://github.com/descriptinc/melgan-neurips)<br>[详情](#tts-22)<br><sub>GAN 声码器；历史低延迟基线。</sub> | [2019-10](https://arxiv.org/abs/1910.06711) · 论文公开 | [代码](https://github.com/descriptinc/melgan-neurips) | — | — | — | — | — | ⚪ 待核实 |
| **[GPT-SoVITS](https://github.com/RVC-Boss/GPT-SoVITS)**<br><sub>少样本音色克隆与合成 · 分块输出能力需区分输入流式</sub> | 2024-01-16 · HF 建仓 | [上游](https://github.com/RVC-Boss/GPT-SoVITS) · [原链接](https://github.com/bilibili/GPT-SoVITS) | [模型卡](https://huggingface.co/lj1995/GPT-SoVITS) | — | — | v2 ProPlus RTF 0.014（RTX 4090，1400词）；非同初始版本 | 中/英等 | ⚪ 待核实 |
| **[ChatTTS](https://github.com/2noise/ChatTTS)**<br><sub>面向对话的韵律合成 · 可分块；权重 CC BY-NC 4.0</sub> | 2024-05-25 · HF 建仓 | [代码](https://github.com/2noise/ChatTTS) | [模型卡](https://huggingface.co/2Noise/ChatTTS) | — | — | README：RTX4090 RTF 约0.3 | 中/英 | ⚪ 待核实 |
| **[OpenVoice V2](https://github.com/myshell-ai/OpenVoice)**<br><sub>跨语言音色克隆与风格控制 · 离线为基线</sub> | 2024-04 · 发布 | [代码](https://github.com/myshell-ai/OpenVoice) | [模型卡](https://huggingface.co/myshell-ai/OpenVoiceV2) | — | — | — | 中/英等 | ⚪ 待核实 |
| **[IndexTTS-2](https://github.com/index-tts/index-tts)**<br><sub>情感及音长可控零样本 TTS · 流式待验证</sub> | 2025-09-08 · 发布 | [代码](https://github.com/index-tts/index-tts) | [模型卡](https://huggingface.co/IndexTeam/IndexTTS-2) | — | — | — | 中/英 | ⚪ 待核实 |
| **[OmniVoice](https://github.com/k2-fsa/OmniVoice)**<br><sub>多语种扩散式语音克隆 · 非流式为基线</sub> | 2026-03-30 · HF 建仓 | [代码](https://github.com/k2-fsa/OmniVoice) | [模型卡](https://huggingface.co/k2-fsa/OmniVoice) | 612.6M（HF 张量） | — | 上游最低 RTF 0.025（非板端） | 多语种，含中文 | ⚪ 待核实 |
| **[ZONOS3-Mini](https://github.com/Zyphra/ZONOS3-Mini)**<br><sub>原生因果波形输出；MoE 轻量算力，非轻量权重</sub> | 2026-11-09 · HF 建仓 | [代码](https://github.com/Zyphra/ZONOS3-Mini) | [模型卡](https://huggingface.co/Zyphra/ZONOS3-Mini) | 800M 主干总量 / 100M 激活；HF 张量 886M | — | H100 80GB、并发8：首音频中位80 ms | 中/英等43语 | ⚪ 待核实 |
| **[Irodori-TTS v5 Small](https://github.com/Aratako/Irodori-TTS)**<br><sub>流匹配音色与风格控制，非中文研究对照</sub> | 2026-12-07 · HF 建仓 | [代码](https://github.com/Aratako/Irodori-TTS) | [模型卡](https://huggingface.co/Aratako/Irodori-TTS-v5-Small) | 约1.19B | — | — | 日语 | ⚪ 待核实 |
| [StyleTTS2](https://github.com/yl4579/StyleTTS2)<br>[详情](#tts-classic-styletts2)<br><sub>风格扩散与对抗训练，离线音质对照</sub> | [2023-06](https://arxiv.org/abs/2306.07691) · 论文首发 | [代码](https://github.com/yl4579/StyleTTS2) | — | — | — | — | 英语 | ⚪ 待核实 |
| [OpenVoice V1](https://github.com/myshell-ai/OpenVoice)<br>[详情](#tts-classic-openvoice-v1)<br><sub>跨语种音色转换，区别于已收录 V2</sub> | [2023-12](https://arxiv.org/abs/2312.01479) · 论文首发 | [代码](https://github.com/myshell-ai/OpenVoice) | — | — | — | — | 多语；中文基础音色按版本核实 | ⚪ 待核实 |
| [XTTS-v2](https://github.com/coqui-ai/TTS)<br>[详情](#tts-classic-xtts-v2)<br><sub>多语零样本合成；支持流式音频输出</sub> | [2023-10-31](https://huggingface.co/coqui/XTTS-v2) · HF 建仓 | [代码](https://github.com/coqui-ai/TTS) | [模型卡](https://huggingface.co/coqui/XTTS-v2) | — | — | — | 17 语含中文 | ⚪ 待核实 |
| [Matcha-TTS](https://github.com/shivammehta25/Matcha-TTS)<br>[详情](#tts-classic-matcha)<br><sub>条件流匹配非自回归声学模型</sub> | [2023-09](https://arxiv.org/abs/2309.03199) · 论文首发 | [代码](https://github.com/shivammehta25/Matcha-TTS) | — | — | — | — | 英语 | ⚪ 待核实 |
| [Parler-TTS Mini v1](https://github.com/huggingface/parler-tts)<br>[详情](#tts-classic-parler)<br><sub>描述控制风格；支持流式音频生成</sub> | [2024-06-26](https://huggingface.co/parler-tts/parler-tts-mini-v1) · HF 建仓 | [代码](https://github.com/huggingface/parler-tts) | [模型卡](https://huggingface.co/parler-tts/parler-tts-mini-v1) | 880M（官方 README） | — | — | 英语 | ⚪ 待核实 |

🟢 官方 · 🟡 同系列 · 🔵 社区 · ⚪ 待核实 · — 未披露。不同数据集、硬件与精度不可直接排名。

<details>
<summary>选型建议</summary>

- **中文轻量流式：** 中文轻量流式优先验证 M5-TTS、CuteTTS 的 PCM 首块与连续输出。
- **通用离线：** OmniVoice、IndexTTS-2、OpenVoice V2 作为零样本离线质量对照。
- **研究对比：** GPT-SoVITS、ChatTTS 分开记录授权以及流式输出接口。

</details>

### 历史版本、指标与参数评测

> **本栏关注**　首块可播放 PCM、实时率、中文可懂度与音色相似度。分开记录文本是否可增量输入、声学模型是否缓存状态、波形是否可分块输出。首包从提交首段文本计至首块可播放 PCM，另记参考音色缓存、包长和长文本稳定性。

#### 版本索引

日期及依据同时列在主表；此处保留历史索引。

<details>
<summary>展开历史版本索引</summary>

| 模型 / 工程 | 时间及依据 | 上游入口 | AXERA 适配 |
| --- | --- | --- | --- |
| [Phonon（4.5M–31M 英语系列）](https://github.com/gradium-ai/xn-ptts) · [详情](#tts-phonon) | [2026-12-14](https://huggingface.co/gradium/phonon-4.5m-en-9voices) · HF 建仓 | [代码](https://github.com/gradium-ai/xn-ptts) · [模型卡](https://huggingface.co/gradium/phonon-4.5m-en-9voices) | ⚪ 待核实 |
| [Hojo-TTS-Light V2](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2) · [详情](#tts-hojo-v2) | [2026-12-11](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2) · HF 权重建仓 | [旧系列代码；新 V2 入口待核](https://github.com/HojoAI/Hojo-TTS-Light) · [模型卡](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2) | 🟡 系列已有 [AX 40M 旧版](https://huggingface.co/AXERA-TECH/Hojo-TTS-Light) |
| [VoXtream3](https://github.com/herimor/voxtream) · [详情](#tts-voxtream3) | [2026-12-06](https://huggingface.co/herimor/voxtream3) · HF 权重建仓 | [代码](https://github.com/herimor/voxtream) · [模型卡](https://huggingface.co/herimor/voxtream3) | ⚪ 待核实 |
| [CuteTTS-Lite](https://github.com/AXERA-TECH/CuteTTS.AXERA) · [详情](#tts-28) | [2026-12-04](https://github.com/AXERA-TECH/CuteTTS.AXERA/commit/e3dcfa23f9c91eb1329e9779180b337c9da9b92b) · Lite 对照发布 | [代码](https://github.com/AXERA-TECH/CuteTTS.AXERA) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/CuteTTS.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/CuteTTS.AXERA) |
| [Paradee-zh 8M](https://github.com/green-dalii/paradee-zh) · [详情](#tts-paradee-zh) | [2026-12-03](https://huggingface.co/greenerdalii/paradee-zh-8m-bilingual) · HF 权重建仓 | [代码](https://github.com/green-dalii/paradee-zh) · [模型卡](https://huggingface.co/greenerdalii/paradee-zh-8m-bilingual) | 🔵 社区适配 [AX 代码](https://github.com/ZY-2012/paradee-zh.AXERA) · [AX 权重](https://huggingface.co/HY-2012/paradee-zh.AXERA) |
| [M5-TTS 50M](https://github.com/ASLP-lab/M5-TTS) · [详情](#tts-02) | [2026-11-09](https://huggingface.co/ASLP-lab/M5-TTS-50M-VoiceClone) · HF 权重建仓 | [代码](https://github.com/ASLP-lab/M5-TTS) · [模型卡](https://huggingface.co/ASLP-lab/M5-TTS-50M-VoiceClone) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/M5-TTS.AXERA) |
| [Ming-3.0-tts-0.5B](https://github.com/inclusionAI/Ming-3.0-tts) · [详情](#tts-ming3-05b) | [2026-09-22](https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B) · HF 权重建仓 | [代码](https://github.com/inclusionAI/Ming-3.0-tts) · [模型卡](https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B) | ⚪ 待核实 |
| [Breeze TTS 2](https://huggingface.co/BreezeBlue/Breeze-TTS-2) · [详情](#tts-27) | [2026-08-25](https://huggingface.co/BreezeBlue/Breeze-TTS-2) · HF 权重建仓 | [模型卡](https://huggingface.co/BreezeBlue/Breeze-TTS-2) | ⚪ 待核实 |
| [CuteTTS-distill](https://github.com/OPPO-Mente-Lab/CuteTTS) · [详情](#tts-01) | [2026-08-24](https://huggingface.co/OPPOer/CuteTTS-distill) · HF 权重建仓 | [代码](https://github.com/OPPO-Mente-Lab/CuteTTS) · [模型卡](https://huggingface.co/OPPOer/CuteTTS-distill) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/CuteTTS.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/CuteTTS.AXERA) |
| [Inflect-Micro-v2-zh](https://github.com/ml-inory/Inflect-Micro-v2-zh) · [详情](#tts-04) | [2026-06-25](https://huggingface.co/owensong/Inflect-Micro-v2) · 上游 v2 权重建仓 | [代码](https://github.com/ml-inory/Inflect-Micro-v2-zh) · [模型卡](https://huggingface.co/owensong/Inflect-Micro-v2) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Inflect-Micro-v2-zh) |
| [Hojo-TTS-Light](https://github.com/HojoAI/Hojo-TTS-Light/tree/main/Hojo-TTS-Light-40M) · [详情](#tts-03) | [2026-06-24](https://huggingface.co/HojoAI/Hojo-TTS-Light-40M) · HF 权重建仓 | [代码](https://github.com/HojoAI/Hojo-TTS-Light) · [模型卡](https://huggingface.co/HojoAI/Hojo-TTS-Light-40M) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Hojo-TTS-Light) |
| [Supertonic 3](https://github.com/supertone-oss-archive/supertonic) · [详情](#tts-20) | [2026-04-29](https://github.com/supertone-oss-archive/supertonic) · 版本发布 | [代码](https://github.com/supertone-oss-archive/supertonic) · [模型卡](https://huggingface.co/Supertone/supertonic-3) | ⚪ 待核实 |
| [MOSS-TTS-Nano](https://github.com/OpenMOSS/MOSS-TTS-Nano) · [详情](#tts-05) | [2026-04-10](https://github.com/OpenMOSS/MOSS-TTS-Nano) · 版本发布 | [代码](https://github.com/OpenMOSS/MOSS-TTS-Nano) · [模型卡](https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano-100M) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Moss-TTS-Nano.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/MOSS-TTS-Nano.AXERA) |
| [VoxCPM2](https://github.com/OpenBMB/VoxCPM) · [详情](#tts-25) | [2026-04](https://github.com/OpenBMB/VoxCPM) · 版本发布 | [代码](https://github.com/OpenBMB/VoxCPM) · [模型卡](https://huggingface.co/openbmb/VoxCPM2) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/VoxCPM2-AX8860-llama.cpp) |
| [Qwen3-TTS 0.6B](https://github.com/QwenLM/Qwen3-TTS) · [详情](#tts-08) | [2026-01-22](https://github.com/QwenLM/Qwen3-TTS) · 版本发布 | [代码](https://github.com/QwenLM/Qwen3-TTS) · [模型卡](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Qwen3-TTS.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3-TTS-12Hz-0.6B-Base-AX650) |
| [Soprano 1.1](https://github.com/ekwek1/soprano) · [详情](#tts-17) | [2026-01-14](https://github.com/ekwek1/soprano) · 版本发布 | [代码](https://github.com/ekwek1/soprano) · [模型卡](https://huggingface.co/ekwek/Soprano-1.1-80M) | ⚪ 待核实 |
| [Pocket TTS](https://github.com/kyutai-labs/pocket-tts) · [详情](#tts-16) | [2025-12-29](https://huggingface.co/kyutai/pocket-tts) · HF 权重建仓 | [代码](https://github.com/kyutai-labs/pocket-tts) · [模型卡](https://huggingface.co/kyutai/pocket-tts) | ⚪ 待核实 |
| [Chatterbox Turbo](https://github.com/resemble-ai/chatterbox) · [详情](#tts-21) | [2025-12-02](https://huggingface.co/ResembleAI/chatterbox-turbo) · HF 权重建仓 | [代码](https://github.com/resemble-ai/chatterbox) · [模型卡](https://huggingface.co/ResembleAI/chatterbox-turbo) | ⚪ 待核实 |
| [CosyVoice 3](https://github.com/QwenAudio/CosyVoice) · [详情](#tts-07) | [2025-12](https://github.com/QwenAudio/CosyVoice) · 版本发布 | [代码](https://github.com/QwenAudio/CosyVoice) · [模型卡](https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/CosyVoice3.Axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/CosyVoice3) |
| [NeuTTS Air](https://github.com/neuphonic/neutts) · [详情](#tts-19) | [2025-09-15](https://huggingface.co/neuphonic/neutts-air) · HF 权重建仓 | [代码](https://github.com/neuphonic/neutts) · [模型卡](https://huggingface.co/neuphonic/neutts-air) | ⚪ 待核实 |
| [VoxCPM 0.5B](https://github.com/OpenBMB/VoxCPM) · [详情](#tts-24) | [2025-09](https://github.com/OpenBMB/VoxCPM) · 版本发布 | [代码](https://github.com/OpenBMB/VoxCPM) · [模型卡](https://huggingface.co/openbmb/VoxCPM-0.5B) | 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/VoxCPM) |
| [KittenTTS Nano](https://github.com/KittenML/KittenTTS) · [详情](#tts-18) | [2025-08-05](https://huggingface.co/KittenML/kitten-tts-nano-0.1) · HF 权重建仓 | [代码](https://github.com/KittenML/KittenTTS) · [模型卡](https://huggingface.co/KittenML/kitten-tts-nano-0.1) | ⚪ 待核实 |
| [ZipVoice](https://github.com/k2-fsa/ZipVoice) · [详情](#tts-10) | [2025-06-16](https://github.com/k2-fsa/ZipVoice) · 版本发布 | [代码](https://github.com/k2-fsa/ZipVoice) · [模型卡](https://huggingface.co/k2-fsa/ZipVoice) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/ZipVoice.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/ZipVoice.AXERA) |
| [Spark-TTS](https://github.com/SparkAudio/Spark-TTS) · [详情](#tts-26) | [2025-02-27](https://huggingface.co/SparkAudio/Spark-TTS-0.5B) · HF 权重建仓 | [代码](https://github.com/SparkAudio/Spark-TTS) · [模型卡](https://huggingface.co/SparkAudio/Spark-TTS-0.5B) | ⚪ 待核实 |
| [Kokoro](https://github.com/hexgrad/kokoro) · [详情](#tts-09) | [2024-12-26](https://huggingface.co/hexgrad/Kokoro-82M) · HF 权重建仓 | [代码](https://github.com/hexgrad/kokoro) · [模型卡](https://huggingface.co/hexgrad/Kokoro-82M) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/kokoro.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/kokoro.axera) |
| [CosyVoice 2](https://github.com/QwenAudio/CosyVoice) · [详情](#tts-06) | [2024-12](https://github.com/QwenAudio/CosyVoice) · 版本发布 | [代码](https://github.com/QwenAudio/CosyVoice) · [模型卡](https://huggingface.co/FunAudioLLM/CosyVoice2-0.5B) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Cosyvoice2.Axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/CosyVoice2) |
| [F5-TTS](https://github.com/SWivid/F5-TTS) · [详情](#tts-13) | [2024-10-07](https://huggingface.co/SWivid/F5-TTS) · HF 权重建仓 | [代码](https://github.com/SWivid/F5-TTS) · [模型卡](https://huggingface.co/SWivid/F5-TTS) | ⚪ 待核实 |
| [MeloTTS](https://github.com/myshell-ai/MeloTTS) · [详情](#tts-11) | [2024-02-29](https://huggingface.co/myshell-ai/MeloTTS-Chinese) · HF 权重建仓 | [代码](https://github.com/myshell-ai/MeloTTS) · [模型卡](https://huggingface.co/myshell-ai/MeloTTS-Chinese) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/MeloTTS) |
| [Vocos](https://github.com/gemelo-ai/vocos) · [详情](#tts-12) | [2023-06-11](https://huggingface.co/charactr/vocos-mel-24khz) · HF 权重建仓 | [代码](https://github.com/gemelo-ai/vocos) · [模型卡](https://huggingface.co/charactr/vocos-mel-24khz) | ⚪ 待核实 |
| [VITS](https://github.com/jaywalnut310/vits) · [详情](#tts-14) | [2021-06](https://arxiv.org/abs/2106.06103) · 论文公开 | [代码](https://github.com/jaywalnut310/vits) | ⚪ 待核实 |
| [FastSpeech 2](https://github.com/ming024/FastSpeech2) · [详情](#tts-15) | [2020-06-08](https://arxiv.org/abs/2006.04558) · 论文公开 | [代码](https://github.com/ming024/FastSpeech2) | ⚪ 待核实 |
| [Parallel WaveGAN（2019）](https://github.com/kan-bayashi/ParallelWaveGAN) · [详情](#tts-23) | [2019-10-25](https://arxiv.org/abs/1910.11480) · 论文公开 | [代码](https://github.com/kan-bayashi/ParallelWaveGAN) | ⚪ 待核实 |
| [MelGAN（2019）](https://github.com/descriptinc/melgan-neurips) · [详情](#tts-22) | [2019-10](https://arxiv.org/abs/1910.06711) · 论文公开 | [代码](https://github.com/descriptinc/melgan-neurips) | ⚪ 待核实 |
| [StyleTTS2](https://github.com/yl4579/StyleTTS2) · [详情](#tts-classic-styletts2) | [2023-06](https://arxiv.org/abs/2306.07691) · 论文首发 | [代码](https://github.com/yl4579/StyleTTS2) | ⚪ 待核实 |
| [OpenVoice V1](https://github.com/myshell-ai/OpenVoice) · [详情](#tts-classic-openvoice-v1) | [2023-12](https://arxiv.org/abs/2312.01479) · 论文首发 | [代码](https://github.com/myshell-ai/OpenVoice) | ⚪ 待核实 |
| [XTTS-v2](https://github.com/coqui-ai/TTS) · [详情](#tts-classic-xtts-v2) | [2023-10-31](https://huggingface.co/coqui/XTTS-v2) · HF 建仓 | [代码](https://github.com/coqui-ai/TTS) · [模型卡](https://huggingface.co/coqui/XTTS-v2) | ⚪ 待核实 |
| [Matcha-TTS](https://github.com/shivammehta25/Matcha-TTS) · [详情](#tts-classic-matcha) | [2023-09](https://arxiv.org/abs/2309.03199) · 论文首发 | [代码](https://github.com/shivammehta25/Matcha-TTS) | ⚪ 待核实 |
| [Parler-TTS Mini v1](https://github.com/huggingface/parler-tts) · [详情](#tts-classic-parler) | [2024-06-26](https://huggingface.co/parler-tts/parler-tts-mini-v1) · HF 建仓 | [代码](https://github.com/huggingface/parler-tts) · [模型卡](https://huggingface.co/parler-tts/parler-tts-mini-v1) | ⚪ 待核实 |

</details>

#### 指标速览

##### 中文合成质量

| 版本 | 测试集 | 中文错误率 ↓ | 中文音色相似度 ↑ | 英文错误率 ↓ |
|---|---|---:|---:|---:|
| [Hojo-TTS-Light V2](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2) | Seed-ZH/EN（一步学生） | 1.13% CER | 0.725 | 1.86% WER |
| [CuteTTS-distill](https://github.com/OPPO-Mente-Lab/CuteTTS) | Seed-TTS | 1.47% WER | 75.6 | 2.03% WER |
| [M5-TTS GRPO](https://github.com/ASLP-lab/M5-TTS) | Seed-TTS | 1.37% CER | — | 2.91% WER |
| [CosyVoice 2](https://github.com/QwenAudio/CosyVoice) | test-zh/en | 1.45% CER | 75.7% | 2.57% WER |
| [CosyVoice 3 2512](https://github.com/QwenAudio/CosyVoice) | test-zh/en | 1.21% CER | 78.0% | 2.24% WER |

中英文错误率沿用各作者的转写与归一化口径。SIM 的模型和量纲也随评测协议变化。

#### 参数与评测

HF 张量统计可能只覆盖一个组件。质量指标随数据集和版本变化；板端延迟受芯片、核数、缓存与输入长度影响。

<a id="tts-phonon"></a>

##### Phonon（4.5M–31M 英语系列）

- **架构与模式：** Pocket TTS 衍生流匹配 Transformer + Mimi decoder；每 80 ms 生成一帧 latent，24 kHz PCM 音频增量输出；输入文本增量待核。
- **精确版本（2026-12-14 小型权重建仓）：** [4.5M（9 固定音色）](https://huggingface.co/gradium/phonon-4.5m-en-9voices)、[6.8M](https://huggingface.co/gradium/phonon-6.8m-en)、[13.3M](https://huggingface.co/gradium/phonon-13.3m-en) 权重 CC BY-NC 4.0；Q8 分别 11.5 / 14.6 / 22.1 MB。[31M](https://huggingface.co/gradium/phonon-31m-en) 权重 Apache-2.0，Q8 64.5 MB；各参数不含音频 tokenizer。
- **工程：** [Rust 运行时](https://github.com/gradium-ai/xn-ptts)；[6.8M ONNX](https://huggingface.co/onnx-community/phonon-6.8m-en-ONNX)、[13.3M ONNX](https://huggingface.co/onnx-community/phonon-13.3m-en-ONNX)、[31M ONNX](https://huggingface.co/onnx-community/phonon-31m-en-ONNX) 为社区转换，非 AXERA。
- **选型：** 不支持中文，适合作为 M5-TTS 蒸馏/codec 研究基线。需测完整 codec 体量、首 PCM、持续 RTF、音质；不把非商用版本用于商用 demo。

<a id="tts-ming3-05b"></a>

##### Ming-3.0-tts-0.5B

**推理模式**　整段/分句推理基线；原生文本增量与缓存 PCM 流式尚未确认。

- **参数 / 语言**　0.5B Qwen 主干；HF 全仓张量 1.48B；中 / 英 / 德 / 西 / 法 / 韩 / 日；川话、粤语。44.1 kHz，参考克隆、音色设计、情感/语速/音高控制。
- **公开指标**　Seed-TTS 模型卡：中文 WER 0.800%、SIM 0.758；英文 WER 1.584%、SIM 0.691（中文一列沿用作者 WER 标题，不擅改 CER）。
- **速度**　RTX 5090 社区 audio.cpp Q8_0 warm RTF 0.167–0.175（官方 Python BF16 0.651–0.675，同作者测试）；8 CPU 线程，社区作者测 154 字请求及重复、40 字请求；不是板端或首包实测。
- **部署**　[GGUF 社区包](https://huggingface.co/audio-cpp/Ming-3.0-TTS-0.5B-GGUF) 为整套组件；MIT 模型卡，总代价高于主干名义 0.5B，非首批轻量流式候选。
- **来源**　[代码](https://github.com/inclusionAI/Ming-3.0-tts) · [模型卡](https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B) · ⚪ 待核实

<a id="tts-voxtream3"></a>

##### VoXtream3

**推理模式**　全流式文本逐词输入、音频逐帧输出；支持零样本音色提示与实时语速控制。

- **参数 / 语言**　HF safetensors 472.7M（仓库张量统计）；80 语（含中文）。
- **公开指标**　Seed-EN WER 1.14%、SIM 0.718、UTMOS 3.96。
- **速度 / 适配**　作者报告首包 20 ms；RTX 3090 >10× 实时；Q8_0 单 CPU 核实时。中文效果需单独实测，权重 CC BY-NC 4.0，作为流式技术研究对照，不列入商用部署首批。
- **来源**　[代码](https://github.com/herimor/voxtream) · [模型卡](https://huggingface.co/herimor/voxtream3) · ⚪ 待核实

<a id="tts-paradee-zh"></a>

##### Paradee-zh 8M

**推理模式**　支持 PCM 流式接口；原生逐步输入/状态增量未证实，暂按非流式基线。

- **参数 / 语言**　7.885M（作者）；中 / 英 / 混读。
- **公开指标**　Public-400 Rust：中文 CER 1.64%、英文 WER 0.16%、混读 CER 3.36%。
- **速度 / 适配**　Apple M1 Pro 单线程 76.6× 实时（Accelerate）/ 50.4×（纯 Rust）；冷 TTFA 37.7 ms（stream-pcm）。v2.0.0 Rust 全栈 16.7 MiB、单句峰值 RSS 55.6 MB；上游为 Kokoro 蒸馏，固定音色不支持克隆；中文质量需用真实录音与主观试听复核。Apache-2.0 模型卡；已有 2026-12-15 社区 AX650N CPU+NPU 混合工程（固定音色）；不把句级合成当原生流式。
- **来源**　[代码](https://github.com/green-dalii/paradee-zh) · [模型卡](https://huggingface.co/greenerdalii/paradee-zh-8m-bilingual) · 🔵 社区适配 [AX 代码](https://github.com/ZY-2012/paradee-zh.AXERA) · [AX 权重](https://huggingface.co/HY-2012/paradee-zh.AXERA)

- **2026-12-15 新适配证据（🔵 社区）：** [C++/Python 工程及转换脚本](https://github.com/ZY-2012/paradee-zh.AXERA) · [AXMODEL/SDK 权重](https://huggingface.co/HY-2012/paradee-zh.AXERA)。AX650N 默认 NPU3，可选 NPU1；文本/时长、F0/帧特征、INT8 decoder 在 CPU ORT，head/iSTFT 在 NPU。作者约 47 MB、C++ RTF 0.055–0.098（不含进程启动）；常规 4.35 s 音频总耗时 256–262 ms，长句 10.20 s 为 556 ms；NPU3 head 约 15 ms、NPU1 约 42 ms。mel vs host 0.9976–0.9996，非 MOS。还需实测首 PCM、真增量输入、中文 CER、CPU/NPU 峰值和并发。

<a id="tts-hojo-v2"></a>

##### Hojo-TTS-Light V2

**版本辨析（2026-12-14 核验）**：官方曾在 2026-08 将 40M / 80M 的 ONNX 推理版本称为 v2；2026-11-05 又单独建立 [Hojo-TTS-Light-40M-V2](https://huggingface.co/HojoAI/Hojo-TTS-Light-40M-V2) 权重仓。两者仍属旧 50 Hz Token-LM 路线。2026-12-11 新建的 [Hojo-TTS-Light-V2](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2) 是 12.5 Hz 连续 latent 的流式克隆新架构，非同一检查点。

| 区分项 | 旧 40M / 80M v2（2026-08；40M-V2 HF 2026-11-05） | 新 Light V2（2026-12-11） |
|---|---|---|
| 主体 | 50 Hz Token-LM；40M 固定音色、80M 支持克隆；ONNX LM + fine_local + decoder | 12.5 Hz、64 维连续 latent；裁剪 Qwen3 LM 86.5M + flow-matching DiT 70.5M + 独立 DAC-style VAE/音色编码器；中英零样本克隆 |
| 流式 | GitHub README 的 streaming 仍在 roadmap；旧 AX 包整句/分句播放 | 逐帧声学生成及缓存分块 VAE 解码；文本增量未证实 |
| 公开权重 | [40M](https://huggingface.co/HojoAI/Hojo-TTS-Light-40M) · [40M-V2](https://huggingface.co/HojoAI/Hojo-TTS-Light-40M-V2) · [80M](https://huggingface.co/HojoAI/Hojo-TTS-Light) | [精确新模型卡与 ONNX/CUDA 文件](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2) |
| AXERA | [40M AX650/NPU3](https://huggingface.co/AXERA-TECH/Hojo-TTS-Light) 自身还标注 2026-08-10 v2 音质修复，15 音色；不能据此确认 11 月 40M-V2 检查点 | 🟡 同系列；暂无精确新 V2 AX 包证据 |

旧 40M 与 40M-V2 模型卡列出的三个 ONNX 模块参数合计均为 75.54M；三个文件大小一致但仓库文件 OID 各不相同，40M-V2 音色表由 15 增至 17（中文增加两个男声）。未板测，不判断具体权重改动或速度差异。[旧系列官方 README](https://github.com/HojoAI/Hojo-TTS-Light) 的路线图与新模型卡命名不一致，故模型名直链新权重仓而非旧代码首页。

**推理模式**　12.5 Hz 增量音频 latent / 分块 PCM；当前示例需完整待合成文本与参考音频/转写，文本增量未证实。

- **参数 / 语言**　LM 86.5M + DiT 70.5M = 157M（不含 codec/编码器）；中 / 英。
- **公开指标**　Seed-ZH CER 1.13%、SIM 0.725；Seed-EN WER 1.86%、SIM 0.688（一步学生）。
- **速度 / 适配**　作者报告平均 TTFA 11.9 ms、P95 12.3 ms、RTF 0.032；硬件未披露。发布仓已有 CUDA 权重与缓存 DiT、分块 VAE 解码、LM prefill/decode ONNX；代码仓 README 仍以旧版为主，V2 入口可复现性需核实。Apache-2.0 模型卡；旧版 AX 包为 40M，并非 V2。
- **来源**　[旧系列代码；新 V2 入口待核](https://github.com/HojoAI/Hojo-TTS-Light) · [模型卡](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2) · 🟡 系列已有 [AX 40M 旧版](https://huggingface.co/AXERA-TECH/Hojo-TTS-Light)

<a id="tts-28"></a>

##### CuteTTS-Lite

**推理模式**　流式（Lite 部署分支）。Lite 分支对照提供分块 PCM 和首块耗时。 **AXERA**　流式（AX650 NPU1）。

蒸馏轻量分支；需切换 [cutetts-lite](https://huggingface.co/AXERA-TECH/CuteTTS.AXERA/tree/cutetts-lite)。

- **部署与评测记录**　NPU1 单核串行中文：RTF 0.699、TTFA 1.14 s、teacher/student SIM 0.9842。
- **来源**　[代码](https://github.com/AXERA-TECH/CuteTTS.AXERA) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/CuteTTS.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/CuteTTS.AXERA)

<a id="tts-02"></a>

##### M5-TTS 50M

**推理模式**　流式＋非流式。完整文本；提供整句推理及有状态 codec 流式解码。 **AXERA**　双模式。

50M 语言模型支持语音克隆与流式播放，codec 单计。

- **权重规模**　HF 张量统计 149.9M。
- **公开指标**　GRPO 版本 Seed-ZH CER 1.37%，Seed-EN WER 2.91%；Xeon 四核热启动首块 225 ms、RTF 0.653。50M 为语言模型，codec 另计。
- **部署与评测记录**　C++ 3–9 s 句 RTF 0.55–0.66；缓存命中 TTFA 0.41 s（平台包支持 AX650N/AX8850）。
- **来源**　[代码](https://github.com/ASLP-lab/M5-TTS) · [模型卡](https://huggingface.co/ASLP-lab/M5-TTS-50M-VoiceClone) · 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/M5-TTS.AXERA)

- **2026-12-14 社区量化线索：** [M5-TTS-50M-ONNX-iOS-Lite](https://huggingface.co/watertang/M5-TTS-50M-ONNX-iOS-Lite) 基于原 ONNX 的 weight-only INT8 + FP16 存储，约 370 MB bundle；M3 Ultra CPU 测量，MatMulNBits 及缓存 codec 可参考，非新的蒸馏检查点或 AX 板端证据。

<a id="tts-27"></a>

##### Breeze TTS 2

**推理模式**　流式＋非流式。整句 CLI 输出 WAV；服务接口可分块返回 24 kHz PCM。 **AXERA**　待核实。

中英合成；重点验证普通话听感、流式首包与许可。

- **权重规模**　HF 张量统计 3.47B。
- **公开指标**　H100 预热 fast path 首音频 <40 ms、RTF 0.32；eager / 全加速显存约 7.7 / 14.4 GiB。
- **来源**　[模型卡](https://huggingface.co/BreezeBlue/Breeze-TTS-2)

<a id="tts-01"></a>

##### CuteTTS-distill

**推理模式**　流式＋非流式。整段文本；可返回整段波形或逐块 PCM。 **AXERA**　双模式。

流式声学生成；中英文。优先对比 main 与 cutetts-lite 同核表现。

- **公开指标**　0.2B（论文取整）；Seed-TTS 中 / 英 WER 1.47% / 2.03%，SIM 75.6 / 74.2；LibriSpeech test-clean WER 2.41%，SIM 76.8。RTX 4090 首块约 40 ms、吞吐约 9× 实时。
- **部署与评测记录**　AX650；参考音色命中 TTFA 0.48 s；单核 Lite 对照另见模型卡。
- **补充数据**　AX650 NPU1 中文同条件对照：distill 首音 1.37 s、RTF 0.984；Lite 首音 1.14 s、RTF 0.699 [对照分支](https://huggingface.co/AXERA-TECH/CuteTTS.AXERA/tree/cutetts-lite)。
- **来源**　[代码](https://github.com/OPPO-Mente-Lab/CuteTTS) · [模型卡](https://huggingface.co/OPPOer/CuteTTS-distill) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/CuteTTS.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/CuteTTS.AXERA)

<a id="tts-04"></a>

##### Inflect-Micro-v2-zh

**推理模式**　非流式。中文文本经声学模型和声码器生成完整音频。 **AXERA**　整句。

中文适配；6.7M 声学模型，vocoder 另计。

- **部署与评测记录**　AX650 CPU+NPU RTF 0.15–0.19。
- **来源**　[代码](https://github.com/ml-inory/Inflect-Micro-v2-zh) · [模型卡](https://huggingface.co/owensong/Inflect-Micro-v2) · 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Inflect-Micro-v2-zh)

<a id="tts-03"></a>

##### Hojo-TTS-Light

**推理模式**　非流式。整句合成；连续播放使用标点切段。 **AXERA**　整句／分句播放。

40M；中英文 24 kHz；按标点切段的上层链路单列。

- **版本说明**　此条记录为旧 50 Hz Token-LM 40M。旧 [40M-V2（2026-11-05）](https://huggingface.co/HojoAI/Hojo-TTS-Light-40M-V2) 与 [新 Light V2（12.5 Hz）](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2) 不同；[版本对比详情](#tts-hojo-v2)。
- **公开指标**　40M 版本的 ONNX decoder 为 30.91M、FP32 文件约 118 MB。
- **部署与评测记录**　AX650 NPU3；decoder_sq 全链路 RTF 约 0.43。
- **来源**　[代码](https://github.com/HojoAI/Hojo-TTS-Light) · [模型卡](https://huggingface.co/HojoAI/Hojo-TTS-Light-40M) · 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Hojo-TTS-Light)

<a id="tts-20"></a>

##### Supertonic 3

**推理模式**　非流式。按文本段生成波形，长文本分段合成。 **AXERA**　待核实。

端侧 ONNX 语音合成；按语言和句长核验。

- **公开指标**　公开 ONNX 组件合计约 99M，31 种语言。
- **来源**　[代码](https://github.com/supertone-oss-archive/supertonic) · [模型卡](https://huggingface.co/Supertone/supertonic-3)

<a id="tts-05"></a>

##### MOSS-TTS-Nano

**推理模式**　流式＋非流式。常规生成输出 WAV；另有增量音频推理。 **AXERA**　整句示例；流式待核。

小型 TTS；建议比较板端默认质量路径与量化分支。

- **公开指标**　M5 作者的同表对照：Seed-ZH CER 3.62%，Seed-EN WER 4.50% [评测](https://github.com/ASLP-lab/M5-TTS)。
- **部署与评测记录**　AX650，仓库默认 FP32 路径稳态 RTF 约 1.10–1.13。
- **来源**　[代码](https://github.com/OpenMOSS/MOSS-TTS-Nano) · [模型卡](https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano-100M) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Moss-TTS-Nano.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/MOSS-TTS-Nano.AXERA)

<a id="tts-25"></a>

##### VoxCPM2

**推理模式**　流式＋非流式。同一运行库提供 generate 和 generate_streaming。 **AXERA**　流式（AX8860）。

2B，30 语言，48 kHz，流式质量对照。

- **权重规模**　HF 张量统计 2.29B。
- **公开指标**　RTX 4090，标准 / Nano-vLLM 两种后端 RTF 约 0.30 / 0.13。
- **部署与评测记录**　AX8860 官方部署包。
- **来源**　[代码](https://github.com/OpenBMB/VoxCPM) · [模型卡](https://huggingface.co/openbmb/VoxCPM2) · 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/VoxCPM2-AX8860-llama.cpp)

<a id="tts-08"></a>

##### Qwen3-TTS 0.6B

**推理模式**　流式＋非流式。12Hz-0.6B-Base 支持流式生成；另有整句语音克隆接口。 **AXERA**　该版本的板端模式待核实。

12 Hz 语音码；Base 支持音色克隆。

- **权重规模**　HF 张量统计 914.6M。
- **公开指标**　12Hz-0.6B-Base，BF16 零样本 Seed-TTS；中 / 英 WER（作者口径）0.92% / 1.32%。
- **部署与评测记录**　AX650；另有 AX8860。
- **来源**　[代码](https://github.com/QwenLM/Qwen3-TTS) · [模型卡](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Qwen3-TTS.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3-TTS-12Hz-0.6B-Base-AX650)

<a id="tts-17"></a>

##### Soprano 1.1

**推理模式**　流式＋非流式。同一版本的 CLI 支持流式播放与非流式文件输出。 **AXERA**　待核实。

约 80M；低延迟生成候选，先验证目标语言。

- **权重规模**　HF 张量统计 79.7M。
- **公开指标**　80M；作者报告 GPU / CPU 流式延迟 <15 / <250 ms；长输入峰值吞吐最高 2000× / 20× 实时。
- **来源**　[代码](https://github.com/ekwek1/soprano) · [模型卡](https://huggingface.co/ekwek/Soprano-1.1-80M)

<a id="tts-16"></a>

##### Pocket TTS

**推理模式**　流式＋非流式。可选择逐块音频或 generate_audio 返回整段波形。 **AXERA**　待核实。

CPU 流式 TTS 对照；中文覆盖按版本核查。

- **公开指标**　100M 版本，2 个 CPU 核，首音频块约 200 ms。
- **来源**　[代码](https://github.com/kyutai-labs/pocket-tts) · [模型卡](https://huggingface.co/kyutai/pocket-tts)

<a id="tts-21"></a>

##### Chatterbox Turbo

**推理模式**　非流式。Turbo 的 generate 接收文本并返回波形。 **AXERA**　待核实。

语音克隆速度/质量对照；Turbo 与多语版分开。

- **公开指标**　350M 英文零样本语音合成。
- **来源**　[代码](https://github.com/resemble-ai/chatterbox) · [模型卡](https://huggingface.co/ResembleAI/chatterbox-turbo)

<a id="tts-07"></a>

##### CosyVoice 3

**推理模式**　流式＋非流式。模型卡列出双流式能力，并给出关闭流式的合成示例。 **AXERA**　该版本的板端模式待核实。

0.5B 系列，流式零样本 TTS。

- **公开指标**　2512 基础版：test-zh CER 1.21%、音色相似度 78.0%；test-en WER 2.24%；test-hard CER 6.71%。RL 权重另列于原表。
- **部署与评测记录**　AX650，0–128 / 128–256 token 预填充 104 / 160 ms；解码 14 token/s。另有 AX8860 包。
- **来源**　[代码](https://github.com/QwenAudio/CosyVoice) · [模型卡](https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/CosyVoice3.Axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/CosyVoice3)

<a id="tts-19"></a>

##### NeuTTS Air

**推理模式**　流式＋非流式。PyTorch 提供整句 infer；增量出声使用 GGUF 后端。 **AXERA**　待核实。

约 0.75B 权重；流式和克隆端侧参考。

- **权重规模**　HF 张量统计 747.9M。
- **公开指标**　Qwen 0.5B 主干，NeuCodec 权重另计。
- **来源**　[代码](https://github.com/neuphonic/neutts) · [模型卡](https://huggingface.co/neuphonic/neutts-air)

<a id="tts-24"></a>

##### VoxCPM 0.5B

**推理模式**　流式＋非流式。0.5B 模型支持增量合成及整句生成。 **AXERA**　该版本的板端模式待核实。

无离散 tokenizer 的中英 TTS，流式波形输出。

- **公开指标**　test-zh CER 0.93%、SIM 77.2%；test-en WER 1.85%、SIM 72.9%；test-hard CER 8.87%。
- **部署与评测记录**　具体权重版本以官方包为准。
- **来源**　[代码](https://github.com/OpenBMB/VoxCPM) · [模型卡](https://huggingface.co/openbmb/VoxCPM-0.5B) · 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/VoxCPM)

<a id="tts-18"></a>

##### KittenTTS Nano

**推理模式**　非流式。nano-0.1 的 generate 接口返回整段波形。 **AXERA**　待核实。

轻量 CPU TTS；对照包体和首声。

- **公开指标**　0.1 版 15M；权重 <25 MB，CPU 推理。
- **来源**　[代码](https://github.com/KittenML/KittenTTS) · [模型卡](https://huggingface.co/KittenML/kitten-tts-nano-0.1)

<a id="tts-10"></a>

##### ZipVoice

**推理模式**　非流式。以文本和参考音频合成目标语音。 **AXERA**　该版本的板端模式待核实。

少步流匹配，含蒸馏方案；分句播放和原生增量分别验证。

- **公开指标**　声学模型 123M，声码器单计。
- **部署与评测记录**　AX650、AX630C，详细 RTF 按平台/句长见适配表。
- **来源**　[代码](https://github.com/k2-fsa/ZipVoice) · [模型卡](https://huggingface.co/k2-fsa/ZipVoice) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/ZipVoice.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/ZipVoice.AXERA)

<a id="tts-26"></a>

##### Spark-TTS

**推理模式**　非流式。公开推理样例按文本生成语音；增量解码待核。 **AXERA**　待核实。

0.5B 级中英音色克隆；候选，增量出声需核实。

- **公开指标**　Qwen 团队对照：Seed-TTS 中 / 英 WER 1.20% / 1.98% [评测](https://github.com/QwenLM/Qwen3-TTS#evaluation)。
- **来源**　[代码](https://github.com/SparkAudio/Spark-TTS) · [模型卡](https://huggingface.co/SparkAudio/Spark-TTS-0.5B)

<a id="tts-09"></a>

##### Kokoro

**推理模式**　非流式。按文本段返回整段波形，可逐段播放。 **AXERA**　整句／分段。

82M；短句/分段合成基线。

- **公开指标**　AX650N 官方例程报告最低 RTF 约 0.07。
- **部署与评测记录**　AX650N。
- **来源**　[代码](https://github.com/hexgrad/kokoro) · [模型卡](https://huggingface.co/hexgrad/Kokoro-82M) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/kokoro.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/kokoro.axera)

<a id="tts-06"></a>

##### CosyVoice 2

**推理模式**　流式＋非流式。文本支持生成器输入，可选择增量出声或整句合成。 **AXERA**　该版本的板端模式待核实。

0.5B 系列，支持流式合成与音色克隆。

- **公开指标**　0.5B；test-zh CER 1.45%、音色相似度 75.7%；test-en WER 2.57%；test-hard CER 6.83%。
- **部署与评测记录**　AX650，0–128 token 预填充 104 ms，128–256 token 为 234 ms；解码 21.24 token/s。
- **来源**　[代码](https://github.com/QwenAudio/CosyVoice) · [模型卡](https://huggingface.co/FunAudioLLM/CosyVoice2-0.5B) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Cosyvoice2.Axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/CosyVoice2)

<a id="tts-13"></a>

##### F5-TTS

**推理模式**　非流式。离线推理及文本切块路径；合成块的算法延迟另测。 **AXERA**　待核实。

流匹配零样本 TTS，作质量对照。

- **公开指标**　单张 L20，16 NFE，26 组输入：并发 2 服务端平均延迟 253 ms、RTF 0.0394；离线 batch 1，PyTorch / TRT-LLM RTF 0.1467 / 0.0402。
- **来源**　[代码](https://github.com/SWivid/F5-TTS) · [模型卡](https://huggingface.co/SWivid/F5-TTS)

<a id="tts-11"></a>

##### MeloTTS

**推理模式**　非流式。按句合成并写出音频。 **AXERA**　整句。

中文多说话人基线；适合句级合成。

- **部署与评测记录**　AX650，生成 12 s 耗时 1.5 s，RTF 0.125。
- **来源**　[代码](https://github.com/myshell-ai/MeloTTS) · [模型卡](https://huggingface.co/myshell-ai/MeloTTS-Chinese) · 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/MeloTTS)

<a id="tts-12"></a>

##### Vocos

**推理模式**　声码器组件。mel 到波形的声码器，输入为声学特征。 **AXERA**　待核实。

24 kHz 神经声码器；用于替换/比较 TTS 后端。

- **公开指标**　24 kHz mel 声码器 13.5M；仅计波形重建模块。
- **来源**　[代码](https://github.com/gemelo-ai/vocos) · [模型卡](https://huggingface.co/charactr/vocos-mel-24khz)

<a id="tts-14"></a>

##### VITS

**推理模式**　非流式。整句文本端到端生成波形。 **AXERA**　待核实。

2021；端到端变分模型，整句合成基线。

- **评测数据**　LJ Speech 主观 MOS 4.43 ± 0.06（95% CI），同场真人录音 4.46 ± 0.06。[论文表 1](https://proceedings.mlr.press/v139/kim21f/kim21f.pdf)
- **来源**　[代码](https://github.com/jaywalnut310/vits)

<a id="tts-15"></a>

##### FastSpeech 2

**推理模式**　非流式。并行生成整句声学特征，需另接声码器。 **AXERA**　待核实。

2020 模型；此处为社区 PyTorch 实现，非自回归。

- **公开指标**　相对 FastSpeech 训练速度约 3×，用于估算训练成本 [论文](https://arxiv.org/abs/2006.04558)。
- **来源**　[代码](https://github.com/ming024/FastSpeech2)

<a id="tts-23"></a>

##### Parallel WaveGAN（2019）

**推理模式**　声码器组件。并行声码器，按声学特征重建波形。 **AXERA**　待核实。

并行神经声码器；对照实时吞吐及音质。

- **公开指标**　1.44M；24 kHz 单 GPU 吞吐 28.68× 实时；与 Transformer TTS 组合的主观 MOS 4.16 [论文](https://arxiv.org/abs/1910.11480)。
- **来源**　[代码](https://github.com/kan-bayashi/ParallelWaveGAN)

<a id="tts-22"></a>

##### MelGAN（2019）

**推理模式**　声码器组件。mel 声码器；实时倍率描述波形生成吞吐。 **AXERA**　待核实。

GAN 声码器；历史低延迟基线。

- **评测数据**　原始 PyTorch 声码器：GTX 1080 Ti 吞吐超过 100× 实时，CPU 超过 2× 实时。[论文](https://arxiv.org/abs/1910.06711)
- **来源**　[代码](https://github.com/descriptinc/melgan-neurips)

[↑ 返回版本索引](#版本索引)　·　[全部专栏](../README.md)

<a id="tts-classic-styletts2"></a>

##### StyleTTS2

风格扩散与对抗训练，离线音质对照。

- **时间及依据**　[2023-06](https://arxiv.org/abs/2306.07691) · 论文首发。
- **上游入口**　[代码](https://github.com/yl4579/StyleTTS2)。
- **参数与评测**　参数：—；质量：—；速度：—。
- **AXERA 适配**　⚪ 待核实。

<a id="tts-classic-openvoice-v1"></a>

##### OpenVoice V1

跨语种音色转换，区别于已收录 V2。

- **时间及依据**　[2023-12](https://arxiv.org/abs/2312.01479) · 论文首发。
- **上游入口**　[代码](https://github.com/myshell-ai/OpenVoice)。
- **参数与评测**　参数：—；质量：—；速度：—。
- **AXERA 适配**　⚪ 待核实。

<a id="tts-classic-xtts-v2"></a>

##### XTTS-v2

多语零样本合成；支持流式音频输出。

- **时间及依据**　[2023-10-31](https://huggingface.co/coqui/XTTS-v2) · HF 建仓。
- **上游入口**　[代码](https://github.com/coqui-ai/TTS) · [模型卡](https://huggingface.co/coqui/XTTS-v2)。
- **参数与评测**　参数：—；质量：—；速度：—。
- **AXERA 适配**　⚪ 待核实。

<a id="tts-classic-matcha"></a>

##### Matcha-TTS

条件流匹配非自回归声学模型。

- **时间及依据**　[2023-09](https://arxiv.org/abs/2309.03199) · 论文首发。
- **上游入口**　[代码](https://github.com/shivammehta25/Matcha-TTS)。
- **参数与评测**　参数：—；质量：—；速度：—。
- **AXERA 适配**　⚪ 待核实。

<a id="tts-classic-parler"></a>

##### Parler-TTS Mini v1

描述控制风格；支持流式音频生成。

- **时间及依据**　[2024-06-26](https://huggingface.co/parler-tts/parler-tts-mini-v1) · HF 建仓。
- **上游入口**　[代码](https://github.com/huggingface/parler-tts) · [模型卡](https://huggingface.co/parler-tts/parler-tts-mini-v1)。
- **参数与评测**　参数：880M（官方 README）；质量：—；速度：—。
- **AXERA 适配**　⚪ 待核实。
