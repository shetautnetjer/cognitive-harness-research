"""Offline regression controls for the source publication gate."""
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import sync_public as s

class PublicationTest(unittest.TestCase):
    def setUp(self):
        self.data=json.loads(s.SNAP.read_text())
    def test_stale_ref_rejected(self):
        actual=copy.deepcopy(self.data)
        actual["repositories"][0]["sha"]="1"*40
        with self.assertRaises(ValueError):
            s.require_fresh(self.data,actual)
        s.require_fresh(self.data,self.data)
    def test_missing_marker_no_partial_update(self):
        with tempfile.TemporaryDirectory() as tmp:
            snap=Path(tmp)/"source.json"
            worker=Path(tmp)/"worker.mjs"
            snap.write_text("old snapshot")
            worker.write_text("no marker")
            with self.assertRaises(ValueError):
                s.write_snapshot(self.data,snap,worker)
            self.assertEqual(snap.read_text(),"old snapshot")
            self.assertEqual(worker.read_text(),"no marker")
    def test_invalid_inventory(self):
        for mutate in (lambda x:x['repositories'][0].update(name='private'),lambda x:x['repositories'][0].update(sha='bad'),lambda x:x['reports']['paths'].append('findings/../../secret.md'),lambda x:x['reports']['paths'].append(x['reports']['paths'][0])):
            data=copy.deepcopy(self.data);mutate(data)
            with self.assertRaises(ValueError):
                s.validate(data)
if __name__=="__main__":unittest.main()
