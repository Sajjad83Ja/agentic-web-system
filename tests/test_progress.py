import json, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
class ProgressTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        shutil.copytree(ROOT/"orchestrator", self.tmp/"orchestrator")
        shutil.copytree(ROOT/"templates", self.tmp/"templates")
    def run_tool(self, script, *args):
        return subprocess.run([sys.executable, str(self.tmp/"orchestrator"/script), *args],
                              capture_output=True, text=True)
    def test_update_gate_render(self):
        r = self.run_tool("progress.py","update","requirements","100","approved","done")
        self.assertEqual(r.returncode, 0, r.stderr); self.assertIn("overall=12.0%", r.stdout)
        r = self.run_tool("gates.py","approve","G1","--human","Sajjad")
        self.assertEqual(r.returncode, 0, r.stderr)
        dash = (self.tmp/"dashboard.html").read_text(encoding="utf-8")
        self.assertIn("12.0%", dash); self.assertIn("G1", dash)
        state = json.loads((self.tmp/"orchestrator"/"state.json").read_text())
        self.assertEqual(state["stages"]["requirements"]["status"], "done")
        self.assertEqual(state["gates"]["G1"]["status"], "approved")
    def test_gate_requires_human(self):
        self.assertEqual(self.run_tool("gates.py","approve","G1").returncode, 1)
    def test_board_counts_move_ready(self):
        board = self.tmp/"tasks.md"
        board.write_text("| ID | Task | Owner | Group | Files | Depends | Risk | State |\n|---|---|---|---|---|---|---|---|\n"
          "| T1 | schemas | web-architect | A | api/openapi.yaml | - | - | merged |\n"
          "| T2 | api | api-engineer | B | src/api/** | T1 | - | todo |\n", encoding="utf-8")
        r = self.run_tool("board.py","ready",str(board)); self.assertIn("T2", r.stdout)
        r = self.run_tool("board.py","move",str(board),"T2","in_progress"); self.assertEqual(r.returncode,0,r.stderr)
        state = json.loads((self.tmp/"orchestrator"/"state.json").read_text())
        self.assertEqual(state["task_counts"]["in_progress"], 1)
    def test_unknown_stage_rejected(self):
        self.assertEqual(self.run_tool("progress.py","update","nope","10","x","active").returncode, 1)
if __name__ == "__main__": unittest.main()
