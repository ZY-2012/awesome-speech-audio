<!-- FILE: docs/search-log-classic.md -->
# 经典工程补录检索记录（2026-12-08）

本轮为指定名单的定向核验，不冒充新一轮 HF/GitHub 全量 API 扫描。通过 GitHub README、HF 模型卡及上游论文核验，保留前两轮排序检索记录；查询映射与下次例行扫描见 [更新协议](update-protocol.md)。

| 类别 | HF pipeline_tag / 关键词 | GitHub topic | 指定名单与处理 | 新增 |
|---|---|---|---|---:|
| TTS | text-to-speech / speech synthesis | text-to-speech | 6 工程；GPT-SoVITS 已有，补规范上游；OpenVoice V1 与 V2 分开 | 5 |
| ASR | automatic-speech-recognition | speech-recognition, asr | 6 工程；Distil-Whisper/WhisperX 已有；fairseq 3 个模型独立 | 6 |
| 助手 | audio-text-to-text / speech to speech | voice-assistant, speech-to-speech | 4 工程及版本全部确认公开入口 | 4 |
| 降噪 | audio-source-separation / speech enhancement | speech-enhancement | 4 工程；Conv-TasNet 2018 参考；ClearerVoice 已有，单列具体权重；DCCRN 原作者样例＋社区实现 | 3 |
| 超分 | audio-to-audio / audio super resolution | audio-super-resolution | 4 名称；NVSR 作者基线仓库确认，3 个未定位 | 1 |
| VAD | voice activity detection | voice-activity-detection, vad | 3 线索；pyannote 已有，其余经典/传统参考 | 0 |
| 声纹 | audio-classification / speaker verification | speaker-verification, speaker-recognition | 4 线索；3 个模型或工程；精确 pyannote 衍生仓库未定位 | 3 |
| Qwen | text-generation / qwen | qwen, llm | 本轮无指定新增，保留既有条目 | 0 |

- 新增 22；2 个 🟡（同系列，不算官方精确版本），20 个 ⚪；总计 167。
- 额外参考 3（不计主表）。未定位 4 个名称（不计主表）。
- 查询为指定 GitHub 仓库 README、HF 模型卡和补充关键词搜索；返回总量、stars/最后提交精确值及全量门槛剔除数未由本轮定向查询统一返回，记为 —，不估算。指定历史项目以公开上游和独立版本/基线依据核验。
- AXERA：已打开 [GitHub 组织页](https://github.com/AXERA-TECH)、[HF 组织页](https://huggingface.co/AXERA-TECH)；Qwen 7B 对照 3B，ERes2Net base 对照 V2。其余没有充分证据，保持 ⚪。非全库逐条重新对账。
- 既有历史标记沿用；尚未验证的链接不新挂猜测 URL。
- [人工核实全量清单](manual-review-classic.md) · [第 2 轮检索](search-log-round2.md) · [第 3 轮检索](search-log-round3.md)
