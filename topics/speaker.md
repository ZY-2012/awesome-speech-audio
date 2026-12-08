# 声纹识别与说话人分离标注

[首页](../README.md)　/　声纹与说话人　·　[适配队列](../BACKLOG.md)　·　[测试口径](../docs/benchmarking.md)

[版本索引](#版本索引) · [指标速览](#指标速览) · [参数与评测](#参数与评测)

> **本栏关注**　声纹验证 EER 与分离标注 DER。声纹验证报告 EER/minDCF 与 trials；多人分离标注另报 DER、collar、是否含重叠。记录 embedding 窗长、步长及阈值。

## 版本索引

6 个条目按可核实的时间倒序排列。点击日期查看出处，点击模型查看参数、质量和速度。权重建仓日期仅表示该仓的创建时间。

| 模型 / 工程 | 时间及依据 | 上游入口 | AXERA 适配 |
|---|---|---|---|
| [Sortformer](#speaker-05) | [2024-12-09](https://huggingface.co/nvidia/diar_sortformer_4spk-v1) · HF 权重建仓 | [代码](https://github.com/NVIDIA-NeMo/Speech) · [模型卡](https://huggingface.co/nvidia/diar_sortformer_4spk-v1) | 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Nemotron-3-Diarization.AXERA) |
| [ERes2NetV2 / 3D-Speaker](#speaker-01) | [2024-08](https://github.com/modelscope/3D-Speaker) · 版本发布 | [代码](https://github.com/modelscope/3D-Speaker) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/3D-Speaker.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/3D-Speaker) |
| [pyannote.audio](#speaker-04) | [2023-11-16](https://huggingface.co/pyannote/speaker-diarization-3.1) · HF 权重建仓 | [代码](https://github.com/pyannote/pyannote-audio) · [模型卡](https://huggingface.co/pyannote/speaker-diarization-3.1) | 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/pyannote-speaker-diarization.axera) |
| [CAMPPlus](#speaker-02) | [2023-08](https://github.com/modelscope/3D-Speaker) · 版本发布 | [代码](https://github.com/modelscope/3D-Speaker) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/asr-llm-tts-chain) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/models-for-asr-chain) |
| [ECAPA-TDNN](#speaker-03) | [2022-03-02](https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb) · HF 权重建仓 | [代码](https://github.com/speechbrain/speechbrain) · [模型卡](https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb) | ⚪ 待核实 |
| [WavLM speaker verification](#speaker-06) | [2022-03-02](https://huggingface.co/microsoft/wavlm-base-plus-sv) · HF 权重建仓 | [代码](https://github.com/microsoft/unilm) · [模型卡](https://huggingface.co/microsoft/wavlm-base-plus-sv) | ⚪ 待核实 |

## 指标速览

### 中文声纹验证

| 模型 | 参数 | VoxCeleb1-O EER ↓ | CNCeleb EER ↓ | 3D-Speaker EER ↓ |
|---|---:|---:|---:|---:|
| [ERes2NetV2](#speaker-01) | 17.8M | 0.61% | 6.14% | 6.52% |
| [CAM++](#speaker-02) | 7.2M | 0.65% | 6.78% | 7.75% |

两行来自 3D-Speaker 的同一张验证表。多人录音的分离标注使用 DER，详见下方 pyannote 与 Sortformer 条目。

## 参数与评测

HF 张量统计可能只覆盖一个组件。质量指标随数据集和版本变化；板端延迟受芯片、核数、缓存与输入长度影响。

<a id="speaker-05"></a>

### Sortformer

多说话人分离标注；AX 包为 Nemotron-3，谱系线索。

- **权重规模**　HF 张量统计 123.5M。
- **公开指标**　123M；4spk-v1 默认后处理，DIHARD3-Eval DER 16.28%，CH109 DER 6.27%。
- **部署与评测记录**　不同变体。
- **来源**　[代码](https://github.com/NVIDIA-NeMo/Speech) · [模型卡](https://huggingface.co/nvidia/diar_sortformer_4spk-v1) · 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Nemotron-3-Diarization.AXERA)

<a id="speaker-01"></a>

### ERes2NetV2 / 3D-Speaker

说话人验证 embedding，阈值需按场景标定。

- **公开指标**　17.8M；VoxCeleb1-O / CNCeleb / 3D-Speaker 的 EER 0.61% / 6.14% / 6.52%。
- **部署与评测记录**　AX650 单次推理 5.09 ms（模型卡）。
- **来源**　[代码](https://github.com/modelscope/3D-Speaker) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/3D-Speaker.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/3D-Speaker)

<a id="speaker-04"></a>

### pyannote.audio

多人会议分离标注；关注 DER。

- **公开指标**　speaker-diarization-3.1，Full 口径 DER：AMI headset mix 18.8%，DIHARD 3 21.7%，VoxConverse v0.3 11.3%。
- **部署与评测记录**　官方包具体版本需复核。
- **来源**　[代码](https://github.com/pyannote/pyannote-audio) · [模型卡](https://huggingface.co/pyannote/speaker-diarization-3.1) · 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/pyannote-speaker-diarization.axera)

<a id="speaker-02"></a>

### CAMPPlus

声纹 embedding；工程含跨话段聚类。

- **公开指标**　7.2M；VoxCeleb1-O / CNCeleb / 3D-Speaker 的 EER 0.65% / 6.78% / 7.75%。
- **部署与评测记录**　AX650 NPU1；每 0.75 s 取样，非推理延迟。
- **来源**　[代码](https://github.com/modelscope/3D-Speaker) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/asr-llm-tts-chain) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/models-for-asr-chain)

<a id="speaker-03"></a>

### ECAPA-TDNN

说话人验证，VoxCeleb 预训练。

- **公开指标**　SpeechBrain 权重，VoxCeleb1-test cleaned EER 0.80%。
- **部署与评测记录**　作者卡 VoxCeleb EER 0.80%（05-03-21 版）。
- **来源**　[代码](https://github.com/speechbrain/speechbrain) · [模型卡](https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb)

<a id="speaker-06"></a>

### WavLM speaker verification

预训练语音表示用于声纹验证；作精度基线。

- **评测数据**　当前版本的质量与速度数值待核实。
- **来源**　[代码](https://github.com/microsoft/unilm) · [模型卡](https://huggingface.co/microsoft/wavlm-base-plus-sv)

[↑ 返回版本索引](#版本索引)　·　[全部专栏](../README.md)
