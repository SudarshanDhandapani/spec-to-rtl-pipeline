import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPECS = sorted((ROOT / "examples" / "specs").iterdir())


def agent(spec, *extra):
    cmd = [sys.executable, "agent.py", "--spec", str(spec), "--verify", "sim", "--overwrite", *extra]
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=120)


class TestExamples(unittest.TestCase):
    def test_every_spec_is_functionally_verified(self):
        for spec in SPECS:
            with self.subTest(spec=spec.name):
                result = agent(spec)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                report = ROOT / "build" / "reports" / f"{spec.stem}_report.yaml"
                self.assertIn("final_classification: functionally_verified", report.read_text())


class TestRepairLoop(unittest.TestCase):
    spec = ROOT / "examples" / "specs" / "upcounter16.yaml"
    fault = ("--inject-fault", "counter_hold_when_enabled")

    def test_injected_bug_is_detected(self):
        self.assertEqual(agent(self.spec, *self.fault, "--max-passes", "1").returncode, 1)

    def test_injected_bug_is_repaired(self):
        result = agent(self.spec, *self.fault)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("attempt=2", result.stdout)


if __name__ == "__main__":
    unittest.main()
