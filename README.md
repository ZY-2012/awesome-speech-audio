# Awesome Speech Audio

2019 年以来的端侧语音模型与 AXERA 适配目录，收录 8 类任务、87 个模型版本与推理工程，优先关注中文轻量流式 TTS 和 ASR。

<a id="从当前适配任务进入"></a>

**怎么用**　选任务 → 比较模型的时间、质量与速度 → 打开上游工程或 AXERA 部署包。

**流式入口**　[TTS](topics/tts.md#流式) · [ASR](topics/asr.md#流式)　｜　**非流式入口**　[TTS](topics/tts.md#非流式) · [ASR](topics/asr.md#非流式)　｜　[下一批适配候选](BACKLOG.md)

<a id="专栏目录"></a>

## 按任务查模型

| 任务 | 条目 | 优先比较 |
|---|---:|---|
| [语音合成 TTS](topics/tts.md) | 28 | 首块 PCM、中文可懂度、音色相似度、整句 RTF |
| [语音识别 ASR](topics/asr.md) | 14 | 中文 CER、分块与右视野、稳定文本延迟 |
| [语音对话助手](topics/assistant.md) | 11 | 停说至出声、中文多轮、打断与常驻内存 |
| [降噪与增强](topics/denoise.md) | 7 | DNSMOS、PESQ、STOI 与算法延迟 |
| [音频超分](topics/sr.md) | 6 | 8 / 16 → 48 kHz 的频谱误差、块边界与速度 |
| [语音活动检测 VAD](topics/vad.md) | 5 | 误报、漏检、帧移与端点延迟 |
| [声纹与说话人标注](topics/speaker.md) | 6 | 验证用 EER，多人录音标注用 DER |
| [Qwen 语言主干](topics/qwen.md) | 10 | 中文能力、首 token、解码速度与板端内存 |

## AXERA 适配状态

🟢 官方工程或权重　·　🟡 同系列已有适配　·　🔵 社区或个人适配　·　⚪ 官方适配待核实

<a id="已有板端基线"></a>

**板端基线**　[CuteTTS-Lite 单核](topics/tts.md#tts-28) · [M5-TTS 缓存首包](topics/tts.md#tts-02) · [Zipformer 实时率](topics/asr.md#asr-01) · [Qwen3-1.7B 解码](topics/qwen.md#qwen-04)。各条目附芯片、测试条件及来源。

**官方发布**　[AXERA GitHub](https://github.com/AXERA-TECH) · [AXERA Hugging Face](https://huggingface.co/AXERA-TECH)

## 推荐与补录模型

[适配候选与验收项](BACKLOG.md) · [收录与维护](docs/maintenance.md) · [板测记录模板](docs/benchmarking.md#板测记录模板) · [更新记录](CHANGELOG.md)
