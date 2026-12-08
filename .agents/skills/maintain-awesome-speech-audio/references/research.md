# 查询映射与证据

## 八类检索
| 文件 | HF pipeline_tag | 补充关键词 | GitHub topic（逐个查询） |
|---|---|---|---|
| tts.md 🗣️ | text-to-speech | speech synthesis, streaming tts, lightweight tts | text-to-speech |
| asr.md 🎧 | automatic-speech-recognition | streaming asr, speech recognition, transducer | speech-recognition, asr |
| assistant.md 🤖 | audio-text-to-text | speech to speech, full duplex, voice assistant, audio language model | voice-assistant, speech-to-speech |
| denoise.md 🧹 | audio-source-separation | speech enhancement, noise suppression, denoising | speech-enhancement, noise-suppression |
| sr.md 🔊 | audio-to-audio（宽泛） | audio super resolution, bandwidth extension, speech super-resolution | audio-super-resolution |
| vad.md 📊 | 无专用标准 tag | voice activity detection, streaming vad | voice-activity-detection, vad |
| speaker.md 🆔 | audio-classification（宽泛） | speaker verification, speaker recognition, diarization | speaker-verification, speaker-recognition, speaker-diarization |
| qwen.md 🧠 | text-generation | qwen（限定家族） | qwen, llm |

- HF：热门 `https://huggingface.co/models?pipeline_tag={TASK}&sort=downloads`，近期改 `sort=lastModified`；VAD/SR 以 `search={KEYWORD}` 为主；补关键词防漏。API /api/models 用当前官方接口文档确认参数；HfApi list_models 记录返回窗口、下载、createdAt、lastModified、pipeline_tag；HF 创建时间不同于发布日期。
- GitHub：`https://api.github.com/search/repositories?q=topic:{topic}+created:>=2019-01-01+stars:>=10+archived:false&sort=stars&order=desc&per_page=100`；近期加滚动 `pushed:>=YYYY-MM-DD` 或 sort=updated。多个 topic 不拼 OR；按各自结果合并。补关键词 in:name/description/readme 和已有项目 release；记录 full_name、html_url、description、stars、created_at、pushed_at、topics。老 repo 的新权重通过 release/HF 补查，不按 repo 创建日期误删。
- 这两平台排序不是覆盖率保证，100 条只是窗口。用平台实际返回值，不伪造检索总数；接口失败明确错误和可复查链接。

## 官方适配核验
入口：https://github.com/AXERA-TECH 和 https://huggingface.co/AXERA-TECH。检查 exact model/version、权重名、芯片、README、运行时、分支或 commit；必要时查 ax-models 合集。每次更新都对账新增项目；用户请求全库对账则逐个复查所有已有与待核记录。
- 🟢 官方工程/包：当前具体型号/版本有官方可用推理工程或 NPU artifact，直链证据。
- 🟡 同系列已有适配：另一具体型号/版本正式适配；明确版本差异和直链，不将 3B 当 7B。
- 🔵 社区适配：有真实社区移植/权重/板测记录；明确具体芯片，个人口述与公开可复现证据区分。
- ⚪ 待核实：查无充分证据，不代表无法移植；未打开来源链接再加 ⚠️ 链接未验证，不能标绿。
- 同一模型可在不同芯片有不同支持；不要把某平台适配等价为所有芯片适配。核实实际 stream runtime 是否使用增量状态，而非只看到权重。

## 版本与公开指标
- 日期：先具体 model release/官方公告，次论文首次发布、GitHub commit、HF 建仓；注明口径及链接。2018预印本→2019期刊仍属2018首次公开。
- 参数量分主干/子模块/总张量/激活；模型权重 MB/GB 与 NPU 内存峰值另外记。量化位宽不改变参数个数。
- 中文能力：训练/声明支持和中文数据集测试要分开；英文专用不能宣传中文。语音输入文本输出不能称原生语音输出。
- 质量、速度必须有模型版本和数据口径；原始来源无数值填 —；不同设备/测试集不可直接排名。质量/速度从官方 README/模型卡或明确标注的独立评测记录获取。
- 权重商用许可：核对代码许可、模型权重许可、训练数据条款和音色/声音授权分别记录；不以 Apache/MIT 代码许可推断权重可商用。商业结论必须独立核验。

