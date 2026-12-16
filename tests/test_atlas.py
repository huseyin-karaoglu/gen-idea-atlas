import unittest

import build

REQ = build.REQ


class AtlasTest(unittest.TestCase):
    def test_thirty_ideas(self):
        ideas = build.load()
        self.assertGreaterEqual(len(ideas), 30)

    def test_unique_ids_and_fields(self):
        ideas = build.load()
        ids = [i["id"] for i in ideas]
        self.assertEqual(len(ids), len(set(ids)))
        for i in ideas:
            for k in REQ:
                self.assertIn(k, i, f"{i.get('id')}: {k} yok")

    def test_scores_in_range(self):
        for i in build.load():
            for k, v in i["skor"].items():
                self.assertTrue(0 <= v <= 5, f"{i['id']}.{k}={v}")

    def test_build_outputs_site(self):
        self.assertEqual(build.build(), 0)
        index = (build.SITE / "index.html").read_text(encoding="utf-8")
        self.assertIn("Fikir Atlası", index)
        pages = list(build.SITE.glob("*.html"))
        self.assertGreaterEqual(len(pages), 31)
        self.assertTrue((build.ROOT / "README.md").exists())

    def test_validation_catches_bad_score(self):
        ideas = build.load()
        broken = [dict(ideas[0])]
        broken[0]["skor"] = dict(broken[0]["skor"])
        broken[0]["skor"]["talep"] = 9
        self.assertTrue(build.validate(broken))


if __name__ == "__main__":
    unittest.main()
