# 全库模型链接与 Hojo 版本核验（2026-12-14）

[首页](../README.md) · [TTS 专栏](../topics/tts.md) · [适配队列](../BACKLOG.md)

## 核验范围与结果

以下联网检查及 637 处内部链接检查属于基于原 main 的 PR #10 核验快照。随后 main 合并 PR #9 的同类链接修复。以主干 6430e2f637fd14fbce7b50a0eea2cb4a643e2478 为基线复核，保留其已有修改，直接补充 Hojo 版本辨析、精确模型链接及 404 修复；补充提交前静态核验 832 处仓内链接（含 313 处「详情」链接，未计本报告新增链接），无缺失，176 条主表模型名称均为外链，主表九列及适配状态不变。PR #10 不再重复合并。

- 基线：main `aab04c3d8d2aa9dd8c56ca3b583e5ad273b627ba`，原有 30 个 Markdown 文件全量扫描。八类主表 176 条及 README、BACKLOG、历史日志、人工核实清单、维护规范均检查。
- 统一模型名：主表 176 个条目全部直达上游工程或精确模型卡；转换 352 处其他模型名称链接（包含页内锚点与原来仅跳到分类页的链接），补充 50 处候选名称直链。保留原 118 个主表详情入口及历史锚点；将原先折叠的评测正文改为可直接跳转的普通章节。类别/文档导航仍作内部链接。
- GitHub：对原文中 181 个不同的仓库、文件、commit 或带片段的工程 URL 使用 GitHub 连接器验证；180 个返回内容，1 个 404。两个上游 README 片段（FastWave Results、Qwen3-TTS Evaluation）另核标题。
- Hugging Face：对原文 181 个不同的模型仓 ID 批量核实，全部存在；其中 5 个权重仓有访问授权门槛。另核 CuteTTS-Lite 的 cutetts-lite 分支与 Hojo 40M 专属目录、旧 40M-V2、新 V2 文件清单。
- 修复原 [Paraformer 检索日志](search-log-2026-12-09-paraformer.md) 的 `github.com/AXERA-TECH/models-for-asr-chain` 404，改指实际存在的 [HF 模型合集](https://huggingface.co/AXERA-TECH/models-for-asr-chain)；保留原历史说明。
- 修订后静态核查 637 处仓内链接（含 118 处单独“详情”链接），路径与锚点均存在；176 条主表名称均为已验证上游直链。仓库现有审计脚本返回 0 error、7 个既有 warning。
- 本轮仅针对模型入口、版本身份与仓内导航进行核验；未重新评估全部论文引用、徽章或板端性能，也不等于逐条通过浏览器人工点击或下载权重。无更新收录数量、适配状态或原评测数据；既有 7 项状态证据/历史 HF-only 提示未改变。

## Hojo 的 V2 命名

- [旧系列工程 README](https://github.com/HojoAI/Hojo-TTS-Light)：2026-08 的 40M/80M v2 ONNX；50 Hz Token-LM；旧 [40M](https://huggingface.co/HojoAI/Hojo-TTS-Light-40M) 与 [40M-V2](https://huggingface.co/HojoAI/Hojo-TTS-Light-40M-V2) 模型卡参数量相同、文件大小相同而 ONNX 文件 OID 不同，固定音色由 15 增至 17。40M-V2 权重仓建于 2026-11-05。
- [新 Light V2](https://huggingface.co/HojoAI/Hojo-TTS-Light-V2)：2026-12-11 HF 建仓；12.5 Hz 连续 latent，86.5M LM＋70.5M DiT，VAE/编码器另计；文件含缓存 DiT、LM prefill/decode、增量 VAE ONNX。官方模型卡声称 11.9 ms 首音频、RTF 0.032，但未披露硬件；GitHub README 对应推理入口仍待确认。
- [AX650 旧 40M 包](https://huggingface.co/AXERA-TECH/Hojo-TTS-Light) README 另有 2026-08-10 v2 音质修复说明，不能据此认定已经适配 11 月的旧 40M-V2 权重，更不能认定适配 12 月新 V2。后者仍标 🟡 系列已有适配。
- [TTS 版本对比详情](../topics/tts.md#tts-hojo-v2)。旧 40M-V2 作为旧 40M 条目的历史版本注明，不另计主表；12 月新版仍独立计数。
