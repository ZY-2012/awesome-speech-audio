<!-- FILE: topics/denoise.md -->
## 降噪与语音增强 Speech Enhancement

> DNSMOS、PESQ、STOI 与算法延迟。


[首页](../README.md) · [适配队列](../BACKLOG.md) · [测试口径](../docs/maintenance.md) · [上一类：语音对话助手](assistant.md) · [下一类：音频超分](sr.md)

模型名称链接直达上游 GitHub 工程或对应 Hugging Face 模型卡；「详情」为本站参数与评测，AXERA 链接为板端适配证据。

### 已适配区

[Lightweight Speech Denoising](https://github.com/AXERA-TECH/Lightweight-Speech-Denoising.axera) 🟢 · [H-GTCRN](https://github.com/Max1Wz/H-GTCRN) 🟢 · [FastEnhancer](https://github.com/aask1357/fastenhancer) 🟢 · [GTCRN](https://github.com/Xiaobin-Rong/gtcrn) 🟢

> 既有标记沿用上轮证据；本轮新增适配证据见完整表，第 4 轮复核全库。

### 待关注候选区

- **[Stream.FM](https://github.com/sp-uhh/streamfm)**：生成式流匹配流式恢复，含带宽扩展配置。
- **[Real-time RE-USE](https://huggingface.co/nvidia/Real-time_RE-USE)**：8–48k输入多退化增强；研究权重非商用。
- **[SE-AGCNet](https://github.com/Jinming00/SE-AGCNet)**：会议联合降噪与自动增益控制。

- **[ClearerVoice-Studio](https://github.com/modelscope/ClearerVoice-Studio)**：工具集；分别评估各权重。
- **[SepFormer WHAM 16k](https://github.com/speechbrain/speechbrain)**：离线。
- **[SGMSE](https://github.com/sp-uhh/sgmse)**：迭代扩散；离线对照。
- **[MP-SENet](https://github.com/yxlu-0102/MP-SENet)**：实时性待测。
- **[DPDFNet](https://github.com/ceva-ip/DPDFNet)**：流式；ONNX/TFLite。

### 完整收录表

| 模型/工程 | 发布时间 | GitHub | HuggingFace | 参数量 | 精度/指标 | 速度 | 语言 | AXERA 状态 |
|---|---|---|---|---|---|---|---|---|
| [Lightweight Speech Denoising](https://github.com/AXERA-TECH/Lightweight-Speech-Denoising.axera)<br>[详情](#denoise-03)<br><sub>轻量实时降噪，适合多芯片回归。 · 来源：AXERA-TECH/Lightweight-Speech-Denoising.axera</sub> | [2026-05-08](https://github.com/AXERA-TECH/Lightweight-Speech-Denoising.axera/commit/c9883a39ecdcc7910b5e9461a95d6af83779596f) · 工程提交 | [代码](https://github.com/AXERA-TECH/Lightweight-Speech-Denoising.axera) | — | — | — | AX620Q、AX630C、AX650 已验证。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Lightweight-Speech-Denoising.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/Lightweight-Speech-Denoising.axera) |
| [H-GTCRN](https://github.com/Max1Wz/H-GTCRN)<br>[详情](#denoise-02)<br><sub>多通道增强；分开计 CPU 空间处理与 NPU 推理。 · 来源：Max1Wz/H-GTCRN</sub> | [2026-03-13](https://github.com/Max1Wz/H-GTCRN) · 代码及权重发布 | [代码](https://github.com/Max1Wz/H-GTCRN) | — | — | AX650 16 kHz 样例，24.2 MB；全链路 RTF 约 0.36，单计 NPU 为 0.0023。 | AX650；10 s 样例端到端约 3.6 s。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/H-GTCRN.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/H-GTCRN.AXERA) |
| [FastEnhancer](https://github.com/aask1357/fastenhancer)<br>[详情](#denoise-07)<br><sub>流式降噪；分别核对采样率、模型加载和端到端耗时。 · 来源：aask1357/fastenhancer</sub> | [2025-09](https://arxiv.org/abs/2509.21867) · 论文公开 | [代码](https://github.com/aask1357/fastenhancer) | — | — | T / B 两款在 Xeon 的 RTF 0.012 / 0.022；原表 PESQ 2.99 / 3.13、STOI 0.940 / 0.945。 | AX650，16 / 48 kHz 的 Tiny 版 21,774 / 28,078 参数；C++ RTF 0.02 / 0.05，Python 0.21 / 0.34，剔除加载耗时。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/fastenhancer.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/fastenhancer.axera) |
| [GTCRN](https://github.com/Xiaobin-Rong/gtcrn)<br>[详情](#denoise-01)<br><sub>低复杂度因果时频增强。 · 来源：Xiaobin-Rong/gtcrn</sub> | [2024](https://github.com/Xiaobin-Rong/gtcrn) · ICASSP 论文 | [代码](https://github.com/Xiaobin-Rong/gtcrn) | — | — | 48.2K，33.0 MMAC/s；DNS3 blind 的 DNSMOS P.808 3.44、OVRL 2.70；i5-12400 流式 RTF 0.07。 | AX650N。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/gtcrn.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/gtcrn.axera) |
| [DeepFilterNet](https://github.com/Rikorose/DeepFilterNet)<br>[详情](#denoise-04)<br><sub>全带宽实时深度滤波；带流式客户端。 · 来源：Rikorose/DeepFilterNet</sub> | [2021-10](https://arxiv.org/abs/2110.05588) · 论文公开 | [代码](https://github.com/Rikorose/DeepFilterNet) | — | — | 第三方 DNS4 blind 复测，DeepFilterNet3 的 DNSMOS P.808 3.71、OVL 2.96 [实验表 3](https://arxiv.org/abs/2512.16420)。 | — | — | ⚪ 待核实 |
| [FullSubNet](https://github.com/Audio-WestlakeU/FullSubNet)<br>[详情](#denoise-05)<br><sub>全频带/子频带融合；语音质量基线。 · 来源：Audio-WestlakeU/FullSubNet</sub> | [2020-10](https://arxiv.org/abs/2010.15508) · 论文公开 | [代码](https://github.com/Audio-WestlakeU/FullSubNet) | — | — | 第三方 DNS4 blind 复测，DNSMOS P.808 3.62、OVL 2.90 [实验表 3](https://arxiv.org/abs/2512.16420)。 | — | — | ⚪ 待核实 |
| [DNS Challenge](https://github.com/microsoft/DNS-Challenge)<br>[详情](#denoise-06)<br><sub>数据、测试集及 DNSMOS 评测入口。 · 来源：microsoft/DNS-Challenge</sub> | [2020-01-14](https://github.com/microsoft/DNS-Challenge/commit/02f176a0d112ebe41257d3c9407ca7f324135705) · 工程提交 | [代码](https://github.com/microsoft/DNS-Challenge) | — | — | — | — | — | ⚪ 待核实 |
| **[ClearerVoice-Studio](https://github.com/modelscope/ClearerVoice-Studio)**<br><sub>FRCRN、MossFormer 等增强工具集 · 工具集；分别评估各权重<br>来源：modelscope/ClearerVoice-Studio</sub> | 2024-11 · 发布 | [代码](https://github.com/modelscope/ClearerVoice-Studio) | — | 随模型 | — | — | 语音 | ⚪ 待核实 |
| **[SepFormer WHAM 16k](https://github.com/speechbrain/speechbrain)**<br><sub>基于分离架构的语音降噪 · 离线<br>来源：speechbrain/speechbrain / speechbrain/sepformer-wham16k-enhancement</sub> | 2022-06-30 · HF 建仓 | [代码](https://github.com/speechbrain/speechbrain) | [模型卡](https://huggingface.co/speechbrain/sepformer-wham16k-enhancement) | — | WHAM test SI-SNR 13.8；PESQ 2.20 | — | 英语评测 | ⚪ 待核实 |
| **[SGMSE](https://github.com/sp-uhh/sgmse)**<br><sub>扩散式语音增强与去混响 · 迭代扩散；离线对照<br>来源：sp-uhh/sgmse / sp-uhh/speech-enhancement-sgmse</sub> | 2021 · 首篇研究 | [代码](https://github.com/sp-uhh/sgmse) | [模型卡](https://huggingface.co/sp-uhh/speech-enhancement-sgmse) | — | — | — | 英语评测 | ⚪ 待核实 |
| **[MP-SENet](https://github.com/yxlu-0102/MP-SENet)**<br><sub>并行估计幅度和相位谱 · 实时性待测<br>来源：yxlu-0102/MP-SENet</sub> | 2023-05 · 论文 | [代码](https://github.com/yxlu-0102/MP-SENet) | — | — | — | — | 语音 | ⚪ 待核实 |
| **[DPDFNet](https://github.com/ceva-ip/DPDFNet)**<br><sub>8/16/48k 有状态实时增强 · 流式；ONNX/TFLite<br>来源：ceva-ip/DPDFNet / Ceva-IP/DPDFNet</sub> | 2025-12-17 · HF 建仓 | [代码](https://github.com/ceva-ip/DPDFNet) | [模型卡](https://huggingface.co/Ceva-IP/DPDFNet) | 16k 2.31–3.54M（README） | — | 首块缓冲约20 ms、后续约10 ms（算法） | 语音 | ⚪ 待核实 |
| **[Stream.FM](https://github.com/sp-uhh/streamfm)**<br><sub>生成式流匹配流式恢复，含带宽扩展配置<br>来源：sp-uhh/streamfm</sub> | 2025-12 · 预印本；2026期刊 | [代码](https://github.com/sp-uhh/streamfm) | — | — | — | — | 语音 | ⚪ 待核实 |
| **[Real-time RE-USE](https://huggingface.co/nvidia/Real-time_RE-USE)**<br><sub>8–48k输入多退化增强；研究权重非商用<br>来源：altunenes/re-use-rs / nvidia/Real-time_RE-USE</sub> | 2026-04-14 · HF 建仓 | [代码](https://github.com/altunenes/re-use-rs) | [模型卡](https://huggingface.co/nvidia/Real-time_RE-USE) | HF张量13.48M | — | 社区Rust：Apple M3、16k，4–8层每20ms帧耗时8.4–14.7ms | 语言无关 | ⚪ 待核实 |
| **[SE-AGCNet](https://github.com/Jinming00/SE-AGCNet)**<br><sub>会议联合降噪与自动增益控制<br>来源：Jinming00/SE-AGCNet</sub> | 2026-06 · 预印本 | [代码](https://github.com/Jinming00/SE-AGCNet) | — | — | — | — | 语音 | ⚪ 待核实 |
| [DCCRN](https://github.com/huyanxin/DeepComplexCRN)<br>[详情](#denoise-classic-dccrn)<br><sub>复数时频增强；原作者样例与社区实现 · 来源：huyanxin/DeepComplexCRN</sub> | [2020-08](https://arxiv.org/abs/2008.00264) · 论文首发 | [代码](https://github.com/huyanxin/DeepComplexCRN) · [社区实现](https://github.com/wangtianrui/DCCRN) | — | — | 社区实现自报 synthetic test PESQ 均值 2.68（150 条） | — | 语音 | ⚪ 待核实 |
| [Demucs / denoiser](https://github.com/facebookresearch/denoiser)<br>[详情](#denoise-classic-denoiser)<br><sub>时域实时降噪，支持真流式评估 · 来源：facebookresearch/denoiser</sub> | [2020](https://github.com/facebookresearch/denoiser) · README 标注 Interspeech 2020 | [代码](https://github.com/facebookresearch/denoiser) | — | — | — | README：每额外增加 1 帧 lookahead 增加 16 ms | 语音 | ⚪ 待核实 |
| [MossFormer2_SE_48K](https://github.com/modelscope/ClearerVoice-Studio)<br>[详情](#denoise-classic-mossformer2)<br><sub>48 kHz 全带宽语音增强权重 · 来源：modelscope/ClearerVoice-Studio / alibabasglab/MossFormer2_SE_48K</sub> | [2024-12](https://github.com/modelscope/ClearerVoice-Studio) · README 记录预训练模型公开（系列口径） | [代码](https://github.com/modelscope/ClearerVoice-Studio) | [模型卡](https://huggingface.co/alibabasglab/MossFormer2_SE_48K) | — | — | — | 语音 | ⚪ 待核实 |

**状态图例：** 🟢 ![官方工程](https://img.shields.io/badge/AXERA-官方-brightgreen) · 🟡 ![同系列](https://img.shields.io/badge/AXERA-同系列-yellow) · 🔵 ![社区](https://img.shields.io/badge/AXERA-社区-blue) · ⚪ ![待核实](https://img.shields.io/badge/AXERA-待核实-lightgrey)

> “—”表示来源未披露或尚未核实；历史数据沿用已有来源，不与本轮重新核验混同。指标列保留原始口径（可能包含多项数据）。

<details>
<summary>选型建议</summary>

- **中文轻量流式：** 实时端侧优先 GTCRN、DPDFNet，测试帧移与算法延迟。
- **通用离线：** ClearerVoice、MP-SENet 按权重测试离线增强。
- **研究对比：** SepFormer、SGMSE 用作质量对照。

</details>

<details>
<summary>补充说明与收录口径</summary>

- 2019 年至今；工程与模型分别计数，同一模型不同部署实现明确标明。旧条目指标和锚点保留于下方历史资料，模型名称改为直达上游。
- 第 2 轮每类新增 5 条。全部候选 GitHub README 已读取，HF 有可用对应卡则附；不以其他任务权重代替当前模型权重。
- 数据不可横向直接比较，速度需记录芯片、精度、输入范围；具体见[维护协议](../CONTRIBUTING.md)及[本轮检索日志](../docs/search-log-round2.md)。
- [待人工核实清单](../docs/manual-review-round2.md)

</details>

### 历史版本、指标与参数评测

[首页](../README.md)　/　降噪与增强　·　[适配队列](../BACKLOG.md)　·　[测试口径](../docs/benchmarking.md)

[版本索引](#版本索引) · [指标速览](#指标速览) · [参数与评测](#参数与评测)

> **本栏关注**　DNSMOS、PESQ、STOI 与算法延时。以相同噪声、输入 SNR 与采样率比较 DNSMOS、STOI、PESQ；另测帧长、lookahead、CPU 前后处理和完整链路 RTF。

#### 版本索引

7 个条目按可核实的时间倒序排列。点击日期查看出处，点击模型名称进入上游工程或模型卡；点击「详情」查看本站参数、质量和速度。权重建仓日期仅表示该仓的创建时间。

| 模型 / 工程 | 时间及依据 | 上游入口 | AXERA 适配 |
|---|---|---|---|
| [Lightweight Speech Denoising](https://github.com/AXERA-TECH/Lightweight-Speech-Denoising.axera) · [详情](#denoise-03) | [2026-05-08](https://github.com/AXERA-TECH/Lightweight-Speech-Denoising.axera/commit/c9883a39ecdcc7910b5e9461a95d6af83779596f) · 工程提交 | [代码](https://github.com/AXERA-TECH/Lightweight-Speech-Denoising.axera) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Lightweight-Speech-Denoising.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/Lightweight-Speech-Denoising.axera) |
| [H-GTCRN](https://github.com/Max1Wz/H-GTCRN) · [详情](#denoise-02) | [2026-03-13](https://github.com/Max1Wz/H-GTCRN) · 代码及权重发布 | [代码](https://github.com/Max1Wz/H-GTCRN) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/H-GTCRN.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/H-GTCRN.AXERA) |
| [FastEnhancer](https://github.com/aask1357/fastenhancer) · [详情](#denoise-07) | [2025-09](https://arxiv.org/abs/2509.21867) · 论文公开 | [代码](https://github.com/aask1357/fastenhancer) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/fastenhancer.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/fastenhancer.axera) |
| [GTCRN](https://github.com/Xiaobin-Rong/gtcrn) · [详情](#denoise-01) | [2024](https://github.com/Xiaobin-Rong/gtcrn) · ICASSP 论文 | [代码](https://github.com/Xiaobin-Rong/gtcrn) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/gtcrn.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/gtcrn.axera) |
| [DeepFilterNet](https://github.com/Rikorose/DeepFilterNet) · [详情](#denoise-04) | [2021-10](https://arxiv.org/abs/2110.05588) · 论文公开 | [代码](https://github.com/Rikorose/DeepFilterNet) | ⚪ 待核实 |
| [FullSubNet](https://github.com/Audio-WestlakeU/FullSubNet) · [详情](#denoise-05) | [2020-10](https://arxiv.org/abs/2010.15508) · 论文公开 | [代码](https://github.com/Audio-WestlakeU/FullSubNet) | ⚪ 待核实 |
| [DNS Challenge](https://github.com/microsoft/DNS-Challenge) · [详情](#denoise-06) | [2020-01-14](https://github.com/microsoft/DNS-Challenge/commit/02f176a0d112ebe41257d3c9407ca7f324135705) · 工程提交 | [代码](https://github.com/microsoft/DNS-Challenge) | ⚪ 待核实 |
| [DCCRN](https://github.com/huyanxin/DeepComplexCRN) · [详情](#denoise-classic-dccrn) | [2020-08](https://arxiv.org/abs/2008.00264) · 论文首发 | [代码](https://github.com/huyanxin/DeepComplexCRN) | ⚪ 待核实 |
| [Demucs / denoiser](https://github.com/facebookresearch/denoiser) · [详情](#denoise-classic-denoiser) | [2020](https://github.com/facebookresearch/denoiser) · README 标注 Interspeech 2020 | [代码](https://github.com/facebookresearch/denoiser) | ⚪ 待核实 |
| [MossFormer2_SE_48K](https://github.com/modelscope/ClearerVoice-Studio) · [详情](#denoise-classic-mossformer2) | [2024-12](https://github.com/modelscope/ClearerVoice-Studio) · README 记录预训练模型公开（系列口径） | [代码](https://github.com/modelscope/ClearerVoice-Studio) · [模型卡](https://huggingface.co/alibabasglab/MossFormer2_SE_48K) | ⚪ 待核实 |

#### 指标速览

##### 板端处理速度

| 工程 | 输入 | AX 端结果 | 计时范围 |
|---|---|---|---|
| [FastEnhancer Tiny](https://github.com/aask1357/fastenhancer) | 16 / 48 kHz | C++ RTF 0.02 / 0.05 | AX650，剔除加载 |
| [H-GTCRN](https://github.com/Max1Wz/H-GTCRN) | 16 kHz | RTF 约 0.36 | AX650，CPU 与 NPU 全链路 |

#### 参数与评测

HF 张量统计可能只覆盖一个组件。质量指标随数据集和版本变化；板端延迟受芯片、核数、缓存与输入长度影响。

<a id="denoise-03"></a>

##### Lightweight Speech Denoising

轻量实时降噪，适合多芯片回归。

- **部署与评测记录**　AX620Q、AX630C、AX650 已验证。
- **补充数据**　tiny_v5 的 AX620Q / AX630C / AX650 实测 RTF 依次为 0.0332 / 0.0232 / 0.0117。
- **来源**　[代码](https://github.com/AXERA-TECH/Lightweight-Speech-Denoising.axera) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Lightweight-Speech-Denoising.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/Lightweight-Speech-Denoising.axera)

<a id="denoise-02"></a>

##### H-GTCRN

多通道增强；分开计 CPU 空间处理与 NPU 推理。

- **公开指标**　AX650 16 kHz 样例，24.2 MB；全链路 RTF 约 0.36，单计 NPU 为 0.0023。
- **部署与评测记录**　AX650；10 s 样例端到端约 3.6 s。
- **来源**　[代码](https://github.com/Max1Wz/H-GTCRN) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/H-GTCRN.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/H-GTCRN.AXERA)

<a id="denoise-07"></a>

##### FastEnhancer

流式降噪；分别核对采样率、模型加载和端到端耗时。

- **公开指标**　T / B 两款在 Xeon 的 RTF 0.012 / 0.022；原表 PESQ 2.99 / 3.13、STOI 0.940 / 0.945。
- **部署与评测记录**　AX650，16 / 48 kHz 的 Tiny 版 21,774 / 28,078 参数；C++ RTF 0.02 / 0.05，Python 0.21 / 0.34，剔除加载耗时。
- **来源**　[代码](https://github.com/aask1357/fastenhancer) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/fastenhancer.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/fastenhancer.axera)

<a id="denoise-01"></a>

##### GTCRN

低复杂度因果时频增强。

- **公开指标**　48.2K，33.0 MMAC/s；DNS3 blind 的 DNSMOS P.808 3.44、OVRL 2.70；i5-12400 流式 RTF 0.07。
- **部署与评测记录**　AX650N。
- **来源**　[代码](https://github.com/Xiaobin-Rong/gtcrn) · 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/gtcrn.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/gtcrn.axera)

<a id="denoise-04"></a>

##### DeepFilterNet

全带宽实时深度滤波；带流式客户端。

- **公开指标**　第三方 DNS4 blind 复测，DeepFilterNet3 的 DNSMOS P.808 3.71、OVL 2.96 [实验表 3](https://arxiv.org/abs/2512.16420)。
- **来源**　[代码](https://github.com/Rikorose/DeepFilterNet)

<a id="denoise-05"></a>

##### FullSubNet

全频带/子频带融合；语音质量基线。

- **公开指标**　第三方 DNS4 blind 复测，DNSMOS P.808 3.62、OVL 2.90 [实验表 3](https://arxiv.org/abs/2512.16420)。
- **来源**　[代码](https://github.com/Audio-WestlakeU/FullSubNet)

<a id="denoise-06"></a>

##### DNS Challenge

数据、测试集及 DNSMOS 评测入口。

- **评测数据**　此条为数据与评测工具。DNSMOS P.835 分项报告语音质量 SIG、背景 BAK、整体 OVRL；权重规模或推理 RTF 按参评降噪模型填写。
- **来源**　[代码](https://github.com/microsoft/DNS-Challenge)

[↑ 返回版本索引](#版本索引)　·　[全部专栏](../README.md)


<a id="denoise-classic-dccrn"></a>

##### DCCRN

复数时频增强；原作者样例与社区实现。

- **时间及依据**　[2020-08](https://arxiv.org/abs/2008.00264) · 论文首发。
- **上游入口**　[代码](https://github.com/huyanxin/DeepComplexCRN) · [社区实现及其独立结果](https://github.com/wangtianrui/DCCRN)。
- **参数与评测**　参数：—；质量：社区实现自报 synthetic test PESQ 均值 2.68（150 条）；速度：—。
- **AXERA 适配**　⚪ 待核实。

<a id="denoise-classic-denoiser"></a>

##### Demucs / denoiser

时域实时降噪，支持真流式评估。

- **时间及依据**　[2020](https://github.com/facebookresearch/denoiser) · README 标注 Interspeech 2020。
- **上游入口**　[代码](https://github.com/facebookresearch/denoiser)。
- **参数与评测**　参数：—；质量：—；速度：README：每额外增加 1 帧 lookahead 增加 16 ms。
- **AXERA 适配**　⚪ 待核实。

<a id="denoise-classic-mossformer2"></a>

##### MossFormer2_SE_48K

48 kHz 全带宽语音增强权重。

- **时间及依据**　[2024-12](https://github.com/modelscope/ClearerVoice-Studio) · README 记录预训练模型公开（系列口径）。
- **上游入口**　[代码](https://github.com/modelscope/ClearerVoice-Studio) · [模型卡](https://huggingface.co/alibabasglab/MossFormer2_SE_48K)。
- **参数与评测**　参数：—；质量：—；速度：—。
- **AXERA 适配**　⚪ 待核实。



### 经典参考

| 模型 / 工程 | 时间及依据 | 上游入口 | AXERA 适配 |
|---|---|---|---|
| [Conv-TasNet](https://github.com/kaituoxu/Conv-TasNet) | [2018-09](https://arxiv.org/abs/1809.07454) · 首次预印本，2019 期刊版 | [代码](https://github.com/kaituoxu/Conv-TasNet) | ⚪ 待核实 |

> 首次公开早于 2019，不计主表；主要任务是语音分离，不等同单通道降噪。
