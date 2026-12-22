import json
from pathlib import Path
import unittest

import parks as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_bridge(self):
        r=model.analyze(self.sample)
        self.assertEqual(r["additional_residents"],300)
        self.assertIsNone(r["current"]["blocks"]["D"]["meters"])

    def test_boundary(self):
        self.sample["limit_m"]=550
        self.assertTrue(model.analyze(self.sample)["current"]["blocks"]["B"]["served"])

    def test_no_links(self):
        self.assertEqual(model.measure(self.sample,[])["served"],0)


if __name__ == "__main__":
    unittest.main()
