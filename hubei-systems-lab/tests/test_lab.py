import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

path = Path(__file__).resolve().parents[1] / 'scripts/lab.py'
spec = importlib.util.spec_from_file_location('lab', path)
lab = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lab)

class LabTests(unittest.TestCase):
    def test_validate(self):
        self.assertTrue(lab.validate()['ok'])
    def test_preflight(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, 'CMakeLists.txt').write_text('not read')
            self.assertEqual(lab.preflight(d)['project_manifests'], ['CMakeLists.txt'])
    def test_invalid_project(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError): lab.preflight(Path(d)/'missing')
    def test_score_and_duplicate(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/'scores.json'
            row = {'variant':'example','case':'hid','run':1,'scores':{m:2 for m in lab.METRICS}}
            p.write_text(json.dumps([row]))
            self.assertEqual(lab.score(p)['variants']['example']['mean_by_metric']['scope'],2)
            p.write_text(json.dumps([row,row]))
            with self.assertRaises(ValueError): lab.score(p)

if __name__ == '__main__': unittest.main()
