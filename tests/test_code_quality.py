"""Exercise the read-only checker with isolated metadata fixtures."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "celebi-code-quality/scripts/check.py"


class QualityTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for path, kind in [(".", "project"), ("Fit", "directory"),
                           ("Fit/Model", "algorithm"), ("Fit/Run", "task")]:
            meta = self.root / path / ".celebi"
            meta.mkdir(parents=True)
            (meta / "config.json").write_text(json.dumps({"object_type": kind}))

    def check(self, expected):
        result = subprocess.run([sys.executable, SCRIPT, self.root],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result.stdout

    def test_portable(self):
        (self.root / ".celebi-workaround").mkdir()
        (self.root / ".celebi-workaround/scratch.py").write_text("random.random()")
        (self.root / "README.md").write_text("Review evidence imp1234567")
        package = self.root / "Fit/Model/src"
        package.mkdir()
        (package / "generate.py").write_text('''import numpy as np
rng = np.random.default_rng(np.random.SeedSequence([seed, index]))
sample = rng.normal(size=10)
relative = f"{index}/toy.json"
svg = '<path fill="none"/>'
''')
        (self.root / "Fit/Run/celebi.yaml").write_text(
            'commands: ["python code/generate.py --input events/stageout/data.root"]')
        self.check(0)

    def test_unmanaged(self):
        (self.root / "Fit/.scratch").mkdir()
        (self.root / "run.py").touch()
        output = self.check(1)
        self.assertIn("Fit/.scratch", output)
        self.assertIn("run.py", output)
        self.assertTrue((self.root / "run.py").exists())

    def test_randomness(self):
        for code in ["import random as r; r.uniform(1, 3)",
                     "from numpy.random import default_rng; default_rng()",
                     "import numpy as np; np.random.seed(None)",
                     "from random import Random; Random()"]:
            with self.subTest(code=code):
                (self.root / "Fit/Model/model.py").write_text(code)
                self.check(1)

    def test_paths(self):
        for path, line in [("Fit/Run/celebi.yaml", "  input: /data/input.root"),
                           ("Fit/Run/task.sh", "cat ../impabc1234/stageout/data"),
                           ("Fit/Model/model.py", 'open(f"/tmp/{index}.root")'),
                           ("Fit/Model/model.cpp", 'TFile f("/Users/test/data.root");')]:
            with self.subTest(path=path):
                target = self.root / path
                target.write_text(line)
                self.assertIn(path, self.check(1))
                target.unlink()

    def test_invalid_root(self):
        (self.root / ".celebi/config.json").write_text("{}")
        self.check(2)


if __name__ == "__main__":
    unittest.main()
