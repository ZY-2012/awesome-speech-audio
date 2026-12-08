<!-- FILE: CONTRIBUTING.md -->
# 贡献与收录标准

## 收录门槛

- 2019 年至今典型项目；2019 年前经典模型单列参考。
- 三项至少满足两项：GitHub stars ≥10、最近 12 个月有提交、存在 README 或 HF 模型卡。
- GitHub 仓库必须打开验证；对应 HF 权重如有则验证并附链接。历史仅有 HF 的条目保留，并列人工核实。
- 同一模型不同权重版本可以独立计数；框架与模型分开标明，跨类别同名不等同同一工程。

## 维护流程

1. 扫描 GitHub topic / release、HF task / 模型卡，筛选热门与近期项目。
2. 打开上游链接、记录发布日期口径、语言、推理模式、参数/质量/速度；公开来源未披露写 —。指标必须带版本、数据集、硬件或精度口径。
3. 查 [AXERA GitHub](https://github.com/AXERA-TECH) 与 [AXERA HF](https://huggingface.co/AXERA-TECH)，只依据证据标记。未打开的链接标 ⚪ 并写 ⚠️ 链接未验证。
4. 更新 `topics/` 主表、README 计数及 CHANGELOG；记录人工核实清单和检索日志。
5. 若 ⚪ 转 🟢，附对应官方链接并同步计数；同系列 🟡 不计入已适配数。

每 2–4 周复扫上游 GitHub Releases、Watch，以及 HF 模型组织页 / Following；具体查询与表格模板见 [更新协议](docs/update-protocol.md)。旧版评测规则保留于 [docs/maintenance.md](docs/maintenance.md)。
