<!-- FILE: docs/search-log-round3.md -->
# 检索日志 · 第 3 轮（2026-12-08）

本轮目标：补录 2025–2026 年新发布或新版本的模型/工程。第 2 轮已有 127 条，本轮新增 18 条，全库 145 条。8 类均达 10+，不为凑数录入重复权重。先按平台任务标签、topic 拉取，再按模型名补检，实际打开 README/模型卡并查 AXERA 证据。

## 检索设置及返回窗口

- HF 主查询：`createdAt.gte=2025-01-01; sort=lastModified; direction=desc; limit=50`；关键词补检每次上限 20。第 2 轮 downloads 查询见 [检索日志](search-log-round2.md)。
- GitHub：`topic:{topic} created:>=2025-01-01 stars:>=10 pushed:>=2025-01-01 archived:false sort:updated-desc`；每个 topic 单独查，每次最多 50。补检精确 repo 的 star/pushed，优先近 12 月（2025-12-08）。
- 返回窗内包含重复权重、交叉 topic、应用项目。未拉取完整分页，因此下表不是全站总量；没有逐条检查全部返回窗口，不能将未入选记录当作门槛不合格。

| 类别 | HF 主 tag / 关键词 | HF 返回数（主） | HF 关键词补检（返回数） | GH topic（返回数） | GH去重数 | 新增 | 门槛剔除数 |
|---|---|---:|---|---|---:|---:|---|
| tts | text-to-speech | 50 | Irodori（20）；ZONOS3（20）；Chollima（1）；VoxCPM（20）；phonon（20） | text-to-speech（50） | 50 | 2 | —（API已预筛；未穷尽逐项审核） |
| asr | automatic-speech-recognition | 50 | nemotron-3.5-asr（20）；cohere-transcribe-2.0-nano（20）；FireRedASR2（18）；Parakeet（20）；granite-speech-5.0（20） | speech-recognition（50）；asr（50） | 82 | 3 | —（API已预筛；未穷尽逐项审核） |
| assistant | audio-text-to-text | 50 | LFM3-Audio（20）；d1-Omni（20）；Ultravox（20）；Qwen-Audio-Jev（19） | voice-assistant（50）；speech-to-speech（50） | 98 | 3 | —（API已预筛；未穷尽逐项审核） |
| denoise | audio-source-separation | 0 | speech enhancement（15）；StreamFM（0）；GTCRN（13）；AuK（20） | speech-enhancement（37）；noise-suppression（19） | 49 | 3 | —（API已预筛；未穷尽逐项审核） |
| sr | audio-to-audio / audio super resolution | 1 | audio super resolution（2）；bandwidth extension（0）；super-resolution（20） | audio-super-resolution（1） | 1 | 1 | —（API已预筛；未穷尽逐项审核） |
| vad | 无 tag / voice activity detection | 4 | VAD（20）；FireRedASR2（18） | voice-activity-detection（50）；vad（49） | 78 | 1 | —（API已预筛；未穷尽逐项审核） |
| speaker | audio-classification / speaker | 21 | diarization（20）；speaker embedding（20） | speaker-verification（13）；speaker-recognition（21） | 28 | 3 | —（API已预筛；未穷尽逐项审核） |
| qwen | text-generation / qwen（Qwen组织） | 50 | Qwen3.5-2B（4）；Qwen3.5-4B（2）；Qwen3-4B-Thinking（5） | qwen（50）；llm（50） | 98 | 2 | —（API已预筛；未穷尽逐项审核） |

注：FireRedASR2 关键词在 ASR/VAD 重复查询，计入各自窗口，不作全站独立模型计数。GitHub 连接器返回 full_name、URL、默认分支、archived 等，但未暴露 star 绝对值、created_at、pushed_at 与 description；用限定符确认门槛，不编造具体字段。

## 主表逐项证据与门槛

| 类别 | 项目 | 已打开 GitHub README | 已打开 HF 模型卡 | 门槛依据 | 状态 |
|---|---|---|---|---|---|
| tts | ZONOS3-Mini | [Zyphra/ZONOS3-Mini](https://github.com/Zyphra/ZONOS3-Mini) | [Zyphra/ZONOS3-Mini](https://huggingface.co/Zyphra/ZONOS3-Mini) | stars≥10（限定查询）+ README/卡 | ⚪ |
| tts | Irodori-TTS v5 Small | [Aratako/Irodori-TTS](https://github.com/Aratako/Irodori-TTS) | [Aratako/Irodori-TTS-v5-Small](https://huggingface.co/Aratako/Irodori-TTS-v5-Small) | stars≥10（限定查询）+ README/卡 | ⚪ |
| asr | Nemotron 3.5 ASR Streaming 0.6B | [NVIDIA/NeMo-Speech.cpp](https://github.com/NVIDIA/NeMo-Speech.cpp) | [nvidia/nemotron-3.5-asr-streaming-0.6b](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b) | stars≥10（限定查询）+ README/卡 | ⚪ |
| asr | FireRedASR2-AED | [FireRedTeam/FireRedASR2S](https://github.com/FireRedTeam/FireRedASR2S) | [FireRedTeam/FireRedASR2-AED](https://huggingface.co/FireRedTeam/FireRedASR2-AED) | stars≥10（限定查询）+ README/卡 | ⚪ |
| asr | Granite Speech 5.0 TurboCTC | [handy-computer/transcribe.cpp](https://github.com/handy-computer/transcribe.cpp) | [ibm-granite/granite-speech-5.0-470m-turboctc](https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc) | stars≥10（限定查询）+ README/卡 | ⚪ |
| assistant | LFM3-Audio-2B | [0xShug0/audio.cpp](https://github.com/0xShug0/audio.cpp) | [LiquidAI/LFM3-Audio-2B](https://huggingface.co/LiquidAI/LFM3-Audio-2B) | stars≥10（限定查询）+ README/卡 | ⚪ |
| assistant | Qwen-Audio-3.1-Jev-Tiny | [QwenAudio/Qwen-Audio-Jev](https://github.com/QwenAudio/Qwen-Audio-Jev) | [FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny](https://huggingface.co/FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny) | stars≥10（限定查询）+ README/卡 | ⚪ |
| assistant | Ultravox 0.5 Llama-3.2-1B | [fixie-ai/ultravox](https://github.com/fixie-ai/ultravox) | [fixie-ai/ultravox-v0_5-llama-3_2-1b](https://huggingface.co/fixie-ai/ultravox-v0_5-llama-3_2-1b) | stars≥10（限定查询）+ README/卡 | ⚪ |
| denoise | Stream.FM | [sp-uhh/streamfm](https://github.com/sp-uhh/streamfm) | — | stars≥10（限定查询）+ README/卡 | ⚪ |
| denoise | Real-time RE-USE | [altunenes/re-use-rs](https://github.com/altunenes/re-use-rs) | [nvidia/Real-time_RE-USE](https://huggingface.co/nvidia/Real-time_RE-USE) | stars≥10（限定查询）+ README/卡 | ⚪ |
| denoise | SE-AGCNet | [Jinming00/SE-AGCNet](https://github.com/Jinming00/SE-AGCNet) | — | stars≥10（限定查询）+ README/卡 | ⚪ |
| sr | AudioSR OpenVINO | [intel/openvino-plugins-ai-audacity](https://github.com/intel/openvino-plugins-ai-audacity) | [BOGDANIMAL/versatile_audio_super_resolution_openvino](https://huggingface.co/BOGDANIMAL/versatile_audio_super_resolution_openvino) | stars≥10（限定查询）+ README/卡 | ⚪ |
| vad | FlashVAD v0.1 | [codingstark-dev/flashvad](https://github.com/codingstark-dev/flashvad) | [oss-codes/flashvad](https://huggingface.co/oss-codes/flashvad) | stars≥10（限定查询）+ README/卡 | ⚪ |
| speaker | Nemotron-3-Diarization | [NVIDIA/NeMo-Speech.cpp](https://github.com/NVIDIA/NeMo-Speech.cpp) | [nvidia/Nemotron-3-Diarization](https://huggingface.co/nvidia/Nemotron-3-Diarization) | stars≥10（限定查询）+ README/卡 | 🟢 [官方证据](https://huggingface.co/AXERA-TECH/Nemotron-3-Diarization.AXERA) |
| speaker | pyannote community-1 | [pyannote/pyannote-audio](https://github.com/pyannote/pyannote-audio) | [pyannote/speaker-diarization-community-1](https://huggingface.co/pyannote/speaker-diarization-community-1) | stars≥10（限定查询）+ README/卡 | ⚪ |
| speaker | SEED | [kaistmm/seed-pytorch](https://github.com/kaistmm/seed-pytorch) | — | stars≥10（限定查询）+ README/卡 | ⚪ |
| qwen | Qwen3.5-2B | [AXERA-TECH/Qwen3_5.AXERA](https://github.com/AXERA-TECH/Qwen3_5.AXERA) | [Qwen/Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B) | 近12月提交 + README/卡 | 🟢 [官方证据](https://huggingface.co/AXERA-TECH/Qwen3.5-2B-AX8860-llama.cpp) |
| qwen | Qwen3.5-4B | [AXERA-TECH/Qwen3_5.AXERA](https://github.com/AXERA-TECH/Qwen3_5.AXERA) | [Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B) | 近12月提交 + README/卡 | 🟢 [官方证据](https://huggingface.co/AXERA-TECH/Qwen3.5-4B-AX8860-llama.cpp) |

## 初步 AXERA 对账

- 打开 [GitHub 组织](https://github.com/AXERA-TECH) 查询返回 100 个仓库；打开 [ax-models README](https://github.com/AXERA-TECH/ax-models)；HF 组织 lastModified 返回 100 个模型。组织首窗不是全量清单，不据此判定不存在。
- 核实 Qwen3.5-2B/4B AX8860 及 Nemotron-3-Diarization AX650N 对应官方包；其余本轮暂标 ⚪。未重标历史条目，完整对账留待第 4 轮。
- 社区 FireRedASR2 CTC 移植不等于 AED，LFM3-Audio-2B-Full-Duplex 官方同名 HF 未返回，未作为新模型收录。stream-vad-small 无可核实 GitHub 暂留候选。

## 分类与排除说明

| 类别 | 非主表或保留原条目理由 |
|---|---|
| TTS | 重复 GGUF、CoreML、ONNX/LoRA 副本不重复计数；Irodori 仅日语对照。 |
| ASR | Cohere 2.0 Nano 衍生量化副本不单独录入；Granite 多语不含中文。 |
| 语音助手 | d1-Omni 属决策模型非生成式助手；Jev 特别标注决策/路由用途，不等同对话；LFM3 官方卡语音聊天为英语。 |
| 降噪 | Stream.FM 归入语音恢复，带宽扩展能力不重复作为单独模型；AuK 语音生成编辑不作为独立降噪模型。 |
| 超分 | FastWave / FlashSR 原表已收录；AudioSR OpenVINO 明确为部署工程而非新网络。 |
| VAD | 重复 Silero 移植不重复记；FlashVAD 误报高，仅实验参照。 |
| 声纹 | Nemotron-3 与旧 Sortformer 4spk-v1 独立版本；社区 1 与 3.1 独立版本。 |
| Qwen | 2B 与 4B 具体版本独立收录；大模型、量化副本、Agent 应用未纳入本轮。 |

[人工核实清单](manual-review-round3.md) · [更新协议](update-protocol.md)
