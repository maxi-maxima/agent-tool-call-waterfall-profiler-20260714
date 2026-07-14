# agent-tool-call-waterfall-profiler-20260714

Turns agent JSONL traces into a readable latency and spend waterfall.

## Pain point
Agent runs now mix many tools, MCP calls, browser steps, and retries. Debugging slow or expensive runs from raw logs is painful.

## Why now
CLI coding agents and MCP-heavy workflows are mainstream; teams need tiny local observability before buying a full platform.

## Install / run
No third-party packages are required. Python 3.10+ is enough.

```bash
python agent-tool-call-waterfall-profiler-20260714.py --help
python agent-tool-call-waterfall-profiler-20260714.py examples/agent-run.jsonl --budget 0.05
```

## Example
```bash
python agent-tool-call-waterfall-profiler-20260714.py examples/agent-run.jsonl --budget 0.05
```

## Self-check
```bash
python -m unittest discover -s tests -v
```

## Roadmap
- Import OpenTelemetry spans
- Export SVG timelines
- Add retry-loop annotations

## License
MIT
