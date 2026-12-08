# Awesome Speech Audio · 端侧音频适配索引

追踪 2019 年起公开的语音模型和可复现工程，优先轻量流式 TTS、流式 ASR、语音助手，面向 AX650N、AX8850 及后续平台。

## 工作入口

**[下一批适配候选 →](BACKLOG.md)**　·　[更新记录](CHANGELOG.md)　·　[收录与测试口径](MAINTENANCE.md)

截至 2026-12-08，首批 87 个模型版本、工具或系统条目。按优先级进入专栏：

| 顺序 | 专栏 | 条目 | 筛选重点 |
|---|---|---:|---|
| 1 | [轻量与流式 TTS](topics/tts.md) | 28 | 首包、增量波形、中文、RTF |
| 2 | [轻量与流式 ASR](topics/asr.md) | 14 | chunk、右视野、CER、尾延迟 |
| 3 | [语音对话助手](topics/assistant.md) | 11 | 中文多轮、首响、打断 |
| 4 | [音频降噪与增强](topics/denoise.md) | 7 | 低延迟、保真 |
| 5 | [音频超分与带宽扩展](topics/sr.md) | 6 | 带宽扩展、块边界 |
| 6 | [语音活动检测](topics/vad.md) | 5 | 漏检、尾点 |
| 7 | [声纹识别与说话人分离标注](topics/speaker.md) | 6 | EER、DER 分开 |
| 8 | [Qwen 系列语言主干](topics/qwen.md) | 10 | Base / Instruct、首 token |

## AXERA 适配图例

- 🟢 官方工程/包：40 条
- ⚪ 待核实：39 条
- 🟡 系列已有：4 条
- 🔵 社区/个人：4 条

🟢 链到 AXERA-TECH 发布的工程或权重，适用范围见具体平台及版本。🟡 仅有系列或其他变体证据。🔵 有个人/社区适配记录。⚪ 本轮未取得匹配的官方证据，可进入候选筛选。

官方来源：[AXERA GitHub](https://github.com/AXERA-TECH) · [AXERA Hugging Face](https://huggingface.co/AXERA-TECH)。按具体仓库确认下载分支、芯片与运行时。
