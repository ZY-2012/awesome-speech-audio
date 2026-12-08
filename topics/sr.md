## 🔊 音频超分 Audio Super-Resolution

> LSD、高频伪影、块边界与端到端 RTF。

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

[首页](../README.md)　/　音频超分　·　[适配队列](../BACKLOG.md)　·　[测试口径](../docs/benchmarking.md)

[版本索引](#版本索引) · [指标速览](#指标速览) · [参数与评测](#参数与评测)

> **本栏关注**　8 / 16 → 48 kHz 的频谱误差与实时率。按 8→48 kHz、16→48 kHz 分开。比较 LSD、高频伪影、块边界、长音频 RTF 与实际首块；区分真增量和分窗 overlap-add。

#### 版本索引

6 个条目按可核实的时间倒序排列。点击日期查看出处，点击模型查看参数、质量和速度。权重建仓日期仅表示该仓的创建时间。

| 模型 / 工程 | 时间及依据 | 上游入口 | AXERA 适配 |
|---|---|---|---|
| [FastWave](#sr-06) | [2026-03](https://arxiv.org/abs/2603.04122) · 论文公开 | [代码](https://github.com/Nikait/FastWave) | 🔵 社区/个人 |
| [UniverSR](#sr-05) | [2026-02-25](https://huggingface.co/woongzip1/universr-speech) · HF 权重建仓 | [代码](https://github.com/woongzip1/UniverSR) · [模型卡](https://huggingface.co/woongzip1/universr-speech) | 🔵 社区/个人 |
| [LavaSR](#sr-01) | [2026-02-11](https://huggingface.co/YatharthS/LavaSR) · HF 权重建仓 | [代码](https://github.com/ysharma3501/LavaSR) · [模型卡](https://huggingface.co/YatharthS/LavaSR) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/LavaSR.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/LavaSR.AXERA) |
| [FlowHigh](#sr-02) | [2025-01](https://arxiv.org/abs/2501.04926) · 论文公开 | [代码](https://github.com/jjunak-yun/FLowHigh_code) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/FlowHigh.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/FlowHigh.AXERA) |
| [AudioSR](#sr-03) | [2023-09](https://arxiv.org/abs/2309.07314) · 论文公开 | [代码](https://github.com/haoheliu/versatile_audio_super_resolution) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/AudioSR.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/AudioSR.AXERA) |
| [NU-Wave 2](#sr-04) | [2022-06](https://arxiv.org/abs/2206.08545) · 论文公开 | [代码](https://github.com/maum-ai/nuwave2) | ⚪ 待核实 |

#### 指标速览

##### 同一测试集下的重建质量

FastWave 作者在 VCTK 的 8 位测试说话人上比较了四种方法。输出均为 48 kHz；LSD 越低，重建与参考音频的对数频谱距离越小。[实验与配置](https://github.com/Nikait/FastWave#results)

| 模型 / 步数 | 8 → 48 kHz LSD ↓ | 16 → 48 kHz LSD ↓ | 参数量（该实验） |
|---|---:|---:|---:|
| FastWave · 4 NFE | 1.18 ± 0.12 | 1.04 ± 0.10 | 1.3M |
| FastWave · 8 NFE | 1.19 ± 0.11 | 0.98 ± 0.08 | 1.3M |
| NU-Wave 2 · 8 NFE | 1.15 ± 0.10 | 0.94 ± 0.08 | 1.8M |
| FlowHigh | 0.96 ± 0.08 | 0.85 ± 0.09 | 49.4M |
| AudioSR | 1.55 ± 0.15 | 1.37 ± 0.16 | 1285.4M |

#### 参数与评测

HF 张量统计可能只覆盖一个组件。质量指标随数据集和版本变化；板端延迟受芯片、核数、缓存与输入长度影响。

<a id="sr-06"></a>

##### FastWave

6–48 kHz → 48 kHz；多步生成。

- **部署与评测记录**　AX650 C++ 4 步 RTF 5.51、8 步 10.97；[社区权重及实测](https://huggingface.co/HY-2012/FastWave.AXERA)。
- **来源**　[代码](https://github.com/Nikait/FastWave)

<a id="sr-05"></a>

##### UniverSR

语音与通用音频分别提供权重，关注量化后高频。

- **公开指标**　speech 权重支持 8 / 12 / 16 / 24 → 48 kHz；板端重点核对 8 kHz、16 kHz 两档。
- **部署与评测记录**　[社区 AX 权重](https://huggingface.co/HY-2012/UniverSR.AXERA)。
- **来源**　[代码](https://github.com/woongzip1/UniverSR) · [模型卡](https://huggingface.co/woongzip1/universr-speech)

<a id="sr-01"></a>

##### LavaSR

8–48 kHz 输入 → 48 kHz；含降噪。

- **公开指标**　AX650 NPU3 三个 axmodel 合计 38 MB。
- **部署与评测记录**　AX650 NPU3 C++ 全链路 RTF 0.061。
- **来源**　[代码](https://github.com/ysharma3501/LavaSR) · [模型卡](https://huggingface.co/YatharthS/LavaSR) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/LavaSR.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/LavaSR.AXERA)

<a id="sr-02"></a>

##### FlowHigh

8/16 kHz → 48 kHz 语音带宽扩展。

- **公开指标**　Flow 35.4M + BigVGAN 14.0M，两个 axmodel 合计 58 MB。
- **部署与评测记录**　AX650 NPU3 Python RTF 0.24（20–60 s）。
- **来源**　[代码](https://github.com/jjunak-yun/FLowHigh_code) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/FlowHigh.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/FlowHigh.AXERA)

<a id="sr-03"></a>

##### AudioSR

扩散式超分至 48 kHz；离线质量对照。

- **部署与评测记录**　AX650 NPU3，5.12 s、DDIM-10；完整链路与 PyTorch 相似度 0.9917。
- **来源**　[代码](https://github.com/haoheliu/versatile_audio_super_resolution) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/AudioSR.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/AudioSR.AXERA)

<a id="sr-04"></a>

##### NU-Wave 2

多输入采样率带宽扩展，扩散声码。

- **评测数据**　VCTK 8 位说话人，8 NFE；8 / 16 → 48 kHz 的 LSD 1.15 / 0.94，详见本栏同协议对照表。
- **来源**　[代码](https://github.com/maum-ai/nuwave2)

[↑ 返回版本索引](#版本索引)　·　[全部专栏](../README.md)


</details>
