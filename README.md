# Awesome Speech Audio

**端侧语音模型与 AXERA 适配目录**

[![模型与工程](https://img.shields.io/badge/模型与工程-87-164e63)](#专栏目录) [![专栏](https://img.shields.io/badge/专栏-8-0f766e)](#专栏目录) [![核对日期](https://img.shields.io/badge/核对日期-2026--12--08-475569)](CHANGELOG.md)

面向中文语音助手的端侧选型，收录 2019 年以来的模型、推理工程与评测基线。优先跟进**轻量流式 TTS**，其次是**轻量流式 ASR** 和**整套助手的首响**。

**[查看下一批适配候选 →](BACKLOG.md)**　·　[更新记录](CHANGELOG.md)　·　[测试与收录口径](MAINTENANCE.md)

## 从当前适配任务进入

| 当前要解决的问题 | 首选入口 | 先看什么 |
|---|---|---|
| 中文 TTS 能否边生成边播？ | [CuteTTS-Lite 单核](topics/tts.md#tts-28) · [M5-TTS 50M](topics/tts.md#tts-02) | 分开看首块 PCM 和整句 RTF，核对参考音色缓存 |
| 流式 ASR 能否跟上实时输入？ | [Zipformer 板端基线](topics/asr.md#asr-01) · [Paraformer 分块](topics/asr.md#asr-02) | 同时看中文 CER、右视野、稳定文本与最终结果延迟 |
| 语音助手慢在哪一段？ | [AX650 级联工程](topics/assistant.md#assistant-01) · [轻量语音助手对照](topics/assistant.md#参数与评测) | 分开计端点等待、语言模型首 token 和 TTS 首块 |

## 专栏目录

每栏先列**指标速览**，再按时间倒序列出版本、上游地址和适配状态。点击模型名称可查看详细评测与来源。

| 专栏 | 条目 | 主要比较项 |
|---|---:|---|
| [轻量与流式 TTS](topics/tts.md) | 28 | 首块可播放 PCM、实时率、中文可懂度与音色相似度 |
| [轻量与流式 ASR](topics/asr.md) | 14 | 中文错字率、首个稳定文本、右视野与尾延迟 |
| [语音对话助手](topics/assistant.md) | 11 | 停说到出声、多轮理解、打断和常驻内存 |
| [音频降噪与增强](topics/denoise.md) | 7 | DNSMOS、PESQ、STOI 与算法延时 |
| [音频超分与带宽扩展](topics/sr.md) | 6 | 8 / 16 → 48 kHz 的频谱误差与实时率 |
| [语音活动检测](topics/vad.md) | 5 | 漏检率、误报率、起止点延迟与帧移 |
| [声纹识别与说话人分离标注](topics/speaker.md) | 6 | 声纹验证 EER 与分离标注 DER |
| [Qwen 系列语言主干](topics/qwen.md) | 10 | 中文能力、首 token、解码速度与板端内存 |

## 已有板端基线

| 模型 / 版本 | 测试条件 | 已公布结果 |
|---|---|---|
| [CuteTTS-Lite](topics/tts.md#tts-28) | AX650 NPU1，单核串行，中文 | 首块 **1.14 s**，RTF **0.699**，teacher/student SIM **0.9842** |
| [M5-TTS 50M](topics/tts.md#tts-02) | C++，3–9 s 句；首块为音色缓存命中 | 首块 **0.41 s**，RTF **0.55–0.66** |
| [Zipformer](topics/asr.md#asr-01) | AX650N，16 kHz 单声道 | C++ RTF **0.039**，Python **0.173** |
| [Qwen3-1.7B](topics/qwen.md#qwen-04) | AX650，W8A16 | 解码 **8.6 tok/s**，CMM **2.4 GiB** |

这些数字来自各自工程，适合作为移植后的回归基线。跨模型选型时，请固定芯片、核数、输入、运行时与缓存，再比较首响和质量。

## AXERA 适配状态

| 标记 | 如何使用 |
|---|---|
| 🟢 **官方工程或权重 · 40** | 可从条目中的 AX 链接复现，先核对芯片和模型版本 |
| 🟡 **同系列已有适配 · 4** | 可借用已有实现，当前变体仍需验证 |
| 🔵 **社区或个人适配 · 4** | 可参考第三方权重、移植记录或板测 |
| ⚪ **官方适配待核实 · 39** | 当前缺少匹配的官方发布证据，可进入适配候选队列 |

[AXERA-TECH · GitHub](https://github.com/AXERA-TECH)　·　[AXERA-TECH · Hugging Face](https://huggingface.co/AXERA-TECH)
