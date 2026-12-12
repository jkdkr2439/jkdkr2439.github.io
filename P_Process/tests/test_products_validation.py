import json
import unittest
import tempfile
from P_Process.validation.products import private_content
from pathlib import Path

from P_Process.validation.products import validate_products


ROOT = Path(__file__).resolve().parents[2]


class ProductsValidationTest(unittest.TestCase):
    def test_media_and_private_files(self):
        def box(kind, data):
            return (8+len(data)).to_bytes(4,"big") + kind + data
        with tempfile.TemporaryDirectory() as d:
            f = Path(d)/"film.mp4"
            prefix = box(b"ftyp",b"isom")
            f.write_bytes(prefix + box(b"mdat", b"\xff.dbN\xfe"))
            self.assertFalse(private_content(f))
            for bad in (b"notes.db", b"token=sample", b"SQLite format 3\x00", b"C:\\Users\\name"):
                f.write_bytes(prefix + box(b"mdat", bad))
                self.assertTrue(private_content(f))
            f.write_bytes(prefix + box(b"moov", b".dbN"))
            self.assertTrue(private_content(f))

    def test_products_are_active_and_public_safe(self):
        registry = json.loads((ROOT / "D_Data/platform/registry/modules.json").read_text(encoding="utf-8"))
        products = next(x for x in registry["modules"] if x["id"] == "products")
        self.assertEqual(("active", "products", "products-artifact-v1"), (products["state"], products["builder"], products["health_contract"]))
        self.assertEqual([], validate_products(ROOT))


if __name__ == "__main__":
    unittest.main()
