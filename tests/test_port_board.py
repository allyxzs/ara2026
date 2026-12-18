import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from port_board.core import band, demo_payload, demo_text, evaluate, grafico_svg, payload
from port_board.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class CoreTest(unittest.TestCase):
    def test_demo_shape(self):
        p = demo_payload()
        self.assertEqual(p["summary"]["count"], 5)
        for r in p["items"]:
            self.assertTrue(0 <= r["score"] <= 100)
            self.assertIn(r["band"], ("good", "watch", "alert", "critical"))

    def test_demo_deterministic(self):
        self.assertEqual(demo_text(), demo_text())
        self.assertIn("ARA 2026", demo_text())

    def test_empty_input(self):
        p = payload([])
        self.assertEqual(p["summary"], {"count": 0, "avg_score": 0.0, "alerts": 0, "worst": "-"})

    def test_bands(self):
        self.assertEqual([band(s) for s in (90, 70, 50, 10)],
                         ["good", "watch", "alert", "critical"])

    def test_worst_is_minimum(self):
        p = demo_payload()
        worst = min(p["items"], key=lambda r: r["score"])
        self.assertEqual(p["summary"]["worst"], worst["name"])

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("#f87171", grafico_svg())

class I18nTest(unittest.TestCase):
    def test_page_dictionaries_same_keys(self):
        m = re.search(r"const I18N=(\{.*?\});", PAGE, re.S)
        self.assertIsNotNone(m)
        d = json.loads(m.group(1))
        self.assertEqual(sorted(d), ["en", "es", "pt"])
        self.assertEqual(set(d["en"]), set(d["pt"]))
        self.assertEqual(set(d["en"]), set(d["es"]))

    def test_selector_and_localstorage(self):
        self.assertIn('data-lang="pt"', PAGE)
        self.assertIn("localStorage", PAGE)
        self.assertIn('||"en"', PAGE)

    def test_readmes_exist_and_link(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                text = fh.read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, text)

if __name__ == "__main__":
    unittest.main()
