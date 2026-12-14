# AgentTraceCheck | Agent 调用轨迹回归评测

When a tool-using assistant returns a plausible answer, did it actually use the requested latency budget? Check recorded calls against an ordered task contract in CI. Offline Python 3.10+, standard library only.

    python check.py contract.json recovered.jsonl
    python check.py contract.json recovered.jsonl wrong.jsonl
    python -m unittest -v

The first example recovers after one failure (3 calls, 60 ms summed tool time, 30 ms nearest-rank P95). The second intentionally fails one of two traces: the agent used 200 ms instead of 20 ms, then compared the wrong candidate. The JSON report lists deviations by line. Exit 0 for all passing, 1 for regression, 2 for invalid input.

## Connect a real tool server

Clone [RunLedger-MCP](https://github.com/xez15727584645-creator/RunLedger-MCP) alongside this repository. Run python demo.py session.jsonl from that directory. Then, here:

    python check.py contract.json ../RunLedger-MCP/session.jsonl

Each file is one ordered task. Emit one object per call with tool, args, status (ok/error) and ms. Change contract.json for your own workflow. Arguments use exact JSON equality after sorting object keys. Each expected step must succeed; failed attempts may be retried with identical arguments up to max_retries per step. Wrong calls, extra calls and missing steps fail. Timing sums tool durations only, excluding model time. This detects protocol regressions; answer quality and alternative valid plans require separate evaluation.
