import importlib.util
import tempfile
import unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location('manifest_audit',Path(__file__).resolve().parents[1]/'scripts/manifest_audit.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class AuditTests(unittest.TestCase):
    def test_changes(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); (p/'Cargo.toml').write_text('one'); (p/'Makefile').write_text('old'); (p/'.env').write_text('secret')
            a=m.snapshot(p); self.assertNotIn('.env',a['files']); (p/'Cargo.toml').write_text('two'); (p/'Makefile').unlink(); (p/'CMakeLists.txt').write_text('new')
            b=m.compare(a,m.snapshot(p));self.assertEqual(b['changed'],['Cargo.toml']);self.assertEqual(b['removed'],['Makefile']);self.assertEqual(b['added'],['CMakeLists.txt'])
    def test_bad_schema(self):
        with self.assertRaises(ValueError):m.compare({'schema':0},{'schema':1})
    def test_oversize(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'Cargo.toml';p.write_bytes(b'x'*(m.LIMIT+1));self.assertEqual(m.snapshot(d)['skipped'],['Cargo.toml'])
