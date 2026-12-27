import subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
class SecretScan(unittest.TestCase):
    def run_scan(self, name, text):
        with tempfile.TemporaryDirectory(dir=ROOT) as d:
            f = Path(d) / name; f.write_text(text)
            return subprocess.run([sys.executable, str(ROOT/"orchestrator/secret_scan.py"), str(f)],
                                  capture_output=True, text=True)
    def test_clean(self):
        self.assertEqual(self.run_scan("a.md", "# hello\n").returncode, 0)
    def test_key_blocked(self):
        self.assertEqual(self.run_scan("a.txt", 'API_KEY="sk-1234567890abcdefghijklmnopqrstuv"\n').returncode, 1)
    def test_env_blocked(self):
        self.assertEqual(self.run_scan(".env", "X=1\n").returncode, 1)
if __name__ == "__main__":
    unittest.main()
