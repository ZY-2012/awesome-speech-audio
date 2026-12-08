## 🤖 语音对话助手 Speech Assistant

> 中文多轮任务成功率、打断恢复、停说至首 PCM。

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

[首页](../README.md)　/　语音助手　·　[适配队列](../BACKLOG.md)　·　[测试口径](../docs/benchmarking.md)

[版本索引](#版本索引) · [指标速览](#指标速览) · [参数与评测](#参数与评测)

> **本栏关注**　停说到出声、多轮理解、打断和常驻内存。先用同一组中文音频测回答正确率、纠正后的三轮记忆。再固定同一 TTS，测停说至首文本、首 PCM 和打断恢复时间。区分端到端、两级和三级级联。

#### 版本索引

11 个条目按可核实的时间倒序排列。点击日期查看出处，点击模型查看参数、质量和速度。权重建仓日期仅表示该仓的创建时间。

| 模型 / 工程 | 时间及依据 | 上游入口 | AXERA 适配 |
|---|---|---|---|
| [Rush-0.8B](#assistant-10) | [2026-11-29](https://huggingface.co/swmt/Rush-0.8B) · HF 权重建仓 | [代码](https://github.com/Shiyao-Huang/rush) · [模型卡](https://huggingface.co/swmt/Rush-0.8B) | ⚪ 待核实 |
| [AX8850 M.2 助手](#assistant-02) | [2026-11-20](https://github.com/AXERA-TECH/asr-llm-tts-m.2-AX8850/commit/eea31d636ec6ef83d4d11aac147e7b55cd517e09) · 工程提交 | [代码](https://github.com/AXERA-TECH/asr-llm-tts-m.2-AX8850) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/asr-llm-tts-m.2-AX8850) |
| [Haru-4B](#assistant-09) | [2026-11-12](https://huggingface.co/higurashi-ai/Haru-4B) · HF 权重建仓 | [代码](https://github.com/higurashi-ai/Haru) · [模型卡](https://huggingface.co/higurashi-ai/Haru-4B) | 🔵 社区/个人 |
| [LFM3-Omni-2B](#assistant-04) | [2026-10-21](https://huggingface.co/LiquidAI/LFM3-Omni-2B) · HF 权重建仓 | [模型卡](https://huggingface.co/LiquidAI/LFM3-Omni-2B) | ⚪ 待核实 |
| [AX Audio SDK（级联）](#assistant-01) | [2026-09-29](https://github.com/AXERA-TECH/asr-llm-tts-chain/commit/e6528b90e5fba97cdd3855be9cef53b3c63ee29e) · 工程提交 | [代码](https://github.com/AXERA-TECH/asr-llm-tts-chain) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/asr-llm-tts-chain) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/models-for-asr-chain) |
| [EdgeIn-v1](#assistant-11) | [2026-09-10](https://huggingface.co/chenjz24/EdgeIn-v1) · HF 权重建仓 | [模型卡](https://huggingface.co/chenjz24/EdgeIn-v1) | ⚪ 待核实 |
| [Audio-Interaction](#assistant-06) | [2026-05-23](https://huggingface.co/zhifeixie/AudioInteraction) · HF 权重建仓 | [代码](https://github.com/xzf-thu/Audio-Interaction) · [模型卡](https://huggingface.co/zhifeixie/AudioInteraction) | ⚪ 待核实 |
| [MiniMind-O](#assistant-08) | [2026-05-05](https://github.com/jingyaogong/minimind-o) · 版本发布 | [代码](https://github.com/jingyaogong/minimind-o) | 🔵 社区/个人 |
| [Eureka-Audio-Instruct](#assistant-05) | [2026-02-17](https://huggingface.co/cslys1999/Eureka-Audio-Instruct) · HF 权重建仓 | [代码](https://github.com/Alittleegg/Eureka-Audio) · [模型卡](https://huggingface.co/cslys1999/Eureka-Audio-Instruct) | ⚪ 待核实 |
| [Qwen2.5-Omni-3B](#assistant-03) | [2025-04-30](https://github.com/QwenLM/Qwen2.5-Omni) · 版本发布 | [代码](https://github.com/QwenLM/Qwen2.5-Omni) · [模型卡](https://huggingface.co/Qwen/Qwen2.5-Omni-3B) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Qwen2.5-Omni-3B.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen2.5-Omni-3B) |
| [LLaMA-Omni 2 Bilingual](#assistant-07) | [2025-04-15](https://huggingface.co/ICTNLP/LLaMA-Omni2-1.5B-Bilingual) · HF 权重建仓 | [代码](https://github.com/ictnlp/LLaMA-Omni2) · [模型卡](https://huggingface.co/ICTNLP/LLaMA-Omni2-1.5B-Bilingual) | ⚪ 待核实 |

#### 指标速览

##### 语音理解与交互时序

| 版本 | 公开结果 | 测量对象 |
|---|---|---|
| [LFM3-Omni-2B](#assistant-04) | OmniBench speech 48.25 | 多模态理解 |
| [Qwen2.5-Omni-3B](#assistant-03) | OmniBench speech 45.65 | 同表对照 |
| [Haru-4B](#assistant-09) | 133 ms / 帧 | 双工状态更新时间 |
| [EdgeIn-v1](#assistant-11) | 完整 JSON 正确率 93.49% | FSC 未见说话人的语音命令 |

#### 参数与评测

HF 张量统计可能只覆盖一个组件。质量指标随数据集和版本变化；板端延迟受芯片、核数、缓存与输入长度影响。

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


</details>
