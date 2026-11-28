"""Offline tests for cite_check.py (network calls are replaced with fakes)."""
import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_p = ROOT / "skills/study-papers/scripts/cite_check.py"
_spec = importlib.util.spec_from_file_location("cite_check", _p)
cc = importlib.util.module_from_spec(_spec)
sys.modules["cite_check"] = cc
_spec.loader.exec_module(cc)

BIB = r"""
@comment{ignore me}
@article{vaswani2017,
  title = {Attention Is {All} You Need},
  author = "Vaswani, Ashish and Shazeer, Noam",
  year = 2017,
  eprint = {1706.03762}
}
@inproceedings{fake2020,
  title = {A Paper That Does Not Exist},
  author = {Nobody, A.},
  year = {2020},
  doi = {10.9999/fake.123}
}
@book{noyear,
  title = {Some Book},
  author = {Writer, B.}
}
"""


def fake_get(url):
    if "arxiv.org" in url:
        return ('<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>Attention Is All\n You Need</title></entry></feed>')
    if "works/10.9999" in url:
        return None
    if "works/10.1000/right" in url:
        return json.dumps({"message": {"title": ["Deep Residual Learning for Image Recognition"]}})
    if "works/10.1000/wrong" in url:
        return json.dumps({"message": {"title": ["Something Completely Different"]}})
    if "query.bibliographic" in url:
        return json.dumps({"message": {"items": [{"title": ["Some Book"], "DOI": "10.1000/book"}]}})
    raise AssertionError("unexpected url " + url)


class CiteCheck(unittest.TestCase):
    def test_parse(self):
        e = cc.parse_bib(BIB)
        self.assertEqual([x["key"] for x in e], ["vaswani2017", "fake2020", "noyear"])
        self.assertEqual(e[0]["fields"]["title"], "Attention Is {All} You Need")
        self.assertEqual(e[0]["fields"]["year"], "2017")
        self.assertEqual(e[0]["fields"]["author"], "Vaswani, Ashish and Shazeer, Noam")

    def test_statuses(self):
        e = {x["key"]: x for x in cc.parse_bib(BIB)}
        self.assertEqual(cc.check_entry(e["vaswani2017"], get=fake_get)[0][0], "OK")
        self.assertEqual(cc.check_entry(e["fake2020"], get=fake_get)[0][0], "MISSING")
        res = [r[0] for r in cc.check_entry(e["noyear"], get=fake_get)]
        self.assertEqual(res, ["LINT", "OK"])

    def test_title_mismatch_is_flagged(self):
        right = {"type": "article", "key": "r", "fields": {"title": "Deep residual learning for image recognition",
                                                           "author": "He, K.", "year": "2016", "doi": "https://doi.org/10.1000/right"}}
        wrong = {"type": "article", "key": "w", "fields": {"title": "Deep residual learning for image recognition",
                                                           "author": "He, K.", "year": "2016", "doi": "10.1000/wrong"}}
        self.assertEqual(cc.check_entry(right, get=fake_get)[0][0], "OK")
        self.assertEqual(cc.check_entry(wrong, get=fake_get)[0][0], "CHECK")

    def test_network_failure_is_not_ok(self):
        def boom(url):
            raise OSError("offline")
        e = cc.parse_bib(BIB)[1]
        self.assertEqual(cc.check_entry(e, get=boom)[0][0], "UNVERIFIED")

    def test_offline_lint_only(self):
        e = {x["key"]: x for x in cc.parse_bib(BIB)}
        self.assertEqual(cc.check_entry(e["noyear"], offline=True)[0][0], "LINT")
        self.assertEqual(cc.check_entry(e["vaswani2017"], offline=True)[0][0], "OK")

    def test_arxiv_url(self):
        self.assertEqual(cc.arxiv_id({"url": "https://arxiv.org/abs/1706.03762v5"}), "1706.03762")


if __name__ == "__main__":
    unittest.main()
