# 板端测试口径

[首页](../README.md) · [适配队列](../BACKLOG.md) · [收录与维护](maintenance.md)

## 板测记录模板

| 提交/模型版本 | 芯片/核配置 | 量化与运行时 | 输入集/语言/句长 | chunk/右视野 | 冷/热、缓存 | 首结果 P50/P95 | RTF 或 tok/s | 质量与口径 | 峰值内存 |
|---|---|---|---|---|---|---|---|---|---|
| 待填 | | | | | | | | | |

RTF=推理耗时/音频时长；ASR 用输入音频，TTS 用输出音频。相似度需注明参照物；teacher/student SIM 反映导出一致性，不能代替听感 MOS。权重体积、模型参数和运行峰值内存分列。商业演示或分发前逐项核对代码、权重、数据与音色条款。

## 分任务验收

| 任务 | 首要质量指标 | 端侧时延 / 资源 |
|---|---|---|
| TTS | 中文 CER、英文 WER、SIM、听感 | 首可播放 PCM、持续 RTF、增量文本/音频、峰值内存 |
| ASR | 中文 CER、英文 WER | 稳定 partial、final、chunk/右视野、缓存、RTF |
| 助手 | 中文多轮、打断与恢复 | 停说至首 PCM、全栈峰值内存 |
| 降噪 / 超分 | DNSMOS/PESQ/STOI 或 LSD/频带、听感 | 算法延迟、因果性、状态、RTF |
| VAD / 声纹 | 漏检/误停、EER/FAR/FRR、DER（标注） | 帧移、端点、embedding 延迟 |
| Qwen | 指令遵循、中文任务 | TTFT、prefill/decoding tok/s、KV/峰值内存 |

[首页](../README.md) · [收录与维护](maintenance.md)
