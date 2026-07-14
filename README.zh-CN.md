# agent-tool-call-waterfall-profiler-20260714

把 agent JSONL 轨迹转换为易读的工具调用耗时/成本瀑布图。

## 解决的痛点
Agent 运行包含大量工具、MCP、浏览器和重试步骤，原始日志很难定位慢点和花费异常。

## 为什么现在值得做
CLI coding agent 和 MCP 工作流正在普及，团队需要无需 SaaS 的本地可观测小工具。

## 安装 / 运行
不需要第三方依赖，Python 3.10+ 即可。

```bash
python agent-tool-call-waterfall-profiler-20260714.py --help
python agent-tool-call-waterfall-profiler-20260714.py examples/agent-run.jsonl --budget 0.05
```

## 示例
```bash
python agent-tool-call-waterfall-profiler-20260714.py examples/agent-run.jsonl --budget 0.05
```

## 自检
```bash
python -m unittest discover -s tests -v
```

## 路线图
- 导入 OpenTelemetry span
- 导出 SVG 时间线
- 标注重试循环

## License
MIT
