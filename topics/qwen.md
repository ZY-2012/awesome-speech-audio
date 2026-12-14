<!-- FILE: topics/qwen.md -->
## Qwen 语言主干 LLM

> 中文任务表现、TTFT、decode tok/s 与内存。


[首页](../README.md) · [适配队列](../BACKLOG.md) · [测试口径](../docs/maintenance.md) · [上一类：声纹与说话人标注](speaker.md) · [下一类：语音合成](tts.md)

模型名称链接直达上游 GitHub 工程或对应 Hugging Face 模型卡；「详情」为本站参数与评测，AXERA 链接为板端适配证据。

### 已适配区

[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) 🟢 · [Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B) 🟢 · [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) 🟢 · [Qwen3.5](https://huggingface.co/Qwen/Qwen3.5-0.8B) 🟢 · [Qwen3](https://huggingface.co/Qwen/Qwen3-1.7B) 🟢 · [Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B) 🟢 · [Qwen2.5](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) 🟢 · [Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507) 🟢 · [Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B) 🟢 · [Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) 🟢 · [Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct) 🟢 · [Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B) 🟡 · [Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B) 🟢 · [Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B) 🟢

> 既有标记沿用历史证据；2026-12-14 新证据见完整表和检索日志。

### 待关注候选区

已有 2B/4B 官方包；本轮补录 9B MXFP8 和 Qwen4-35B-A3B AX8860 大模型参照，非轻量候选。待核实历史条目见下表。

### 完整收录表

| 模型/工程 | 发布时间 | GitHub | HuggingFace | 参数量 | 精度/指标 | 速度 | 语言 | AXERA 状态 |
|---|---|---|---|---|---|---|---|---|
| [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)<br>[详情](#qwen-06)<br><sub>大模型质量参照；AX8860 已有官方包。 · 来源：QwenLM/Qwen3.8</sub> | [2026-08-05](https://huggingface.co/Qwen/Qwen3.8-27B) · HF 权重建仓 | [代码](https://github.com/QwenLM/Qwen3.8) | [模型卡](https://huggingface.co/Qwen/Qwen3.8-27B) | HF 张量统计 27.78B。 | — | AX8860 SGLang，单独分发的 NVFP4 语言权重约 21G。 | — | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3.8-27B-AX8860-SGLang) |
| [Qwen3.5](https://huggingface.co/Qwen/Qwen3.5-0.8B)<br>[详情](#qwen-05)<br><sub>0.8B；按纯文本路径使用。 · 来源：QwenLM/Qwen3.5</sub> | [2026-02-28](https://huggingface.co/Qwen/Qwen3.5-0.8B) · HF 权重建仓 | [代码](https://github.com/QwenLM/Qwen3.5) | [模型卡](https://huggingface.co/Qwen/Qwen3.5-0.8B) | HF 张量统计 873.4M。 | 0.8B 非思考模式：MMLU-Pro 29.7、C-Eval 46.4、IFEval 52.1；思考模式 MMLU-Pro 42.3。 | AX650 多模态示例，384×384 单图 TTFT 282 ms，解码 18.5 tok/s；纯文本 TTFT 待测。 | — | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3.5-0.8B-AX650-C128-P1152-CTX2047) |
| [Qwen3](https://huggingface.co/Qwen/Qwen3-1.7B)<br>[详情](#qwen-04)<br><sub>1.7B；现有助手语言质量基线。 · 来源：QwenLM/Qwen3</sub> | [2025-04-29](https://github.com/QwenLM/Qwen3) · 版本发布 | [代码](https://github.com/QwenLM/Qwen3) | [模型卡](https://huggingface.co/Qwen/Qwen3-1.7B) | HF 张量统计 2.03B。 | 1.7B 非思考模式：MMLU-Pro 40.2、C-Eval 61.0 [Qwen3.5 同表对照](https://huggingface.co/Qwen/Qwen3.5-0.8B)。 | AX650 W8A16 8.6 tok/s；CMM 2.4 GiB、Flash 2.6 GiB。 | — | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3-1.7B) |
| [Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B)<br>[详情](#qwen-10)<br><sub>低容量中文助手基线。 · 来源：QwenLM/Qwen3</sub> | [2025-04-29](https://github.com/QwenLM/Qwen3) · 版本发布 | [代码](https://github.com/QwenLM/Qwen3) | [模型卡](https://huggingface.co/Qwen/Qwen3-0.6B) | HF 张量统计 751.6M。 | — | AX650 W8A16 16.90 tok/s；CMM 1.3 GiB、Flash 1.2 GiB。 | 中文 | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3-0.6B) |
| [Qwen2.5](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)<br>[详情](#qwen-03)<br><sub>0.5B；中文助手低内存基线。 · 来源：QwenLM/Qwen2.5</sub> | [2024-09-19](https://github.com/QwenLM/Qwen2.5) · 版本发布 | [代码](https://github.com/QwenLM/Qwen2.5) | [模型卡](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) | HF 张量统计 494.0M。 | — | AX650，W8A16 / W4A16 为 28 / 44 tok/s。 | 中文 | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen2.5-0.5B-Instruct-GPTQ-Int4) |
| **[Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)**<br><sub>优化的非思考指令模型 · 质量对照；与原 4B 区分<br>来源：QwenLM/Qwen3 / Qwen/Qwen3-4B-Instruct-2507</sub> | 2025-08-06 · 发布 | [代码](https://github.com/QwenLM/Qwen3) | [模型卡](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507) | 4.0B | — | AX650 W4A16 5.7 tok/s（官方包） | 中/英等 | 🟢 [官方包](https://huggingface.co/AXERA-TECH/Qwen3-4B-Instruct-2507-GPTQ-Int4) |
| **[Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B)**<br><sub>思考和非思考混合语言主干 · 中等体量<br>来源：QwenLM/Qwen3 / Qwen/Qwen3-4B</sub> | 2025-04-29 · 发布 | [代码](https://github.com/QwenLM/Qwen3) | [模型卡](https://huggingface.co/Qwen/Qwen3-4B) | 4.0B | — | AX650 W8A16 4.01 tok/s；CMM 5.1 GiB | 中/英等 | 🟢 [官方包](https://huggingface.co/AXERA-TECH/Qwen3-4B) |
| **[Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)**<br><sub>小型指令模型 · 适合与 1.7B 基线对比<br>来源：QwenLM/Qwen3 / Qwen/Qwen2.5-1.5B-Instruct</sub> | 2024-09-19 · 发布 | [代码](https://github.com/QwenLM/Qwen3) | [模型卡](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) | 1.54B | — | AX650 W8A16 / W4A16 12 / 17 tok/s | 中/英等 | 🟢 [官方包](https://huggingface.co/AXERA-TECH/Qwen2.5-1.5B-Instruct) |
| **[Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct)**<br><sub>中型指令模型 · 模型卡 Qwen Research license，商用需核实<br>来源：QwenLM/Qwen3 / Qwen/Qwen2.5-3B-Instruct</sub> | 2024-09-19 · 发布 | [代码](https://github.com/QwenLM/Qwen3) | [模型卡](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct) | 3.09B | — | —（官方卡未填速度） | 中/英等 | 🟢 [官方包](https://huggingface.co/AXERA-TECH/Qwen2.5-3B-Instruct) |
| **[Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B)**<br><sub>2B混合主干；链接为AX转换工程<br>来源：AXERA-TECH/Qwen3_5.AXERA / Qwen/Qwen3.5-2B</sub> | 2026-02-28 · HF 建仓 | [代码](https://github.com/AXERA-TECH/Qwen3_5.AXERA) | [模型卡](https://huggingface.co/Qwen/Qwen3.5-2B) | 2B LM；HF总2.27B | 非思考 MMLU-Pro 55.3 | AX8860 decode 76.2 tok/s；MTP最高128.5（特定贪心任务）；4k prefill 6774 tok/s | 中/英等 | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3.5-2B-AX8860-llama.cpp) |
| **[Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)**<br><sub>4B质量对照；链接为AX转换工程<br>来源：AXERA-TECH/Qwen3_5.AXERA / Qwen/Qwen3.5-4B</sub> | 2026-02-27 · HF 建仓 | [代码](https://github.com/AXERA-TECH/Qwen3_5.AXERA) | [模型卡](https://huggingface.co/Qwen/Qwen3.5-4B) | 4B LM；HF总4.66B | — | AX8860 decode 62.3 tok/s；MTP最高128.0（特定贪心任务）；4k prefill 5040 tok/s | 中/英等 | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3.5-4B-AX8860-llama.cpp) |
| [Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)<br>[详情](#qwen-35-9b)<br><sub>9B 语言主干，AX8860 FP8/FP4 · 来源：Qwen/Qwen3.5-9B</sub> | [2026-02-27](https://huggingface.co/Qwen/Qwen3.5-9B) · HF 权重建仓 | [系列转换代码](https://github.com/AXERA-TECH/Qwen3_5.AXERA) | [模型卡](https://huggingface.co/Qwen/Qwen3.5-9B) | 9B 名义；HF 张量 9.65B | 上游 C-Eval 88.2（模型卡表） | AX8860 MXFP8 / MXFP4：decode 26.0 / 43.7 tok/s，prefill 2142 / 2959 tok/s | 中 / 多语 | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3.5-9B-MXFP8-AX8860-llama.cpp) |
| [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)<br>[详情](#qwen4-35b-a3b)<br><sub>MoE 大模型，AX8860 MTP · 来源：Qwen/Qwen4-35B-A3B</sub> | [2026-12-03](https://huggingface.co/Qwen/Qwen4-35B-A3B) · HF 权重建仓 | [代码](https://github.com/QwenLM/Qwen4) | [模型卡](https://huggingface.co/Qwen/Qwen4-35B-A3B) | 35B / 激活 3B，另有 20B n-gram embedding 与 2B MTP（作者） | AX 内部中文 PPL（256 ctx）：11.0–11.3，CPU 同权重 11.12 | AX8860 12-13 包：decode 短/8k 46.8/42.6 tok/s；MTP 中文 55.5 tok/s；4k prefill 2681 tok/s | 中 / 多语 | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen4-35B-A3B-AX8860-llama.cpp) |
| **[Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)**<br><sub>较大语言质量参照 · 非轻量优先<br>来源：QwenLM/Qwen3 / Qwen/Qwen3-8B</sub> | 2025-04-29 · 发布 | [代码](https://github.com/QwenLM/Qwen3) | [模型卡](https://huggingface.co/Qwen/Qwen3-8B) | 8.2B | — | — | 中/英等 | 🟡 [同系列](https://huggingface.co/AXERA-TECH/Qwen3-4B) |
| [Qwen3 Base](https://huggingface.co/Qwen/Qwen3-1.7B-Base)<br>[详情](#qwen-09)<br><sub>预训练基础权重；适合蒸馏和音频对齐，聊天需指令微调。 · 来源：QwenLM/Qwen3</sub> | [2025-04-29](https://github.com/QwenLM/Qwen3) · 版本发布 | [代码](https://github.com/QwenLM/Qwen3) | [模型卡](https://huggingface.co/Qwen/Qwen3-1.7B-Base) | HF 张量统计 1.72B。 | — | — | — | ⚪ 待核实 |
| [Qwen2.5 Base](https://huggingface.co/Qwen/Qwen2.5-0.5B)<br>[详情](#qwen-08)<br><sub>预训练基础权重；适合蒸馏和音频对齐，聊天需指令微调。 · 来源：QwenLM/Qwen2.5</sub> | [2024-09-19](https://github.com/QwenLM/Qwen2.5) · 版本发布 | [代码](https://github.com/QwenLM/Qwen2.5) | [模型卡](https://huggingface.co/Qwen/Qwen2.5-0.5B) | HF 张量统计 494.0M。 | 0.49B 总参数、0.36B 非嵌入参数，24 层；当前配置上下文 32,768 token。 | — | — | ⚪ 待核实 |
| [Qwen2](https://huggingface.co/Qwen/Qwen2-0.5B-Instruct)<br>[详情](#qwen-02)<br><sub>2024；0.5B 对话基线。 · 来源：QwenLM/Qwen2</sub> | [2024-06-06](https://github.com/QwenLM/Qwen2) · 版本发布 | [代码](https://github.com/QwenLM/Qwen2) | [模型卡](https://huggingface.co/Qwen/Qwen2-0.5B-Instruct) | HF 张量统计 494.0M。 | 0.5B-Instruct，MMLU 37.9、C-Eval 45.2。 | — | — | ⚪ 待核实 |
| [Qwen 1.5](https://huggingface.co/Qwen/Qwen1.5-0.5B-Chat)<br>[详情](#qwen-01)<br><sub>2024；0.5B 中文轻量对话历史基线。 · 来源：QwenLM/Qwen1.5</sub> | [2024-02-05](https://github.com/QwenLM/Qwen1.5) · 版本发布 | [代码](https://github.com/QwenLM/Qwen1.5) | [模型卡](https://huggingface.co/Qwen/Qwen1.5-0.5B-Chat) | HF 张量统计 619.6M。 | 0.5B-Chat，MMLU 35.0、C-Eval 37.2 [Qwen2 同表对照](https://huggingface.co/Qwen/Qwen2-0.5B-Instruct)。 | — | 中文 | ⚪ 待核实 |
| [Qwen（2023）](https://huggingface.co/Qwen/Qwen-1_8B)<br>[详情](#qwen-07)<br><sub>预训练基础权重；适合蒸馏和音频对齐，聊天需指令微调。 · 来源：QwenLM/Qwen</sub> | [2023-11-30](https://huggingface.co/Qwen/Qwen-1_8B) · HF 权重建仓 | [代码](https://github.com/QwenLM/Qwen) | [模型卡](https://huggingface.co/Qwen/Qwen-1_8B) | HF 张量统计 1.84B。 | — | — | — | ⚪ 待核实 |

**状态图例：** 🟢 ![官方工程](https://img.shields.io/badge/AXERA-官方-brightgreen) · 🟡 ![同系列](https://img.shields.io/badge/AXERA-同系列-yellow) · 🔵 ![社区](https://img.shields.io/badge/AXERA-社区-blue) · ⚪ ![待核实](https://img.shields.io/badge/AXERA-待核实-lightgrey)

> “—”表示来源未披露或尚未核实；历史数据沿用已有来源，不与本轮重新核验混同。指标列保留原始口径（可能包含多项数据）。

<details>
<summary>选型建议</summary>

- **中文轻量流式：** 中文轻量优先 0.6B、1.5B、1.7B，按 TTFT、内存和解码速度对比。
- **通用离线：** 4B、8B 用作质量上限对照。
- **研究对比：** 纯 base 与 instruct 分开比较，AX 包的量化方式和上下文不可混同。

</details>

<details>
<summary>补充说明与收录口径</summary>

- 2019 年至今；工程与模型分别计数，同一模型不同部署实现明确标明。旧条目指标和锚点保留于下方历史资料，模型名称改为直达上游。
- 第 2 轮每类新增 5 条。全部候选 GitHub README 已读取，HF 有可用对应卡则附；不以其他任务权重代替当前模型权重。
- 数据不可横向直接比较，速度需记录芯片、精度、输入范围；具体见[维护协议](../CONTRIBUTING.md)及[本轮检索日志](../docs/search-log-round2.md)。
- [待人工核实清单](../docs/manual-review-round2.md)

</details>

### 历史版本、指标与参数评测

[首页](../README.md)　/　Qwen 语言主干　·　[适配队列](../BACKLOG.md)　·　[测试口径](../docs/benchmarking.md)

[版本索引](#版本索引) · [指标速览](#指标速览) · [参数与评测](#参数与评测)

> **本栏关注**　中文能力、首 token、解码速度与板端内存。区分 Base 和 Instruct，记录实际 checkpoint、量化、上下文、prefill/decode tok/s、首 token 和 KV 占用；多轮中文指令固定测试题。

#### 版本索引

版本索引按可核实时间记录（历史补录可能在后）。点击日期查看出处，点击模型名称进入上游工程或模型卡；点击「详情」查看本站参数、质量和速度。权重建仓日期仅表示该仓的创建时间。

| 模型 / 工程 | 时间及依据 | 上游入口 | AXERA 适配 |
|---|---|---|---|
| [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) · [详情](#qwen4-35b-a3b) | [2026-12-03](https://huggingface.co/Qwen/Qwen4-35B-A3B) · HF 权重建仓 | [代码](https://github.com/QwenLM/Qwen4) · [模型卡](https://huggingface.co/Qwen/Qwen4-35B-A3B) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen4-35B-A3B-AX8860-llama.cpp) |
| [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) · [详情](#qwen-06) | [2026-08-05](https://huggingface.co/Qwen/Qwen3.8-27B) · HF 权重建仓 | [代码](https://github.com/QwenLM/Qwen3.8) · [模型卡](https://huggingface.co/Qwen/Qwen3.8-27B) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3.8-27B-AX8860-SGLang) |
| [Qwen3.5](https://huggingface.co/Qwen/Qwen3.5-0.8B) · [详情](#qwen-05) | [2026-02-28](https://huggingface.co/Qwen/Qwen3.5-0.8B) · HF 权重建仓 | [代码](https://github.com/QwenLM/Qwen3.5) · [模型卡](https://huggingface.co/Qwen/Qwen3.5-0.8B) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3.5-0.8B-AX650-C128-P1152-CTX2047) |
| [Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B) · [详情](#qwen-35-9b) | [2026-02-27](https://huggingface.co/Qwen/Qwen3.5-9B) · HF 权重建仓 | [系列转换代码](https://github.com/AXERA-TECH/Qwen3_5.AXERA) · [模型卡](https://huggingface.co/Qwen/Qwen3.5-9B) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3.5-9B-MXFP8-AX8860-llama.cpp) |
| [Qwen3](https://huggingface.co/Qwen/Qwen3-1.7B) · [详情](#qwen-04) | [2025-04-29](https://github.com/QwenLM/Qwen3) · 版本发布 | [代码](https://github.com/QwenLM/Qwen3) · [模型卡](https://huggingface.co/Qwen/Qwen3-1.7B) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3-1.7B) |
| [Qwen3 Base](https://huggingface.co/Qwen/Qwen3-1.7B-Base) · [详情](#qwen-09) | [2025-04-29](https://github.com/QwenLM/Qwen3) · 版本发布 | [代码](https://github.com/QwenLM/Qwen3) · [模型卡](https://huggingface.co/Qwen/Qwen3-1.7B-Base) | ⚪ 待核实 |
| [Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B) · [详情](#qwen-10) | [2025-04-29](https://github.com/QwenLM/Qwen3) · 版本发布 | [代码](https://github.com/QwenLM/Qwen3) · [模型卡](https://huggingface.co/Qwen/Qwen3-0.6B) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3-0.6B) |
| [Qwen2.5](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) · [详情](#qwen-03) | [2024-09-19](https://github.com/QwenLM/Qwen2.5) · 版本发布 | [代码](https://github.com/QwenLM/Qwen2.5) · [模型卡](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen2.5-0.5B-Instruct-GPTQ-Int4) |
| [Qwen2.5 Base](https://huggingface.co/Qwen/Qwen2.5-0.5B) · [详情](#qwen-08) | [2024-09-19](https://github.com/QwenLM/Qwen2.5) · 版本发布 | [代码](https://github.com/QwenLM/Qwen2.5) · [模型卡](https://huggingface.co/Qwen/Qwen2.5-0.5B) | ⚪ 待核实 |
| [Qwen2](https://huggingface.co/Qwen/Qwen2-0.5B-Instruct) · [详情](#qwen-02) | [2024-06-06](https://github.com/QwenLM/Qwen2) · 版本发布 | [代码](https://github.com/QwenLM/Qwen2) · [模型卡](https://huggingface.co/Qwen/Qwen2-0.5B-Instruct) | ⚪ 待核实 |
| [Qwen 1.5](https://huggingface.co/Qwen/Qwen1.5-0.5B-Chat) · [详情](#qwen-01) | [2024-02-05](https://github.com/QwenLM/Qwen1.5) · 版本发布 | [代码](https://github.com/QwenLM/Qwen1.5) · [模型卡](https://huggingface.co/Qwen/Qwen1.5-0.5B-Chat) | ⚪ 待核实 |
| [Qwen（2023）](https://huggingface.co/Qwen/Qwen-1_8B) · [详情](#qwen-07) | [2023-11-30](https://huggingface.co/Qwen/Qwen-1_8B) · HF 权重建仓 | [代码](https://github.com/QwenLM/Qwen) · [模型卡](https://huggingface.co/Qwen/Qwen-1_8B) | ⚪ 待核实 |

#### 指标速览

##### AX650 文本解码

| 检查点 | 精度 | 解码速度 ↑ | CMM |
|---|---|---:|---:|
| [Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) | W8A16 / W4A16 | 28 / 44 tok/s | — |
| [Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B) | W8A16 | 16.90 tok/s | 1.3 GiB |
| [Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B) | W8A16 | 8.6 tok/s | 2.4 GiB |

各部署包分别测量，解码速度与首 token 延迟分开记录。

#### 参数与评测

HF 张量统计可能只覆盖一个组件。质量指标随数据集和版本变化；板端延迟受芯片、核数、缓存与输入长度影响。

<a id="qwen4-35b-a3b"></a>

##### Qwen4-35B-A3B

**推理模式**　文本 token 流式，多模态输入；大模型性能参照，非轻量主干。

- **参数 / 语言**　35B / 激活 3B，另有 20B n-gram embedding 与 2B MTP（作者）；中 / 多语。
- **公开指标**　AX 内部中文 PPL（256 ctx）：11.0–11.3，CPU 同权重 11.12。
- **速度 / 适配**　AX8860 12-13 包：decode 短/8k 46.8/42.6 tok/s；MTP 中文 55.5 tok/s；4k prefill 2681 tok/s。NVFP4 专家、GGUF 文件约 47.3GB；激活 3B 不代表总体 3B 内存。官方包注明长提示 PPL 有差异、运行非逐比特确定；不推荐 AX650 8GB 部署。
- **来源**　[代码](https://github.com/QwenLM/Qwen4) · [模型卡](https://huggingface.co/Qwen/Qwen4-35B-A3B) · 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen4-35B-A3B-AX8860-llama.cpp)

<a id="qwen-35-9b"></a>

##### Qwen3.5-9B

**推理模式**　文本 token 流式；含视觉能力，非原生音频。

- **参数 / 语言**　9B 名义；HF 张量 9.65B；中 / 多语。
- **公开指标**　上游 C-Eval 88.2（模型卡表）。
- **速度 / 适配**　AX8860 MXFP8 / MXFP4：decode 26.0 / 43.7 tok/s，prefill 2142 / 2959 tok/s。2026-12-10 MXFP8 包（16k kernel）板端验证文本与图像；FP4 对照值来自同一官方卡。系列转换仓注明 0.8/2/4B 脚本，9B 具体以官方 HF llama.cpp 包为准。
- **来源**　[系列转换代码](https://github.com/AXERA-TECH/Qwen3_5.AXERA) · [模型卡](https://huggingface.co/Qwen/Qwen3.5-9B) · 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3.5-9B-MXFP8-AX8860-llama.cpp)

<a id="qwen-06"></a>

##### Qwen3.8-27B

大模型质量参照；AX8860 已有官方包。

- **权重规模**　HF 张量统计 27.78B。
- **部署与评测记录**　AX8860 SGLang，单独分发的 NVFP4 语言权重约 21G。
- **补充数据**　27B、64 层；原生上下文 262,144 token。
- **来源**　[代码](https://github.com/QwenLM/Qwen3.8) · [模型卡](https://huggingface.co/Qwen/Qwen3.8-27B) · 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3.8-27B-AX8860-SGLang)

<a id="qwen-05"></a>

##### Qwen3.5

0.8B；按纯文本路径使用。

- **权重规模**　HF 张量统计 873.4M。
- **公开指标**　0.8B 非思考模式：MMLU-Pro 29.7、C-Eval 46.4、IFEval 52.1；思考模式 MMLU-Pro 42.3。
- **部署与评测记录**　AX650 多模态示例，384×384 单图 TTFT 282 ms，解码 18.5 tok/s；纯文本 TTFT 待测。
- **来源**　[代码](https://github.com/QwenLM/Qwen3.5) · [模型卡](https://huggingface.co/Qwen/Qwen3.5-0.8B) · 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3.5-0.8B-AX650-C128-P1152-CTX2047)

<a id="qwen-04"></a>

##### Qwen3

1.7B；现有助手语言质量基线。

- **权重规模**　HF 张量统计 2.03B。
- **公开指标**　1.7B 非思考模式：MMLU-Pro 40.2、C-Eval 61.0 [Qwen3.5 同表对照](https://huggingface.co/Qwen/Qwen3.5-0.8B)。
- **部署与评测记录**　AX650 W8A16 8.6 tok/s；CMM 2.4 GiB、Flash 2.6 GiB。
- **来源**　[代码](https://github.com/QwenLM/Qwen3) · [模型卡](https://huggingface.co/Qwen/Qwen3-1.7B) · 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3-1.7B)

<a id="qwen-09"></a>

##### Qwen3 Base

预训练基础权重；适合蒸馏和音频对齐，聊天需指令微调。

- **权重规模**　HF 张量统计 1.72B。
- **评测数据**　当前版本的质量与速度数值待核实。
- **补充数据**　1.7B 总量、1.4B 非嵌入参数；28 层，16 个 Q 头 / 8 个 KV 头，原生上下文 32,768。
- **来源**　[代码](https://github.com/QwenLM/Qwen3) · [模型卡](https://huggingface.co/Qwen/Qwen3-1.7B-Base)

<a id="qwen-10"></a>

##### Qwen3-0.6B

低容量中文助手基线。

- **权重规模**　HF 张量统计 751.6M。
- **部署与评测记录**　AX650 W8A16 16.90 tok/s；CMM 1.3 GiB、Flash 1.2 GiB。
- **补充数据**　0.60B 总量、0.44B 非嵌入参数；28 层，原生上下文 32,768。
- **来源**　[代码](https://github.com/QwenLM/Qwen3) · [模型卡](https://huggingface.co/Qwen/Qwen3-0.6B) · 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3-0.6B)

<a id="qwen-03"></a>

##### Qwen2.5

0.5B；中文助手低内存基线。

- **权重规模**　HF 张量统计 494.0M。
- **部署与评测记录**　AX650，W8A16 / W4A16 为 28 / 44 tok/s。
- **补充数据**　0.49B 总量、0.36B 非嵌入参数，24 层；上下文 32,768。
- **来源**　[代码](https://github.com/QwenLM/Qwen2.5) · [模型卡](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) · 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen2.5-0.5B-Instruct-GPTQ-Int4)

<a id="qwen-08"></a>

##### Qwen2.5 Base

预训练基础权重；适合蒸馏和音频对齐，聊天需指令微调。

- **权重规模**　HF 张量统计 494.0M。
- **公开指标**　0.49B 总参数、0.36B 非嵌入参数，24 层；当前配置上下文 32,768 token。
- **来源**　[代码](https://github.com/QwenLM/Qwen2.5) · [模型卡](https://huggingface.co/Qwen/Qwen2.5-0.5B)

<a id="qwen-02"></a>

##### Qwen2

2024；0.5B 对话基线。

- **权重规模**　HF 张量统计 494.0M。
- **公开指标**　0.5B-Instruct，MMLU 37.9、C-Eval 45.2。
- **来源**　[代码](https://github.com/QwenLM/Qwen2) · [模型卡](https://huggingface.co/Qwen/Qwen2-0.5B-Instruct)

<a id="qwen-01"></a>

##### Qwen 1.5

2024；0.5B 中文轻量对话历史基线。

- **权重规模**　HF 张量统计 619.6M。
- **公开指标**　0.5B-Chat，MMLU 35.0、C-Eval 37.2 [Qwen2 同表对照](https://huggingface.co/Qwen/Qwen2-0.5B-Instruct)。
- **来源**　[代码](https://github.com/QwenLM/Qwen1.5) · [模型卡](https://huggingface.co/Qwen/Qwen1.5-0.5B-Chat)

<a id="qwen-07"></a>

##### Qwen（2023）

预训练基础权重；适合蒸馏和音频对齐，聊天需指令微调。

- **权重规模**　HF 张量统计 1.84B。
- **评测数据**　当前版本的质量与速度数值待核实。
- **来源**　[代码](https://github.com/QwenLM/Qwen) · [模型卡](https://huggingface.co/Qwen/Qwen-1_8B)

[↑ 返回版本索引](#版本索引)　·　[全部专栏](../README.md)



