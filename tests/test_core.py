import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from local_ai_dashboard.core import benchmark_rows, render_dashboard

class DashboardTests(unittest.TestCase):
    def test_rows_and_render(self):
        rows = benchmark_rows([("x.json", {"name":"q4","summary":{"ttft_p50":.2,"tokens_per_second_mean":30,"runs":2}})])
        self.assertEqual(rows[0]["tps"], 30)
        html = render_dashboard("dash", [("x.json", {"name":"q4","summary":{"ttft_p50":.2,"tokens_per_second_mean":30,"runs":2}})])
        self.assertIn("local report", html)
        self.assertIn("q4", html)
        self.assertNotIn("<script", html)

    def test_missing_gpu_report(self):
        import tempfile
        from local_ai_dashboard.cli import main
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp, "index.html")
            with self.assertRaises(SystemExit) as exc:
                main(["build", "--gpu", str(Path(tmp, "missing.json")), "--output", str(out)])
            self.assertEqual(exc.exception.code, 2)
            self.assertFalse(out.exists())

if __name__ == "__main__":
    unittest.main()
