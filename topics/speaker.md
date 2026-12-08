# 声纹识别与说话人分离标注

[返回首页](../README.md) · [适配候选](../BACKLOG.md)

声纹验证报告 EER/minDCF 与 trials；多人分离标注另报 DER、collar、是否含重叠。记录 embedding 窗长、步长及阈值。

| 项目 / 版本 | 功能及流式口径 | HF 张量统计 | 公开质量 / 速度 / 板型 | GitHub · Hugging Face | AXERA 状态及证据 |
|---|---|---:|---|---|---|
| **ERes2NetV2 / 3D-Speaker** | 说话人验证 embedding，阈值需按场景标定 | — | AX650 单次推理 5.09 ms（模型卡） | [代码](https://github.com/modelscope/3D-Speaker) · — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/3D-Speaker.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/3D-Speaker) |
| **CAMPPlus** | 声纹 embedding；工程含跨话段聚类 | — | AX650 NPU1；每 0.75 s 取样，非推理延迟 | [代码](https://github.com/modelscope/3D-Speaker) · — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/asr-llm-tts-chain) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/models-for-asr-chain) |
| **ECAPA-TDNN** | 说话人验证，VoxCeleb 预训练 | — | 作者卡 VoxCeleb EER 0.80%（05-03-21 版） | [代码](https://github.com/speechbrain/speechbrain) · [模型卡](https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb) | ⚪ 待核实  |
| **pyannote.audio** | 多人会议分离标注；关注 DER | — | 官方包具体版本需复核 | [代码](https://github.com/pyannote/pyannote-audio) · [模型卡](https://huggingface.co/pyannote/speaker-diarization-3.1) | 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/pyannote-speaker-diarization.axera) |
| **Sortformer** | 多说话人分离标注；AX 包为 Nemotron-3，谱系线索 | 123.5M | 不同变体 | [代码](https://github.com/NVIDIA-NeMo/Speech) · [模型卡](https://huggingface.co/nvidia/diar_sortformer_4spk-v1) | 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Nemotron-3-Diarization.AXERA) |
| **WavLM speaker verification** | 预训练语音表示用于声纹验证；作精度基线 | — | — | [代码](https://github.com/microsoft/unilm) · [模型卡](https://huggingface.co/microsoft/wavlm-base-plus-sv) | ⚪ 待核实  |

HF 张量统计取对应仓库可读元数据；可能只计单个组件，完整系统还可能依赖声码器、tokenizer 等。— 表示本轮未核实独立入口或指标。板端数字来自行内 AX 文档，上游数字来自行内模型卡或工程。更多对照规则见[维护说明](../MAINTENANCE.md)。
