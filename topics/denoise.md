# 音频降噪与增强

[返回首页](../README.md) · [适配候选](../BACKLOG.md)

以相同噪声、输入 SNR 与采样率比较 DNSMOS、STOI、PESQ；另测帧长、lookahead、CPU 前后处理和完整链路 RTF。

| 项目 / 版本 | 功能及流式口径 | HF 张量统计 | 公开质量 / 速度 / 板型 | GitHub · Hugging Face | AXERA 状态及证据 |
|---|---|---:|---|---|---|
| **GTCRN** | 低复杂度因果时频增强 | — | AX650N | [代码](https://github.com/Xiaobin-Rong/gtcrn) · — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/gtcrn.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/gtcrn.axera) |
| **H-GTCRN** | 多通道增强；分开计 CPU 空间处理与 NPU 推理 | — | AX650；10 s 样例端到端约 3.6 s | [代码](https://github.com/Max1Wz/H-GTCRN) · — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/H-GTCRN.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/H-GTCRN.AXERA) |
| **Lightweight Speech Denoising** | 轻量实时降噪，适合多芯片回归 | — | AX620Q、AX630C、AX650 已验证 | [代码](https://github.com/AXERA-TECH/Lightweight-Speech-Denoising.axera) · — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Lightweight-Speech-Denoising.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/Lightweight-Speech-Denoising.axera) |
| **DeepFilterNet** | 全带宽实时深度滤波；带流式客户端 | — | — | [代码](https://github.com/Rikorose/DeepFilterNet) · — | ⚪ 待核实  |
| **FullSubNet** | 全频带/子频带融合；语音质量基线 | — | — | [代码](https://github.com/Audio-WestlakeU/FullSubNet) · — | ⚪ 待核实  |
| **DNS Challenge** | 数据、测试集及 DNSMOS 评测入口 | — | — | [代码](https://github.com/microsoft/DNS-Challenge) · — | ⚪ 待核实  |
| **FastEnhancer** | 流式降噪；分别核对采样率、模型加载和端到端耗时 | — | AX650 C++ / Python 对照见模型卡 | [代码](https://github.com/aask1357/fastenhancer) · — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/fastenhancer.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/fastenhancer.axera) |

HF 张量统计取对应仓库可读元数据；可能只计单个组件，完整系统还可能依赖声码器、tokenizer 等。— 表示本轮未核实独立入口或指标。板端数字来自行内 AX 文档，上游数字来自行内模型卡或工程。更多对照规则见[维护说明](../MAINTENANCE.md)。
