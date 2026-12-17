---
name: tiangang
description: 故障自愈引擎：自动巡检—发现—处置—上报
---

# 天罡

当需要故障自愈引擎相关能力时使用（智能体运维、Agent OS、企业级AI平台、故障自愈）。

## 用法

```bash
git clone https://github.com/tanbopiao/tiangang.git
# 见 README 快速开始
```

```python
from guard import TiangangGuard, ESCALATION_THRESHOLD

g = TiangangGuard(probes={"心跳": lambda: (True, 0, "正常"),
                          "真值库": lambda: (False, ESCALATION_THRESHOLD, "内核基准被改")})
events = g.sweep()      # 绿probe静默；逾阈事件上报体系总控入台账
g.verify_ledger()       # True；台账被改即抛 TamperError
```

详细接入手册见 `docs/agent-setup.md`。
