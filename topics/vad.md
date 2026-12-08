# 语音活动检测

[返回首页](../README.md) · [适配候选](../BACKLOG.md)

比较漏检、误报、截断句首比例和尾点延迟；固定帧长、采样率、阈值和尾静音，同一测试集做噪声分层。

| 项目 / 版本 | 功能及流式口径 | HF 张量统计 | 公开质量 / 速度 / 板型 | GitHub · Hugging Face | AXERA 状态及证据 |
|---|---|---:|---|---|---|
| **TEN VAD** | 帧级轻量语音活动检测；核对起止点和误切 | — | AX650 SDK 可复用 | [代码](https://github.com/TEN-framework/ten-vad) · — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/ten-vad.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/ten-vad) |
| **Silero VAD** | 轻量神经 VAD；关注窗口与状态复用 | — | 见 AXERA 权重 | [代码](https://github.com/snakers4/silero-vad) · — | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/SileroVAD) |
| **FSMN-VAD** | 板端包附带 10 s FSMN-VAD 模块；中文端点检测；流式状态缓存与尾静音可配置 | — | — | [代码](https://github.com/modelscope/FunASR) · [模型卡](https://huggingface.co/funasr/fsmn-vad) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/FireRedASR-AED) |
| **MarbleNet** | 多语种帧级 VAD；TDNN 系列 | — | — | [代码](https://github.com/NVIDIA-NeMo/Speech) · [模型卡](https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0) | ⚪ 待核实  |
| **FireRedVAD** | 帧级 VAD；适合评估中文长静音、短停顿与噪声误触发 | — | — | [代码](https://github.com/FireRedTeam/FireRedVAD) · [模型卡](https://huggingface.co/FireRedTeam/FireRedVAD) | ⚪ 待核实  |

HF 张量统计取对应仓库可读元数据；可能只计单个组件，完整系统还可能依赖声码器、tokenizer 等。— 表示本轮未核实独立入口或指标。板端数字来自行内 AX 文档，上游数字来自行内模型卡或工程。更多对照规则见[维护说明](../MAINTENANCE.md)。
