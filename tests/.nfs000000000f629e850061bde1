# 回归记录（regression）

## R1 内核漏入库：外壳在、内核缺，import 即失败
- 现象：commit 783d0d4「tiangang 算子转正：内核与用例入库」实际只入了外壳 tiangang.py 与两个测试文件，内核 guard.py 从未入库；仓库长期处于 `from guard import ...` 即 ModuleNotFoundError 的坏状态，unittest discover 2 errors。
- 修复（2026-12-01）：按外壳契约与既有用例重建 guard.py——TiangangGuard(probes)、sweep() 巡检主循环、ESCALATION_THRESHOLD=10 分级（未逾阈七步治乱收口、逾阈上报体系总控入台账）、上报台账 sha256 封印 verify_ledger() 篡改现形。重建后 8 项既有用例全绿。
- 教训：转正类提交必须以「干净环境 unittest discover 全绿」为完成标准，不能以提交说明文字为准；外壳 import 的每个模块都要在 git ls-files 里核对存在。

## R2 分级口径：越阈上报、未逾阈就地收口
- 现象：守护循环的分级边界若含糊，会出现常规故障刷屏上报或严重故障被静默吞掉两类失效。
- 修正：severity >= ESCALATION_THRESHOLD（10）必上报且 resolved=False；低于阈值走七步治乱收口（巡检→发现→隔离→修复→复检→记录→归档）且不入台账；回归锁定 test_severe_fault_escalates_to_zongyuan 与 test_mild_never_enters_ledger 两端。

## R3 上报台账封印：篡改现形
- 现象：台账是越阈上报的唯一留痕，若可被静默改写，上报即失去证据力。
- 修正：每次 sweep 后对 reports 取 sha256 指纹封印，verify_ledger() 重算比对，不符抛 TamperError；未巡检先校验也抛 TamperError（无封印状态不可信）。
