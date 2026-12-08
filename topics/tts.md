## 🗣️ 语音合成 Text-to-Speech

> 首块可播放 PCM、中文可懂度、音色相似度与端到端 RTF。

[返回总览](../README.md) · [维护协议](../docs/maintenance.md) · [更新记录](../CHANGELOG.md)

### 已适配区

> 本轮先统一栏目结构，不在此阶段重新判定既有适配结论。第 4 轮将逐项对照 AXERA 官方 GitHub 与 Hugging Face 入口复核。

| 模型/工程 | AXERA 状态 | 官方适配依据 |
|---|---|---|
| 第 4 轮统一核验并迁移 | — | — |

### 待关注候选区

> 第 2、3 轮依据 GitHub stars、近期提交与 Hugging Face 下载量/更新时间补录；未完成链接核验的条目统一标记为 ⚪。

| 候选方向 | 关注重点 | 核实状态 |
|---|---|---|
| 待第 2 轮检索补录 | 参数规模、中文能力、流式能力、质量与速度 | ⚪ 待核实 |

### 完整收录表

| 模型/工程 | 发布时间 | GitHub | HuggingFace | 参数量 | 精度/指标 | 速度 | 语言 | AXERA 状态 |
|---|---|---|---|---|---|---|---|---|
| 第 2 轮起按来源核验后迁移既有条目 | — | — | — | — | — | — | — | ⚪ 待核实 |

<details>
<summary>选型建议（第 2–3 轮补充）</summary>

- **中文轻量流式：** 待按端侧芯片、流式接口和中文实测结果筛选。
- **通用离线：** 待按质量、参数量及推理资源筛选。
- **研究对比：** 保留有论文、模型卡或可复现实验的代表性工程。

</details>

<details>
<summary>补充说明：收录标准、数据口径与待补录项</summary>

- 主表范围：2019 年至今；2019 年以前的经典工程单列为“经典参考”。
- 数据只采用上游 README、模型卡、论文或官方部署记录；未披露的数据写“—”。
- 适配状态以 AXERA 官方 GitHub / Hugging Face 可核实条目为准。
- 本轮保留既有内容及锚点，下一轮再按统一表格迁移，避免丢失历史信息。

</details>

---

<details>
<summary>现有专栏内容（原文保留，下一轮统一迁移）</summary>

[首页](../README.md)　/　语音合成　·　[适配队列](../BACKLOG.md)　·　[测试口径](../docs/benchmarking.md)

[版本索引](#版本索引) · [指标速览](#指标速览) · [参数与评测](#参数与评测)

> **本栏关注**　首块可播放 PCM、实时率、中文可懂度与音色相似度。分开记录文本是否可增量输入、声学模型是否缓存状态、波形是否可分块输出。首包从提交首段文本计至首块可播放 PCM，另记参考音色缓存、包长和长文本稳定性。

#### 按推理模式选模型

流式以首块可播放 PCM 为准；文本能否逐步输入，见具体接口。分句合成列入非流式。双模式在两处列出，总数按条目去重。

##### 流式

[CuteTTS-Lite](#tts-28) · [M5-TTS 50M](#tts-02) · [Breeze TTS 2](#tts-27) · [CuteTTS-distill](#tts-01) · [MOSS-TTS-Nano](#tts-05) · [VoxCPM2](#tts-25) · [Qwen3-TTS 0.6B](#tts-08) · [Soprano 1.1](#tts-17) · [Pocket TTS](#tts-16) · [CosyVoice 3](#tts-07) · [NeuTTS Air](#tts-19) · [VoxCPM 0.5B](#tts-24) · [CosyVoice 2](#tts-06)

##### 非流式

[M5-TTS 50M](#tts-02) · [Breeze TTS 2](#tts-27) · [CuteTTS-distill](#tts-01) · [Inflect-Micro-v2-zh](#tts-04) · [Hojo-TTS-Light](#tts-03) · [Supertonic 3](#tts-20) · [MOSS-TTS-Nano](#tts-05) · [VoxCPM2](#tts-25) · [Qwen3-TTS 0.6B](#tts-08) · [Soprano 1.1](#tts-17) · [Pocket TTS](#tts-16) · [Chatterbox Turbo](#tts-21) · [CosyVoice 3](#tts-07) · [NeuTTS Air](#tts-19) · [VoxCPM 0.5B](#tts-24) · [KittenTTS Nano](#tts-18) · [ZipVoice](#tts-10) · [Spark-TTS](#tts-26) · [Kokoro](#tts-09) · [CosyVoice 2](#tts-06) · [F5-TTS](#tts-13) · [MeloTTS](#tts-11) · [VITS](#tts-14) · [FastSpeech 2](#tts-15)

##### 声码器组件

[Vocos](#tts-12) · [Parallel WaveGAN（2019）](#tts-23) · [MelGAN（2019）](#tts-22)

#### 版本索引

28 个条目按可核实的时间倒序排列。点击日期查看出处，点击模型查看参数、质量和速度。权重建仓日期仅表示该仓的创建时间。

| 模型 / 工程 | 时间及依据 | 上游入口 | AXERA 适配 |
|---|---|---|---|
| [CuteTTS-Lite](#tts-28) | [2026-12-04](https://github.com/AXERA-TECH/CuteTTS.AXERA/commit/e3dcfa23f9c91eb1329e9779180b337c9da9b92b) · Lite 对照发布 | [代码](https://github.com/AXERA-TECH/CuteTTS.AXERA) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/CuteTTS.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/CuteTTS.AXERA) |
| [M5-TTS 50M](#tts-02) | [2026-11-09](https://huggingface.co/ASLP-lab/M5-TTS-50M-VoiceClone) · HF 权重建仓 | [代码](https://github.com/ASLP-lab/M5-TTS) · [模型卡](https://huggingface.co/ASLP-lab/M5-TTS-50M-VoiceClone) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/M5-TTS.AXERA) |
| [Breeze TTS 2](#tts-27) | [2026-08-25](https://huggingface.co/BreezeBlue/Breeze-TTS-2) · HF 权重建仓 | [模型卡](https://huggingface.co/BreezeBlue/Breeze-TTS-2) | ⚪ 待核实 |
| [CuteTTS-distill](#tts-01) | [2026-08-24](https://huggingface.co/OPPOer/CuteTTS-distill) · HF 权重建仓 | [代码](https://github.com/OPPO-Mente-Lab/CuteTTS) · [模型卡](https://huggingface.co/OPPOer/CuteTTS-distill) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/CuteTTS.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/CuteTTS.AXERA) |
| [Inflect-Micro-v2-zh](#tts-04) | [2026-06-25](https://huggingface.co/owensong/Inflect-Micro-v2) · 上游 v2 权重建仓 | [代码](https://github.com/ml-inory/Inflect-Micro-v2-zh) · [模型卡](https://huggingface.co/owensong/Inflect-Micro-v2) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Inflect-Micro-v2-zh) |
| [Hojo-TTS-Light](#tts-03) | [2026-06-24](https://huggingface.co/HojoAI/Hojo-TTS-Light-40M) · HF 权重建仓 | [代码](https://github.com/HojoAI/Hojo-TTS-Light) · [模型卡](https://huggingface.co/HojoAI/Hojo-TTS-Light-40M) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Hojo-TTS-Light) |
| [Supertonic 3](#tts-20) | [2026-04-29](https://github.com/supertone-oss-archive/supertonic) · 版本发布 | [代码](https://github.com/supertone-oss-archive/supertonic) · [模型卡](https://huggingface.co/Supertone/supertonic-3) | ⚪ 待核实 |
| [MOSS-TTS-Nano](#tts-05) | [2026-04-10](https://github.com/OpenMOSS/MOSS-TTS-Nano) · 版本发布 | [代码](https://github.com/OpenMOSS/MOSS-TTS-Nano) · [模型卡](https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano-100M) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Moss-TTS-Nano.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/MOSS-TTS-Nano.AXERA) |
| [VoxCPM2](#tts-25) | [2026-04](https://github.com/OpenBMB/VoxCPM) · 版本发布 | [代码](https://github.com/OpenBMB/VoxCPM) · [模型卡](https://huggingface.co/openbmb/VoxCPM2) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/VoxCPM2-AX8860-llama.cpp) |
| [Qwen3-TTS 0.6B](#tts-08) | [2026-01-22](https://github.com/QwenLM/Qwen3-TTS) · 版本发布 | [代码](https://github.com/QwenLM/Qwen3-TTS) · [模型卡](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Qwen3-TTS.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3-TTS-12Hz-0.6B-Base-AX650) |
| [Soprano 1.1](#tts-17) | [2026-01-14](https://github.com/ekwek1/soprano) · 版本发布 | [代码](https://github.com/ekwek1/soprano) · [模型卡](https://huggingface.co/ekwek/Soprano-1.1-80M) | ⚪ 待核实 |
| [Pocket TTS](#tts-16) | [2025-12-29](https://huggingface.co/kyutai/pocket-tts) · HF 权重建仓 | [代码](https://github.com/kyutai-labs/pocket-tts) · [模型卡](https://huggingface.co/kyutai/pocket-tts) | ⚪ 待核实 |
| [Chatterbox Turbo](#tts-21) | [2025-12-02](https://huggingface.co/ResembleAI/chatterbox-turbo) · HF 权重建仓 | [代码](https://github.com/resemble-ai/chatterbox) · [模型卡](https://huggingface.co/ResembleAI/chatterbox-turbo) | ⚪ 待核实 |
| [CosyVoice 3](#tts-07) | [2025-12](https://github.com/QwenAudio/CosyVoice) · 版本发布 | [代码](https://github.com/QwenAudio/CosyVoice) · [模型卡](https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/CosyVoice3.Axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/CosyVoice3) |
| [NeuTTS Air](#tts-19) | [2025-09-15](https://huggingface.co/neuphonic/neutts-air) · HF 权重建仓 | [代码](https://github.com/neuphonic/neutts) · [模型卡](https://huggingface.co/neuphonic/neutts-air) | ⚪ 待核实 |
| [VoxCPM 0.5B](#tts-24) | [2025-09](https://github.com/OpenBMB/VoxCPM) · 版本发布 | [代码](https://github.com/OpenBMB/VoxCPM) · [模型卡](https://huggingface.co/openbmb/VoxCPM-0.5B) | 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/VoxCPM) |
| [KittenTTS Nano](#tts-18) | [2025-08-05](https://huggingface.co/KittenML/kitten-tts-nano-0.1) · HF 权重建仓 | [代码](https://github.com/KittenML/KittenTTS) · [模型卡](https://huggingface.co/KittenML/kitten-tts-nano-0.1) | ⚪ 待核实 |
| [ZipVoice](#tts-10) | [2025-06-16](https://github.com/k2-fsa/ZipVoice) · 版本发布 | [代码](https://github.com/k2-fsa/ZipVoice) · [模型卡](https://huggingface.co/k2-fsa/ZipVoice) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/ZipVoice.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/ZipVoice.AXERA) |
| [Spark-TTS](#tts-26) | [2025-02-27](https://huggingface.co/SparkAudio/Spark-TTS-0.5B) · HF 权重建仓 | [代码](https://github.com/SparkAudio/Spark-TTS) · [模型卡](https://huggingface.co/SparkAudio/Spark-TTS-0.5B) | ⚪ 待核实 |
| [Kokoro](#tts-09) | [2024-12-26](https://huggingface.co/hexgrad/Kokoro-82M) · HF 权重建仓 | [代码](https://github.com/hexgrad/kokoro) · [模型卡](https://huggingface.co/hexgrad/Kokoro-82M) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/kokoro.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/kokoro.axera) |
| [CosyVoice 2](#tts-06) | [2024-12](https://github.com/QwenAudio/CosyVoice) · 版本发布 | [代码](https://github.com/QwenAudio/CosyVoice) · [模型卡](https://huggingface.co/FunAudioLLM/CosyVoice2-0.5B) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Cosyvoice2.Axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/CosyVoice2) |
| [F5-TTS](#tts-13) | [2024-10-07](https://huggingface.co/SWivid/F5-TTS) · HF 权重建仓 | [代码](https://github.com/SWivid/F5-TTS) · [模型卡](https://huggingface.co/SWivid/F5-TTS) | ⚪ 待核实 |
| [MeloTTS](#tts-11) | [2024-02-29](https://huggingface.co/myshell-ai/MeloTTS-Chinese) · HF 权重建仓 | [代码](https://github.com/myshell-ai/MeloTTS) · [模型卡](https://huggingface.co/myshell-ai/MeloTTS-Chinese) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/MeloTTS) |
| [Vocos](#tts-12) | [2023-06-11](https://huggingface.co/charactr/vocos-mel-24khz) · HF 权重建仓 | [代码](https://github.com/gemelo-ai/vocos) · [模型卡](https://huggingface.co/charactr/vocos-mel-24khz) | ⚪ 待核实 |
| [VITS](#tts-14) | [2021-06](https://arxiv.org/abs/2106.06103) · 论文公开 | [代码](https://github.com/jaywalnut310/vits) | ⚪ 待核实 |
| [FastSpeech 2](#tts-15) | [2020-06-08](https://arxiv.org/abs/2006.04558) · 论文公开 | [代码](https://github.com/ming024/FastSpeech2) | ⚪ 待核实 |
| [Parallel WaveGAN（2019）](#tts-23) | [2019-10-25](https://arxiv.org/abs/1910.11480) · 论文公开 | [代码](https://github.com/kan-bayashi/ParallelWaveGAN) | ⚪ 待核实 |
| [MelGAN（2019）](#tts-22) | [2019-10](https://arxiv.org/abs/1910.06711) · 论文公开 | [代码](https://github.com/descriptinc/melgan-neurips) | ⚪ 待核实 |

#### 指标速览

##### 中文合成质量

| 版本 | 测试集 | 中文错误率 ↓ | 中文音色相似度 ↑ | 英文错误率 ↓ |
|---|---|---:|---:|---:|
| [CuteTTS-distill](#tts-01) | Seed-TTS | 1.47% WER | 75.6 | 2.03% WER |
| [M5-TTS GRPO](#tts-02) | Seed-TTS | 1.37% CER | — | 2.91% WER |
| [CosyVoice 2](#tts-06) | test-zh/en | 1.45% CER | 75.7% | 2.57% WER |
| [CosyVoice 3 2512](#tts-07) | test-zh/en | 1.21% CER | 78.0% | 2.24% WER |

中英文错误率沿用各作者的转写与归一化口径。SIM 的模型和量纲也随评测协议变化。

#### 参数与评测

HF 张量统计可能只覆盖一个组件。质量指标随数据集和版本变化；板端延迟受芯片、核数、缓存与输入长度影响。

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


</details>
