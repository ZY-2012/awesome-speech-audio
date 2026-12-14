<!-- FILE: topics/speaker.md -->
## 声纹与说话人标注 Speaker Recognition & Diarization

> EER/minDCF、DER、实时性与模型规模。


[首页](../README.md) · [适配队列](../BACKLOG.md) · [测试口径](../docs/maintenance.md) · [上一类：语音活动检测](vad.md) · [下一类：Qwen 语言主干](qwen.md)

模型名称链接直达上游 GitHub 工程或对应 Hugging Face 模型卡；「详情」为本站参数与评测，AXERA 链接为板端适配证据。

### 已适配区

[ERes2NetV2 / 3D-Speaker](https://github.com/modelscope/3D-Speaker) 🟢 · [CAMPPlus](https://github.com/modelscope/3D-Speaker) 🟢 · [Sortformer](https://github.com/NVIDIA-NeMo/Speech) 🟡 · [pyannote.audio](https://github.com/pyannote/pyannote-audio) 🟡 · [Nemotron-3-Diarization](https://github.com/NVIDIA/NeMo-Speech.cpp) 🟢 · [ERes2Net-base](https://github.com/modelscope/3D-Speaker) 🟡

> 既有标记沿用历史证据；2026-12-14 新证据见完整表和检索日志。

### 待关注候选区

- **[pyannote community-1](https://huggingface.co/pyannote/speaker-diarization-community-1)**：离线分离标注；区别3.1，权重需授权访问。
- **[SEED](https://github.com/kaistmm/seed-pytorch)**：扩散声纹嵌入增强；研究对照。

- **[WeSpeaker / ResNet34-LM](https://github.com/wenet-e2e/wespeaker)**：HF 为 pyannote 集成检查点。
- **[VoxCeleb trainer](https://github.com/clovaai/voxceleb_trainer)**：训练框架；不等同单一模型。
- **[VoiceprintRecognition-Pytorch](https://github.com/yeyupiaoling/VoiceprintRecognition-Pytorch)**：适配前拆分具体网络。
- **[SSLSV](https://github.com/theolepage/sslsv)**：研究对照。
- **[Diart](https://github.com/juanmc2005/diart)**：流式管线；非单网络。

### 完整收录表

| 模型/工程 | 发布时间 | GitHub | HuggingFace | 参数量 | 精度/指标 | 速度 | 语言 | AXERA 状态 |
|---|---|---|---|---|---|---|---|---|
| [ERes2NetV2 / 3D-Speaker](https://github.com/modelscope/3D-Speaker)<br>[详情](#speaker-01)<br><sub>说话人验证 embedding，阈值需按场景标定。 · 来源：modelscope/3D-Speaker</sub> | [2024-08](https://github.com/modelscope/3D-Speaker) · 版本发布 | [代码](https://github.com/modelscope/3D-Speaker) | — | — | 17.8M；VoxCeleb1-O / CNCeleb / 3D-Speaker 的 EER 0.61% / 6.14% / 6.52%。 | AX650 单次推理 5.09 ms（模型卡）。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/3D-Speaker.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/3D-Speaker) |
| [CAMPPlus](https://github.com/modelscope/3D-Speaker)<br>[详情](#speaker-02)<br><sub>声纹 embedding；工程含跨话段聚类。 · 来源：modelscope/3D-Speaker</sub> | [2023-08](https://github.com/modelscope/3D-Speaker) · 版本发布 | [代码](https://github.com/modelscope/3D-Speaker) | — | 7.2M（上游） | VoxCeleb1-O / CNCeleb / 3D-Speaker 的 EER 0.65% / 6.78% / 7.75%；AX C++ 对 ONNX cosine 0.9941 / 0.9927（93 chunks） | AX650 NPU1；每 0.75 s 取样，非推理延迟；新包 AX650N NPU3 / AX8860 NPU4 单次 NPU 2.559 / 0.990 ms，C++ 端到端均 28.2 ms/chunk | 中 / 英（声纹权重） | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/asr-llm-tts-chain) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/models-for-asr-chain) · [AX 代码](https://github.com/AXERA-TECH/campplus.AXERA) · [AX 新权重/说明](https://huggingface.co/AXERA-TECH/campplus.AXERA) |
| **[Nemotron-3-Diarization](https://github.com/NVIDIA/NeMo-Speech.cpp)**<br><sub>最多8人，流式/离线；独立于4spk-v1<br>来源：NVIDIA/NeMo-Speech.cpp / nvidia/Nemotron-3-Diarization</sub> | 2026-09-23 · 发布 | [代码](https://github.com/NVIDIA/NeMo-Speech.cpp) | [模型卡](https://huggingface.co/nvidia/Nemotron-3-Diarization) | — | AX650N AMI两场低延迟DER 29.08% | AX650N NPU3 C++ RTF 0.179（低延迟）；0.0066（offline） | 中/英（AX包标签） | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Nemotron-3-Diarization.AXERA) |
| [Sortformer](https://github.com/NVIDIA-NeMo/Speech)<br>[详情](#speaker-05)<br><sub>多说话人分离标注；AX 包为 Nemotron-3，谱系线索 · 来源：NVIDIA-NeMo/Speech</sub> | [2024-12-09](https://huggingface.co/nvidia/diar_sortformer_4spk-v1) · HF 权重建仓 | [代码](https://github.com/NVIDIA-NeMo/Speech) | [模型卡](https://huggingface.co/nvidia/diar_sortformer_4spk-v1) | HF 张量统计 123.5M。 | 123M；4spk-v1 默认后处理，DIHARD3-Eval DER 16.28%，CH109 DER 6.27%。 | 不同变体。 | — | 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Nemotron-3-Diarization.AXERA) |
| [pyannote.audio](https://github.com/pyannote/pyannote-audio)<br>[详情](#speaker-04)<br><sub>多人会议分离标注；关注 DER。 · 来源：pyannote/pyannote-audio</sub> | [2023-11-16](https://huggingface.co/pyannote/speaker-diarization-3.1) · HF 权重建仓 | [代码](https://github.com/pyannote/pyannote-audio) | [模型卡](https://huggingface.co/pyannote/speaker-diarization-3.1) | — | speaker-diarization-3.1，Full 口径 DER：AMI headset mix 18.8%，DIHARD 3 21.7%，VoxConverse v0.3 11.3%。 | 官方包具体版本需复核。 | — | 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/pyannote-speaker-diarization.axera) |
| [ERes2Net-base](https://github.com/modelscope/3D-Speaker)<br>[详情](#speaker-classic-eres2net)<br><sub>局部与全局特征融合声纹模型 · 来源：modelscope/3D-Speaker</sub> | [2023-11](https://github.com/modelscope/3D-Speaker) · README 中文 Base 权重发布 | [代码](https://github.com/modelscope/3D-Speaker) | — | 6.61M | VoxCeleb1-O/CNCeleb/3D-Speaker EER 0.84%/6.69%/7.21% | — | 中/英（评测集） | 🟡 同系列已有适配 [V2 官方工程](https://github.com/AXERA-TECH/3D-Speaker.axera) |
| [ECAPA-TDNN](https://github.com/speechbrain/speechbrain)<br>[详情](#speaker-03)<br><sub>说话人验证，VoxCeleb 预训练。 · 来源：speechbrain/speechbrain</sub> | [2022-03-02](https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb) · HF 权重建仓 | [代码](https://github.com/speechbrain/speechbrain) | [模型卡](https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb) | — | SpeechBrain 权重，VoxCeleb1-test cleaned EER 0.80%。 | 作者卡 VoxCeleb EER 0.80%（05-03-21 版）。 | — | ⚪ 待核实 |
| [WavLM speaker verification](https://github.com/microsoft/unilm)<br>[详情](#speaker-06)<br><sub>预训练语音表示用于声纹验证；作精度基线。 · 来源：microsoft/unilm</sub> | [2022-03-02](https://huggingface.co/microsoft/wavlm-base-plus-sv) · HF 权重建仓 | [代码](https://github.com/microsoft/unilm) | [模型卡](https://huggingface.co/microsoft/wavlm-base-plus-sv) | — | — | — | — | ⚪ 待核实 |
| **[WeSpeaker / ResNet34-LM](https://github.com/wenet-e2e/wespeaker)**<br><sub>声纹嵌入训练与验证 · HF 为 pyannote 集成检查点<br>来源：wenet-e2e/wespeaker / pyannote/wespeaker-voxceleb-resnet34-LM</sub> | 2023-11-13 · HF 建仓 | [代码](https://github.com/wenet-e2e/wespeaker) | [模型卡](https://huggingface.co/pyannote/wespeaker-voxceleb-resnet34-LM) | — | — | — | 语音 | ⚪ 待核实 |
| **[VoxCeleb trainer](https://github.com/clovaai/voxceleb_trainer)**<br><sub>度量学习与声纹训练基线 · 训练框架；不等同单一模型<br>来源：clovaai/voxceleb_trainer</sub> | 2020 · 论文 | [代码](https://github.com/clovaai/voxceleb_trainer) | — | — | — | — | 语音 | ⚪ 待核实 |
| **[VoiceprintRecognition-Pytorch](https://github.com/yeyupiaoling/VoiceprintRecognition-Pytorch)**<br><sub>声纹训练和推理工程 · 适配前拆分具体网络<br>来源：yeyupiaoling/VoiceprintRecognition-Pytorch</sub> | 2024-10-12 · v1.1 | [代码](https://github.com/yeyupiaoling/VoiceprintRecognition-Pytorch) | — | 随模型 | — | — | 中文数据可选 | ⚪ 待核实 |
| **[SSLSV](https://github.com/theolepage/sslsv)**<br><sub>自监督说话人验证训练 · 研究对照<br>来源：theolepage/sslsv</sub> | 2025-06 · v2.0 | [代码](https://github.com/theolepage/sslsv) | — | 随模型 | — | — | 语音 | ⚪ 待核实 |
| **[Diart](https://github.com/juanmc2005/diart)**<br><sub>低延迟在线说话人标注 · 流式管线；非单网络<br>来源：juanmc2005/diart</sub> | 2021 · 论文 | [代码](https://github.com/juanmc2005/diart) | — | — | — | — | 语音 | ⚪ 待核实 |
| **[pyannote community-1](https://huggingface.co/pyannote/speaker-diarization-community-1)**<br><sub>离线分离标注；区别3.1，权重需授权访问<br>来源：pyannote/pyannote-audio / pyannote/speaker-diarization-community-1</sub> | 2025-09 · 模型卡评测版本 | [代码](https://github.com/pyannote/pyannote-audio) | [模型卡](https://huggingface.co/pyannote/speaker-diarization-community-1) | — | CALLHOME DER 26.7%；VoxConverse v0.3 11.2% | — | 语音 | ⚪ 待核实 |
| **[SEED](https://github.com/kaistmm/seed-pytorch)**<br><sub>扩散声纹嵌入增强；研究对照<br>来源：kaistmm/seed-pytorch</sub> | 2025-05 · 预印本 | [代码](https://github.com/kaistmm/seed-pytorch) | — | — | 环境失配评测作者报告识别准确度较基线最高改善19.6% | — | 语音 | ⚪ 待核实 |
| [Res2Net（3D-Speaker）](https://github.com/modelscope/3D-Speaker)<br>[详情](#speaker-classic-res2net)<br><sub>多尺度卷积声纹 embedding · 来源：modelscope/3D-Speaker</sub> | [2024-01](https://github.com/modelscope/3D-Speaker) · README 训练推理 recipe 发布 | [代码](https://github.com/modelscope/3D-Speaker) | — | 4.03M | VoxCeleb1-O/CNCeleb/3D-Speaker EER 1.56%/7.96%/8.03% | — | 中/英（评测集） | ⚪ 待核实 |
| [EEND](https://github.com/hitachi-speech/EEND)<br>[详情](#speaker-classic-eend)<br><sub>端到端说话人标注，支持重叠语音 · 来源：hitachi-speech/EEND</sub> | [2019](https://github.com/hitachi-speech/EEND) · README Interspeech / ASRU 2019 | [代码](https://github.com/hitachi-speech/EEND) | — | — | — | — | 语音 | ⚪ 待核实 |

**状态图例：** 🟢 ![官方工程](https://img.shields.io/badge/AXERA-官方-brightgreen) · 🟡 ![同系列](https://img.shields.io/badge/AXERA-同系列-yellow) · 🔵 ![社区](https://img.shields.io/badge/AXERA-社区-blue) · ⚪ ![待核实](https://img.shields.io/badge/AXERA-待核实-lightgrey)

> “—”表示来源未披露或尚未核实；历史数据沿用已有来源，不与本轮重新核验混同。指标列保留原始口径（可能包含多项数据）。

<details>
<summary>选型建议</summary>

- **中文轻量流式：** 端侧优先 CAM++、ERes2NetV2、WeSpeaker 轻量权重。
- **通用离线：** VoxCeleb trainer 和 VoiceprintRecognition 用于离线验证。
- **研究对比：** SSLSV、Diart 用作自监督和在线说话人标注研究。

</details>

<details>
<summary>补充说明与收录口径</summary>

- 2019 年至今；工程与模型分别计数，同一模型不同部署实现明确标明。旧条目指标和锚点保留于下方历史资料，模型名称改为直达上游。
- 第 2 轮每类新增 5 条。全部候选 GitHub README 已读取，HF 有可用对应卡则附；不以其他任务权重代替当前模型权重。
- 数据不可横向直接比较，速度需记录芯片、精度、输入范围；具体见[维护协议](../CONTRIBUTING.md)及[本轮检索日志](../docs/search-log-round2.md)。
- [待人工核实清单](../docs/manual-review-round2.md)

</details>

### 历史版本、指标与参数评测

[首页](../README.md)　/　声纹与说话人　·　[适配队列](../BACKLOG.md)　·　[测试口径](../docs/benchmarking.md)

[版本索引](#版本索引) · [指标速览](#指标速览) · [参数与评测](#参数与评测)

> **本栏关注**　声纹验证 EER 与分离标注 DER。声纹验证报告 EER/minDCF 与 trials；多人分离标注另报 DER、collar、是否含重叠。记录 embedding 窗长、步长及阈值。

#### 版本索引

版本索引按可核实时间记录（历史补录可能在后）。点击日期查看出处，点击模型名称进入上游工程或模型卡；点击「详情」查看本站参数、质量和速度。权重建仓日期仅表示该仓的创建时间。

| 模型 / 工程 | 时间及依据 | 上游入口 | AXERA 适配 |
|---|---|---|---|
| [Sortformer](https://github.com/NVIDIA-NeMo/Speech) · [详情](#speaker-05) | [2024-12-09](https://huggingface.co/nvidia/diar_sortformer_4spk-v1) · HF 权重建仓 | [代码](https://github.com/NVIDIA-NeMo/Speech) · [模型卡](https://huggingface.co/nvidia/diar_sortformer_4spk-v1) | 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Nemotron-3-Diarization.AXERA) |
| [ERes2NetV2 / 3D-Speaker](https://github.com/modelscope/3D-Speaker) · [详情](#speaker-01) | [2024-08](https://github.com/modelscope/3D-Speaker) · 版本发布 | [代码](https://github.com/modelscope/3D-Speaker) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/3D-Speaker.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/3D-Speaker) |
| [pyannote.audio](https://github.com/pyannote/pyannote-audio) · [详情](#speaker-04) | [2023-11-16](https://huggingface.co/pyannote/speaker-diarization-3.1) · HF 权重建仓 | [代码](https://github.com/pyannote/pyannote-audio) · [模型卡](https://huggingface.co/pyannote/speaker-diarization-3.1) | 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/pyannote-speaker-diarization.axera) |
| [CAMPPlus](https://github.com/modelscope/3D-Speaker) · [详情](#speaker-02) | [2023-08](https://github.com/modelscope/3D-Speaker) · 版本发布 | [代码](https://github.com/modelscope/3D-Speaker) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/asr-llm-tts-chain) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/models-for-asr-chain) · [AX 代码](https://github.com/AXERA-TECH/campplus.AXERA) · [AX 新权重/说明](https://huggingface.co/AXERA-TECH/campplus.AXERA) |
| [ECAPA-TDNN](https://github.com/speechbrain/speechbrain) · [详情](#speaker-03) | [2022-03-02](https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb) · HF 权重建仓 | [代码](https://github.com/speechbrain/speechbrain) · [模型卡](https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb) | ⚪ 待核实 |
| [WavLM speaker verification](https://github.com/microsoft/unilm) · [详情](#speaker-06) | [2022-03-02](https://huggingface.co/microsoft/wavlm-base-plus-sv) · HF 权重建仓 | [代码](https://github.com/microsoft/unilm) · [模型卡](https://huggingface.co/microsoft/wavlm-base-plus-sv) | ⚪ 待核实 |
| [Res2Net（3D-Speaker）](https://github.com/modelscope/3D-Speaker) · [详情](#speaker-classic-res2net) | [2024-01](https://github.com/modelscope/3D-Speaker) · README 训练推理 recipe 发布 | [代码](https://github.com/modelscope/3D-Speaker) | ⚪ 待核实 |
| [ERes2Net-base](https://github.com/modelscope/3D-Speaker) · [详情](#speaker-classic-eres2net) | [2023-11](https://github.com/modelscope/3D-Speaker) · README 中文 Base 权重发布 | [代码](https://github.com/modelscope/3D-Speaker) | 🟡 同系列已有适配 [V2 官方工程](https://github.com/AXERA-TECH/3D-Speaker.axera) |
| [EEND](https://github.com/hitachi-speech/EEND) · [详情](#speaker-classic-eend) | [2019](https://github.com/hitachi-speech/EEND) · README Interspeech / ASRU 2019 | [代码](https://github.com/hitachi-speech/EEND) | ⚪ 待核实 |

#### 指标速览

##### 中文声纹验证

| 模型 | 参数 | VoxCeleb1-O EER ↓ | CNCeleb EER ↓ | 3D-Speaker EER ↓ |
|---|---:|---:|---:|---:|
| [ERes2NetV2](https://github.com/modelscope/3D-Speaker) | 17.8M | 0.61% | 6.14% | 6.52% |
| [CAM++](https://github.com/modelscope/3D-Speaker) | 7.2M | 0.65% | 6.78% | 7.75% |

两行来自 3D-Speaker 的同一张验证表。多人录音的分离标注使用 DER，详见下方 pyannote 与 Sortformer 条目。

#### 参数与评测

HF 张量统计可能只覆盖一个组件。质量指标随数据集和版本变化；板端延迟受芯片、核数、缓存与输入长度影响。

<a id="speaker-05"></a>

##### Sortformer

多说话人分离标注；AX 包为 Nemotron-3，谱系线索。

- **权重规模**　HF 张量统计 123.5M。
- **公开指标**　123M；4spk-v1 默认后处理，DIHARD3-Eval DER 16.28%，CH109 DER 6.27%。
- **部署与评测记录**　不同变体。
- **来源**　[代码](https://github.com/NVIDIA-NeMo/Speech) · [模型卡](https://huggingface.co/nvidia/diar_sortformer_4spk-v1) · 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/Nemotron-3-Diarization.AXERA)

<a id="speaker-01"></a>

##### ERes2NetV2 / 3D-Speaker

说话人验证 embedding，阈值需按场景标定。

- **公开指标**　17.8M；VoxCeleb1-O / CNCeleb / 3D-Speaker 的 EER 0.61% / 6.14% / 6.52%。
- **部署与评测记录**　AX650 单次推理 5.09 ms（模型卡）。
- **来源**　[代码](https://github.com/modelscope/3D-Speaker) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/3D-Speaker.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/3D-Speaker)

<a id="speaker-04"></a>

##### pyannote.audio

多人会议分离标注；关注 DER。

- **公开指标**　speaker-diarization-3.1，Full 口径 DER：AMI headset mix 18.8%，DIHARD 3 21.7%，VoxConverse v0.3 11.3%。
- **部署与评测记录**　官方包具体版本需复核。
- **来源**　[代码](https://github.com/pyannote/pyannote-audio) · [模型卡](https://huggingface.co/pyannote/speaker-diarization-3.1) · 🟡 系列已有 [AX 权重/说明](https://huggingface.co/AXERA-TECH/pyannote-speaker-diarization.axera)

<a id="speaker-02"></a>

##### CAMPPlus

声纹 embedding；工程含跨话段聚类。

- **公开指标**　7.2M；VoxCeleb1-O / CNCeleb / 3D-Speaker 的 EER 0.65% / 6.78% / 7.75%。
- **部署与评测记录**　AX650 NPU1；每 0.75 s 取样，非推理延迟。
- **来源**　[代码](https://github.com/modelscope/3D-Speaker) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/asr-llm-tts-chain) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/models-for-asr-chain)

- **2026-12-10 官方新包**　精确基线 speech_campplus_sv_zh_en_16k-common_advanced；输入 [1,360,80]，输出 192 维；AX650N NPU3 / AX8860 NPU4，U16 + SmoothQuant，93 chunks C++ 对 ONNX cosine 0.9941 / 0.9927，单 NPU 2.559 / 0.990 ms，含 fbank 的 C++ 28.2 ms/chunk，RTF 均 0.037。旧 NPU1 级联记录保留。[AX 代码](https://github.com/AXERA-TECH/campplus.AXERA) · [AX 新权重/说明](https://huggingface.co/AXERA-TECH/campplus.AXERA)。

<a id="speaker-03"></a>

##### ECAPA-TDNN

说话人验证，VoxCeleb 预训练。

- **公开指标**　SpeechBrain 权重，VoxCeleb1-test cleaned EER 0.80%。
- **部署与评测记录**　作者卡 VoxCeleb EER 0.80%（05-03-21 版）。
- **来源**　[代码](https://github.com/speechbrain/speechbrain) · [模型卡](https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb)

<a id="speaker-06"></a>

##### WavLM speaker verification

预训练语音表示用于声纹验证；作精度基线。

- **评测数据**　当前版本的质量与速度数值待核实。
- **来源**　[代码](https://github.com/microsoft/unilm) · [模型卡](https://huggingface.co/microsoft/wavlm-base-plus-sv)

[↑ 返回版本索引](#版本索引)　·　[全部专栏](../README.md)


<a id="speaker-classic-res2net"></a>

##### Res2Net（3D-Speaker）

多尺度卷积声纹 embedding。

- **时间及依据**　[2024-01](https://github.com/modelscope/3D-Speaker) · README 训练推理 recipe 发布。
- **上游入口**　[代码](https://github.com/modelscope/3D-Speaker)。
- **参数与评测**　参数：4.03M；质量：VoxCeleb1-O/CNCeleb/3D-Speaker EER 1.56%/7.96%/8.03%；速度：—。
- **AXERA 适配**　⚪ 待核实。

<a id="speaker-classic-eres2net"></a>

##### ERes2Net-base

局部与全局特征融合声纹模型。

- **时间及依据**　[2023-11](https://github.com/modelscope/3D-Speaker) · README 中文 Base 权重发布。
- **上游入口**　[代码](https://github.com/modelscope/3D-Speaker)。
- **参数与评测**　参数：6.61M；质量：VoxCeleb1-O/CNCeleb/3D-Speaker EER 0.84%/6.69%/7.21%；速度：—。
- **AXERA 适配**　🟡 同系列已有适配 [V2 官方工程](https://github.com/AXERA-TECH/3D-Speaker.axera)。

<a id="speaker-classic-eend"></a>

##### EEND

端到端说话人标注，支持重叠语音。

- **时间及依据**　[2019](https://github.com/hitachi-speech/EEND) · README Interspeech / ASRU 2019。
- **上游入口**　[代码](https://github.com/hitachi-speech/EEND)。
- **参数与评测**　参数：—；质量：—；速度：—。
- **AXERA 适配**　⚪ 待核实。



### 待核实线索（不计主表）

- `hbredin/pyannote-derived-diarization`：未定位到该精确仓库，⚠️ 链接未验证。现有 pyannote.audio 与 community-1 项目保留。
