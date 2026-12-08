<!-- FILE: docs/search-log-round2.md -->
# 第 2 轮检索日志 · 2026-12-08

## 调用及覆盖

通过 HF Hub 模型搜索按 downloads 降序（每类上限 50），GitHub Search 逐 topic 查询（每 topic 上限 100），使用 `created:>=2019-01-01 stars:>=10 pushed:>=2025-01-01 archived:false sort:stars-desc`。结果是返回窗口，不宣称全网排名。HF 任务宽于实际类别时人工筛选。

| 类别 | HF pipeline_tag / search | HF 返回数 | GitHub topic / 返回数 | GH topic 合并去重 | 新收录 |
|---|---|---:|---|---:|---:|
| tts | text-to-speech | 50 | text-to-speech: 100 | 100 | 5 |
| asr | automatic-speech-recognition | 50 | speech-recognition: 100；asr: 100 | 166 | 5 |
| assistant | audio-text-to-text | 50 | voice-assistant: 100；speech-to-speech: 79 | 173 | 5 |
| denoise | audio-source-separation | 0 + 33（补关键词） | speech-enhancement: 74；noise-suppression: 27 | 89 | 5 |
| sr | audio-to-audio / audio super resolution | 1 + 4（补关键词） | audio-super-resolution: 4 | 4 | 5 |
| vad | 关键词 / voice activity detection | 6 + 50（补关键词） | voice-activity-detection: 81；vad: 70 | 117 | 5 |
| speaker | audio-classification | 50 + 18（补关键词） | speaker-verification: 26；speaker-recognition: 44 | 56 | 5 |
| qwen | text-generation / qwen | 50 | qwen: 100；llm: 100 | 190 | 5 |

**补充查询：** HF speech enhancement、audio super resolution、vad、speaker verification、MOSS-Speech、MooER-omni、voicefixer、ClearVoice、sherpa-ncnn、Vosk；GitHub FlashSR、OmniVoice、Qwen3、nuwave、pyannote-audio 和候选 repo 精确 gate 查询。中文、端侧适配价值、去重、已有版本、项目性质均优先于单纯 star 数；语音助手保留大型研究基线并标注，VAD / ASR 包含实际推理工程。第 3 轮再做 lastModified。

**门槛与数据限制：** topic 结果已服务端施加 stars/date/pushed/archived 条件；补查候选以 stars≥10 与 README/模型卡为双门槛。连接器的 GitHub 返回未提供 stars、created_at、pushed_at、description 原始字段，也未给过滤前的总量，故不能准确统计门槛剔除数与逐仓库具体星数；不编造。未进入人工精查的返回条目不计为门槛剔除。原始接口搜索结果数不等于独立模型数量。

## 本轮逐项来源

| 类别 | 工程 | GitHub full_name | HF 模型 ID（已打开） | 时间口径 | 结果 |
|---|---|---|---|---|---|
| tts | GPT-SoVITS | [bilibili/GPT-SoVITS](https://github.com/bilibili/GPT-SoVITS) | [lj1995/GPT-SoVITS](https://huggingface.co/lj1995/GPT-SoVITS) | 2024-01-16 · HF 建仓 | 收录；README 已读 |
| tts | ChatTTS | [2noise/ChatTTS](https://github.com/2noise/ChatTTS) | [2Noise/ChatTTS](https://huggingface.co/2Noise/ChatTTS) | 2024-05-25 · HF 建仓 | 收录；README 已读 |
| tts | OpenVoice V2 | [myshell-ai/OpenVoice](https://github.com/myshell-ai/OpenVoice) | [myshell-ai/OpenVoiceV2](https://huggingface.co/myshell-ai/OpenVoiceV2) | 2024-04 · 发布 | 收录；README 已读 |
| tts | IndexTTS-2 | [index-tts/index-tts](https://github.com/index-tts/index-tts) | [IndexTeam/IndexTTS-2](https://huggingface.co/IndexTeam/IndexTTS-2) | 2025-09-08 · 发布 | 收录；README 已读 |
| tts | OmniVoice | [k2-fsa/OmniVoice](https://github.com/k2-fsa/OmniVoice) | [k2-fsa/OmniVoice](https://huggingface.co/k2-fsa/OmniVoice) | 2026-03-30 · HF 建仓 | 收录；README 已读 |
| asr | faster-whisper / small | [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | [Systran/faster-whisper-small](https://huggingface.co/Systran/faster-whisper-small) | 2023-11-23 · HF 建仓 | 收录；README 已读 |
| asr | WhisperX | [m-bain/whisperX](https://github.com/m-bain/whisperX) | — | 2023 · 论文 | 收录；README 已读 |
| asr | Vosk API | [alphacep/vosk-api](https://github.com/alphacep/vosk-api) | — | 2019-09-03 · 建仓 | 收录；README 已读 |
| asr | Distil-Whisper large-v3 | [huggingface/distil-whisper](https://github.com/huggingface/distil-whisper) | [distil-whisper/distil-large-v3](https://huggingface.co/distil-whisper/distil-large-v3) | 2024-03-21 · HF 建仓 | 收录；README 已读 |
| asr | Sherpa-NCNN / 双语小型 Zipformer | [k2-fsa/sherpa-ncnn](https://github.com/k2-fsa/sherpa-ncnn) | [csukuangfj/sherpa-ncnn-streaming-zipformer-small-bilingual-zh-en-2023-02-16](https://huggingface.co/csukuangfj/sherpa-ncnn-streaming-zipformer-small-bilingual-zh-en-2023-02-16) | 2023-02-16 · HF 建仓 | 收录；README 已读 |
| assistant | LLaMA-Omni | [ictnlp/LLaMA-Omni](https://github.com/ictnlp/LLaMA-Omni) | [ICTNLP/Llama-3.1-8B-Omni](https://huggingface.co/ICTNLP/Llama-3.1-8B-Omni) | 2024-09-10 · HF 建仓 | 收录；README 已读 |
| assistant | Freeze-Omni | [VITA-MLLM/Freeze-Omni](https://github.com/VITA-MLLM/Freeze-Omni) | [VITA-MLLM/Freeze-Omni](https://huggingface.co/VITA-MLLM/Freeze-Omni) | 2024-11-26 · 发布 | 收录；README 已读 |
| assistant | MooER-omni-v1 | [MooreThreads/MooER](https://github.com/MooreThreads/MooER) | — | 2024-10-24 · 发布 | 收录；README 已读 |
| assistant | MOSS-Speech | [OpenMOSS/MOSS-Speech](https://github.com/OpenMOSS/MOSS-Speech) | [OpenMOSS-Team/MOSS-Speech](https://huggingface.co/OpenMOSS-Team/MOSS-Speech) | 2025-09-28 · HF 建仓 | 收录；README 已读 |
| assistant | SpeechGPT 2.0 Preview | [OpenMOSS/SpeechGPT-2.0-preview](https://github.com/OpenMOSS/SpeechGPT-2.0-preview) | [OpenMOSS-Team/SpeechGPT-2.0-preview-7B](https://huggingface.co/OpenMOSS-Team/SpeechGPT-2.0-preview-7B) | 2025-01-26 · HF 建仓 | 收录；README 已读 |
| denoise | ClearerVoice-Studio | [modelscope/ClearerVoice-Studio](https://github.com/modelscope/ClearerVoice-Studio) | — | 2024-11 · 发布 | 收录；README 已读 |
| denoise | SepFormer WHAM 16k | [speechbrain/speechbrain](https://github.com/speechbrain/speechbrain) | [speechbrain/sepformer-wham16k-enhancement](https://huggingface.co/speechbrain/sepformer-wham16k-enhancement) | 2022-06-30 · HF 建仓 | 收录；README 已读 |
| denoise | SGMSE | [sp-uhh/sgmse](https://github.com/sp-uhh/sgmse) | [sp-uhh/speech-enhancement-sgmse](https://huggingface.co/sp-uhh/speech-enhancement-sgmse) | 2021 · 首篇研究 | 收录；README 已读 |
| denoise | MP-SENet | [yxlu-0102/MP-SENet](https://github.com/yxlu-0102/MP-SENet) | — | 2023-05 · 论文 | 收录；README 已读 |
| denoise | DPDFNet | [ceva-ip/DPDFNet](https://github.com/ceva-ip/DPDFNet) | [Ceva-IP/DPDFNet](https://huggingface.co/Ceva-IP/DPDFNet) | 2025-12-17 · HF 建仓 | 收录；README 已读 |
| sr | AERO | [slp-rl/aero](https://github.com/slp-rl/aero) | — | 2022-11 · 论文 | 收录；README 已读 |
| sr | FlashSR（KAIST） | [jakeoneijk/FlashSR_Inference](https://github.com/jakeoneijk/FlashSR_Inference) | [laion/FlashSR_One-step_Versatile_Audio_Super-resolution](https://huggingface.co/laion/FlashSR_One-step_Versatile_Audio_Super-resolution) | 2025-01 · 论文 | 收录；README 已读 |
| sr | VoiceFixer | [haoheliu/voicefixer](https://github.com/haoheliu/voicefixer) | — | 2021-09 · 论文 | 收录；README 已读 |
| sr | NU-Wave | [maum-ai/nuwave](https://github.com/maum-ai/nuwave) | — | 2021-04 · 论文 | 收录；README 已读 |
| sr | FlashSR（YatharthS） | [ysharma3501/FlashSR](https://github.com/ysharma3501/FlashSR) | [YatharthS/FlashSR](https://huggingface.co/YatharthS/FlashSR) | 2025-11-16 · HF 建仓 | 收录；README 已读 |
| vad | pyannote VAD | [pyannote/pyannote-audio](https://github.com/pyannote/pyannote-audio) | [pyannote/voice-activity-detection](https://huggingface.co/pyannote/voice-activity-detection) | 2022-03-02 · HF 建仓 | 收录；README 已读 |
| vad | ricky0123/vad | [ricky0123/vad](https://github.com/ricky0123/vad) | — | 2022-10-17 · 建仓 | 收录；README 已读 |
| vad | Earshot | [pykeio/earshot](https://github.com/pykeio/earshot) | — | 2026 · PyPI 发布 | 收录；README 已读 |
| vad | rVADfast | [zhenghuatan/rVADfast](https://github.com/zhenghuatan/rVADfast) | — | 2019-06 · 预印本 | 收录；README 已读 |
| vad | SpeechBrain CRDNN VAD | [speechbrain/speechbrain](https://github.com/speechbrain/speechbrain) | [speechbrain/vad-crdnn-libriparty](https://huggingface.co/speechbrain/vad-crdnn-libriparty) | 2022-03-02 · HF 建仓 | 收录；README 已读 |
| speaker | WeSpeaker / ResNet34-LM | [wenet-e2e/wespeaker](https://github.com/wenet-e2e/wespeaker) | [pyannote/wespeaker-voxceleb-resnet34-LM](https://huggingface.co/pyannote/wespeaker-voxceleb-resnet34-LM) | 2023-11-13 · HF 建仓 | 收录；README 已读 |
| speaker | VoxCeleb trainer | [clovaai/voxceleb_trainer](https://github.com/clovaai/voxceleb_trainer) | — | 2020 · 论文 | 收录；README 已读 |
| speaker | VoiceprintRecognition-Pytorch | [yeyupiaoling/VoiceprintRecognition-Pytorch](https://github.com/yeyupiaoling/VoiceprintRecognition-Pytorch) | — | 2024-10-12 · v1.1 | 收录；README 已读 |
| speaker | SSLSV | [theolepage/sslsv](https://github.com/theolepage/sslsv) | — | 2025-06 · v2.0 | 收录；README 已读 |
| speaker | Diart | [juanmc2005/diart](https://github.com/juanmc2005/diart) | — | 2021 · 论文 | 收录；README 已读 |
| qwen | Qwen3-4B-Instruct-2507 | [QwenLM/Qwen3](https://github.com/QwenLM/Qwen3) | [Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507) | 2025-08-06 · 发布 | 收录；README 已读 |
| qwen | Qwen3-4B | [QwenLM/Qwen3](https://github.com/QwenLM/Qwen3) | [Qwen/Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B) | 2025-04-29 · 发布 | 收录；README 已读 |
| qwen | Qwen2.5-1.5B-Instruct | [QwenLM/Qwen3](https://github.com/QwenLM/Qwen3) | [Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) | 2024-09-19 · 发布 | 收录；README 已读 |
| qwen | Qwen2.5-3B-Instruct | [QwenLM/Qwen3](https://github.com/QwenLM/Qwen3) | [Qwen/Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct) | 2024-09-19 · 发布 | 收录；README 已读 |
| qwen | Qwen3-8B | [QwenLM/Qwen3](https://github.com/QwenLM/Qwen3) | [Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B) | 2025-04-29 · 发布 | 收录；README 已读 |

## AXERA 初筛

- GitHub AXERA-TECH 首个返回窗口 100 仓库；打开 ax-models README。
- HF AXERA-TECH 首个返回窗口 100 模型；按 Qwen 新版本再做精确关键词检索，打开 4 个官方模型卡，均明确 NPU 转换/执行信息。
- 新增 4 个 🟢（Qwen3-4B、4B-Instruct-2507、Qwen2.5-1.5B-Instruct、3B-Instruct）；Qwen3-8B 🟡（同系列 4B 证据，不等于 8B 已适配）；剩余 35 个 ⚪。全量逐项官方对账留第 4 轮。
- 原 87 条状态继承，无本轮重新验证承诺；[人工核实清单](manual-review-round2.md)保留所有 ⚪。
