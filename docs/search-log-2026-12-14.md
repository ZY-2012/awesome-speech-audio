# 2026-12-14 周更检索日志

[返回首页](../README.md) · [人工核实](manual-review-2026-12-14.md)

- 时间窗：2026-12-09（上次主表更新）至 2026-12-14（含）；并回补 2019+ 历史遗漏。以当前 main（`9656e0f`）为基线。
- GitHub：各 topic 分开查询 `created:>=2019-01-01 stars:>=10 pushed:>=2026-12-09 archived:false sort:updated-desc`，每次最多 30 条；HF：指定任务或关键词分别按 downloads / lastModified 取首 25 条，中文专项和补充查询另列。
- 下列是实际返回条数（非平台总数，跨查询可能重复）。连接器未提供全部搜索项的 stars/created/pushed 原字段；对入选项实际读取 GitHub README、近期提交或 HF 模型卡及权重元数据。不是全站穷尽；未逐项读取的搜索结果不冒充门槛不合格，也不逐条计作“已排除”。

| 类别 | HF 任务/关键词 | HF downloads / lastModified | GitHub topic / 返回 | HF 补充查询/返回 | 新收录 |
|---|---|---:|---|---|---:|
| TTS | text-to-speech | 25 / 25 | text-to-speech 30 | zh-recent 60、zh-popular 40 | 4 |
| ASR | automatic-speech-recognition | 25 / 25 | speech-recognition 30、asr 30 | zh-recent 40 | 1 |
| 语音助手 | audio-text-to-text | 25 / 25 | voice-assistant 30、speech-to-speech 24 | ming 12、duplex 9、tts-omni 25； | 1 |
| 降噪 | audio-source-separation | 0 / 0 | speech-enhancement 9、noise-suppression 9 | keyword 25、enhance 25 | 0 |
| 超分 | audio-super-resolution | 4 / 4 | audio-super-resolution 0 | — | 0 |
| VAD | vad | 25 / 25 | voice-activity-detection 10、vad 4 | — | 0 |
| 声纹 | audio-classification | 25 / 25 | speaker-verification 3、speaker-recognition 8 | keyword 18、diarization 25 | 0 |
| Qwen | text-generation + qwen | 25 / 25 | qwen 30、llm 30 | official 35 | 2 |

## AXERA 官方对账

GitHub [AXERA-TECH](https://github.com/AXERA-TECH)：按时间窗返回 7 个仓库；HF [AXERA-TECH](https://huggingface.co/AXERA-TECH) 最近 100 条中有 15 条在时间窗内修改。按精确型号关键词复查 Hojo、Paradee、VoXtream、Cohere、Sano、Ming：仅 Hojo 旧 40M 包有明确系列证据；未见其余精确 AX 包。词检索命中或未命中不等于板端验证。

| 官方项目 | 日期及验证依据 | 本轮处理 |
|---|---|---|
| [Paraformer GitHub](https://github.com/AXERA-TECH/paraformer-zh.AXERA) · [权重](https://huggingface.co/AXERA-TECH/paraformer-zh.AXERA) | HF 12-09 建仓/12-10 更新；卡明确在线/离线权重、AX650N NPU3/AX8860 NPU4 | 两旧条目 ⚪→🟢；test50 CER/RTF 按模式保留 |
| [CAM++ GitHub](https://github.com/AXERA-TECH/campplus.AXERA) · [权重](https://huggingface.co/AXERA-TECH/campplus.AXERA) | 12-10 修改；精确中英声纹权重、AX650N/AX8860、板测 | 保持 🟢，补核数、端到端、NPU 与 cosine |
| [MOSS-Transcribe-Diarize AX8860](https://huggingface.co/AXERA-TECH/MOSS-Transcribe-Diarize-0.9B-AX8860-llama.cpp) | 12-09 发布；README 给出 58 s/3.32 s 等 | 保持 🟢，补 AX8860 芯片及整段模式 |
| [Qwen3.5-9B MXFP8](https://huggingface.co/AXERA-TECH/Qwen3.5-9B-MXFP8-AX8860-llama.cpp) | 12-10 发布 | 新增 🟢，不作为 8GB 轻量主干 |
| [Qwen4-35B-A3B](https://huggingface.co/AXERA-TECH/Qwen4-35B-A3B-AX8860-llama.cpp) | 12-04 建仓，12-13 修复，12-14 HF 更新 | 新增 🟢，注明激活量与总存储差异 |
| [Qwen3.5-0.8B SGLang](https://huggingface.co/AXERA-TECH/Qwen3.5-0.8B-AX8860-SGLang) · [2B](https://huggingface.co/AXERA-TECH/Qwen3.5-2B-AX8860-SGLang) · [4B](https://huggingface.co/AXERA-TECH/Qwen3.5-4B-AX8860-SGLang) | 12-09 建仓；实际列目录仅 .gitattributes、30 字节 README（许可） | 仅线索；不以空仓证明 AX8860 可运行；保留已有其他芯片状态 |
| [AX8860-Demucs](https://huggingface.co/AXERA-TECH/AX8860-Demucs) | 12-09 更新；HTDemucs 四轨音乐分离、44.1 kHz stereo、AX8860P/NPU4；15 s 输入总 6.070 s | 不误标 facebookresearch/denoiser 的语音增强模型；音乐分离不增本轮主表 |

其余 HF 最新项含 OCR、Qwen 大模型、embedding 与视觉模型；优先级和任务范围不符或已收录，本轮不将其视作轻量语音新增。Qwen3.6-35B-A3B / Qwen3.8-Flash-Next SGLang/llama.cpp 等为后续大模型参考线索。

## 入选与取舍

| 类别 | 项目与源链接 | 核实结果及理由 |
|---|---|---|
| TTS | [Hojo V2](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2) · [GitHub](https://github.com/HojoAI/Hojo-TTS-Light) | 12-11 权重；HF 文件实际含 LM、DiT、分块 VAE ONNX，公开来源与活跃代码满足门槛；代码 README/模型卡版本存在差异。🟡 旧 40M 非 V2 |
| TTS | [Paradee-zh](https://huggingface.co/greenerdalii/paradee-zh-8m-bilingual) · [GitHub](https://github.com/green-dalii/paradee-zh/commit/0966c3f1ba9a9cc897f722085b6d13094bab0760) | 12-03 建仓，12-11 近期更新；主表收录 CPU 极小双语基线；不把 PCM 接口等同模型真流式 |
| TTS | [VoXtream3](https://huggingface.co/herimor/voxtream3) · [GitHub](https://github.com/herimor/voxtream) | 12-06 建仓，12-12 更新，代码持续更新；文本/音频全流式，CC BY-NC 4.0，限制商用 |
| TTS | [Ming-3.0-tts-0.5B](https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B) · [GitHub](https://github.com/inclusionAI/Ming-3.0-tts/commit/c88c023ea6ccc08fd1e7a1d289cb6246c21deff1) | 09-22 建仓，11-19 提交；历史回补。0.5B 主干不是 1.48B 全仓统计，流式待验证 |
| ASR | [Cohere Transcribe 2 Nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) · [fast-gpu-asr](https://github.com/SoundsGoodAI/fast-gpu-asr) | 12-04 建仓，12-13 权重/推理项目更新；转写和对齐，离线吞吐不能当流式延迟 |
| 助手 | [Ming-3.0-audio-tiny](https://huggingface.co/inclusionAI/Ming-3.0-audio-tiny) · [GitHub](https://github.com/inclusionAI/Ming-3.0-audio-flash/commit/bdd3a031cb25727340aef95954f5f82afb8ced46) | 09-03 建仓，11-18 提交；历史回补，总 9.3B/激活 2.7B，未证实全双工 |
| Qwen | [Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B) · [系列转换代码](https://github.com/AXERA-TECH/Qwen3_5.AXERA) | 02-27 上游权重，12-10 官方 AX8860 MXFP8，精确部署包为 HF |
| Qwen | [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) · [GitHub](https://github.com/QwenLM/Qwen4) | 12-03 上游权重，12-13 官方迭代；大模型对照，不标轻量 |

- **降噪/超分/VAD：** 未找到足以新增且符合范围的实质性版本。通用音频分类、推理封装和已有模型的 ONNX 导出不重复记作新模型；超分关键词两次各返回 4 条，无时间窗内更新。未发现新 AX 官方超分或 VAD 证据。
- **声纹：** 仅 CAM++ 官方适配扩展；说话人模型格式转换非新架构，未增加。
- **助手：** 未确认新发布的开源中文轻量全双工（尤其 1–3B 总参数）候选；分类/路由模型不当成语音助手。
- **TTS 其他线索：** sanoTTS 新 release 有超小音色，中文新版本、真流式及评测证据不足，暂不新增。
- 严格门槛：8 个入选项都有公开 README / 模型卡及近一年仓库提交证据（具体精确权重见来源）；不依靠未经返回的 stars 数。原始搜索记录按平台/任务统计，未进行全量人工筛除计数。

合计新增 8 条、历史条目两项状态升级、两项芯片/速度更新；主表 176 条（🟢 51 / 🟡 8 / 🔵 4 / ⚪ 113）。具体核实项见 [人工核实清单](manual-review-2026-12-14.md)。
