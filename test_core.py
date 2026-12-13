# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import MagicMock,patch
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_missing(self):
        self.assertEqual(run(E)["assets"][1]["issues"],["proxy_missing"])
    def test_complete(self):
        d=copy.deepcopy(E);d["proxies"].append({"id":"clip-b","sha256":"d"*64});self.assertTrue(run(d)["manifest_complete"])
    def test_mismatch(self):
        d=copy.deepcopy(E);d["proxies"][0]["sha256"]="f"*64;self.assertIn("proxy_mismatch",run(d)["assets"][0]["issues"])
    def test_duplicates(self):
        self.assertRaises(ValueError,run,dict(E,local=E["local"]*2))
    def test_extra(self):
        d=copy.deepcopy(E);d["proxies"].append({"id":"extra","sha256":"f"*64});self.assertEqual(run(d)["extra"],["extra"])
    def test_redaction(self):
        from core import inspect
        app=MagicMock();pm=app.GetProjectManager.return_value;pm.GetCurrentDatabase.return_value={"DbType":"Cloud","DbName":"sensitive"};pm.GetDatabaseList.return_value=[{"DbType":"Disk","DbName":"private"}];r=inspect(app);self.assertEqual(r["current_library_type"],"cloud");self.assertNotIn("sensitive",json.dumps(r));self.assertFalse(r["cloud_sync_verified"])
