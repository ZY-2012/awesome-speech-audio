## 🎧 语音识别 Automatic Speech Recognition

> 中文 CER、稳定 partial 延迟、final 延迟与实时率。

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

[首页](../README.md)　/　语音识别　·　[适配队列](../BACKLOG.md)　·　[测试口径](../docs/benchmarking.md)

[版本索引](#版本索引) · [指标速览](#指标速览) · [参数与评测](#参数与评测)

> **本栏关注**　中文错字率、首个稳定文本、右视野与尾延迟。记录 chunk、右视野、历史缓存及尾静音，分别报首个 partial、稳定文本延迟、final 延迟。普通话报 CER、英语报 WER；保留数据集、标点/数字归一化规则。

#### 按推理模式选模型

流式以话音结束前可获得中间文本为准。各条目注明增量推理、滚动窗口或部署包提供的能力。双模式在两处列出，总数按条目去重。

##### 流式

[Qwen3-ASR-0.6B](#asr-07) · [Moonshine Streaming Tiny](#asr-11) · [Fun-ASR](#asr-09) · [SenseVoiceSmall](#asr-05) · [Paraformer-streaming](#asr-02) · [Zipformer / streaming transducer](#asr-01) · [Whisper.cpp](#asr-12) · [Sherpa-ONNX](#asr-14) · [Conv-Emformer Transducer](#asr-13) · [WeNet / U2](#asr-03)

##### 非流式

[MOSS-Transcribe-Diarize](#asr-10) · [Qwen3-ASR-0.6B](#asr-07) · [Fun-ASR](#asr-09) · [FireRedASR AED-L](#asr-06) · [Moonshine](#asr-04) · [SenseVoiceSmall](#asr-05) · [Whisper.cpp](#asr-12) · [Sherpa-ONNX](#asr-14) · [Whisper](#asr-08) · [WeNet / U2](#asr-03)

#### 版本索引

14 个条目按可核实的时间倒序排列。点击日期查看出处，点击模型查看参数、质量和速度。权重建仓日期仅表示该仓的创建时间。

| 模型 / 工程 | 时间及依据 | 上游入口 | AXERA 适配 |
|---|---|---|---|
| [MOSS-Transcribe-Diarize](#asr-10) | [2026-07-09](https://github.com/OpenMOSS/MOSS-Transcribe-Diarize) · 版本发布 | [代码](https://github.com/OpenMOSS/MOSS-Transcribe-Diarize) · [模型卡](https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/MOSS-Transcribe-Diarize-0.9B) |
| [Qwen3-ASR-0.6B](#asr-07) | [2026-01-29](https://github.com/QwenLM/Qwen3-ASR) · 版本发布 | [代码](https://github.com/QwenLM/Qwen3-ASR) · [模型卡](https://huggingface.co/Qwen/Qwen3-ASR-0.6B) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3-ASR-0.6B-AX650-C64-P448-CTX2047) |
| [Moonshine Streaming Tiny](#asr-11) | [2026-01-06](https://huggingface.co/moonshine-ai/moonshine-streaming-tiny) · HF 权重建仓 | [代码](https://github.com/moonshine-ai/moonshine) · [模型卡](https://huggingface.co/moonshine-ai/moonshine-streaming-tiny) | ⚪ 待核实 |
| [Fun-ASR](#asr-09) | [2025-12-15](https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512) · HF 权重建仓 | [代码](https://github.com/QwenAudio/Fun-ASR) · [模型卡](https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Fun-ASR.AXERA) |
| [FireRedASR AED-L](#asr-06) | [2025-01-24](https://github.com/FireRedTeam/FireRedASR) · 版本发布 | [代码](https://github.com/FireRedTeam/FireRedASR) · [模型卡](https://huggingface.co/FireRedTeam/FireRedASR-AED-L) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/FireRedASR-AED) |
| [Moonshine](#asr-04) | [2024-10-21](https://petewarden.com/2024/10/21/introducing-moonshine-the-new-state-of-the-art-for-speech-to-text/) · 作者公告 | [代码](https://github.com/moonshine-ai/moonshine) · [模型卡](https://huggingface.co/moonshine-ai/moonshine-tiny) | ⚪ 待核实 |
| [SenseVoiceSmall](#asr-05) | [2024-07](https://arxiv.org/abs/2407.04051) · 技术报告 | [代码](https://github.com/QwenAudio/SenseVoice) · [模型卡](https://huggingface.co/FunAudioLLM/SenseVoiceSmall) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/ax_asr_api) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/SenseVoice) |
| [Paraformer-streaming](#asr-02) | [2024-02-01](https://huggingface.co/funasr/paraformer-zh-streaming) · HF 权重建仓 | [代码](https://github.com/modelscope/FunASR) · [模型卡](https://huggingface.co/funasr/paraformer-zh-streaming) | ⚪ 待核实 |
| [Zipformer / streaming transducer](#asr-01) | [2023-06-15](https://huggingface.co/pkufool/icefall-asr-zipformer-streaming-wenetspeech-20230615) · HF 权重建仓 | [代码](https://github.com/k2-fsa/icefall) · [模型卡](https://huggingface.co/pkufool/icefall-asr-zipformer-streaming-wenetspeech-20230615) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/zipformer.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/Zipformer.axera) |
| [Whisper.cpp](#asr-12) | [2023-03-22](https://huggingface.co/ggerganov/whisper.cpp) · HF 权重建仓 | [代码](https://github.com/ggml-org/whisper.cpp) · [模型卡](https://huggingface.co/ggerganov/whisper.cpp) | ⚪ 待核实 |
| [Sherpa-ONNX](#asr-14) | [2023-02-16](https://github.com/k2-fsa/sherpa-onnx) · 中英流式模型版本 | [代码](https://github.com/k2-fsa/sherpa-onnx) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Sherpa-onnx.axera) |
| [Conv-Emformer Transducer](#asr-13) | [2022-12-08](https://huggingface.co/csukuangfj/icefall-asr-wenetspeech-conv-emformer-transducer-stateless-small-2022-12-08) · HF 权重建仓 | [代码](https://github.com/k2-fsa/icefall) · [模型卡](https://huggingface.co/csukuangfj/icefall-asr-wenetspeech-conv-emformer-transducer-stateless-small-2022-12-08) | ⚪ 待核实 |
| [Whisper](#asr-08) | [2022-09-26](https://huggingface.co/openai/whisper-small) · HF 权重建仓 | [代码](https://github.com/openai/whisper) · [模型卡](https://huggingface.co/openai/whisper-small) | 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Whisper) |
| [WeNet / U2](#asr-03) | [2021](https://github.com/wenet-e2e/wenet) · WeNet 论文 | [代码](https://github.com/wenet-e2e/wenet) | ⚪ 待核实 |

#### 指标速览

##### AX650N 识别速度

| 模型 | 实现或模式 | RTF ↓ | 适用条件 |
|---|---|---:|---|
| [Zipformer](#asr-01) | C++ / Python | 0.039 / 0.173 | 16 kHz 单声道 |
| [SenseVoiceSmall](#asr-05) | 工程流式 / 非流式 | 0.11 / 0.014 | Pulsar2 7.0 |
| [FireRedASR AED-L](#asr-06) | C++ | 0.225 | 4 条音频 |

RTF 衡量处理一秒输入所需的时间。首个稳定文本何时出现，还要看分块、右视野和端点策略。

#### 参数与评测

HF 张量统计可能只覆盖一个组件。质量指标随数据集和版本变化；板端延迟受芯片、核数、缓存与输入长度影响。

<a id="asr-10"></a>

##### MOSS-Transcribe-Diarize

**推理模式**　非流式。整段录音输入，联合生成转写和说话人时间戳。 **AXERA**　整段录音（AX650）。

约 0.9B；识别并做说话人归属。

- **权重规模**　HF 张量统计 908.5M。
- **公开指标**　0.9B，单次录音最长 90 分钟，支持 50+ 语言。
- **部署与评测记录**　AX650，30 s 输入，encoder 588 ms、TTFT 1.93 s（476 token），W8A16 6.33 tok/s，CMM 3.3 GiB。
- **来源**　[代码](https://github.com/OpenMOSS/MOSS-Transcribe-Diarize) · [模型卡](https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize) · 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/MOSS-Transcribe-Diarize-0.9B)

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

**推理模式**　流式。指定 streaming 检查点，按块传入音频并复用 cache。 **AXERA**　待核实。

中文增量识别；记录 chunk、右视野、partial/final 延迟。

- **公开指标**　示例配置 [0,10,5]：每单位 60 ms，显示粒度 600 ms、右视野 300 ms。
- **来源**　[代码](https://github.com/modelscope/FunASR) · [模型卡](https://huggingface.co/funasr/paraformer-zh-streaming)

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


</details>
