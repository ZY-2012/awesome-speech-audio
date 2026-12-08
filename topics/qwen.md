## 🧠 Qwen 语言主干 Qwen Language Backbone

> 中文任务表现、TTFT、decode tok/s 与内存。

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

[首页](../README.md)　/　Qwen 语言主干　·　[适配队列](../BACKLOG.md)　·　[测试口径](../docs/benchmarking.md)

[版本索引](#版本索引) · [指标速览](#指标速览) · [参数与评测](#参数与评测)

> **本栏关注**　中文能力、首 token、解码速度与板端内存。区分 Base 和 Instruct，记录实际 checkpoint、量化、上下文、prefill/decode tok/s、首 token 和 KV 占用；多轮中文指令固定测试题。

#### 版本索引

10 个条目按可核实的时间倒序排列。点击日期查看出处，点击模型查看参数、质量和速度。权重建仓日期仅表示该仓的创建时间。

| 模型 / 工程 | 时间及依据 | 上游入口 | AXERA 适配 |
|---|---|---|---|
| [Qwen3.8-27B](#qwen-06) | [2026-08-05](https://huggingface.co/Qwen/Qwen3.8-27B) · HF 权重建仓 | [代码](https://github.com/QwenLM/Qwen3.8) · [模型卡](https://huggingface.co/Qwen/Qwen3.8-27B) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3.8-27B-AX8860-SGLang) |
| [Qwen3.5](#qwen-05) | [2026-02-28](https://huggingface.co/Qwen/Qwen3.5-0.8B) · HF 权重建仓 | [代码](https://github.com/QwenLM/Qwen3.5) · [模型卡](https://huggingface.co/Qwen/Qwen3.5-0.8B) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3.5-0.8B-AX650-C128-P1152-CTX2047) |
| [Qwen3](#qwen-04) | [2025-04-29](https://github.com/QwenLM/Qwen3) · 版本发布 | [代码](https://github.com/QwenLM/Qwen3) · [模型卡](https://huggingface.co/Qwen/Qwen3-1.7B) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3-1.7B) |
| [Qwen3 Base](#qwen-09) | [2025-04-29](https://github.com/QwenLM/Qwen3) · 版本发布 | [代码](https://github.com/QwenLM/Qwen3) · [模型卡](https://huggingface.co/Qwen/Qwen3-1.7B-Base) | ⚪ 待核实 |
| [Qwen3-0.6B](#qwen-10) | [2025-04-29](https://github.com/QwenLM/Qwen3) · 版本发布 | [代码](https://github.com/QwenLM/Qwen3) · [模型卡](https://huggingface.co/Qwen/Qwen3-0.6B) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3-0.6B) |
| [Qwen2.5](#qwen-03) | [2024-09-19](https://github.com/QwenLM/Qwen2.5) · 版本发布 | [代码](https://github.com/QwenLM/Qwen2.5) · [模型卡](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen2.5-0.5B-Instruct-GPTQ-Int4) |
| [Qwen2.5 Base](#qwen-08) | [2024-09-19](https://github.com/QwenLM/Qwen2.5) · 版本发布 | [代码](https://github.com/QwenLM/Qwen2.5) · [模型卡](https://huggingface.co/Qwen/Qwen2.5-0.5B) | ⚪ 待核实 |
| [Qwen2](#qwen-02) | [2024-06-06](https://github.com/QwenLM/Qwen2) · 版本发布 | [代码](https://github.com/QwenLM/Qwen2) · [模型卡](https://huggingface.co/Qwen/Qwen2-0.5B-Instruct) | ⚪ 待核实 |
| [Qwen 1.5](#qwen-01) | [2024-02-05](https://github.com/QwenLM/Qwen1.5) · 版本发布 | [代码](https://github.com/QwenLM/Qwen1.5) · [模型卡](https://huggingface.co/Qwen/Qwen1.5-0.5B-Chat) | ⚪ 待核实 |
| [Qwen（2023）](#qwen-07) | [2023-11-30](https://huggingface.co/Qwen/Qwen-1_8B) · HF 权重建仓 | [代码](https://github.com/QwenLM/Qwen) · [模型卡](https://huggingface.co/Qwen/Qwen-1_8B) | ⚪ 待核实 |

#### 指标速览

##### AX650 文本解码

| 检查点 | 精度 | 解码速度 ↑ | CMM |
|---|---|---:|---:|
| [Qwen2.5-0.5B-Instruct](#qwen-03) | W8A16 / W4A16 | 28 / 44 tok/s | — |
| [Qwen3-0.6B](#qwen-10) | W8A16 | 16.90 tok/s | 1.3 GiB |
| [Qwen3-1.7B](#qwen-04) | W8A16 | 8.6 tok/s | 2.4 GiB |

各部署包分别测量，解码速度与首 token 延迟分开记录。

#### 参数与评测

HF 张量统计可能只覆盖一个组件。质量指标随数据集和版本变化；板端延迟受芯片、核数、缓存与输入长度影响。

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


</details>
