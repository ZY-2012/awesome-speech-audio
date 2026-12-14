---
name: maintain-awesome-speech-audio
description: Maintain the specific repository ZY-2012/awesome-speech-audio (https://github.com/ZY-2012/awesome-speech-audio). Use when the user asks to update or review this repository, discover new speech/audio models for it, reconcile AXERA adaptations, fill metrics or dates, improve its README/topic pages, update the adaptation backlog, run weekly/monthly discovery, or directly maintain its eight categories on the main branch.
---

# Awesome Speech & Audio — 仓库专属维护

## 固定仓库与边界
- 目标：`ZY-2012/awesome-speech-audio`，优先使用 GitHub 连接器；查询模型用 GitHub、Hugging Face 官方接口/连接器及原始 README、模型卡、论文。网络受限时如实记录。
- 先读取实际默认分支、README、目标 topics、BACKLOG、CONTRIBUTING、CHANGELOG、docs/update-protocol.md、docs/maintenance.md、docs/benchmarking.md，及未合并 PR/最新扫描报告。仓库现状比本 skill 的旧示例优先；不要固定历史统计数或重复上轮内容。
- 维护中文八类端侧选型库：tts、asr、assistant、denoise、sr、vad、speaker、qwen。优先中文轻量真流式 TTS，其次 ASR，再语音助手。首页八类平级，仅优先级不同。保留双模式正文、历史版本索引、逐项指标、旧锚点与外链；不擅改代码/依赖、许可证、仓库结构或其他仓库。
- 默认 AX650/AX650N、AX8850，后续 AX8860；AX650/AX650N NPU 可用内存按用户已明确的 8 GB 约束预研（实际芯片运行空间/并发/峰值另核）。TTS 优先约 0.2B 内或真正更快的模型；助手优先 1–3B 主干并评估全链路内存，以用户当前要求为准。
- 读取 [检索与证据](references/research.md)、[端侧验收指标](references/edge-metrics.md) 和 [仓库操作协议](references/repository.md)。

## 工作流
1. **基线与窗口**：以仓库最近实际更新时间、上次扫描报告、版本记录确定增量时间段；把未完成的旧候选并入而不重复检索记录。若用户指定某类别，优先该类别；未指定则八类逐一覆盖。
2. **检索**：按 research.md 中的 HF task/关键词和 GitHub topic 分别查询热门与近期，关注 releases、重大权重、蒸馏/小模型及流式改进。对账 AXERA 官方 GitHub/HF、必要时查官方 ax-models 清单。旧项目遗漏也可补录（2019+）；不要为了数量引入不相关或无出处项目。
3. **证据闸门**：打开真实 GitHub 仓库与 HF 模型卡；记录准确模型 ID、时间依据、参数口径、语言、输入/输出流式、质量和速度数据。仅原文有数据才填，否则 —。未核链接标 ⚪ + ⚠️，不作已验证条目；查不到 AXERA 证据但上游已验证只写 ⚪。用真实版本区分 🟢 精确官方、🟡 同系列其他版本、🔵 社区/个人、⚪ 待核实；不能将系列或名字命中当作官方适配。历史状态复核时保留原证据，给出改标依据。
4. **筛选**：至少满足仓库收录标准三项中两项（stars≥10、近12个月提交、README/HF卡），并符合任务/2019+。精确 checkpoint/version 去重，区分模型、组件、框架、移植工程。2019前、传统基线与不明身份另列，不计主表。按端侧指标排序出下一批候选，硬件实测与预估分开。
5. **增量编辑**：按 repository.md 修改对应 topics 主表、适配区/候选区/推理模式/版本索引/详情，同时更新 README 实际计数和徽章、BACKLOG、CHANGELOG、检索日志与人工核实清单。没有实质变更不提交；不把扫描报告中的所有候选自动写进主表。
6. **自检与提交**：如有本地检出，运行 `python scripts/audit_speech_catalog.py REPO`（此脚本位于 skill 内）；有旧版快照可加 `--baseline OLD_REPO`。用连接器时也可等价审计表格/锚点/汇总。验证链接、时间、指标来源、状态、原有条目与历史资料；错误修复或明确披露。用户已于 2026-12-14 明确授权常规维护直接提交默认主干 main，不例行创建 PR。提交前读取最新主干 SHA，以其为父提交，核查 diff 与审计结果；非强制快进，主干有并发更新时先重新核对，不能覆盖他人修改。仅用户明确要求 PR 或仓库保护规则阻止直接提交时走 PR；遵守用户指定的分轮确认，不自行跨轮。
7. **汇报**：八类新增、状态变化、总数及缺口，列最值得适配候选、未核条目及本轮确实运行的查询和失败项，给 main 提交/文件链接（如确实走 PR 则给 PR 链接）。没有真实远程执行不能声称成功。

## 定期扫描
仓库已有 `.github/workflows/monthly-scan.yml` 与 `scripts/scan.py`，每月1日09:00中国时间生成候选报告；先确认现有 workflow/最近运行及文档，再决定是否改动。周更用户请求与既有自动化按独立任务处理；不重复创建定时任务。扫描只产生候选，人工核验后再更新台账。不要因为自动化执行失败而假称无更新。
