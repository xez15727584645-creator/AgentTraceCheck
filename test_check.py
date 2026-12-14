import unittest
from check import evaluate


class TraceTests(unittest.TestCase):
    def setUp(self):
        self.step = dict(tool="lookup", args={"id": 1})
        self.spec = dict(steps=[self.step], max_retries=1, max_ms=20)
        self.ok = dict(self.step, status="ok", ms=10)
        self.fail = dict(self.ok, status="error")

    def test_recovery(self):
        r = evaluate(self.spec, [self.fail, self.ok])
        self.assertTrue(r["passed"])
        self.assertEqual(r["recovered_steps"], 1)

    def test_unfinished(self):
        for events in ([], [self.fail], [self.fail, self.fail, self.ok]):
            self.assertFalse(evaluate(self.spec, events)["passed"])

    def test_extra(self):
        self.assertFalse(evaluate(self.spec, [self.ok, self.ok])["passed"])

    def test_args(self):
        self.assertFalse(evaluate(self.spec, [dict(self.ok, args={"id": True})])["passed"])

    def test_budget(self):
        self.assertFalse(evaluate(self.spec, [dict(self.ok, ms=21)])["passed"])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            evaluate(self.spec, [dict(self.ok, ms=-1)])
