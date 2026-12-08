# 仓库文档与提交协议

## 路径与更新顺序
绑定 GitHub 仓库 ZY-2012/awesome-speech-audio。现有目录以实读结果为准，优先增量编辑。
1. README.md：四个徽章（实际更新日、实际 entries、categories=8、实际 license/未指定）；八行平级目录、速览六列、状态图例、跨类别 Top10、维护协议、最近5条真实更新。
2. topics/{tts,asr,assistant,denoise,sr,vad,speaker,qwen}.md：H2 中英名，首页/适配队列/测试口径/上一类/下一类导航，已适配区、待关注候选区、TTS/ASR正文内推理模式、完整收录表、折叠的选型建议及历史版本索引/指标速览/参数与评测。保留原锚点与标题所引用的路径。添加条目用稳定不冲突的锚点。
3. BACKLOG.md：优先级、候选链接、为什么值得适配、对照工程、建议验收项、难度估计；分新适配、已适配性能优化、研究基线。真正需要中文/流式的主线不要被英文-only候选占据。
4. CONTRIBUTING.md、docs/update-protocol.md、docs/maintenance.md、docs/benchmarking.md：已有规范，除非确实改规则不重写。CHANGELOG.md：追加日期及真实新增/状态变动。
5. docs/search-log-YYYY-MM-DD[-suffix].md、docs/manual-review-YYYY-MM-DD[-suffix].md：同日不同轮避免覆盖。已存在的历史日志、清单不要删。docs/scan-report-YYYY-MM.md：自动扫描候选，不能代替已核主表。只在确实需要时修改 scripts/scan.py 与 .github/workflows/monthly-scan.yml。
 
## 固定主表和统计
```markdown
| 模型/工程 | 发布时间 | GitHub | HuggingFace | 参数量 | 精度/指标 | 速度 | 语言 | AXERA 状态 |
|---|---|---|---|---|---|---|---|---|
| [Model](#稳定锚点)<br><sub>短简介 · 来源：owner/repo / org/model</sub> | [YYYY-MM-DD](来源) · 时间口径 | [代码](真实链接) | [模型卡](真实链接) or — | — | — | — | 中/英等 | ⚪ 待核实 |
```
上面是模板，不把占位链接原样写入。非 pending 状态需直接证据；按 🟢🟡🔵⚪ 排或尊重仓库现有排序。副表：模型 / 工程 | 时间及依据 | 上游入口 | AXERA 适配。主表同一模型版本只计一次，即使模式/历史索引重复。主表的日期/证据、版本索引和详情一致。前2019经典、传统基线与不明身份不计。
 
README 的速览列保持：类别 | 收录数 | 🟢已适配 | ⚪待核实 | 优先级 | 跳转。总条目 = 绿色 + 黄色 + 蓝色 + 灰色。黄/蓝不混入精确官方已适配数。每次按解析出的实际主表行重算汇总及 badge，不按旧数加减猜测。保持八类平级；标题和导航无 TTS/ASR 专属首页入口。
 
## 报告与对账
- 检索日志：实际查询、时间、返回窗口/总量、去重/筛除/入表数或 —，失败/限流。须注明本轮是定向核验还是全面检索。
- 人工核实：现有所有 unresolved ⚪、新线索未验证、🟡 版本差异、证据待补。列具体链接、缺失项；未确认 URL 不猜测。
- 状态升降：保留前次证据/说明，补新证据链接、芯片、具体版本；同步已适配区及统计、BACKLOG。用户已有个人移植不能无证据标官方。
 
## PR 及审查
确认最新默认分支 SHA，不复用过期分支；查已开 PR 防止重复。按请求拆 commits，commit message 写 why + what；无有效变更只汇报不提交。创建/更新获授权的 PR，不默认合并。查 compare diff，确认没有历史文件删改、无意添加依赖、无断链、标题/索引一致。报告真实 PR URL、是否合并、状态和未执行的测试。用户要求分轮则每次停止等确认，不因 skill 自动推进下一轮。

