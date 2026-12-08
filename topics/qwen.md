# Qwen 系列语言主干

[返回首页](../README.md) · [适配候选](../BACKLOG.md)

区分 Base 和 Instruct，记录实际 checkpoint、量化、上下文、prefill/decode tok/s、首 token 和 KV 占用；多轮中文指令固定测试题。

| 项目 / 版本 | 功能及流式口径 | HF 张量统计 | 公开质量 / 速度 / 板型 | GitHub · Hugging Face | AXERA 状态及证据 |
|---|---|---:|---|---|---|
| **Qwen 1.5** | 2024；0.5B 中文轻量对话历史基线 | 619.6M | — | [代码](https://github.com/QwenLM/Qwen1.5) · [模型卡](https://huggingface.co/Qwen/Qwen1.5-0.5B-Chat) | ⚪ 待核实  |
| **Qwen2** | 2024；0.5B 对话基线 | 494.0M | — | [代码](https://github.com/QwenLM/Qwen2) · [模型卡](https://huggingface.co/Qwen/Qwen2-0.5B-Instruct) | ⚪ 待核实  |
| **Qwen2.5** | 0.5B；中文助手低内存基线 | 494.0M | 官方 GPTQ INT4 | [代码](https://github.com/QwenLM/Qwen2.5) · [模型卡](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen2.5-0.5B-Instruct-GPTQ-Int4) |
| **Qwen3** | 1.7B；现有助手语言质量基线 | 2.03B | 官方板端权重 | [代码](https://github.com/QwenLM/Qwen3) · [模型卡](https://huggingface.co/Qwen/Qwen3-1.7B) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3-1.7B) |
| **Qwen3.5** | 0.8B；按纯文本路径使用 | 873.4M | AX650；官方包注明 C128/P1152/CTX2047 | [代码](https://github.com/QwenLM/Qwen3.5) · [模型卡](https://huggingface.co/Qwen/Qwen3.5-0.8B) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3.5-0.8B-AX650-C128-P1152-CTX2047) |
| **Qwen3.8-27B** | 大模型质量参照；AX8860 已有官方包 | 27.78B | AX8860 SGLang | [代码](https://github.com/QwenLM/Qwen3.8) · [模型卡](https://huggingface.co/Qwen/Qwen3.8-27B) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3.8-27B-AX8860-SGLang) |
| **Qwen（2023）** | 预训练基础权重；适合蒸馏和音频对齐，聊天需指令微调 | 1.84B | — | [代码](https://github.com/QwenLM/Qwen) · [模型卡](https://huggingface.co/Qwen/Qwen-1_8B) | ⚪ 待核实  |
| **Qwen2.5 Base** | 预训练基础权重；适合蒸馏和音频对齐，聊天需指令微调 | 494.0M | — | [代码](https://github.com/QwenLM/Qwen2.5) · [模型卡](https://huggingface.co/Qwen/Qwen2.5-0.5B) | ⚪ 待核实  |
| **Qwen3 Base** | 预训练基础权重；适合蒸馏和音频对齐，聊天需指令微调 | 1.72B | — | [代码](https://github.com/QwenLM/Qwen3) · [模型卡](https://huggingface.co/Qwen/Qwen3-1.7B-Base) | ⚪ 待核实  |
| **Qwen3-0.6B** | 低容量中文助手基线 | 751.6M | 官方权重 | [代码](https://github.com/QwenLM/Qwen3) · [模型卡](https://huggingface.co/Qwen/Qwen3-0.6B) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen3-0.6B) |

HF 张量统计取对应仓库可读元数据；可能只计单个组件，完整系统还可能依赖声码器、tokenizer 等。— 表示本轮未核实独立入口或指标。板端数字来自行内 AX 文档，上游数字来自行内模型卡或工程。更多对照规则见[维护说明](../MAINTENANCE.md)。
