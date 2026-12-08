# 下一批适配候选

[返回首页](README.md)　·　[更新记录](CHANGELOG.md)

## 本轮适配优先级

2026-12-08 初筛。按“有无可复用板端工程→目标语言→是否真流式→工作量”排先后。

| 优先 | 建议动作 | 对照工程 | 第一项验收 |
|---|---|---|---|
| 1 · TTS 新适配预研 | [Spark-TTS 0.5B](https://huggingface.co/SparkAudio/Spark-TTS-0.5B)：先查 codec 能否增量解码，再决定投入 | [已适配 M5 / Hojo](topics/tts.md) | 同一中文长句比较首 PCM、峰值内存、边界声；若只支持句级，明确标记 |
| 1 · TTS 性能优化 | [CuteTTS-Lite](https://huggingface.co/AXERA-TECH/CuteTTS.AXERA/tree/cutetts-lite) 已有单核分支，优先复用 | main 与 lite 固定 NPU1、同一音色缓存 | 复核中文 RTF 0.699、TTFA 1.14 s；分别报词错和相似度 |
| 2 · 流式 ASR | [中文小型 Conv-Emformer](topics/asr.md) 对照已适配的 Zipformer | 固定普通话近讲/远讲录音及 chunk | CER、稳定 partial 延迟、final 延迟、持续运行 RTF |
| 3 · 中文助手 | [LFM3-Omni-2B](https://huggingface.co/LiquidAI/LFM3-Omni-2B) 先测语音输入、文本回复；通过后移植 | [AX650 官方级联](https://github.com/AXERA-TECH/asr-llm-tts-chain) 固定同一 TTS | 三轮中文条件纠正、停说至首 PCM、静置/峰值内存 |

[AX650 / AX8850 超分现有工程](topics/sr.md)用于量化回归；FastWave 有社区板测但实时性仍待优化。
