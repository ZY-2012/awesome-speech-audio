# Paraformer 定向检索日志 · 2026-12-09

[返回首页](../README.md) · [ASR 专栏](../topics/asr.md)

本轮只对 Paraformer 中英文流式/离线检查点核查，不是八类全量扫描。

| 平台/范围 | 检索条件 | 原始结果/处理 |
|---|---|---|
| HF FunASR | 作者 funasr；关键词 paraformer（ASR 任务，关键词定向检索） | 5 个 ID，2 个目标检查点（流式已有、离线新增）；3 个其他版本/导出本留作后续，不计数 |
| GitHub AXERA-TECH | 组织，paraformer，仓库名/描述，代码检索 | 仓库 0；代码搜索 0 |
| GitHub 全局 | paraformer axera | 0 个仓库返回 |
| HF AXERA-TECH | 作者 AXERA-TECH；关键词 paraformer | 0 个模型返回 |
| AXERA 官方合集 | [ax-models](https://github.com/AXERA-TECH/ax-models)、[models-for-asr-chain（HF）](https://huggingface.co/AXERA-TECH/models-for-asr-chain)（原 GitHub 入口 2026-12-14 返回 404） | 查阅公开页面；未发现精确检查点 |

- 上游：[FunASR](https://github.com/modelscope/FunASR)；两个 HF 模型卡均打开，符合公开工程和模型卡收录条件。
- 参数来自各 HF 模型卡；CER 来自 [FunASR 基准](https://github.com/modelscope/FunASR/blob/main/benchmarks/benchmark_pipeline_cer.md)，对应其命名的 online/offline 管线，不证明与 HF 权重逐文件一致。
- 本轮新增 1、修订 1、新增待核实 1；两个检查点均待核实。搜索未命中不证明内部或其他命名适配不存在。
