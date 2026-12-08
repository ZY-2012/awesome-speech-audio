## 🧹 降噪与语音增强 Speech Enhancement

> DNSMOS、PESQ、STOI 与算法延迟。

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

[首页](../README.md)　/　降噪与增强　·　[适配队列](../BACKLOG.md)　·　[测试口径](../docs/benchmarking.md)

[版本索引](#版本索引) · [指标速览](#指标速览) · [参数与评测](#参数与评测)

> **本栏关注**　DNSMOS、PESQ、STOI 与算法延时。以相同噪声、输入 SNR 与采样率比较 DNSMOS、STOI、PESQ；另测帧长、lookahead、CPU 前后处理和完整链路 RTF。

#### 版本索引

7 个条目按可核实的时间倒序排列。点击日期查看出处，点击模型查看参数、质量和速度。权重建仓日期仅表示该仓的创建时间。

| 模型 / 工程 | 时间及依据 | 上游入口 | AXERA 适配 |
|---|---|---|---|
| [Lightweight Speech Denoising](#denoise-03) | [2026-05-08](https://github.com/AXERA-TECH/Lightweight-Speech-Denoising.axera/commit/c9883a39ecdcc7910b5e9461a95d6af83779596f) · 工程提交 | [代码](https://github.com/AXERA-TECH/Lightweight-Speech-Denoising.axera) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/Lightweight-Speech-Denoising.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/Lightweight-Speech-Denoising.axera) |
| [H-GTCRN](#denoise-02) | [2026-03-13](https://github.com/Max1Wz/H-GTCRN) · 代码及权重发布 | [代码](https://github.com/Max1Wz/H-GTCRN) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/H-GTCRN.AXERA) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/H-GTCRN.AXERA) |
| [FastEnhancer](#denoise-07) | [2025-09](https://arxiv.org/abs/2509.21867) · 论文公开 | [代码](https://github.com/aask1357/fastenhancer) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/fastenhancer.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/fastenhancer.axera) |
| [GTCRN](#denoise-01) | [2024](https://github.com/Xiaobin-Rong/gtcrn) · ICASSP 论文 | [代码](https://github.com/Xiaobin-Rong/gtcrn) | 🟢 官方工程/包 [AX 代码](https://github.com/AXERA-TECH/gtcrn.axera) · [AX 权重/说明](https://huggingface.co/AXERA-TECH/gtcrn.axera) |
| [DeepFilterNet](#denoise-04) | [2021-10](https://arxiv.org/abs/2110.05588) · 论文公开 | [代码](https://github.com/Rikorose/DeepFilterNet) | ⚪ 待核实 |
| [FullSubNet](#denoise-05) | [2020-10](https://arxiv.org/abs/2010.15508) · 论文公开 | [代码](https://github.com/Audio-WestlakeU/FullSubNet) | ⚪ 待核实 |
| [DNS Challenge](#denoise-06) | [2020-01-14](https://github.com/microsoft/DNS-Challenge/commit/02f176a0d112ebe41257d3c9407ca7f324135705) · 工程提交 | [代码](https://github.com/microsoft/DNS-Challenge) | ⚪ 待核实 |

#### 指标速览

##### 板端处理速度

| 工程 | 输入 | AX 端结果 | 计时范围 |
|---|---|---|---|
| [FastEnhancer Tiny](#denoise-07) | 16 / 48 kHz | C++ RTF 0.02 / 0.05 | AX650，剔除加载 |
| [H-GTCRN](#denoise-02) | 16 kHz | RTF 约 0.36 | AX650，CPU 与 NPU 全链路 |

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


</details>
