<!-- FILE: topics/vad.md -->
## 语音活动检测 VAD

> 误报率、漏检率、端点延迟与帧移。

[首页](../README.md) · [适配队列](../BACKLOG.md) · [测试口径](../docs/maintenance.md) · [上一类：音频超分](sr.md) · [下一类：声纹与说话人标注](speaker.md)

[候选](#待关注候选区) · [完整表](#完整收录表) · [指标](#指标速览) · [模型详情](#参数与评测)

模型名称 → 上游；详情 → 本页；AX 链接 → 适配依据。

### 已适配区

**🟢 3 · 🟡 0 · 🔵 0 · ⚪ 9** · 共 12 条。

完整证据按状态列在[主表](#完整收录表)；🟡 只表示同系列，不能当作本版本已适配。

### 待关注候选区

- [Euphon VAD-R](https://huggingface.co/tetiai/euphon-vad-r) · [详情](#vad-euphon)：6.52M，话轮/打断/附和，优先对照 TEN 与 Silero。
- [FlashVAD](https://github.com/codingstark-dev/flashvad)：极轻量因果 ONNX，仍属实验。

<details>
<summary>其他候选与历史选型线索</summary>

- **[FlashVAD v0.1](https://github.com/codingstark-dev/flashvad)**：因果流式ONNX；实验阶段非生产推荐。

- **[pyannote VAD](https://github.com/pyannote/pyannote-audio)**：模型卡版本；非 diarization 主任务。
- **[ricky0123/vad](https://github.com/ricky0123/vad)**：JS 流式集成参考，不是新网络。
- **[Earshot](https://github.com/pykeio/earshot)**：流式、无需浮点。
- **[rVADfast](https://github.com/zhenghuatan/rVADfast)**：分段算法参考。
- **[SpeechBrain CRDNN VAD](https://github.com/speechbrain/speechbrain)**：模型独立；流式需验证。

</details>

### 完整收录表

| 模型/工程 | 发布时间 | GitHub | HuggingFace | 参数量 | 精度/指标 | 速度 | 语言 | AXERA 状态 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [TEN VAD](https://github.com/TEN-framework/ten-vad)<br>[详情](#vad-01)<br><sub>帧级轻量语音活动检测；核对起止点和误切。</sub> | [2025-06](https://github.com/TEN-framework/ten-vad) · 版本发布 | [代码](https://github.com/TEN-framework/ten-vad) | — | — | 16 kHz 输入，160 / 256 样本对应 10 / 16 ms 帧移；Xeon Gold 6348，RTF 0.0086。 | AX650 SDK 可复用。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/ten-vad.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/ten-vad) |
| [FSMN-VAD](https://github.com/modelscope/FunASR)<br>[详情](#vad-03)<br><sub>板端包附带 10 s FSMN-VAD 模块；中文端点检测；</sub> | [2024-02-01](https://huggingface.co/funasr/fsmn-vad) · HF 权重建仓 | [代码](https://github.com/modelscope/FunASR) | [模型卡](https://huggingface.co/funasr/fsmn-vad) | — | 16 kHz；提供流式与离线接口。 | — | 中文 | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/FireRedASR-AED) |
| [Silero VAD](https://github.com/snakers4/silero-vad)<br>[详情](#vad-02)<br><sub>轻量神经 VAD；关注窗口与状态复用。</sub> | [2021-04-30](https://github.com/snakers4/silero-vad/commit/8e4ec7ed6e9595590f74e951879c6af433c051e9) · 工程提交 | [代码](https://github.com/snakers4/silero-vad) | — | — | 上游报告单 CPU 线程处理 30+ ms 音频块耗时 <1 ms。 | 见 AXERA 权重。 | — | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/SileroVAD) |
| [Euphon VAD-R](https://huggingface.co/tetiai/euphon-vad-r)<br>[详情](#vad-euphon)<br><sub>语音活动、话轮结束、打断及附和检测</sub> | [2026-12-14](https://huggingface.co/tetiai/euphon-vad-r) · HF 建仓 | —（HF 内含运行代码） | [模型卡](https://huggingface.co/tetiai/euphon-vad-r) | 6.52M | 20语 VAD AUC 0.983；真通话 EOT AUC 0.692；打断检出 71%、误停 12% | INT8 单线程 CPU 3.3 ms/20 ms，零 lookahead；默认 EOT median 600 ms | 29 语标签，含中文 | ⚪ 待核实 |
| [FireRedVAD](https://github.com/FireRedTeam/FireRedVAD)<br>[详情](#vad-05)<br><sub>帧级 VAD；适合评估中文长静音、短停顿与噪声误触发。</sub> | [2026-03-03](https://github.com/FireRedTeam/FireRedVAD) · 独立工程发布 | [代码](https://github.com/FireRedTeam/FireRedVAD) | [模型卡](https://huggingface.co/FireRedTeam/FireRedVAD) | — | FLEURS-VAD-102 离线模式：F1 97.57%、ROC-AUC 99.60%、误报率 2.69%、漏检率 3.62%。 | — | 中文 | ⚪ 待核实 |
| [MarbleNet](https://github.com/NVIDIA-NeMo/Speech)<br>[详情](#vad-04)<br><sub>多语种帧级 VAD；TDNN 系列。</sub> | [2025-05-08](https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0) · HF 权重建仓 | [代码](https://github.com/NVIDIA-NeMo/Speech) | [模型卡](https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0) | — | 多语言 v2：ROC-AUC（作者百分制），AISHELL4-test 92.27、AMI-test 96.25、VoxConverse-test 96.65。 | — | — | ⚪ 待核实 |
| **[pyannote VAD](https://github.com/pyannote/pyannote-audio)**<br><sub>预训练语音活动检测流水线 · 模型卡版本；非 diarization 主任务</sub> | 2022-03-02 · HF 建仓 | [代码](https://github.com/pyannote/pyannote-audio) | [模型卡](https://huggingface.co/pyannote/voice-activity-detection) | — | — | — | 语音 | ⚪ 待核实 |
| **[ricky0123/vad](https://github.com/ricky0123/vad)**<br><sub>浏览器端 Silero VAD 封装 · JS 流式集成参考，不是新网络</sub> | 2022-10-17 · 建仓 | [代码](https://github.com/ricky0123/vad) | — | — | — | — | 语音 | ⚪ 待核实 |
| **[Earshot](https://github.com/pykeio/earshot)**<br><sub>Rust 超轻量流式检测 · 流式、无需浮点</sub> | 2026 · PyPI 发布 | [代码](https://github.com/pykeio/earshot) | — | — | AISHELL-4 AUROC 0.93、80%召回 FPR 5.8% | Ryzen 7 5800X 单线程 SIMD RTF 0.00005 | 语音（含中文评测） | ⚪ 待核实 |
| **[rVADfast](https://github.com/zhenghuatan/rVADfast)**<br><sub>无监督鲁棒语音活动检测 · 分段算法参考</sub> | 2019-06 · 预印本 | [代码](https://github.com/zhenghuatan/rVADfast) | — | 非神经算法 | — | — | 语音 | ⚪ 待核实 |
| **[SpeechBrain CRDNN VAD](https://github.com/speechbrain/speechbrain)**<br><sub>小型卷积循环语音活动检测 · 模型独立；流式需验证</sub> | 2022-03-02 · HF 建仓 | [代码](https://github.com/speechbrain/speechbrain) | [模型卡](https://huggingface.co/speechbrain/vad-crdnn-libriparty) | — | — | — | 英语评测 | ⚪ 待核实 |
| **[FlashVAD v0.1](https://github.com/codingstark-dev/flashvad)**<br><sub>因果流式ONNX；实验阶段非生产推荐</sub> | 2026-07-27 · HF 建仓 | [代码](https://github.com/codingstark-dev/flashvad) | [模型卡](https://huggingface.co/oss-codes/flashvad) | 46,170 | 公开30段集误报26.3%（有选型偏差） | — | 多语训练，无中文验证 | ⚪ 待核实 |

🟢 官方 · 🟡 同系列 · 🔵 社区 · ⚪ 待核实 · — 未披露。不同数据集、硬件与精度不可直接排名。

<details>
<summary>选型建议</summary>

- **中文轻量流式：** 低延迟优先 Earshot、TEN、Silero，验证中文噪声场景。
- **通用离线：** pyannote VAD、CRDNN 用于离线校准。
- **研究对比：** rVADfast 为无监督对照；JS 封装不算新网络。

</details>

### 历史版本、指标与参数评测

> **本栏关注**　漏检率、误报率、起止点延迟与帧移。比较漏检、误报、截断句首比例和尾点延迟；固定帧长、采样率、阈值和尾静音，同一测试集做噪声分层。

#### 版本索引

日期及依据同时列在主表；此处保留历史索引。

<details>
<summary>展开历史版本索引</summary>

| 模型 / 工程 | 时间及依据 | 上游入口 | AXERA 适配 |
| --- | --- | --- | --- |
| [Euphon VAD-R](https://huggingface.co/tetiai/euphon-vad-r) · [详情](#vad-euphon) | [2026-12-14](https://huggingface.co/tetiai/euphon-vad-r) · HF 建仓 | [模型卡](https://huggingface.co/tetiai/euphon-vad-r) | ⚪ 待核实 |
| [FireRedVAD](https://github.com/FireRedTeam/FireRedVAD) · [详情](#vad-05) | [2026-03-03](https://github.com/FireRedTeam/FireRedVAD) · 独立工程发布 | [代码](https://github.com/FireRedTeam/FireRedVAD) · [模型卡](https://huggingface.co/FireRedTeam/FireRedVAD) | ⚪ 待核实 |
| [TEN VAD](https://github.com/TEN-framework/ten-vad) · [详情](#vad-01) | [2025-06](https://github.com/TEN-framework/ten-vad) · 版本发布 | [代码](https://github.com/TEN-framework/ten-vad) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/ten-vad.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/ten-vad) |
| [MarbleNet](https://github.com/NVIDIA-NeMo/Speech) · [详情](#vad-04) | [2025-05-08](https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0) · HF 权重建仓 | [代码](https://github.com/NVIDIA-NeMo/Speech) · [模型卡](https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0) | ⚪ 待核实 |
| [FSMN-VAD](https://github.com/modelscope/FunASR) · [详情](#vad-03) | [2024-02-01](https://huggingface.co/funasr/fsmn-vad) · HF 权重建仓 | [代码](https://github.com/modelscope/FunASR) · [模型卡](https://huggingface.co/funasr/fsmn-vad) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/FireRedASR-AED) |
| [Silero VAD](https://github.com/snakers4/silero-vad) · [详情](#vad-02) | [2021-04-30](https://github.com/snakers4/silero-vad/commit/8e4ec7ed6e9595590f74e951879c6af433c051e9) · 工程提交 | [代码](https://github.com/snakers4/silero-vad) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/SileroVAD) |

</details>

#### 指标速览

##### 检测质量与帧移

| 版本 | 评测条件 | 主要指标 |
|---|---|---|
| [Euphon VAD-R](https://huggingface.co/tetiai/euphon-vad-r) | 20ms、单线程 INT8；真实电话 | AUC 0.983；打断检出 71% / 误停 12%；3.3ms/帧 |
| [FireRedVAD](https://github.com/FireRedTeam/FireRedVAD) | FLEURS-VAD-102，离线 | F1 97.57%，误报 2.69%，漏检 3.62% |
| [MarbleNet v2](https://github.com/NVIDIA-NeMo/Speech) | AISHELL4-test | ROC-AUC 92.27（百分制） |
| [TEN VAD](https://github.com/TEN-framework/ten-vad) | 16 kHz | 帧移 10 / 16 ms |

#### 参数与评测

HF 张量统计可能只覆盖一个组件。质量指标随数据集和版本变化；板端延迟受芯片、核数、缓存与输入长度影响。

<a id="vad-euphon"></a>

##### Euphon VAD-R

- [精确模型、ONNX、推理包](https://huggingface.co/tetiai/euphon-vad-r)；Apache-2.0，2026-12-16 更新。INT8 9.4 MB、FP32 27.9 MB（作者标注），16 kHz 双输入（AEC 后麦克风 + 助手播放）；20 ms 输出、零 lookahead。
- **作用：** 区分话轮结束、抢话、简短附和；不是 ASR/TTS 或完整全双工模型。真实通话默认阈值下话轮中位延迟 600 ms，打断检出 71%、误停 12%；不能以 3.3 ms 计算时间代替交互延迟。
- **验收：** [技术报告](https://doi.org/10.5281/zenodo.25216456)；用中文短停顿、嗯/对、真正打断、回声与远场对照 TEN-VAD/Silero。训练代码未发布，权重及运行时可用。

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
