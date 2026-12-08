# 语音对话助手

[返回首页](../README.md) · [适配候选](../BACKLOG.md)

先用同一组中文音频测回答正确率、纠正后的三轮记忆。再固定同一 TTS，测停说至首文本、首 PCM 和打断恢复时间。区分端到端、两级和三级级联。

| 项目 / 版本 | 功能及流式口径 | HF 张量统计 | 公开质量 / 速度 / 板型 | GitHub · Hugging Face | AXERA 状态及证据 |
|---|---|---:|---|---|---|
| **AX Audio SDK（级联）** | TEN-VAD、SenseVoice、Qwen3-1.7B、Hojo；C++ 常驻 | — | AX650；按 README 区分 NPU1/2 | [代码](https://github.com/AXERA-TECH/asr-llm-tts-chain) · — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/asr-llm-tts-chain) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/models-for-asr-chain) |
| **AX8850 M.2 助手** | 主机 + M.2 加速，适合 AX8850 对照 | — | AX8850 | [代码](https://github.com/AXERA-TECH/asr-llm-tts-m.2-AX8850) · — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/asr-llm-tts-m.2-AX8850) |
| **Qwen2.5-Omni-3B** | Thinker/Talker；支持纯文本回答后外接 TTS | 5.54B | 3B 指主干 | [代码](https://github.com/QwenLM/Qwen2.5-Omni) · [模型卡](https://huggingface.co/Qwen/Qwen2.5-Omni-3B) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Qwen2.5-Omni-3B.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/Qwen2.5-Omni-3B) |
| **LFM3-Omni-2B** | 2.17B 总量；语音直接问答，文本输出可外接 TTS | 2.17B | 中文多轮与首播待板测 | — · [模型卡](https://huggingface.co/LiquidAI/LFM3-Omni-2B) | ⚪ 待核实  |
| **Eureka-Audio-Instruct** | Qwen3-1.7B + Whisper 编码器；完整权重约 2.54B | 2.54B | 论文 MMAR 56.20；非中文多轮评分 | [代码](https://github.com/Alittleegg/Eureka-Audio) · [模型卡](https://huggingface.co/cslys1999/Eureka-Audio-Instruct) | ⚪ 待核实  |
| **Audio-Interaction** | 每 0.4 s 音频块决策，流式输入并输出文本 | 3.40B | 块长不等于首响 | [代码](https://github.com/xzf-thu/Audio-Interaction) · [模型卡](https://huggingface.co/zhifeixie/AudioInteraction) | ⚪ 待核实  |
| **LLaMA-Omni 2 Bilingual** | 中英双语，1.5B 指语言主干；研究权重 | 3.08B | — | [代码](https://github.com/ictnlp/LLaMA-Omni2) · [模型卡](https://huggingface.co/ICTNLP/LLaMA-Omni2-1.5B-Bilingual) | ⚪ 待核实  |
| **MiniMind-O** | 轻量语音交互；对照短问答与多轮记忆 | — | 用户已有板端经验；官方状态单独核验 | [代码](https://github.com/jingyaogong/minimind-o) · — | 🔵 社区/个人  |
| **Haru-4B** | 用户已有移植工作；4B 级全双工参照 | 5.27B | [个人适配记录](https://github.com/ZY-2012/Large-Model-Adaptation/tree/main/examples/haru) | [代码](https://github.com/higurashi-ai/Haru) · [模型卡](https://huggingface.co/higurashi-ai/Haru-4B) | 🔵 社区/个人  |
| **Rush-0.8B** | 轻量语音交互研究；中文开放问答需区分 checkpoint | — | — | [代码](https://github.com/Shiyao-Huang/rush) · [模型卡](https://huggingface.co/swmt/Rush-0.8B) | ⚪ 待核实  |
| **EdgeIn-v1** | 中英语音指令、文本回答；约 2.03B 全量 | 2.03B | 复杂口述推理待测 | — · [模型卡](https://huggingface.co/chenjz24/EdgeIn-v1) | ⚪ 待核实  |

HF 张量统计取对应仓库可读元数据；可能只计单个组件，完整系统还可能依赖声码器、tokenizer 等。— 表示本轮未核实独立入口或指标。板端数字来自行内 AX 文档，上游数字来自行内模型卡或工程。更多对照规则见[维护说明](../MAINTENANCE.md)。
