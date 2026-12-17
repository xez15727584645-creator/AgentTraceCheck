# AgentTraceCheck 智能体调用轨迹回归测试

智能体给出了看似合理的答案，它调用工具时遵守了指定的延迟上限吗？在持续集成中，可以按预设步骤逐项检查调用记录。使用 Python 3.10 及以上版本的标准库即可离线运行。

    python check.py contract.json recovered.jsonl
    python check.py contract.json recovered.jsonl wrong.jsonl
    python -m unittest -v

第一条命令演示一次失败后重试成功的情况。共调用 3 次，工具总耗时 60 毫秒，按最近秩法计算的 P95 为 30 毫秒。第二条命令包含一条故意出错的轨迹，智能体把 20 毫秒的上限写成 200 毫秒，又比较了错误的候选模型。JSON 报告按行列出偏差。退出码 0 表示全部通过，1 表示回归检查失败，2 表示输入无效。

## 接入实际工具服务

将 [RunLedger-MCP](https://github.com/xez15727584645-creator/RunLedger-MCP) 克隆到与本仓库同级的目录。在该目录中运行 `python demo.py session.jsonl`，再回到本仓库执行以下命令。

    python check.py contract.json ../RunLedger-MCP/session.jsonl

每个文件对应一个按顺序执行的任务。每次调用写入一行 JSON，包含工具名 `tool`、参数 `args`、状态 `status`（`ok` 或 `error`）和耗时 `ms`。在 `contract.json` 中定义步骤。对象键排序后，参数必须完全匹配。每步都须成功，失败后可用相同参数重试，次数上限为 `max_retries`。调用错误、多调用或漏步骤都会导致检查失败。计时只累加工具耗时。回答质量和其他可行的执行方案需要单独评估。
