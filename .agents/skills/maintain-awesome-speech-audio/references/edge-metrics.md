# 端侧适配筛选与验收

按用户优先任务：轻量流式 TTS ★★★、流式 ASR ★★★、语音助手 ★★，其余 ★。模型质量、语言、体量和实际端侧运行能力优先于人气。默认 TTS 尽可能 ~0.2B 级且中英，助手优先 1–3B LM 主干、含音频模块总量及 8GB NPU 内存可行性；仅供筛选，不是硬阈值。

| 类别 | 质量/验收 | 性能/工程检查 |
|---|---|---|
| TTS | 中文 CER、英文 WER、MOS、SIM（参照对象）、音色及长句稳定性 | 首个可播放 PCM TTFA、RTF=耗时/输出音频、P50/P95、增量文本输入/声学生成/codec 输出、chunk、峰值内存 |
| ASR | 普通话 CER，英文 WER，AISHELL/WenetSpeech等具体集；近远讲与噪声 | first/stable partial、final 延迟、chunk/右视野、缓存状态、RTF=耗时/输入音频 |
| 助手 | 中文开放问答、多轮记忆/纠正、打断恢复、ASR/TTS质量与对话任务成功 | 停说至首 PCM、TTFT、并发听说、encoder+LM+decoder/codec 各模块、全链路内存与峰值、冷/热启动 |
| 降噪 | PESQ、STOI、SI-SDR、DNSMOS，固定采样率和噪声测试集 | 实时 RTF、帧长、lookahead、状态缓存、长时连续稳定 |
| 超分 | LSD、SNR、频带重建和听感；明确 8k/16k→48k 或其他路径 | 流式因果性、边界连续性、RTF、采样率、状态与峰值内存；普通声码器不自动归作超分 |
| VAD | F1、漏检、误触发、起止点误差、长静音 | 帧长/帧移、启动/结束延迟、lookahead、资源 |
| 声纹/标注 | EER、minDCF、FAR/FRR、CNCeleb/VoxCeleb；DER 仅用于 diarization | embedding 延迟、模型大小、重叠语音、聚类、长时稳定 |
| Qwen | 主干精确版本；中文任务与指令遵循 | prefill/decoding tok/s、TTFT、上下文、KV/运行内存、量化 |

## 模式定义
- TTS 真流式：模型实际增量输出可播放 PCM，且明确输入文本是否也支持增量；分句合成、仅音频分块播放单列。双模式可以在两个索引出现，主表只计一次。
- ASR 真流式：音频增量输入、跨 chunk 缓存/state、partial 输出；rolling window/offline utterance/VAD 切段是不同实现。双模式单计。
- 全双工语音助手：能同时接收听觉输入和生成语音输出（含用户打断时处理），需要运行时/API/论文明确证据。半双工一体化、级联 ASR+LM+TTS、语音理解→文本+外接 TTS 分开。是否可打断不单独等同真正全双工。
- 候选需要量化/编译评估：动态 shape、attention/cache、flow/vocoder/codec、CPU fallback、NPU算子/精度敏感性、是否多次跨 NPU 往返。难度只做低/中/高预估，未板测不标实测。
- 使用仓库 docs/benchmarking.md 板测模板。附版本/commit、芯片和核配置、量化与运行时、句长/输入集、chunk、冷/热与 cache、首结果 P50/P95、吞吐、质量、峰值内存。teacher/student SIM/SNR 不能替代主观听感或任务质量。

