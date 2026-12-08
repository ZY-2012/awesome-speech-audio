# 音频超分与带宽扩展

[返回首页](../README.md) · [适配候选](../BACKLOG.md)

按 8→48 kHz、16→48 kHz 分开。比较 LSD、高频伪影、块边界、长音频 RTF 与实际首块；区分真增量和分窗 overlap-add。

| 项目 / 版本 | 功能及流式口径 | HF 张量统计 | 公开质量 / 速度 / 板型 | GitHub · Hugging Face | AXERA 状态及证据 |
|---|---|---:|---|---|---|
| **LavaSR** | 8–48 kHz 输入 → 48 kHz；含降噪 | — | AX650 NPU3 C++ 全链路 RTF 0.061 | [代码](https://github.com/ysharma3501/LavaSR) · [模型卡](https://huggingface.co/YatharthS/LavaSR) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/LavaSR.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/LavaSR.AXERA) |
| **FlowHigh** | 8/16 kHz → 48 kHz 语音带宽扩展 | — | AX650 NPU3 Python RTF 0.24（20–60 s） | [代码](https://github.com/jjunak-yun/FLowHigh_code) · — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/FlowHigh.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/FlowHigh.AXERA) |
| **AudioSR** | 扩散式超分至 48 kHz；离线质量对照 | — | AX650 NPU3，5.12 s、DDIM-10；完整链路与 PyTorch 相似度 0.9917 | [代码](https://github.com/haoheliu/versatile_audio_super_resolution) · — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/AudioSR.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/AudioSR.AXERA) |
| **NU-Wave 2** | 多输入采样率带宽扩展，扩散声码 | — | — | [代码](https://github.com/maum-ai/nuwave2) · — | ⚪ 待核实  |
| **UniverSR** | 语音与通用音频分别提供权重，关注量化后高频 | — | [社区 AX 权重](https://huggingface.co/HY-2012/UniverSR.AXERA) | [代码](https://github.com/woongzip1/UniverSR) · [模型卡](https://huggingface.co/woongzip1/universr-speech) | 🔵 社区/个人  |
| **FastWave** | 6–48 kHz → 48 kHz；多步生成 | — | AX650 C++ 4 步 RTF 5.51、8 步 10.97；[社区权重及实测](https://huggingface.co/HY-2012/FastWave.AXERA) | [代码](https://github.com/Nikait/FastWave) · — | 🔵 社区/个人  |

HF 张量统计取对应仓库可读元数据；可能只计单个组件，完整系统还可能依赖声码器、tokenizer 等。— 表示本轮未核实独立入口或指标。板端数字来自行内 AX 文档，上游数字来自行内模型卡或工程。更多对照规则见[维护说明](../MAINTENANCE.md)。
