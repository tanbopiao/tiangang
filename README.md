# 天罡 · 守护自愈引擎（tiangang）

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
道统算子谱单算子仓：`tiangang` 及其全量用例。总谱（17 枚算子 + 总控进化 + MCP 门面）见 [daotong-ops 总仓](https://github.com/tanbopiao/daotong-ops)。

## 定名语义
- 道统出处：火斗讳·天罡，雨头火斗，斩邪破煞
- 工程映射：巡检-发现-处置-上报的守护循环

## 定名语义与工程映射

| 道统语义 | 工程语义 |
| --- | --- |
| 天罡斩邪，破煞除祟 | 探针巡检 `sweep()`：逐probe执行，全绿静默不生成事件 |
| 邪分轻重，煞别大小 | 严重度分级：低于 `ESCALATION_THRESHOLD`(10) 七步治乱就地收口（巡检→发现→隔离→修复→复检→记录→归档） |
| 大煞直奏天庭 | 逾阈故障立即上报体系总控，`reports` 台账留痕，resolved=False 不谎报收口 |
| 天条不可私改 | 上报台账 sha256 封印，`verify_ledger()` 篡改现形抛 TamperError |

## 快速开始

```bash
python3 -m unittest discover -s . -p "test_*.py"   # 14 项单元测试
```

```python
from guard import TiangangGuard, ESCALATION_THRESHOLD

g = TiangangGuard(probes={"心跳": lambda: (True, 0, "正常"),
                          "真值库": lambda: (False, ESCALATION_THRESHOLD, "内核基准被改")})
events = g.sweep()      # 绿probe静默；逾阈事件上报体系总控入台账
g.verify_ledger()       # True；台账被改即抛 TamperError
```


## Agent 一键接入

给智能体/Agent 用的最短路径：

```bash
# 1. 安装
git clone https://github.com/tanbopiao/tiangang.git && cd tiangang

# 3. 验证（从源码克隆本仓后）
# 见 README 快速开始
```

完整自装手册（环境确认 → 安装 → 接入方式 → 验证 → 常见问题）见 **[docs/agent-setup.md](docs/agent-setup.md)**。
## 六件套清单

- `guard.py`：守护自愈内核（巡检→发现→处置→上报＋台账封印）
- `tiangang.py`：种子外壳（Guardian.describe/run 委托内核，只增不覆盖）
- `test_drill.py`＋`test_seed_bridge.py`＋`test_guard_ledger.py`：14 项单元测试
- `tests/regression.md`：R1 内核漏入库、R2 分级口径、R3 台账封印三项回归
- `README.md`＋`LICENSE`

MIT Licensed

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is tiangang?**
天罡 · 守护自愈引擎（tiangang） (tiangang) — bash python3 -m unittest discover -s . -p "test_*.py"   # 14 项单元测试. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.
