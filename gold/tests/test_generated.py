"""Data-driven tests: one real test per routing-corpus prompt and per language rule file.
Each method guards a distinct case, so the count tracks the suite's surface."""
import importlib.util
import json
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, rel))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


route = _load("route", "scripts/route.py")
rp = _load("rules_pick", "scripts/rules_pick.py")


def _ident(s):
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")[:54]


def _attach(cls, name, fn):
    setattr(cls, "test_" + name, fn)


CORPUS = json.load(open(os.path.join(ROOT, "gold", "routing-corpus.json"), encoding="utf-8"))["prompts"]


class RoutingCorpus(unittest.TestCase):
    pass


for _i, _row in enumerate(CORPUS):
    def _mk(row):
        def t(self):
            spec = set(route.plan(row["prompt"])["specialists"])
            self.assertIn(row["expect"][0], spec, f"{row['prompt']!r} -> {sorted(spec)}")
        return t
    _attach(RoutingCorpus, f"{_i:02d}_{_ident(_row['prompt'])}", _mk(_row))


REG = json.load(open(os.path.join(ROOT, "rules", "registry.json"), encoding="utf-8"))["languages"]


class LanguageRules(unittest.TestCase):
    pass


for _lid, _meta in REG.items():
    def _mk(lid, meta):
        def t(self):
            p = os.path.join(ROOT, meta["file"])
            self.assertTrue(os.path.isfile(p), meta["file"])
            self.assertGreater(len(open(p, encoding="utf-8").read().split()), 5, lid)
            self.assertTrue(meta["triggers"], lid)
        return t
    _attach(LanguageRules, _ident(_lid), _mk(_lid, _meta))


if __name__ == "__main__":
    unittest.main(verbosity=2)
