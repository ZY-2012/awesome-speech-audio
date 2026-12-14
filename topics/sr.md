<!-- FILE: topics/sr.md -->
## 音频超分 Audio Super-Resolution

> LSD、高频伪影、块边界与端到端 RTF。


[首页](../README.md) · [适配队列](../BACKLOG.md) · [测试口径](../docs/maintenance.md) · [上一类：降噪与语音增强](denoise.md) · [下一类：语音活动检测](vad.md)

模型名称链接直达上游 GitHub 工程或对应 Hugging Face 模型卡；「详情」为本站参数与评测，AXERA 链接为板端适配证据。

### 已适配区

[LavaSR](https://github.com/ysharma3501/LavaSR) 🟢 · [FlowHigh](https://github.com/jjunak-yun/FLowHigh_code) 🟢 · [AudioSR](https://github.com/haoheliu/versatile_audio_super_resolution) 🟢 · [FastWave](https://github.com/Nikait/FastWave) 🔵 · [UniverSR](https://github.com/woongzip1/UniverSR) 🔵

> 既有标记沿用上轮证据；本轮新增适配证据见完整表，第 4 轮复核全库。

### 待关注候选区

- **[AudioSR OpenVINO](https://github.com/intel/openvino-plugins-ai-audacity)**：AudioSR的OpenVINO拆图部署，非新架构。

- **[AERO](https://github.com/slp-rl/aero)**：8→16/24k、12→48k。
- **[FlashSR（KAIST）](https://github.com/jakeoneijk/FlashSR_Inference)**：48k 输出；HF 为第三方再分发。
- **[VoiceFixer](https://github.com/haoheliu/voicefixer)**：2–44.1k→44.1k；非流式。
- **[NU-Wave](https://github.com/maum-ai/nuwave)**：研究基线。
- **[FlashSR（YatharthS）](https://github.com/ysharma3501/FlashSR)**：16→48k；非 KAIST 同名模型。

### 完整收录表

| 模型/工程 | 发布时间 | GitHub | HuggingFace | 参数量 | 精度/指标 | 速度 | 语言 | AXERA 状态 |
|---|---|---|---|---|---|---|---|---|
| [LavaSR](https://github.com/ysharma3501/LavaSR)<br>[详情](#sr-01)<br><sub>8–48 kHz 输入 → 48 kHz；含降噪。 · 来源：ysharma3501/LavaSR</sub> | [2026-02-11](https://huggingface.co/YatharthS/LavaSR) · HF 权重建仓 | [代码](https://github.com/ysharma3501/LavaSR) | [模型卡](https://huggingface.co/YatharthS/LavaSR) | — | AX650 NPU3 三个 axmodel 合计 38 MB。 | AX650 NPU3 C++ 全链路 RTF 0.061。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/LavaSR.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/LavaSR.AXERA) |
| [FlowHigh](https://github.com/jjunak-yun/FLowHigh_code)<br>[详情](#sr-02)<br><sub>8/16 kHz → 48 kHz 语音带宽扩展。 · 来源：jjunak-yun/FLowHigh_code</sub> | [2025-01](https://arxiv.org/abs/2501.04926) · 论文公开 | [代码](https://github.com/jjunak-yun/FLowHigh_code) | — | — | Flow 35.4M + BigVGAN 14.0M，两个 axmodel 合计 58 MB。 | AX650 NPU3 Python RTF 0.24（20–60 s）。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/FlowHigh.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/FlowHigh.AXERA) |
| [AudioSR](https://github.com/haoheliu/versatile_audio_super_resolution)<br>[详情](#sr-03)<br><sub>扩散式超分至 48 kHz；离线质量对照。 · 来源：haoheliu/versatile_audio_super_resolution</sub> | [2023-09](https://arxiv.org/abs/2309.07314) · 论文公开 | [代码](https://github.com/haoheliu/versatile_audio_super_resolution) | — | — | — | AX650 NPU3，5.12 s、DDIM-10；完整链路与 PyTorch 相似度 0.9917。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/AudioSR.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/AudioSR.AXERA) |
| [FastWave](https://github.com/Nikait/FastWave)<br>[详情](#sr-06)<br><sub>6–48 kHz → 48 kHz；多步生成。 · 来源：Nikait/FastWave</sub> | [2026-03](https://arxiv.org/abs/2603.04122) · 论文公开 | [代码](https://github.com/Nikait/FastWave) | — | — | — | AX650 C++ 4 步 RTF 5.51、8 步 10.97；[社区权重及实测](https://huggingface.co/HY-2012/FastWave.AXERA)。 | — | 🔵 社区/个人 |
| [UniverSR](https://github.com/woongzip1/UniverSR)<br>[详情](#sr-05)<br><sub>语音与通用音频分别提供权重，关注量化后高频。 · 来源：woongzip1/UniverSR</sub> | [2026-02-25](https://huggingface.co/woongzip1/universr-speech) · HF 权重建仓 | [代码](https://github.com/woongzip1/UniverSR) | [模型卡](https://huggingface.co/woongzip1/universr-speech) | — | speech 权重支持 8 / 12 / 16 / 24 → 48 kHz；板端重点核对 8 kHz、16 kHz 两档。 | [社区 AX 权重](https://huggingface.co/HY-2012/UniverSR.AXERA)。 | — | 🔵 社区/个人 |
| [NU-Wave 2](https://github.com/maum-ai/nuwave2)<br>[详情](#sr-04)<br><sub>多输入采样率带宽扩展，扩散声码。 · 来源：maum-ai/nuwave2</sub> | [2022-06](https://arxiv.org/abs/2206.08545) · 论文公开 | [代码](https://github.com/maum-ai/nuwave2) | — | — | — | — | — | ⚪ 待核实 |
| **[AERO](https://github.com/slp-rl/aero)**<br><sub>频谱域语音带宽扩展 · 8→16/24k、12→48k<br>来源：slp-rl/aero</sub> | 2022-11 · 论文 | [代码](https://github.com/slp-rl/aero) | — | — | — | — | 语音 | ⚪ 待核实 |
| **[FlashSR（KAIST）](https://github.com/jakeoneijk/FlashSR_Inference)**<br><sub>单步蒸馏扩散通用音频超分 · 48k 输出；HF 为第三方再分发<br>来源：jakeoneijk/FlashSR_Inference / laion/FlashSR_One-step_Versatile_Audio_Super-resolution</sub> | 2025-01 · 论文 | [代码](https://github.com/jakeoneijk/FlashSR_Inference) | [模型卡](https://huggingface.co/laion/FlashSR_One-step_Versatile_Audio_Super-resolution) | — | — | — | 语音/音乐/音效 | ⚪ 待核实 |
| **[VoiceFixer](https://github.com/haoheliu/voicefixer)**<br><sub>修复低分辨率、削波及噪声 · 2–44.1k→44.1k；非流式<br>来源：haoheliu/voicefixer</sub> | 2021-09 · 论文 | [代码](https://github.com/haoheliu/voicefixer) | — | — | — | — | 语音 | ⚪ 待核实 |
| **[NU-Wave](https://github.com/maum-ai/nuwave)**<br><sub>扩散式神经音频上采样 · 研究基线<br>来源：maum-ai/nuwave</sub> | 2021-04 · 论文 | [代码](https://github.com/maum-ai/nuwave) | — | — | — | — | 音频 | ⚪ 待核实 |
| **[FlashSR（YatharthS）](https://github.com/ysharma3501/FlashSR)**<br><sub>HierSpeech++ 轻量上采样 · 16→48k；非 KAIST 同名模型<br>来源：ysharma3501/FlashSR / YatharthS/FlashSR</sub> | 2025-11-16 · HF 建仓 | [代码](https://github.com/ysharma3501/FlashSR) | [模型卡](https://huggingface.co/YatharthS/FlashSR) | —（ONNX约500KB非参数量） | — | 上游称200–400×实时，设备未明 | 音频 | ⚪ 待核实 |
| **[AudioSR OpenVINO](https://github.com/intel/openvino-plugins-ai-audacity)**<br><sub>AudioSR的OpenVINO拆图部署，非新架构<br>来源：intel/openvino-plugins-ai-audacity / BOGDANIMAL/versatile_audio_super_resolution_openvino</sub> | 2026-04-25 · HF IR 建仓 | [代码](https://github.com/intel/openvino-plugins-ai-audacity) | [模型卡](https://huggingface.co/BOGDANIMAL/versatile_audio_super_resolution_openvino) | — | — | — | 通用音频 | ⚪ 待核实 |
| [NVSR](https://github.com/haoheliu/ssr_eval)<br>[详情](#sr-classic-nvsr)<br><sub>声码器式语音带宽扩展，离线对照 · 来源：haoheliu/ssr_eval</sub> | [2022](https://www.isca-archive.org/interspeech_2022/liu22x_interspeech.html) · Interspeech 2022 | [代码](https://github.com/haoheliu/ssr_eval) | — | 99.0M | README：44.1 kHz 输出，8k/16k 输入 LSD 0.91/0.79 | — | 语音 | ⚪ 待核实 |

**状态图例：** 🟢 ![官方工程](https://img.shields.io/badge/AXERA-官方-brightgreen) · 🟡 ![同系列](https://img.shields.io/badge/AXERA-同系列-yellow) · 🔵 ![社区](https://img.shields.io/badge/AXERA-社区-blue) · ⚪ ![待核实](https://img.shields.io/badge/AXERA-待核实-lightgrey)

> “—”表示来源未披露或尚未核实；历史数据沿用已有来源，不与本轮重新核验混同。指标列保留原始口径（可能包含多项数据）。

<details>
<summary>选型建议</summary>

- **中文轻量流式：** 16→48k 优先评估 YatharthS FlashSR、LavaSR、FlowHigh。
- **通用离线：** AERO、VoiceFixer 是不同输出采样率的离线对照。
- **研究对比：** KAIST FlashSR、NU-Wave 用于扩散研究；块处理不等于真流式。

</details>

<details>
<summary>补充说明与收录口径</summary>

- 2019 年至今；工程与模型分别计数，同一模型不同部署实现明确标明。旧条目指标和锚点保留于下方历史资料，模型名称改为直达上游。
- 第 2 轮每类新增 5 条。全部候选 GitHub README 已读取，HF 有可用对应卡则附；不以其他任务权重代替当前模型权重。
- 数据不可横向直接比较，速度需记录芯片、精度、输入范围；具体见[维护协议](../CONTRIBUTING.md)及[本轮检索日志](../docs/search-log-round2.md)。
- [待人工核实清单](../docs/manual-review-round2.md)

</details>

### 历史版本、指标与参数评测

[首页](../README.md)　/　音频超分　·　[适配队列](../BACKLOG.md)　·　[测试口径](../docs/benchmarking.md)

[版本索引](#版本索引) · [指标速览](#指标速览) · [参数与评测](#参数与评测)

> **本栏关注**　8 / 16 → 48 kHz 的频谱误差与实时率。按 8→48 kHz、16→48 kHz 分开。比较 LSD、高频伪影、块边界、长音频 RTF 与实际首块；区分真增量和分窗 overlap-add。

#### 版本索引

6 个条目按可核实的时间倒序排列。点击日期查看出处，点击模型名称进入上游工程或模型卡；点击「详情」查看本站参数、质量和速度。权重建仓日期仅表示该仓的创建时间。

| 模型 / 工程 | 时间及依据 | 上游入口 | AXERA 适配 |
|---|---|---|---|
| [FastWave](https://github.com/Nikait/FastWave) · [详情](#sr-06) | [2026-03](https://arxiv.org/abs/2603.04122) · 论文公开 | [代码](https://github.com/Nikait/FastWave) | 🔵 社区/个人 |
| [UniverSR](https://github.com/woongzip1/UniverSR) · [详情](#sr-05) | [2026-02-25](https://huggingface.co/woongzip1/universr-speech) · HF 权重建仓 | [代码](https://github.com/woongzip1/UniverSR) · [模型卡](https://huggingface.co/woongzip1/universr-speech) | 🔵 社区/个人 |
| [LavaSR](https://github.com/ysharma3501/LavaSR) · [详情](#sr-01) | [2026-02-11](https://huggingface.co/YatharthS/LavaSR) · HF 权重建仓 | [代码](https://github.com/ysharma3501/LavaSR) · [模型卡](https://huggingface.co/YatharthS/LavaSR) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/LavaSR.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/LavaSR.AXERA) |
| [FlowHigh](https://github.com/jjunak-yun/FLowHigh_code) · [详情](#sr-02) | [2025-01](https://arxiv.org/abs/2501.04926) · 论文公开 | [代码](https://github.com/jjunak-yun/FLowHigh_code) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/FlowHigh.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/FlowHigh.AXERA) |
| [AudioSR](https://github.com/haoheliu/versatile_audio_super_resolution) · [详情](#sr-03) | [2023-09](https://arxiv.org/abs/2309.07314) · 论文公开 | [代码](https://github.com/haoheliu/versatile_audio_super_resolution) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/AudioSR.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/AudioSR.AXERA) |
| [NU-Wave 2](https://github.com/maum-ai/nuwave2) · [详情](#sr-04) | [2022-06](https://arxiv.org/abs/2206.08545) · 论文公开 | [代码](https://github.com/maum-ai/nuwave2) | ⚪ 待核实 |
| [NVSR](https://github.com/haoheliu/ssr_eval) · [详情](#sr-classic-nvsr) | [2022](https://www.isca-archive.org/interspeech_2022/liu22x_interspeech.html) · Interspeech 2022 | [代码](https://github.com/haoheliu/ssr_eval) | ⚪ 待核实 |

#### 指标速览

##### 同一测试集下的重建质量

FastWave 作者在 VCTK 的 8 位测试说话人上比较了四种方法。输出均为 48 kHz；LSD 越低，重建与参考音频的对数频谱距离越小。[实验与配置](https://github.com/Nikait/FastWave#results)

| 模型 / 步数 | 8 → 48 kHz LSD ↓ | 16 → 48 kHz LSD ↓ | 参数量（该实验） |
|---|---:|---:|---:|
| [FastWave](https://github.com/Nikait/FastWave) · 4 NFE | 1.18 ± 0.12 | 1.04 ± 0.10 | 1.3M |
| [FastWave](https://github.com/Nikait/FastWave) · 8 NFE | 1.19 ± 0.11 | 0.98 ± 0.08 | 1.3M |
| [NU-Wave 2](https://github.com/maum-ai/nuwave2) · 8 NFE | 1.15 ± 0.10 | 0.94 ± 0.08 | 1.8M |
| [FlowHigh](https://github.com/jjunak-yun/FLowHigh_code) | 0.96 ± 0.08 | 0.85 ± 0.09 | 49.4M |
| [AudioSR](https://github.com/haoheliu/versatile_audio_super_resolution) | 1.55 ± 0.15 | 1.37 ± 0.16 | 1285.4M |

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


<a id="sr-classic-nvsr"></a>

##### NVSR

声码器式语音带宽扩展，离线对照。

- **时间及依据**　[2022](https://www.isca-archive.org/interspeech_2022/liu22x_interspeech.html) · Interspeech 2022。
- **上游入口**　[代码](https://github.com/haoheliu/ssr_eval)。
- **参数与评测**　参数：99.0M；质量：README：44.1 kHz 输出，8k/16k 输入 LSD 0.91/0.79；速度：—。
- **AXERA 适配**　⚪ 待核实。



### 待核实线索（不计主表）

- APNet：名称对应声码器线索，未证实指定作者的独立超分工程。
- BEVGAN、TF-GAN：未定位到可验证的同名音频超分上游；⚠️ 链接未验证，暂不提供猜测链接。
- NVSR：已确认作者评测仓库含基线和权重入口，44.1 kHz 结果不得当作 48 kHz 实测。
