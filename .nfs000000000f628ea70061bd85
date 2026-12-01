# -*- coding: utf-8 -*-
"""guard.py —— 天罡守护自愈内核。
道统出处：火斗讳·天罡，雨头火斗，斩邪破煞。
工程映射：巡检-发现-处置-上报的守护循环。

职责：
- 探针巡检（sweep）：逐探针执行，绿probe不生成事件；
- 发现与分级：故障按严重度分级，未逾阈走七步治乱收口（巡检→发现→
  隔离→修复→复检→记录→归档），逾阈（>= ESCALATION_THRESHOLD）立即
  上报体系总控，台账留痕；
- 上报台账封印：reports 台账以 sha256 指纹封印，verify_ledger()
  校验台账未被篡改，篡改现形抛 TamperError。

仅依赖标准库。本文件为 2026-12-01 重建版：783d0d4 提交时内核漏入库，
按外壳契约与用例重建，行为以 test_drill.py / test_seed_bridge.py 为准。
"""

from __future__ import annotations

import hashlib
import json
from typing import Any, Callable, Dict, List

__all__ = ["ESCALATION_THRESHOLD", "TamperError", "TiangangGuard"]

# 严重度达到该值即越阈上报体系总控；低于该值由守护循环就地收口
ESCALATION_THRESHOLD = 10

SEVEN_STEPS = ("巡检", "发现", "隔离", "修复", "复检", "记录", "归档")


class TamperError(RuntimeError):
    """上报台账指纹校验不符、台账遭篡改时抛出。"""


class TiangangGuard:
    """守护自愈内核：探针巡检 → 分级处置 → 越阈上报 → 台账封印。"""

    def __init__(self, probes: Dict[str, Callable[[], tuple]] | None = None,
                 threshold: int = ESCALATION_THRESHOLD):
        self.probes: Dict[str, Callable[[], tuple]] = dict(probes or {})
        self.threshold = threshold
        self.reports: List[Dict[str, Any]] = []  # 越阈上报台账
        self._ledger_fingerprint: str | None = None

    # ---- 巡检主循环 ----
    def sweep(self) -> List[Dict[str, Any]]:
        """执行一巡：绿probe静默，故障按严重度分级处置，返回事件清单。"""
        events: List[Dict[str, Any]] = []
        for name, probe in self.probes.items():
            ok, severity, message = probe()
            if ok:
                continue  # 全绿不生成事件
            event: Dict[str, Any] = {
                "probe": name,
                "severity": severity,
                "message": message,
            }
            if severity >= self.threshold:
                event["resolved"] = False
                event["escalated"] = True
                event["action"] = f"上报体系总控：{message}"
                self.reports.append({
                    "probe": name,
                    "severity": severity,
                    "message": message,
                    "action": event["action"],
                })
            else:
                event["resolved"] = True
                event["escalated"] = False
                event["action"] = "七步治乱收口：" + "→".join(SEVEN_STEPS)
            events.append(event)
        self._ledger_fingerprint = self._seal()
        return events

    # ---- 台账封印：篡改现形 ----
    def _canonical(self) -> bytes:
        return json.dumps(self.reports, ensure_ascii=False,
                          sort_keys=True, separators=(",", ":")).encode("utf-8")

    def _seal(self) -> str:
        return hashlib.sha256(self._canonical()).hexdigest()

    def verify_ledger(self) -> bool:
        """校验上报台账未被篡改；不符抛 TamperError。"""
        actual = self._seal()
        if self._ledger_fingerprint is None:
            raise TamperError("台账尚未封印：先执行一巡 sweep()")
        if actual != self._ledger_fingerprint:
            raise TamperError(
                f"篡改现形：期望指纹 {self._ledger_fingerprint[:16]}…，"
                f"实际 {actual[:16]}…")
        return True
