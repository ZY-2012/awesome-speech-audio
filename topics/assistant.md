<!-- FILE: topics/assistant.md -->
## 语音对话助手 Speech Assistant

> 中文多轮任务成功率、打断恢复、停说至首 PCM。


[首页](../README.md) · [适配队列](../BACKLOG.md) · [测试口径](../docs/maintenance.md) · [上一类：语音识别](asr.md) · [下一类：降噪与语音增强](denoise.md)

模型名称链接直达上游 GitHub 工程或对应 Hugging Face 模型卡；「详情」为本站参数与评测，AXERA 链接为板端适配证据。

### 已适配区

[AX8850 M.2 助手](https://github.com/AXERA-TECH/asr-llm-tts-m.2-AX8850) 🟢 · [AX Audio SDK（级联）](https://github.com/AXERA-TECH/asr-llm-tts-chain) 🟢 · [Qwen2.5-Omni-3B](https://github.com/QwenLM/Qwen2.5-Omni) 🟢 · [Haru-4B](https://github.com/higurashi-ai/Haru) 🔵 · [MiniMind-O](https://github.com/jingyaogong/minimind-o) 🔵 · [Qwen2.5-Omni-7B](https://github.com/QwenLM/Qwen2.5-Omni) 🟡

> 既有标记沿用历史证据；2026-12-14 新证据见完整表和检索日志。

### 待关注候选区

- **[Ming-3.0-audio-tiny](https://github.com/inclusionAI/Ming-3.0-audio-flash)**：回补 2026 年版本；2.7B 激活但总 9.3B，先做架构/量化评估，非真全双工结论。
- **[LFM3-Audio-2B](https://huggingface.co/LiquidAI/LFM3-Audio-2B)**：流式听说；社区推理工程，非全双工证据。
- **[Qwen-Audio-3.1-Jev-Tiny](https://github.com/QwenAudio/Qwen-Audio-Jev)**：流式音频决策/路由；非开放式LM或TTS。
- **[Ultravox 0.5 Llama-3.2-1B](https://github.com/fixie-ai/ultravox)**：语音输入、流式文本输出，外接TTS。

- **[LLaMA-Omni](https://github.com/ictnlp/LLaMA-Omni)**：非中文，语音响应延迟参照。
- **[Freeze-Omni](https://github.com/VITA-MLLM/Freeze-Omni)**：流式语音输出；低延迟参考。
- **[MooER-omni-v1](https://github.com/MooreThreads/MooER)**：Omni 权重源见 GitHub，非其他任务权重。
- **[MOSS-Speech](https://github.com/OpenMOSS/MOSS-Speech)**：网页流式尚待实现；研究对照。
- **[SpeechGPT 2.0 Preview](https://github.com/OpenMOSS/SpeechGPT-2.0-preview)**：研究对照，端侧体量较大。

### 完整收录表

| 模型/工程 | 发布时间 | GitHub | HuggingFace | 参数量 | 精度/指标 | 速度 | 语言 | AXERA 状态 |
|---|---|---|---|---|---|---|---|---|
| [AX8850 M.2 助手](https://github.com/AXERA-TECH/asr-llm-tts-m.2-AX8850)<br>[详情](#assistant-02)<br><sub>主机 + M.2 加速，适合 AX8850 对照。 · 来源：AXERA-TECH/asr-llm-tts-m.2-AX8850</sub> | [2026-11-20](https://github.com/AXERA-TECH/asr-llm-tts-m.2-AX8850/commit/eea31d636ec6ef83d4d11aac147e7b55cd517e09) · 工程提交 | [代码](https://github.com/AXERA-TECH/asr-llm-tts-m.2-AX8850) | — | — | 默认配置：48 kHz 输入每请求 ≤100 ms，尾静音 1 s，话段上限 30 s；这些是切段设置。 | AX8850。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/asr-llm-tts-m.2-AX8850) |
| [AX Audio SDK（级联）](https://github.com/AXERA-TECH/asr-llm-tts-chain)<br>[详情](#assistant-01)<br><sub>TEN-VAD、SenseVoice、Qwen3-1.7B、 · 来源：AXERA-TECH/asr-llm-tts-chain</sub> | [2026-09-29](https://github.com/AXERA-TECH/asr-llm-tts-chain/commit/e6528b90e5fba97cdd3855be9cef53b3c63ee29e) · 工程提交 | [代码](https://github.com/AXERA-TECH/asr-llm-tts-chain) | — | — | — | AX650；按 README 区分 NPU1/2。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/asr-llm-tts-chain) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/models-for-asr-chain) |
| [Qwen2.5-Omni-3B](https://github.com/QwenLM/Qwen2.5-Omni)<br>[详情](#assistant-03)<br><sub>Thinker/Talker；支持纯文本回答后外接 TTS。 · 来源：QwenLM/Qwen2.5-Omni</sub> | [2025-04-30](https://github.com/QwenLM/Qwen2.5-Omni) · 版本发布 | [代码](https://github.com/QwenLM/Qwen2.5-Omni) | [模型卡](https://huggingface.co/Qwen/Qwen2.5-Omni-3B) | HF 张量统计 5.54B。 | LiquidAI 同表：OmniBench overall / speech 47.11 / 45.65 [对照表](https://huggingface.co/LiquidAI/LFM3-Omni-2B)。 | 3B 指主干。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Qwen2.5-Omni-3B.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen2.5-Omni-3B) |
| [Qwen2.5-Omni-7B](https://github.com/QwenLM/Qwen2.5-Omni)<br>[详情](#assistant-classic-omni7b)<br><sub>Thinker/Talker 多模态听说，非全双工证据 · 来源：QwenLM/Qwen2.5-Omni / Qwen/Qwen2.5-Omni-7B</sub> | [2025-03-22](https://huggingface.co/Qwen/Qwen2.5-Omni-7B) · HF 建仓 | [代码](https://github.com/QwenLM/Qwen2.5-Omni) | [模型卡](https://huggingface.co/Qwen/Qwen2.5-Omni-7B) | 7B 主干；HF 张量约 10.73B | — | — | 中/英 | 🟡 同系列已有适配 [3B 官方包](https://huggingface.co/AXERA-TECH/Qwen2.5-Omni-3B) |
| [Haru-4B](https://github.com/higurashi-ai/Haru)<br>[详情](#assistant-09)<br><sub>用户已有移植工作；4B 级全双工参照。 · 来源：higurashi-ai/Haru</sub> | [2026-11-12](https://huggingface.co/higurashi-ai/Haru-4B) · HF 权重建仓 | [代码](https://github.com/higurashi-ai/Haru) | [模型卡](https://huggingface.co/higurashi-ai/Haru-4B) | HF 张量统计 5.27B。 | 原生双工 7.5 Hz，每 133 ms 更新一帧；首个有声回答延迟待板测。 | [个人适配记录](https://github.com/ZY-2012/Large-Model-Adaptation/tree/main/examples/haru)。 | — | 🔵 社区/个人 |
| [MiniMind-O](https://github.com/jingyaogong/minimind-o)<br>[详情](#assistant-08)<br><sub>轻量语音交互；对照短问答与多轮记忆。 · 来源：jingyaogong/minimind-o</sub> | [2026-05-05](https://github.com/jingyaogong/minimind-o) · 版本发布 | [代码](https://github.com/jingyaogong/minimind-o) | — | — | minimind-3o 约 0.1B；3o-moe 约 0.3B 总量、约 0.1B 激活。 | 用户已有板端经验；官方状态单独核验。 | — | 🔵 社区/个人 |
| [Ming-3.0-audio-tiny](https://github.com/inclusionAI/Ming-3.0-audio-flash)<br>[详情](#assistant-ming3-tiny)<br><sub>原生语音理解与可选 Talker · 来源：inclusionAI/Ming-3.0-audio-tiny</sub> | [2026-09-03](https://huggingface.co/inclusionAI/Ming-3.0-audio-tiny) · HF 权重建仓 | [代码](https://github.com/inclusionAI/Ming-3.0-audio-flash) | [模型卡](https://huggingface.co/inclusionAI/Ming-3.0-audio-tiny) | 总 9.3B，激活 2.7B（作者）；HF 张量 8.87B | —（Tiny 数值未从共享评测图逐项核定） | — | 中 / 英 | ⚪ 待核实 |
| [Rush-0.8B](https://github.com/Shiyao-Huang/rush)<br>[详情](#assistant-10)<br><sub>语音输入、文本主干与适配器；中文开放问答和完整出声链路需按权 · 来源：Shiyao-Huang/rush</sub> | [2026-11-29](https://huggingface.co/swmt/Rush-0.8B) · HF 权重建仓 | [代码](https://github.com/Shiyao-Huang/rush) | [模型卡](https://huggingface.co/swmt/Rush-0.8B) | — | v0.1.0：Qwen3.5-0.8B 主干 + 冻结的 185M ASR encoder + 24 层 DualFFN 适配器；该包未附 FastReflexHead 权重。0.8B 版 VoiceBench 与首响待核。 | — | 中文 | ⚪ 待核实 |
| [LFM3-Omni-2B](https://huggingface.co/LiquidAI/LFM3-Omni-2B)<br>[详情](#assistant-04)<br><sub>2.17B 总量；语音直接问答，文本输出可外接 TTS。 · 来源：LiquidAI/LFM3-Omni-2B</sub> | [2026-10-21](https://huggingface.co/LiquidAI/LFM3-Omni-2B) · HF 权重建仓 | — | [模型卡](https://huggingface.co/LiquidAI/LFM3-Omni-2B) | HF 张量统计 2.17B。 | OmniBench overall / speech 46.32 / 48.25，衡量多模态理解。 | 中文多轮与首播待板测。 | — | ⚪ 待核实 |
| [EdgeIn-v1](https://huggingface.co/chenjz24/EdgeIn-v1)<br>[详情](#assistant-11)<br><sub>中英语音指令、文本回答；约 2.03B 全量。 · 来源：chenjz24/EdgeIn-v1</sub> | [2026-09-10](https://huggingface.co/chenjz24/EdgeIn-v1) · HF 权重建仓 | — | [模型卡](https://huggingface.co/chenjz24/EdgeIn-v1) | HF 张量统计 2.03B。 | FSC 未见说话人验证：每种视图 3,118 条；整条 JSON 正确率 93.49%，字段准确率 96.79%。 | 复杂口述推理待测。 | 中/英 | ⚪ 待核实 |
| [Audio-Interaction](https://github.com/xzf-thu/Audio-Interaction)<br>[详情](#assistant-06)<br><sub>每 0.4 s 音频块决策，流式输入并输出文本。 · 来源：xzf-thu/Audio-Interaction</sub> | [2026-05-23](https://huggingface.co/zhifeixie/AudioInteraction) · HF 权重建仓 | [代码](https://github.com/xzf-thu/Audio-Interaction) | [模型卡](https://huggingface.co/zhifeixie/AudioInteraction) | HF 张量统计 3.40B。 | LibriSpeech clean / other WER 3.17% / 6.04%；CoVoST2 英→中 / 中→英 BLEU 55.22 / 35.21。 | 块长不等于首响。 | — | ⚪ 待核实 |
| [Eureka-Audio-Instruct](https://github.com/Alittleegg/Eureka-Audio)<br>[详情](#assistant-05)<br><sub>Qwen3-1.7B + Whisper 编码器；完整权重约 · 来源：Alittleegg/Eureka-Audio</sub> | [2026-02-17](https://huggingface.co/cslys1999/Eureka-Audio-Instruct) · HF 权重建仓 | [代码](https://github.com/Alittleegg/Eureka-Audio) | [模型卡](https://huggingface.co/cslys1999/Eureka-Audio-Instruct) | HF 张量统计 2.54B。 | — | 论文 MMAR 56.20；非中文多轮评分。 | — | ⚪ 待核实 |
| [LLaMA-Omni 2 Bilingual](https://github.com/ictnlp/LLaMA-Omni2)<br>[详情](#assistant-07)<br><sub>中英双语，1.5B 指语言主干；研究权重。 · 来源：ictnlp/LLaMA-Omni2</sub> | [2025-04-15](https://huggingface.co/ICTNLP/LLaMA-Omni2-1.5B-Bilingual) · HF 权重建仓 | [代码](https://github.com/ictnlp/LLaMA-Omni2) | [模型卡](https://huggingface.co/ICTNLP/LLaMA-Omni2-1.5B-Bilingual) | HF 张量统计 3.08B。 | — | — | 中/英 | ⚪ 待核实 |
| **[LLaMA-Omni](https://github.com/ictnlp/LLaMA-Omni)**<br><sub>语音指令直接生成文字和语音 · 非中文，语音响应延迟参照<br>来源：ictnlp/LLaMA-Omni / ICTNLP/Llama-3.1-8B-Omni</sub> | 2024-09-10 · HF 建仓 | [代码](https://github.com/ictnlp/LLaMA-Omni) | [模型卡](https://huggingface.co/ICTNLP/Llama-3.1-8B-Omni) | 9.11B（HF 张量） | — | 最低 226 ms（上游） | 英语 | ⚪ 待核实 |
| **[Freeze-Omni](https://github.com/VITA-MLLM/Freeze-Omni)**<br><sub>冻结语言主干的语音对话 · 流式语音输出；低延迟参考<br>来源：VITA-MLLM/Freeze-Omni / VITA-MLLM/Freeze-Omni</sub> | 2024-11-26 · 发布 | [代码](https://github.com/VITA-MLLM/Freeze-Omni) | [模型卡](https://huggingface.co/VITA-MLLM/Freeze-Omni) | 7B 主干（Qwen2） | — | — | 中/英 | ⚪ 待核实 |
| **[MooER-omni-v1](https://github.com/MooreThreads/MooER)**<br><sub>端到端听说对话与语音理解 · Omni 权重源见 GitHub，非其他任务权重<br>来源：MooreThreads/MooER</sub> | 2024-10-24 · 发布 | [代码](https://github.com/MooreThreads/MooER) | — | — | — | — | 普通话输入 | ⚪ 待核实 |
| **[MOSS-Speech](https://github.com/OpenMOSS/MOSS-Speech)**<br><sub>不依赖文本引导的原生语音对话 · 网页流式尚待实现；研究对照<br>来源：OpenMOSS/MOSS-Speech / OpenMOSS-Team/MOSS-Speech</sub> | 2025-09-28 · HF 建仓 | [代码](https://github.com/OpenMOSS/MOSS-Speech) | [模型卡](https://huggingface.co/OpenMOSS-Team/MOSS-Speech) | 9.10B（HF 张量） | — | — | 中/英 | ⚪ 待核实 |
| **[SpeechGPT 2.0 Preview](https://github.com/OpenMOSS/SpeechGPT-2.0-preview)**<br><sub>语音生成与跨模态推理 · 研究对照，端侧体量较大<br>来源：OpenMOSS/SpeechGPT-2.0-preview / OpenMOSS-Team/SpeechGPT-2.0-preview-7B</sub> | 2025-01-26 · HF 建仓 | [代码](https://github.com/OpenMOSS/SpeechGPT-2.0-preview) | [模型卡](https://huggingface.co/OpenMOSS-Team/SpeechGPT-2.0-preview-7B) | 7.77B（HF 张量） | — | — | — | ⚪ 待核实 |
| **[LFM3-Audio-2B](https://huggingface.co/LiquidAI/LFM3-Audio-2B)**<br><sub>流式听说；社区推理工程，非全双工证据<br>来源：0xShug0/audio.cpp / LiquidAI/LFM3-Audio-2B</sub> | 2026-09-08 · HF 建仓 | [代码](https://github.com/0xShug0/audio.cpp) | [模型卡](https://huggingface.co/LiquidAI/LFM3-Audio-2B) | 2B 总量 | — | — | 英语语音对话；中文ASR/TTS等 | ⚪ 待核实 |
| **[Qwen-Audio-3.1-Jev-Tiny](https://github.com/QwenAudio/Qwen-Audio-Jev)**<br><sub>流式音频决策/路由；非开放式LM或TTS<br>来源：QwenAudio/Qwen-Audio-Jev / FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny</sub> | 2026-11-30 · HF 建仓 | [代码](https://github.com/QwenAudio/Qwen-Audio-Jev) | [模型卡](https://huggingface.co/FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny) | HF 张量927M（0.8B主干） | — | 160 ms 决策窗；L20Z缓存30/40窗达标（一次冷启动实验） | 中文能力需分任务测 | ⚪ 待核实 |
| **[Ultravox 0.5 Llama-3.2-1B](https://github.com/fixie-ai/ultravox)**<br><sub>语音输入、流式文本输出，外接TTS<br>来源：fixie-ai/ultravox / fixie-ai/ultravox-v0_5-llama-3_2-1b</sub> | 2025-02 · 版本发布 | [代码](https://github.com/fixie-ai/ultravox) | [模型卡](https://huggingface.co/fixie-ai/ultravox-v0_5-llama-3_2-1b) | 1B LM + Whisper-large-v3-turbo encoder；HF张量非全量 | CoVoST2 zh→en BLEU 4.76 | — | 含中文标签；问答质量待测 | ⚪ 待核实 |
| [Moshi](https://github.com/kyutai-labs/moshi)<br>[详情](#assistant-classic-moshi)<br><sub>原生全双工英语语音对话 · 来源：kyutai-labs/moshi / kyutai/moshika-pytorch-bf16</sub> | [2024-09-17](https://huggingface.co/kyutai/moshika-pytorch-bf16) · HF 建仓 | [代码](https://github.com/kyutai-labs/moshi) | [模型卡](https://huggingface.co/kyutai/moshika-pytorch-bf16) | 7B 主干；HF 张量约 7.69B | — | README：理论 160 ms，L4 实际约 200 ms；非板测 | 英语 | ⚪ 待核实 |
| [Mini-Omni](https://github.com/gpt-omni/mini-omni)<br>[详情](#assistant-classic-mini-omni)<br><sub>流式语音输出研究基线，非全双工证据 · 来源：gpt-omni/mini-omni / gpt-omni/mini-omni</sub> | [2024-08-27](https://huggingface.co/gpt-omni/mini-omni) · HF 建仓 | [代码](https://github.com/gpt-omni/mini-omni) | [模型卡](https://huggingface.co/gpt-omni/mini-omni) | — | — | — | 英语 | ⚪ 待核实 |
| [FunAudioLLM-APP](https://github.com/QwenAudio/FunAudioLLM-APP)<br>[详情](#assistant-classic-funaudiollm)<br><sub>SenseVoice＋LLM＋CosyVoice 应用 · 来源：QwenAudio/FunAudioLLM-APP</sub> | [2024-07](https://arxiv.org/abs/2407.04051) · 技术报告（非 App 建仓日） | [代码](https://github.com/QwenAudio/FunAudioLLM-APP) | — | — | — | — | 多语含中文（组件能力） | ⚪ 待核实 |

**状态图例：** 🟢 ![官方工程](https://img.shields.io/badge/AXERA-官方-brightgreen) · 🟡 ![同系列](https://img.shields.io/badge/AXERA-同系列-yellow) · 🔵 ![社区](https://img.shields.io/badge/AXERA-社区-blue) · ⚪ ![待核实](https://img.shields.io/badge/AXERA-待核实-lightgrey)

> “—”表示来源未披露或尚未核实；历史数据沿用已有来源，不与本轮重新核验混同。指标列保留原始口径（可能包含多项数据）。

<details>
<summary>选型建议</summary>

- **中文轻量流式：** 中文对话先评估既有轻量级联及 MiniMind-O；区分语言主干与总参数。
- **通用离线：** Freeze-Omni、MooER、MOSS-Speech 用于语音输出链路研究。
- **研究对比：** LLaMA-Omni 和 SpeechGPT 大模型作为研究质量基线，不代表全双工。

</details>

<details>
<summary>补充说明与收录口径</summary>

- 2019 年至今；工程与模型分别计数，同一模型不同部署实现明确标明。旧条目指标和锚点保留于下方历史资料，模型名称改为直达上游。
- 第 2 轮每类新增 5 条。全部候选 GitHub README 已读取，HF 有可用对应卡则附；不以其他任务权重代替当前模型权重。
- 数据不可横向直接比较，速度需记录芯片、精度、输入范围；具体见[维护协议](../CONTRIBUTING.md)及[本轮检索日志](../docs/search-log-round2.md)。
- [待人工核实清单](../docs/manual-review-round2.md)

</details>

### 历史版本、指标与参数评测

[首页](../README.md)　/　语音助手　·　[适配队列](../BACKLOG.md)　·　[测试口径](../docs/benchmarking.md)

[版本索引](#版本索引) · [指标速览](#指标速览) · [参数与评测](#参数与评测)

> **本栏关注**　停说到出声、多轮理解、打断和常驻内存。先用同一组中文音频测回答正确率、纠正后的三轮记忆。再固定同一 TTS，测停说至首文本、首 PCM 和打断恢复时间。区分端到端、两级和三级级联。

#### 版本索引

版本索引按可核实时间记录（历史补录可能在后）。点击日期查看出处，点击模型名称进入上游工程或模型卡；点击「详情」查看本站参数、质量和速度。权重建仓日期仅表示该仓的创建时间。

| 模型 / 工程 | 时间及依据 | 上游入口 | AXERA 适配 |
|---|---|---|---|
| [Rush-0.8B](https://github.com/Shiyao-Huang/rush) · [详情](#assistant-10) | [2026-11-29](https://huggingface.co/swmt/Rush-0.8B) · HF 权重建仓 | [代码](https://github.com/Shiyao-Huang/rush) · [模型卡](https://huggingface.co/swmt/Rush-0.8B) | ⚪ 待核实 |
| [AX8850 M.2 助手](https://github.com/AXERA-TECH/asr-llm-tts-m.2-AX8850) · [详情](#assistant-02) | [2026-11-20](https://github.com/AXERA-TECH/asr-llm-tts-m.2-AX8850/commit/eea31d636ec6ef83d4d11aac147e7b55cd517e09) · 工程提交 | [代码](https://github.com/AXERA-TECH/asr-llm-tts-m.2-AX8850) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/asr-llm-tts-m.2-AX8850) |
| [Haru-4B](https://github.com/higurashi-ai/Haru) · [详情](#assistant-09) | [2026-11-12](https://huggingface.co/higurashi-ai/Haru-4B) · HF 权重建仓 | [代码](https://github.com/higurashi-ai/Haru) · [模型卡](https://huggingface.co/higurashi-ai/Haru-4B) | 🔵 社区/个人 |
| [LFM3-Omni-2B](https://huggingface.co/LiquidAI/LFM3-Omni-2B) · [详情](#assistant-04) | [2026-10-21](https://huggingface.co/LiquidAI/LFM3-Omni-2B) · HF 权重建仓 | [模型卡](https://huggingface.co/LiquidAI/LFM3-Omni-2B) | ⚪ 待核实 |
| [AX Audio SDK（级联）](https://github.com/AXERA-TECH/asr-llm-tts-chain) · [详情](#assistant-01) | [2026-09-29](https://github.com/AXERA-TECH/asr-llm-tts-chain/commit/e6528b90e5fba97cdd3855be9cef53b3c63ee29e) · 工程提交 | [代码](https://github.com/AXERA-TECH/asr-llm-tts-chain) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/asr-llm-tts-chain) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/models-for-asr-chain) |
| [EdgeIn-v1](https://huggingface.co/chenjz24/EdgeIn-v1) · [详情](#assistant-11) | [2026-09-10](https://huggingface.co/chenjz24/EdgeIn-v1) · HF 权重建仓 | [模型卡](https://huggingface.co/chenjz24/EdgeIn-v1) | ⚪ 待核实 |
| [Ming-3.0-audio-tiny](https://github.com/inclusionAI/Ming-3.0-audio-flash) · [详情](#assistant-ming3-tiny) | [2026-09-03](https://huggingface.co/inclusionAI/Ming-3.0-audio-tiny) · HF 权重建仓 | [代码](https://github.com/inclusionAI/Ming-3.0-audio-flash) · [模型卡](https://huggingface.co/inclusionAI/Ming-3.0-audio-tiny) | ⚪ 待核实 |
| [Audio-Interaction](https://github.com/xzf-thu/Audio-Interaction) · [详情](#assistant-06) | [2026-05-23](https://huggingface.co/zhifeixie/AudioInteraction) · HF 权重建仓 | [代码](https://github.com/xzf-thu/Audio-Interaction) · [模型卡](https://huggingface.co/zhifeixie/AudioInteraction) | ⚪ 待核实 |
| [MiniMind-O](https://github.com/jingyaogong/minimind-o) · [详情](#assistant-08) | [2026-05-05](https://github.com/jingyaogong/minimind-o) · 版本发布 | [代码](https://github.com/jingyaogong/minimind-o) | 🔵 社区/个人 |
| [Eureka-Audio-Instruct](https://github.com/Alittleegg/Eureka-Audio) · [详情](#assistant-05) | [2026-02-17](https://huggingface.co/cslys1999/Eureka-Audio-Instruct) · HF 权重建仓 | [代码](https://github.com/Alittleegg/Eureka-Audio) · [模型卡](https://huggingface.co/cslys1999/Eureka-Audio-Instruct) | ⚪ 待核实 |
| [Qwen2.5-Omni-3B](https://github.com/QwenLM/Qwen2.5-Omni) · [详情](#assistant-03) | [2025-04-30](https://github.com/QwenLM/Qwen2.5-Omni) · 版本发布 | [代码](https://github.com/QwenLM/Qwen2.5-Omni) · [模型卡](https://huggingface.co/Qwen/Qwen2.5-Omni-3B) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Qwen2.5-Omni-3B.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen2.5-Omni-3B) |
| [LLaMA-Omni 2 Bilingual](https://github.com/ictnlp/LLaMA-Omni2) · [详情](#assistant-07) | [2025-04-15](https://huggingface.co/ICTNLP/LLaMA-Omni2-1.5B-Bilingual) · HF 权重建仓 | [代码](https://github.com/ictnlp/LLaMA-Omni2) · [模型卡](https://huggingface.co/ICTNLP/LLaMA-Omni2-1.5B-Bilingual) | ⚪ 待核实 |
| [Qwen2.5-Omni-7B](https://github.com/QwenLM/Qwen2.5-Omni) · [详情](#assistant-classic-omni7b) | [2025-03-22](https://huggingface.co/Qwen/Qwen2.5-Omni-7B) · HF 建仓 | [代码](https://github.com/QwenLM/Qwen2.5-Omni) · [模型卡](https://huggingface.co/Qwen/Qwen2.5-Omni-7B) | 🟡 同系列已有适配 [3B 官方包](https://huggingface.co/AXERA-TECH/Qwen2.5-Omni-3B) |
| [Moshi](https://github.com/kyutai-labs/moshi) · [详情](#assistant-classic-moshi) | [2024-09-17](https://huggingface.co/kyutai/moshika-pytorch-bf16) · HF 建仓 | [代码](https://github.com/kyutai-labs/moshi) · [模型卡](https://huggingface.co/kyutai/moshika-pytorch-bf16) | ⚪ 待核实 |
| [Mini-Omni](https://github.com/gpt-omni/mini-omni) · [详情](#assistant-classic-mini-omni) | [2024-08-27](https://huggingface.co/gpt-omni/mini-omni) · HF 建仓 | [代码](https://github.com/gpt-omni/mini-omni) · [模型卡](https://huggingface.co/gpt-omni/mini-omni) | ⚪ 待核实 |
| [FunAudioLLM-APP](https://github.com/QwenAudio/FunAudioLLM-APP) · [详情](#assistant-classic-funaudiollm) | [2024-07](https://arxiv.org/abs/2407.04051) · 技术报告（非 App 建仓日） | [代码](https://github.com/QwenAudio/FunAudioLLM-APP) | ⚪ 待核实 |

#### 指标速览

##### 语音理解与交互时序

| 版本 | 公开结果 | 测量对象 |
|---|---|---|
| [LFM3-Omni-2B](https://huggingface.co/LiquidAI/LFM3-Omni-2B) | OmniBench speech 48.25 | 多模态理解 |
| [Qwen2.5-Omni-3B](https://github.com/QwenLM/Qwen2.5-Omni) | OmniBench speech 45.65 | 同表对照 |
| [Haru-4B](https://github.com/higurashi-ai/Haru) | 133 ms / 帧 | 双工状态更新时间 |
| [EdgeIn-v1](https://huggingface.co/chenjz24/EdgeIn-v1) | 完整 JSON 正确率 93.49% | FSC 未见说话人的语音命令 |

#### 参数与评测

HF 张量统计可能只覆盖一个组件。质量指标随数据集和版本变化；板端延迟受芯片、核数、缓存与输入长度影响。

<a id="assistant-ming3-tiny"></a>

##### Ming-3.0-audio-tiny

**推理模式**　音频+文本指令输入，Thinker 文本/识别，Talker 可选语音回复；原生全双工未证实。

- **参数 / 语言**　总 9.3B，激活 2.7B（作者）；HF 张量 8.87B；中 / 英。
- **公开指标**　—（Tiny 数值未从共享评测图逐项核定）。
- **速度 / 适配**　—。权重 MIT；总代价不是 2.7B。先量化 Thinker、评估 Talker/编码器占用及 AX650N 8GB 的总内存，暂非轻量首选。
- **来源**　[代码](https://github.com/inclusionAI/Ming-3.0-audio-flash) · [模型卡](https://huggingface.co/inclusionAI/Ming-3.0-audio-tiny) · ⚪ 待核实

<a id="assistant-10"></a>

##### Rush-0.8B

语音输入、文本主干与适配器；中文开放问答和完整出声链路需按权重实测。

- **公开指标**　v0.1.0：Qwen3.5-0.8B 主干 + 冻结的 185M ASR encoder + 24 层 DualFFN 适配器；该包未附 FastReflexHead 权重。0.8B 版 VoiceBench 与首响待核。
- **来源**　[代码](https://github.com/Shiyao-Huang/rush) · [模型卡](https://huggingface.co/swmt/Rush-0.8B)

<a id="assistant-02"></a>

##### AX8850 M.2 助手

主机 + M.2 加速，适合 AX8850 对照。

- **公开指标**　默认配置：48 kHz 输入每请求 ≤100 ms，尾静音 1 s，话段上限 30 s；这些是切段设置。
- **部署与评测记录**　AX8850。
- **来源**　[代码](https://github.com/AXERA-TECH/asr-llm-tts-m.2-AX8850) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/asr-llm-tts-m.2-AX8850)

<a id="assistant-09"></a>

##### Haru-4B

用户已有移植工作；4B 级全双工参照。

- **权重规模**　HF 张量统计 5.27B。
- **公开指标**　原生双工 7.5 Hz，每 133 ms 更新一帧；首个有声回答延迟待板测。
- **部署与评测记录**　[个人适配记录](https://github.com/ZY-2012/Large-Model-Adaptation/tree/main/examples/haru)。
- **来源**　[代码](https://github.com/higurashi-ai/Haru) · [模型卡](https://huggingface.co/higurashi-ai/Haru-4B)

<a id="assistant-04"></a>

##### LFM3-Omni-2B

2.17B 总量；语音直接问答，文本输出可外接 TTS。

- **权重规模**　HF 张量统计 2.17B。
- **公开指标**　OmniBench overall / speech 46.32 / 48.25，衡量多模态理解。
- **部署与评测记录**　中文多轮与首播待板测。
- **来源**　[模型卡](https://huggingface.co/LiquidAI/LFM3-Omni-2B)

<a id="assistant-01"></a>

##### AX Audio SDK（级联）

TEN-VAD、SenseVoice、Qwen3-1.7B、Hojo；C++ 常驻。

- **部署与评测记录**　AX650；按 README 区分 NPU1/2。
- **来源**　[代码](https://github.com/AXERA-TECH/asr-llm-tts-chain) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/asr-llm-tts-chain) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/models-for-asr-chain)

<a id="assistant-11"></a>

##### EdgeIn-v1

中英语音指令、文本回答；约 2.03B 全量。

- **权重规模**　HF 张量统计 2.03B。
- **公开指标**　FSC 未见说话人验证：每种视图 3,118 条；整条 JSON 正确率 93.49%，字段准确率 96.79%。
- **部署与评测记录**　复杂口述推理待测。
- **来源**　[模型卡](https://huggingface.co/chenjz24/EdgeIn-v1)

<a id="assistant-06"></a>

##### Audio-Interaction

每 0.4 s 音频块决策，流式输入并输出文本。

- **权重规模**　HF 张量统计 3.40B。
- **公开指标**　LibriSpeech clean / other WER 3.17% / 6.04%；CoVoST2 英→中 / 中→英 BLEU 55.22 / 35.21。
- **部署与评测记录**　块长不等于首响。
- **来源**　[代码](https://github.com/xzf-thu/Audio-Interaction) · [模型卡](https://huggingface.co/zhifeixie/AudioInteraction)

<a id="assistant-08"></a>

##### MiniMind-O

轻量语音交互；对照短问答与多轮记忆。

- **公开指标**　minimind-3o 约 0.1B；3o-moe 约 0.3B 总量、约 0.1B 激活。
- **部署与评测记录**　用户已有板端经验；官方状态单独核验。
- **来源**　[代码](https://github.com/jingyaogong/minimind-o)

<a id="assistant-05"></a>

##### Eureka-Audio-Instruct

Qwen3-1.7B + Whisper 编码器；完整权重约 2.54B。

- **权重规模**　HF 张量统计 2.54B。
- **部署与评测记录**　论文 MMAR 56.20；非中文多轮评分。
- **来源**　[代码](https://github.com/Alittleegg/Eureka-Audio) · [模型卡](https://huggingface.co/cslys1999/Eureka-Audio-Instruct)

<a id="assistant-03"></a>

##### Qwen2.5-Omni-3B

Thinker/Talker；支持纯文本回答后外接 TTS。

- **权重规模**　HF 张量统计 5.54B。
- **公开指标**　LiquidAI 同表：OmniBench overall / speech 47.11 / 45.65 [对照表](https://huggingface.co/LiquidAI/LFM3-Omni-2B)。
- **部署与评测记录**　3B 指主干。
- **来源**　[代码](https://github.com/QwenLM/Qwen2.5-Omni) · [模型卡](https://huggingface.co/Qwen/Qwen2.5-Omni-3B) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Qwen2.5-Omni-3B.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen2.5-Omni-3B)

<a id="assistant-07"></a>

##### LLaMA-Omni 2 Bilingual

中英双语，1.5B 指语言主干；研究权重。

- **权重规模**　HF 张量统计 3.08B。
- **评测数据**　运行另需 Whisper-large-v3 语音编码器以及 CosyVoice 2 flow-matching 与声码器。请按完整链路计内存；该双语 1.5B 版的中文多轮分数与板端首响待核。
- **来源**　[代码](https://github.com/ictnlp/LLaMA-Omni2) · [模型卡](https://huggingface.co/ICTNLP/LLaMA-Omni2-1.5B-Bilingual)

[↑ 返回版本索引](#版本索引)　·　[全部专栏](../README.md)


<a id="assistant-classic-omni7b"></a>

##### Qwen2.5-Omni-7B

Thinker/Talker 多模态听说，非全双工证据。

- **时间及依据**　[2025-03-22](https://huggingface.co/Qwen/Qwen2.5-Omni-7B) · HF 建仓。
- **上游入口**　[代码](https://github.com/QwenLM/Qwen2.5-Omni) · [模型卡](https://huggingface.co/Qwen/Qwen2.5-Omni-7B)。
- **参数与评测**　参数：7B 主干；HF 张量约 10.73B；质量：—；速度：—。
- **AXERA 适配**　🟡 同系列已有适配 [3B 官方包](https://huggingface.co/AXERA-TECH/Qwen2.5-Omni-3B)。

<a id="assistant-classic-moshi"></a>

##### Moshi

原生全双工英语语音对话。

- **时间及依据**　[2024-09-17](https://huggingface.co/kyutai/moshika-pytorch-bf16) · HF 建仓。
- **上游入口**　[代码](https://github.com/kyutai-labs/moshi) · [模型卡](https://huggingface.co/kyutai/moshika-pytorch-bf16)。
- **参数与评测**　参数：7B 主干；HF 张量约 7.69B；质量：—；速度：README：理论 160 ms，L4 实际约 200 ms；非板测。
- **AXERA 适配**　⚪ 待核实。

<a id="assistant-classic-mini-omni"></a>

##### Mini-Omni

流式语音输出研究基线，非全双工证据。

- **时间及依据**　[2024-08-27](https://huggingface.co/gpt-omni/mini-omni) · HF 建仓。
- **上游入口**　[代码](https://github.com/gpt-omni/mini-omni) · [模型卡](https://huggingface.co/gpt-omni/mini-omni)。
- **参数与评测**　参数：—；质量：—；速度：—。
- **AXERA 适配**　⚪ 待核实。

<a id="assistant-classic-funaudiollm"></a>

##### FunAudioLLM-APP

SenseVoice＋LLM＋CosyVoice 应用。

- **时间及依据**　[2024-07](https://arxiv.org/abs/2407.04051) · 技术报告（非 App 建仓日）。
- **上游入口**　[代码](https://github.com/QwenAudio/FunAudioLLM-APP)。
- **参数与评测**　参数：—；质量：—；速度：—。
- **AXERA 适配**　⚪ 待核实。


