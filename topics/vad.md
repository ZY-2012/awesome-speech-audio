<!-- FILE: topics/vad.md -->
## 语音活动检测 VAD

> 误报率、漏检率、端点延迟与帧移。


[首页](../README.md) · [适配队列](../BACKLOG.md) · [测试口径](../docs/maintenance.md) · [上一类：音频超分](sr.md) · [下一类：声纹与说话人标注](speaker.md)

模型名称链接直达上游 GitHub 工程或对应 Hugging Face 模型卡；「详情」为本站参数与评测，AXERA 链接为板端适配证据。

### 已适配区

[TEN VAD](https://github.com/TEN-framework/ten-vad) 🟢 · [FSMN-VAD](https://github.com/modelscope/FunASR) 🟢 · [Silero VAD](https://github.com/snakers4/silero-vad) 🟢

> 既有标记沿用上轮证据；本轮新增适配证据见完整表，第 4 轮复核全库。

### 待关注候选区

- **[FlashVAD v0.1](https://github.com/codingstark-dev/flashvad)**：因果流式ONNX；实验阶段非生产推荐。

- **[pyannote VAD](https://github.com/pyannote/pyannote-audio)**：模型卡版本；非 diarization 主任务。
- **[ricky0123/vad](https://github.com/ricky0123/vad)**：JS 流式集成参考，不是新网络。
- **[Earshot](https://github.com/pykeio/earshot)**：流式、无需浮点。
- **[rVADfast](https://github.com/zhenghuatan/rVADfast)**：分段算法参考。
- **[SpeechBrain CRDNN VAD](https://github.com/speechbrain/speechbrain)**：模型独立；流式需验证。

### 完整收录表

| 模型/工程 | 发布时间 | GitHub | HuggingFace | 参数量 | 精度/指标 | 速度 | 语言 | AXERA 状态 |
|---|---|---|---|---|---|---|---|---|
| [TEN VAD](https://github.com/TEN-framework/ten-vad)<br>[详情](#vad-01)<br><sub>帧级轻量语音活动检测；核对起止点和误切。 · 来源：TEN-framework/ten-vad</sub> | [2025-06](https://github.com/TEN-framework/ten-vad) · 版本发布 | [代码](https://github.com/TEN-framework/ten-vad) | — | — | 16 kHz 输入，160 / 256 样本对应 10 / 16 ms 帧移；Xeon Gold 6348，RTF 0.0086。 | AX650 SDK 可复用。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/ten-vad.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/ten-vad) |
| [FSMN-VAD](https://github.com/modelscope/FunASR)<br>[详情](#vad-03)<br><sub>板端包附带 10 s FSMN-VAD 模块；中文端点检测； · 来源：modelscope/FunASR</sub> | [2024-02-01](https://huggingface.co/funasr/fsmn-vad) · HF 权重建仓 | [代码](https://github.com/modelscope/FunASR) | [模型卡](https://huggingface.co/funasr/fsmn-vad) | — | 16 kHz；提供流式与离线接口。 | — | 中文 | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/FireRedASR-AED) |
| [Silero VAD](https://github.com/snakers4/silero-vad)<br>[详情](#vad-02)<br><sub>轻量神经 VAD；关注窗口与状态复用。 · 来源：snakers4/silero-vad</sub> | [2021-04-30](https://github.com/snakers4/silero-vad/commit/8e4ec7ed6e9595590f74e951879c6af433c051e9) · 工程提交 | [代码](https://github.com/snakers4/silero-vad) | — | — | 上游报告单 CPU 线程处理 30+ ms 音频块耗时 <1 ms。 | 见 AXERA 权重。 | — | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/SileroVAD) |
| [FireRedVAD](https://github.com/FireRedTeam/FireRedVAD)<br>[详情](#vad-05)<br><sub>帧级 VAD；适合评估中文长静音、短停顿与噪声误触发。 · 来源：FireRedTeam/FireRedVAD</sub> | [2026-03-03](https://github.com/FireRedTeam/FireRedVAD) · 独立工程发布 | [代码](https://github.com/FireRedTeam/FireRedVAD) | [模型卡](https://huggingface.co/FireRedTeam/FireRedVAD) | — | FLEURS-VAD-102 离线模式：F1 97.57%、ROC-AUC 99.60%、误报率 2.69%、漏检率 3.62%。 | — | 中文 | ⚪ 待核实 |
| [MarbleNet](https://github.com/NVIDIA-NeMo/Speech)<br>[详情](#vad-04)<br><sub>多语种帧级 VAD；TDNN 系列。 · 来源：NVIDIA-NeMo/Speech</sub> | [2025-05-08](https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0) · HF 权重建仓 | [代码](https://github.com/NVIDIA-NeMo/Speech) | [模型卡](https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0) | — | 多语言 v2：ROC-AUC（作者百分制），AISHELL4-test 92.27、AMI-test 96.25、VoxConverse-test 96.65。 | — | — | ⚪ 待核实 |
| **[pyannote VAD](https://github.com/pyannote/pyannote-audio)**<br><sub>预训练语音活动检测流水线 · 模型卡版本；非 diarization 主任务<br>来源：pyannote/pyannote-audio / pyannote/voice-activity-detection</sub> | 2022-03-02 · HF 建仓 | [代码](https://github.com/pyannote/pyannote-audio) | [模型卡](https://huggingface.co/pyannote/voice-activity-detection) | — | — | — | 语音 | ⚪ 待核实 |
| **[ricky0123/vad](https://github.com/ricky0123/vad)**<br><sub>浏览器端 Silero VAD 封装 · JS 流式集成参考，不是新网络<br>来源：ricky0123/vad</sub> | 2022-10-17 · 建仓 | [代码](https://github.com/ricky0123/vad) | — | — | — | — | 语音 | ⚪ 待核实 |
| **[Earshot](https://github.com/pykeio/earshot)**<br><sub>Rust 超轻量流式检测 · 流式、无需浮点<br>来源：pykeio/earshot</sub> | 2026 · PyPI 发布 | [代码](https://github.com/pykeio/earshot) | — | — | AISHELL-4 AUROC 0.93、80%召回 FPR 5.8% | Ryzen 7 5800X 单线程 SIMD RTF 0.00005 | 语音（含中文评测） | ⚪ 待核实 |
| **[rVADfast](https://github.com/zhenghuatan/rVADfast)**<br><sub>无监督鲁棒语音活动检测 · 分段算法参考<br>来源：zhenghuatan/rVADfast</sub> | 2019-06 · 预印本 | [代码](https://github.com/zhenghuatan/rVADfast) | — | 非神经算法 | — | — | 语音 | ⚪ 待核实 |
| **[SpeechBrain CRDNN VAD](https://github.com/speechbrain/speechbrain)**<br><sub>小型卷积循环语音活动检测 · 模型独立；流式需验证<br>来源：speechbrain/speechbrain / speechbrain/vad-crdnn-libriparty</sub> | 2022-03-02 · HF 建仓 | [代码](https://github.com/speechbrain/speechbrain) | [模型卡](https://huggingface.co/speechbrain/vad-crdnn-libriparty) | — | — | — | 英语评测 | ⚪ 待核实 |
| **[FlashVAD v0.1](https://github.com/codingstark-dev/flashvad)**<br><sub>因果流式ONNX；实验阶段非生产推荐<br>来源：codingstark-dev/flashvad / oss-codes/flashvad</sub> | 2026-07-27 · HF 建仓 | [代码](https://github.com/codingstark-dev/flashvad) | [模型卡](https://huggingface.co/oss-codes/flashvad) | 46,170 | 公开30段集误报26.3%（有选型偏差） | — | 多语训练，无中文验证 | ⚪ 待核实 |

**状态图例：** 🟢 ![官方工程](https://img.shields.io/badge/AXERA-官方-brightgreen) · 🟡 ![同系列](https://img.shields.io/badge/AXERA-同系列-yellow) · 🔵 ![社区](https://img.shields.io/badge/AXERA-社区-blue) · ⚪ ![待核实](https://img.shields.io/badge/AXERA-待核实-lightgrey)

> “—”表示来源未披露或尚未核实；历史数据沿用已有来源，不与本轮重新核验混同。指标列保留原始口径（可能包含多项数据）。

<details>
<summary>选型建议</summary>

- **中文轻量流式：** 低延迟优先 Earshot、TEN、Silero，验证中文噪声场景。
- **通用离线：** pyannote VAD、CRDNN 用于离线校准。
- **研究对比：** rVADfast 为无监督对照；JS 封装不算新网络。

</details>

<details>
<summary>补充说明与收录口径</summary>

- 2019 年至今；工程与模型分别计数，同一模型不同部署实现明确标明。旧条目指标和锚点保留于下方历史资料，模型名称改为直达上游。
- 第 2 轮每类新增 5 条。全部候选 GitHub README 已读取，HF 有可用对应卡则附；不以其他任务权重代替当前模型权重。
- 数据不可横向直接比较，速度需记录芯片、精度、输入范围；具体见[维护协议](../CONTRIBUTING.md)及[本轮检索日志](../docs/search-log-round2.md)。
- [待人工核实清单](../docs/manual-review-round2.md)

</details>

### 历史版本、指标与参数评测

[首页](../README.md)　/　语音活动检测　·　[适配队列](../BACKLOG.md)　·　[测试口径](../docs/benchmarking.md)

[版本索引](#版本索引) · [指标速览](#指标速览) · [参数与评测](#参数与评测)

> **本栏关注**　漏检率、误报率、起止点延迟与帧移。比较漏检、误报、截断句首比例和尾点延迟；固定帧长、采样率、阈值和尾静音，同一测试集做噪声分层。

#### 版本索引

5 个条目按可核实的时间倒序排列。点击日期查看出处，点击模型名称进入上游工程或模型卡；点击「详情」查看本站参数、质量和速度。权重建仓日期仅表示该仓的创建时间。

| 模型 / 工程 | 时间及依据 | 上游入口 | AXERA 适配 |
|---|---|---|---|
| [FireRedVAD](https://github.com/FireRedTeam/FireRedVAD) · [详情](#vad-05) | [2026-03-03](https://github.com/FireRedTeam/FireRedVAD) · 独立工程发布 | [代码](https://github.com/FireRedTeam/FireRedVAD) · [模型卡](https://huggingface.co/FireRedTeam/FireRedVAD) | ⚪ 待核实 |
| [TEN VAD](https://github.com/TEN-framework/ten-vad) · [详情](#vad-01) | [2025-06](https://github.com/TEN-framework/ten-vad) · 版本发布 | [代码](https://github.com/TEN-framework/ten-vad) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/ten-vad.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/ten-vad) |
| [MarbleNet](https://github.com/NVIDIA-NeMo/Speech) · [详情](#vad-04) | [2025-05-08](https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0) · HF 权重建仓 | [代码](https://github.com/NVIDIA-NeMo/Speech) · [模型卡](https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0) | ⚪ 待核实 |
| [FSMN-VAD](https://github.com/modelscope/FunASR) · [详情](#vad-03) | [2024-02-01](https://huggingface.co/funasr/fsmn-vad) · HF 权重建仓 | [代码](https://github.com/modelscope/FunASR) · [模型卡](https://huggingface.co/funasr/fsmn-vad) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/FireRedASR-AED) |
| [Silero VAD](https://github.com/snakers4/silero-vad) · [详情](#vad-02) | [2021-04-30](https://github.com/snakers4/silero-vad/commit/8e4ec7ed6e9595590f74e951879c6af433c051e9) · 工程提交 | [代码](https://github.com/snakers4/silero-vad) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/SileroVAD) |

#### 指标速览

##### 检测质量与帧移

| 版本 | 评测条件 | 主要指标 |
|---|---|---|
| [FireRedVAD](https://github.com/FireRedTeam/FireRedVAD) | FLEURS-VAD-102，离线 | F1 97.57%，误报 2.69%，漏检 3.62% |
| [MarbleNet v2](https://github.com/NVIDIA-NeMo/Speech) | AISHELL4-test | ROC-AUC 92.27（百分制） |
| [TEN VAD](https://github.com/TEN-framework/ten-vad) | 16 kHz | 帧移 10 / 16 ms |

#### 参数与评测

HF 张量统计可能只覆盖一个组件。质量指标随数据集和版本变化；板端延迟受芯片、核数、缓存与输入长度影响。

<a id="vad-05"></a>

##### FireRedVAD

帧级 VAD；适合评估中文长静音、短停顿与噪声误触发。

- **公开指标**　FLEURS-VAD-102 离线模式：F1 97.57%、ROC-AUC 99.60%、误报率 2.69%、漏检率 3.62%。
- **来源**　[代码](https://github.com/FireRedTeam/FireRedVAD) · [模型卡](https://huggingface.co/FireRedTeam/FireRedVAD)

<a id="vad-01"></a>

##### TEN VAD

帧级轻量语音活动检测；核对起止点和误切。

- **公开指标**　16 kHz 输入，160 / 256 样本对应 10 / 16 ms 帧移；Xeon Gold 6348，RTF 0.0086。
- **部署与评测记录**　AX650 SDK 可复用。
- **来源**　[代码](https://github.com/TEN-framework/ten-vad) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/ten-vad.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/ten-vad)

<a id="vad-04"></a>

##### MarbleNet

多语种帧级 VAD；TDNN 系列。

- **公开指标**　多语言 v2：ROC-AUC（作者百分制），AISHELL4-test 92.27、AMI-test 96.25、VoxConverse-test 96.65。
- **来源**　[代码](https://github.com/NVIDIA-NeMo/Speech) · [模型卡](https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0)

<a id="vad-03"></a>

##### FSMN-VAD

板端包附带 10 s FSMN-VAD 模块；中文端点检测；流式状态缓存与尾静音可配置。

- **公开指标**　16 kHz；提供流式与离线接口。
- **来源**　[代码](https://github.com/modelscope/FunASR) · [模型卡](https://huggingface.co/funasr/fsmn-vad) · 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/FireRedASR-AED)

<a id="vad-02"></a>

##### Silero VAD

轻量神经 VAD；关注窗口与状态复用。

- **公开指标**　上游报告单 CPU 线程处理 30+ ms 音频块耗时 <1 ms。
- **部署与评测记录**　见 AXERA 权重。
- **来源**　[代码](https://github.com/snakers4/silero-vad) · 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/SileroVAD)

[↑ 返回版本索引](#版本索引)　·　[全部专栏](../README.md)




### 经典参考及非神经基线

| 模型 / 工程 | 时间及依据 | 上游入口 | AXERA 适配 |
|---|---|---|---|
| [WebRTC VAD（Python 封装）](https://github.com/wiseman/py-webrtcvad) | 2016 · 历史实现 | [代码与 README](https://github.com/wiseman/py-webrtcvad/blob/master/README.rst) | ⚪ 待核实 |
| [Energy VAD](https://github.com/rhasspy/energy-vad) | — · 传统能量阈值基线；示例仓库已归档 | [代码](https://github.com/rhasspy/energy-vad) | ⚪ 待核实 |

> WebRTC 支持 10/20/30 ms 帧及 8/16/32/48 kHz 输入；能量 VAD 无神经模型参数，适合作误触发和端点延迟基线。均不计主表。
