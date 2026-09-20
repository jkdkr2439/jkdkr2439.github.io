import json
import tempfile
import unittest
from pathlib import Path

from P_Process.build.build_platform import build_platform


ROOT = Path(__file__).resolve().parents[2]


class BookPagesTest(unittest.TestCase):
    def test_builds_catalog_and_eight_viewable_tables_of_contents(self) -> None:
        catalog = json.loads(
            (ROOT / "D_Data/platform/books/catalog.json").read_text(encoding="utf-8")
        )
        with tempfile.TemporaryDirectory() as raw:
            destination = Path(raw) / "platform"
            build_platform(ROOT, destination)
            index = (destination / "books/index.html").read_text(encoding="utf-8")
            self.assertIn("Tám cuốn", index)
            self.assertIn('application/ld+json', index)
            self.assertTrue((destination / "books/sitemap.xml").is_file())
            for book in catalog["books"]:
                page = destination.joinpath(
                    *Path(book["detail_route"].strip("/")).parts, "index.html"
                )
                text = page.read_text(encoding="utf-8")
                self.assertIn(book["title"]["vi"], text)
                self.assertIn("Mục lục", text)
                self.assertEqual(book["entry_count"], text.count('class="toc-entry '))
                self.assertIn(f'/canvas/{book["cover"]}', text)


if __name__ == "__main__":
    unittest.main()
