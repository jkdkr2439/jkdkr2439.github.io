import tempfile
import unittest
from pathlib import Path

from P_Process.build.build_products import build_products
from P_Process.build.compose_site import CompositionError, compose_site


ROOT = Path(__file__).resolve().parents[2]


class ProductsBuildTest(unittest.TestCase):
    def test_builds_gallery_demos_and_case_studies(self):
        with tempfile.TemporaryDirectory() as raw:
            target = Path(raw) / "products"
            report = build_products(ROOT, target)
            self.assertTrue(report.ok)
            self.assertTrue((target/"index.html").is_file())
            gallery = (target/"index.html").read_text(encoding="utf-8")
            self.assertIn('href="riff/index.html"', gallery)
            for asset in ("index.html", "site.js", "site.css", "preview.png", "demo/index.html",
                          "demo/app.js", "demo/preview.js", "demo/player.js", "demo/assets/inter.ttf",
                          "demo/feed.js", "demo/feed.css", "demo/status.js",
                          "RIFF-Platform-Investor-Deck.pptx"):
                self.assertTrue((target/"riff"/asset).is_file(), asset)
            self.assertFalse((target/"riff/backend").exists())
            for asset in ("show.js","products.css","exhibit.css"):
                self.assertTrue((target / asset).is_file())
            for slug in ("null-01","calibre","aperture","flux","orbit","lattice","spectrum","cortex","form","pulse"):
                for path in ("demo/index.html","case-study/index.html","demo/film.mp4","demo/cover.jpg","case-study/case-study.json"):
                    self.assertTrue((target/slug/path).is_file(), (slug,path))
            for old in ("signal","digital-store","incident-ops","saas-launch","workflow-builder","fortress","specimen","dayfold"):
                self.assertFalse((target/old).exists())

    def test_compositor_mounts_products_and_writing(self):
        with tempfile.TemporaryDirectory() as raw:
            target = Path(raw) / "site"
            def writing(_root, destination):
                destination.mkdir(parents=True)
                (destination / "index.html").write_text("writing", encoding="utf-8")
            report = compose_site(ROOT, target, writing_builder=writing)
            self.assertTrue(report.ok)
            self.assertTrue((target / "products/index.html").is_file())
            self.assertTrue((target / "writing/index.html").is_file())


if __name__ == "__main__":
    unittest.main()
