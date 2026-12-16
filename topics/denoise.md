<!-- FILE: topics/denoise.md -->
## 降噪与语音增强 Speech Enhancement

> DNSMOS、PESQ、STOI 与算法延迟。

[首页](../README.md) · [适配队列](../BACKLOG.md) · [测试口径](../docs/maintenance.md) · [上一类：语音对话助手](assistant.md) · [下一类：音频超分](sr.md)

[候选](#待关注候选区) · [完整表](#完整收录表) · [指标](#指标速览) · [模型详情](#参数与评测)

模型名称 → 上游；详情 → 本页；AX 链接 → 适配依据。

### 已适配区

**🟢 4 · 🟡 1 · 🔵 0 · ⚪ 16** · 共 21 条。

完整证据按状态列在[主表](#完整收录表)；🟡 只表示同系列，不能当作本版本已适配。

### 待关注候选区

- [FastEnhancer Students](https://github.com/hernan-lc/fastenhancer-students) · [详情](#denoise-fast-students)：首选 Tiny/Base 复用原 AX 工程，对照 Tono9。
- [Voice Isolator CPU](https://huggingface.co/Scicom-intl/voice-isolator-cpu) · [详情](#denoise-voice-isolator-cpu)：10M 背景人声抑制，先做中文联测。
- [HarmoChrono v1.2](https://github.com/vovanphuc/HarmoChrono) · [详情](#denoise-harmochrono)：因果增强与说话人锁定；权重非商用。

<details>
<summary>其他候选与历史选型线索</summary>

- **[Stream.FM](https://github.com/sp-uhh/streamfm)**：生成式流匹配流式恢复，含带宽扩展配置。
- **[Real-time RE-USE](https://huggingface.co/nvidia/Real-time_RE-USE)**：8–48k输入多退化增强；研究权重非商用。
- **[SE-AGCNet](https://github.com/Jinming00/SE-AGCNet)**：会议联合降噪与自动增益控制。

- **[ClearerVoice-Studio](https://github.com/modelscope/ClearerVoice-Studio)**：工具集；分别评估各权重。
- **[SepFormer WHAM 16k](https://github.com/speechbrain/speechbrain)**：离线。
- **[SGMSE](https://github.com/sp-uhh/sgmse)**：迭代扩散；离线对照。
- **[MP-SENet](https://github.com/yxlu-0102/MP-SENet)**：实时性待测。
- **[DPDFNet](https://github.com/ceva-ip/DPDFNet)**：流式；ONNX/TFLite。

</details>

### 完整收录表

| 模型/工程 | 发布时间 | GitHub | HuggingFace | 参数量 | 精度/指标 | 速度 | 语言 | AXERA 状态 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Lightweight Speech Denoising](https://github.com/AXERA-TECH/Lightweight-Speech-Denoising.axera)<br>[详情](#denoise-03)<br><sub>轻量实时降噪，适合多芯片回归。</sub> | [2026-05-08](https://github.com/AXERA-TECH/Lightweight-Speech-Denoising.axera/commit/c9883a39ecdcc7910b5e9461a95d6af83779596f) · 工程提交 | [代码](https://github.com/AXERA-TECH/Lightweight-Speech-Denoising.axera) | — | — | — | AX620Q、AX630C、AX650 已验证。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Lightweight-Speech-Denoising.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/Lightweight-Speech-Denoising.axera) |
| [H-GTCRN](https://github.com/Max1Wz/H-GTCRN)<br>[详情](#denoise-02)<br><sub>多通道增强；分开计 CPU 空间处理与 NPU 推理。</sub> | [2026-03-13](https://github.com/Max1Wz/H-GTCRN) · 代码及权重发布 | [代码](https://github.com/Max1Wz/H-GTCRN) | — | — | AX650 16 kHz 样例，24.2 MB；全链路 RTF 约 0.36，单计 NPU 为 0.0023。 | AX650；10 s 样例端到端约 3.6 s。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/H-GTCRN.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/H-GTCRN.AXERA) |
| [FastEnhancer](https://github.com/aask1357/fastenhancer)<br>[详情](#denoise-07)<br><sub>流式降噪；分别核对采样率、模型加载和端到端耗时。</sub> | [2025-09](https://arxiv.org/abs/2509.21867) · 论文公开 | [代码](https://github.com/aask1357/fastenhancer) | — | — | T / B 两款在 Xeon 的 RTF 0.012 / 0.022；原表 PESQ 2.99 / 3.13、STOI 0.940 / 0.945。 | AX650，16 / 48 kHz 的 Tiny 版 21,774 / 28,078 参数；C++ RTF 0.02 / 0.05，Python 0.21 / 0.34，剔除加载耗时。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/fastenhancer.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/fastenhancer.axera) |
| [GTCRN](https://github.com/Xiaobin-Rong/gtcrn)<br>[详情](#denoise-01)<br><sub>低复杂度因果时频增强。</sub> | [2024](https://github.com/Xiaobin-Rong/gtcrn) · ICASSP 论文 | [代码](https://github.com/Xiaobin-Rong/gtcrn) | — | — | 48.2K，33.0 MMAC/s；DNS3 blind 的 DNSMOS P.808 3.44、OVRL 2.70；i5-12400 流式 RTF 0.07。 | AX650N。 | — | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/gtcrn.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/gtcrn.axera) |
| [FastEnhancer Students](https://github.com/hernan-lc/fastenhancer-students)<br>[详情](#denoise-fast-students)<br><sub>48 kHz 因果流式；Voice Isolator 蒸馏</sub> | [2026-12-14](https://huggingface.co/melser/fastenhancer-students-onnx) · HF 建仓 | [代码](https://github.com/hernan-lc/fastenhancer-students) | [模型卡](https://huggingface.co/melser/fastenhancer-students-onnx) | 28K / 101K / 207K / 516K | p257 SI-SDR：Tiny 17.37、Base 17.71、Small 17.93、Tono9 18.32 dB | Xeon 21.5× / 14× / 10.2× / 2.5× 实时 | 语音，英文评测 | 🟡 同系列 [FastEnhancer AX 官方包](https://huggingface.co/AXERA-TECH/fastenhancer.axera) |
| [HarmoChrono v1.2](https://github.com/vovanphuc/HarmoChrono)<br>[详情](#denoise-harmochrono)<br><sub>因果增强 / 音乐分离 / 目标说话人提取；研究权重</sub> | [2026-12-07](https://huggingface.co/VoVanPhuc/HarmoChrono) · HF 建仓 | [代码](https://github.com/vovanphuc/HarmoChrono) | [模型卡](https://huggingface.co/VoVanPhuc/HarmoChrono) | 11.5–25.8M（各 preset） | MUSDB18-HQ 50 首 sep_base/pro vocal median cSDR 7.30/7.41 dB；TSE multilingual SI-SDR 4.45 dB（keep） | 16/48 kHz；算法延迟 50–72.67 ms；base_16k 4 CPU threads RTF ~0.46 | 语音 EN/VI/多语；中文单测待补 | ⚪ 待核实 |
| [Voice Isolator CPU](https://huggingface.co/Scicom-intl/voice-isolator-cpu)<br>[详情](#denoise-voice-isolator-cpu)<br><sub>实时目标人声隔离；10 ms 帧</sub> | [2026-10-25](https://huggingface.co/Scicom-intl/voice-isolator-cpu) · HF 建仓 | —（HF 内含运行代码） | [模型卡](https://huggingface.co/Scicom-intl/voice-isolator-cpu) | 10M / 22M | AliMeeting CER：原始 29.40% → 22M CPU live 15.82%（作者） | 16 kHz，10 ms 帧/算法延迟；单线程 ORT（非 AX 板测） | 语音；含中文 AliMeeting 评测 | ⚪ 待核实 |
| [DeepFilterNet](https://github.com/Rikorose/DeepFilterNet)<br>[详情](#denoise-04)<br><sub>全带宽实时深度滤波；带流式客户端。</sub> | [2021-10](https://arxiv.org/abs/2110.05588) · 论文公开 | [代码](https://github.com/Rikorose/DeepFilterNet) | — | — | 第三方 DNS4 blind 复测，DeepFilterNet3 的 DNSMOS P.808 3.71、OVL 2.96 [实验表 3](https://arxiv.org/abs/2512.16420)。 | — | — | ⚪ 待核实 |
| [FullSubNet](https://github.com/Audio-WestlakeU/FullSubNet)<br>[详情](#denoise-05)<br><sub>全频带/子频带融合；语音质量基线。</sub> | [2020-10](https://arxiv.org/abs/2010.15508) · 论文公开 | [代码](https://github.com/Audio-WestlakeU/FullSubNet) | — | — | 第三方 DNS4 blind 复测，DNSMOS P.808 3.62、OVL 2.90 [实验表 3](https://arxiv.org/abs/2512.16420)。 | — | — | ⚪ 待核实 |
| [DNS Challenge](https://github.com/microsoft/DNS-Challenge)<br>[详情](#denoise-06)<br><sub>数据、测试集及 DNSMOS 评测入口。</sub> | [2020-01-14](https://github.com/microsoft/DNS-Challenge/commit/02f176a0d112ebe41257d3c9407ca7f324135705) · 工程提交 | [代码](https://github.com/microsoft/DNS-Challenge) | — | — | — | — | — | ⚪ 待核实 |
| **[ClearerVoice-Studio](https://github.com/modelscope/ClearerVoice-Studio)**<br><sub>FRCRN、MossFormer 等增强工具集 · 工具集；分别评估各权重</sub> | 2024-11 · 发布 | [代码](https://github.com/modelscope/ClearerVoice-Studio) | — | 随模型 | — | — | 语音 | ⚪ 待核实 |
| **[SepFormer WHAM 16k](https://github.com/speechbrain/speechbrain)**<br><sub>基于分离架构的语音降噪 · 离线</sub> | 2022-06-30 · HF 建仓 | [代码](https://github.com/speechbrain/speechbrain) | [模型卡](https://huggingface.co/speechbrain/sepformer-wham16k-enhancement) | — | WHAM test SI-SNR 13.8；PESQ 2.20 | — | 英语评测 | ⚪ 待核实 |
| **[SGMSE](https://github.com/sp-uhh/sgmse)**<br><sub>扩散式语音增强与去混响 · 迭代扩散；离线对照</sub> | 2021 · 首篇研究 | [代码](https://github.com/sp-uhh/sgmse) | [模型卡](https://huggingface.co/sp-uhh/speech-enhancement-sgmse) | — | — | — | 英语评测 | ⚪ 待核实 |
| **[MP-SENet](https://github.com/yxlu-0102/MP-SENet)**<br><sub>并行估计幅度和相位谱 · 实时性待测</sub> | 2023-05 · 论文 | [代码](https://github.com/yxlu-0102/MP-SENet) | — | — | — | — | 语音 | ⚪ 待核实 |
| **[DPDFNet](https://github.com/ceva-ip/DPDFNet)**<br><sub>8/16/48k 有状态实时增强 · 流式；ONNX/TFLite</sub> | 2025-12-17 · HF 建仓 | [代码](https://github.com/ceva-ip/DPDFNet) | [模型卡](https://huggingface.co/Ceva-IP/DPDFNet) | 16k 2.31–3.54M（README） | — | 首块缓冲约20 ms、后续约10 ms（算法） | 语音 | ⚪ 待核实 |
| **[Stream.FM](https://github.com/sp-uhh/streamfm)**<br><sub>生成式流匹配流式恢复，含带宽扩展配置</sub> | 2025-12 · 预印本；2026期刊 | [代码](https://github.com/sp-uhh/streamfm) | — | — | — | — | 语音 | ⚪ 待核实 |
| **[Real-time RE-USE](https://huggingface.co/nvidia/Real-time_RE-USE)**<br><sub>8–48k输入多退化增强；研究权重非商用</sub> | 2026-04-14 · HF 建仓 | [代码](https://github.com/altunenes/re-use-rs) | [模型卡](https://huggingface.co/nvidia/Real-time_RE-USE) | HF张量13.48M | — | 社区Rust：Apple M3、16k，4–8层每20ms帧耗时8.4–14.7ms | 语言无关 | ⚪ 待核实 |
| **[SE-AGCNet](https://github.com/Jinming00/SE-AGCNet)**<br><sub>会议联合降噪与自动增益控制</sub> | 2026-06 · 预印本 | [代码](https://github.com/Jinming00/SE-AGCNet) | — | — | — | — | 语音 | ⚪ 待核实 |
| [DCCRN](https://github.com/huyanxin/DeepComplexCRN)<br>[详情](#denoise-classic-dccrn)<br><sub>复数时频增强；原作者样例与社区实现</sub> | [2020-08](https://arxiv.org/abs/2008.00264) · 论文首发 | [代码](https://github.com/huyanxin/DeepComplexCRN) · [社区实现](https://github.com/wangtianrui/DCCRN) | — | — | 社区实现自报 synthetic test PESQ 均值 2.68（150 条） | — | 语音 | ⚪ 待核实 |
| [Demucs / denoiser](https://github.com/facebookresearch/denoiser)<br>[详情](#denoise-classic-denoiser)<br><sub>时域实时降噪，支持真流式评估</sub> | [2020](https://github.com/facebookresearch/denoiser) · README 标注 Interspeech 2020 | [代码](https://github.com/facebookresearch/denoiser) | — | — | — | README：每额外增加 1 帧 lookahead 增加 16 ms | 语音 | ⚪ 待核实 |
| [MossFormer2_SE_48K](https://github.com/modelscope/ClearerVoice-Studio)<br>[详情](#denoise-classic-mossformer2)<br><sub>48 kHz 全带宽语音增强权重</sub> | [2024-12](https://github.com/modelscope/ClearerVoice-Studio) · README 记录预训练模型公开（系列口径） | [代码](https://github.com/modelscope/ClearerVoice-Studio) | [模型卡](https://huggingface.co/alibabasglab/MossFormer2_SE_48K) | — | — | — | 语音 | ⚪ 待核实 |

🟢 官方 · 🟡 同系列 · 🔵 社区 · ⚪ 待核实 · — 未披露。不同数据集、硬件与精度不可直接排名。

<details>
<summary>选型建议</summary>

- **中文轻量流式：** 实时端侧优先 GTCRN、DPDFNet，测试帧移与算法延迟。
- **通用离线：** ClearerVoice、MP-SENet 按权重测试离线增强。
- **研究对比：** SepFormer、SGMSE 用作质量对照。

</details>

### 历史版本、指标与参数评测

> **本栏关注**　DNSMOS、PESQ、STOI 与算法延时。以相同噪声、输入 SNR 与采样率比较 DNSMOS、STOI、PESQ；另测帧长、lookahead、CPU 前后处理和完整链路 RTF。

#### 版本索引

日期及依据同时列在主表；此处保留历史索引。

<details>
<summary>展开历史版本索引</summary>

| 模型 / 工程 | 时间及依据 | 上游入口 | AXERA 适配 |
| --- | --- | --- | --- |
| [FastEnhancer Students](https://github.com/hernan-lc/fastenhancer-students) · [详情](#denoise-fast-students) | [2026-12-14](https://huggingface.co/melser/fastenhancer-students-onnx) · HF 建仓 | [代码](https://github.com/hernan-lc/fastenhancer-students) · [模型卡](https://huggingface.co/melser/fastenhancer-students-onnx) | 🟡 同系列 [FastEnhancer AX 官方包](https://huggingface.co/AXERA-TECH/fastenhancer.axera) |
| [Voice Isolator CPU](https://huggingface.co/Scicom-intl/voice-isolator-cpu) · [详情](#denoise-voice-isolator-cpu) | [2026-10-25](https://huggingface.co/Scicom-intl/voice-isolator-cpu) · HF 建仓 | [模型卡](https://huggingface.co/Scicom-intl/voice-isolator-cpu) | ⚪ 待核实 |
| [HarmoChrono v1.2](https://github.com/vovanphuc/HarmoChrono) · [详情](#denoise-harmochrono) | [2026-12-07](https://huggingface.co/VoVanPhuc/HarmoChrono) · HF 建仓 | [代码](https://github.com/vovanphuc/HarmoChrono) · [模型卡](https://huggingface.co/VoVanPhuc/HarmoChrono) | ⚪ 待核实 |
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

</details>

#### 指标速览

##### 板端处理速度

| 工程 | 输入 | AX 端结果 | 计时范围 |
|---|---|---|---|
| [FastEnhancer Tiny](https://github.com/aask1357/fastenhancer) | 16 / 48 kHz | C++ RTF 0.02 / 0.05 | AX650，剔除加载 |
| [H-GTCRN](https://github.com/Max1Wz/H-GTCRN) | 16 kHz | RTF 约 0.36 | AX650，CPU 与 NPU 全链路 |

#### 参数与评测

HF 张量统计可能只覆盖一个组件。质量指标随数据集和版本变化；板端延迟受芯片、核数、缓存与输入长度影响。

<a id="denoise-fast-students"></a>

##### FastEnhancer Students

- **四档模型：** Tiny 28,078（142 KB）；Base 101,078（430 KB）；Small 207,282（847 KB）；Tono9 516,147（约 2 MB）；48 kHz 因果流式、显式状态，最大算法延迟约 21 ms。
- **依据：** [原始学生项目](https://github.com/hernan-lc/fastenhancer-students)、[v1.4.0 ONNX 镜像](https://huggingface.co/melser/fastenhancer-students-onnx)；镜像 2026-12-14 建仓，MIT；教师为 [Inworld Voice Isolator](https://github.com/inworld-ai/voice-isolator)。v1.5 duo/i10 为后续背景说话人隔离版本，先核精确权重。
- **部署：** [原 FastEnhancer AX 工程](https://github.com/AXERA-TECH/fastenhancer.axera) 可参考，非这些学生模型的精确 AX 包。优先 Tiny/Base 测 PESQ、STOI、DNSMOS、去混响、状态一致性和 AX650N RTF，Tono9 作质量上限。

<a id="denoise-voice-isolator-cpu"></a>

##### Voice Isolator CPU

- [模型卡、ONNX 及代码](https://huggingface.co/Scicom-intl/voice-isolator-cpu)；2026-12-16 更新，Apache-2.0；常规/agent 及 10M 版本，22M 蒸馏自 GPU 版。10M INT8 step 图约 12.2 MB，单独 enroll 图约 3.5 MB。
- 16 kHz 语音隔离；保留呼叫者、抑制背景人声，10 ms 帧与延迟。需要测试冷启动、主说话人误锁与 AEC 场景。
- [论文](https://arxiv.org/abs/2610.35272)；[LiveKit 运行接口](https://github.com/Scicom-AI-Enterprise-Organization/STT-API/tree/main/stt_api/livekit_plugin/voice_isolator)。先验证 10M ONNX、LSTM/state、中文远场 CER，再与 VAD/ASR 联测。

<a id="denoise-harmochrono"></a>

##### HarmoChrono v1.2

- [v1.2 权重及指标](https://huggingface.co/VoVanPhuc/HarmoChrono)（2026-12-16 更新）；[代码](https://github.com/vovanphuc/HarmoChrono) Apache-2.0，预训练权重 CC BY-NC-SA 4.0，**不作为商用 demo**。
- base_16k：11.5M、INT8 13.1MB、50ms；se_base_48k：12.5M、14.8MB、52.67ms；tse_16k：13.8M、14.3MB、50ms，CAM++ 7.2M 单计。
- 降噪与音乐分离不是超分指标；以研究基线记录。优先测试 16k 说话人隔离、中文远场、ONNX state 和 STFT 前后处理。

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
