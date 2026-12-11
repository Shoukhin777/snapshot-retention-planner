# Created and owned by Shoukhin.
import unittest
from tool import plan

def sample(name,stamp):
    return {"id":name,"utc":stamp+"Z"}
class Tests(unittest.TestCase):
    def test_union(self):
        r=plan([sample("a","2026-01-01T12:00:00"),sample("b","2026-01-02T10:00:00"),sample("c","2026-01-02T12:00:00")],1,2,0,0)
        self.assertEqual(r["keep"],[{"id":"c","reasons":["latest","daily"]},{"id":"a","reasons":["daily"]}])
        self.assertEqual(r["prune_candidates"],["b"])
    def test_iso_week(self):
        r=plan([sample("a","2025-12-29T12:00:00"),sample("b","2026-01-01T12:00:00"),sample("c","2026-01-05T12:00:00")],0,0,2,0)
        self.assertEqual([x["id"] for x in r["keep"]],["c","b"])
    def test_month(self):
        r=plan([sample("a","2026-01-01T00:00:00"),sample("b","2026-04-01T00:00:00")],0,0,0,2)
        self.assertEqual(len(r["keep"]),2)
    def test_tie(self):
        r=plan([sample("z","2026-01-01T00:00:00"),sample("a","2026-01-01T00:00:00")],1,0,0,0)
        self.assertEqual(r["keep"][0]["id"],"a")
    def test_zero(self):
        self.assertEqual(plan([sample("a","2026-01-01T00:00:00")],0,0,0,0)["prune_candidates"],["a"])
    def test_invalid(self):
        for entries in ({},[{"id":"a","utc":"2026-01-01T00:00:00"}],[sample("a","2026-01-01T00:00:00")]*2):
            with self.assertRaises(ValueError): plan(entries)
        with self.assertRaises(ValueError): plan([],latest=-1)
