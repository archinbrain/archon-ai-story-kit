import contextlib, io, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import story

class Gate(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory(); self.d = str(Path(self.t.name) / "My Story")
        self.out = contextlib.redirect_stdout(io.StringIO()); self.out.__enter__(); self.run_("new")
    def tearDown(self): self.out.__exit__(None, None, None); self.t.cleanup()
    def run_(self, cmd, *a): return story.main([cmd, self.d, *a])
    def fill(self):
        for k in story.NAMES:
            with open(Path(self.d) / story.FILES[k], "a", encoding="utf-8") as f: f.write("\nmy words\n")
            self.run_("done", k)
    def test_blank_worksheet_is_refused(self):
        p = Path(self.d) / "01-idea.md"
        blank = p.read_text(encoding="utf-8")
        for text in (blank, blank + " " * 3, "", "   "):
            p.write_text(text, encoding="utf-8")
            with self.assertRaises(SystemExit): self.run_("done", "idea")
    def test_cannot_approve_early(self):
        with self.assertRaises(SystemExit): self.run_("approve", "--words", "yes")
    def test_full_run_opens_the_gate(self):
        self.assertEqual(self.run_("status"), 2); self.fill(); self.run_("approve", "--words", "Yes, start.")
        self.assertEqual(self.run_("status"), 0); story.require(self.d)
    def test_edit_after_approval_closes_the_gate(self):
        self.fill(); self.run_("approve", "--words", "yes")
        with open(Path(self.d) / "04-script.md", "a", encoding="utf-8") as f: f.write("new ending")
        with self.assertRaises(SystemExit): story.require(self.d)
        self.run_("done", "script")                       # re-marking is not enough...
        with self.assertRaises(SystemExit): story.require(self.d)
        self.run_("approve", "--words", "yes again"); story.require(self.d)   # ...a new yes is
    def test_new_never_overwrites(self):
        with self.assertRaises(SystemExit): self.run_("new")

if __name__ == "__main__": unittest.main()
