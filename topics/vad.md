## 📊 语音活动检测 Voice Activity Detection

> 误报率、漏检率、端点延迟与帧移。

[返回总览](../README.md) · [维护协议](../docs/maintenance.md) · [更新记录](../CHANGELOG.md)

### 已适配区

> 本轮先统一栏目结构，不在此阶段重新判定既有适配结论。第 4 轮将逐项对照 AXERA 官方 GitHub 与 Hugging Face 入口复核。

| 模型/工程 | AXERA 状态 | 官方适配依据 |
|---|---|---|
| 第 4 轮统一核验并迁移 | — | — |

### 待关注候选区

> 第 2、3 轮依据 GitHub stars、近期提交与 Hugging Face 下载量/更新时间补录；未完成链接核验的条目统一标记为 ⚪。

| 候选方向 | 关注重点 | 核实状态 |
|---|---|---|
| 待第 2 轮检索补录 | 参数规模、中文能力、流式能力、质量与速度 | ⚪ 待核实 |

### 完整收录表

| 模型/工程 | 发布时间 | GitHub | HuggingFace | 参数量 | 精度/指标 | 速度 | 语言 | AXERA 状态 |
|---|---|---|---|---|---|---|---|---|
| 第 2 轮起按来源核验后迁移既有条目 | — | — | — | — | — | — | — | ⚪ 待核实 |

<details>
<summary>选型建议（第 2–3 轮补充）</summary>

- **中文轻量流式：** 待按端侧芯片、流式接口和中文实测结果筛选。
- **通用离线：** 待按质量、参数量及推理资源筛选。
- **研究对比：** 保留有论文、模型卡或可复现实验的代表性工程。

</details>

<details>
<summary>补充说明：收录标准、数据口径与待补录项</summary>

- 主表范围：2019 年至今；2019 年以前的经典工程单列为“经典参考”。
- 数据只采用上游 README、模型卡、论文或官方部署记录；未披露的数据写“—”。
- 适配状态以 AXERA 官方 GitHub / Hugging Face 可核实条目为准。
- 本轮保留既有内容及锚点，下一轮再按统一表格迁移，避免丢失历史信息。

</details>

---

<details>
<summary>现有专栏内容（原文保留，下一轮统一迁移）</summary>

[首页](../README.md)　/　语音活动检测　·　[适配队列](../BACKLOG.md)　·　[测试口径](../docs/benchmarking.md)

[版本索引](#版本索引) · [指标速览](#指标速览) · [参数与评测](#参数与评测)

> **本栏关注**　漏检率、误报率、起止点延迟与帧移。比较漏检、误报、截断句首比例和尾点延迟；固定帧长、采样率、阈值和尾静音，同一测试集做噪声分层。

#### 版本索引

5 个条目按可核实的时间倒序排列。点击日期查看出处，点击模型查看参数、质量和速度。权重建仓日期仅表示该仓的创建时间。

| 模型 / 工程 | 时间及依据 | 上游入口 | AXERA 适配 |
|---|---|---|---|
| [FireRedVAD](#vad-05) | [2026-03-03](https://github.com/FireRedTeam/FireRedVAD) · 独立工程发布 | [代码](https://github.com/FireRedTeam/FireRedVAD) · [模型卡](https://huggingface.co/FireRedTeam/FireRedVAD) | ⚪ 待核实 |
| [TEN VAD](#vad-01) | [2025-06](https://github.com/TEN-framework/ten-vad) · 版本发布 | [代码](https://github.com/TEN-framework/ten-vad) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/ten-vad.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/ten-vad) |
| [MarbleNet](#vad-04) | [2025-05-08](https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0) · HF 权重建仓 | [代码](https://github.com/NVIDIA-NeMo/Speech) · [模型卡](https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0) | ⚪ 待核实 |
| [FSMN-VAD](#vad-03) | [2024-02-01](https://huggingface.co/funasr/fsmn-vad) · HF 权重建仓 | [代码](https://github.com/modelscope/FunASR) · [模型卡](https://huggingface.co/funasr/fsmn-vad) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/FireRedASR-AED) |
| [Silero VAD](#vad-02) | [2021-04-30](https://github.com/snakers4/silero-vad/commit/8e4ec7ed6e9595590f74e951879c6af433c051e9) · 工程提交 | [代码](https://github.com/snakers4/silero-vad) | 🟢 官方工程/包 [AX 权重/说明](https://huggingface.co/AXERA-TECH/SileroVAD) |

#### 指标速览

##### 检测质量与帧移

| 版本 | 评测条件 | 主要指标 |
|---|---|---|
| [FireRedVAD](#vad-05) | FLEURS-VAD-102，离线 | F1 97.57%，误报 2.69%，漏检 3.62% |
| [MarbleNet v2](#vad-04) | AISHELL4-test | ROC-AUC 92.27（百分制） |
| [TEN VAD](#vad-01) | 16 kHz | 帧移 10 / 16 ms |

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


</details>
