# -*- coding: utf-8 -*-
"""内核重建回归：上报台账封印与篡改现形（guard.py 重建版补充用例）。"""

import unittest

from guard import ESCALATION_THRESHOLD, TamperError, TiangangGuard


def _severe():
    return (False, ESCALATION_THRESHOLD, "内核基准被改")


def _mild():
    return (False, 3, "快照滞后")


class T(unittest.TestCase):
    def test_threshold_value(self):
        self.assertEqual(ESCALATION_THRESHOLD, 10)

    def test_green_sweep_seals_empty_ledger(self):
        g = TiangangGuard(probes={"ok": lambda: (True, 0, "正常")})
        self.assertEqual(g.sweep(), [])
        self.assertTrue(g.verify_ledger())

    def test_ledger_records_escalation(self):
        g = TiangangGuard(probes={"真值库": _severe})
        g.sweep()
        self.assertEqual(len(g.reports), 1)
        self.assertTrue(g.verify_ledger())

    def test_ledger_tamper_detected(self):
        g = TiangangGuard(probes={"真值库": _severe, "档案": _mild})
        g.sweep()
        g.reports[0]["severity"] = 1  # 篡改台账
        with self.assertRaises(TamperError):
            g.verify_ledger()

    def test_verify_before_sweep_raises(self):
        g = TiangangGuard()
        with self.assertRaises(TamperError):
            g.verify_ledger()

    def test_mild_never_enters_ledger(self):
        g = TiangangGuard(probes={"档案": _mild})
        g.sweep()
        self.assertEqual(g.reports, [])
        self.assertTrue(g.verify_ledger())


if __name__ == "__main__":
    unittest.main()
