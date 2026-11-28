import tempfile
from pathlib import Path
import unittest
from P_Process.build.build_discovery import records, card

ROOT=Path(__file__).resolve().parents[2]

class DiscoveryTest(unittest.TestCase):
    def test_only_built_records_are_indexed(self):
        with tempfile.TemporaryDirectory() as temp:
            out=Path(temp)
            self.assertEqual(records(ROOT,out),[])
            page=out/'writing/hieu-lam-can-ban-luong-tu/index.html'
            page.parent.mkdir(parents=True);page.write_text('<main>Quantum text</main>',encoding='utf-8')
            found=records(ROOT,out)
            self.assertEqual(len(found),1)
            self.assertEqual(found[0]['date'],'2026-11-28')
            self.assertTrue(found[0]['latest'])
            self.assertIn('quantum text',found[0]['text'])
    def test_cards_escape_titles(self):
        html=card(dict(kind='article',date='2026-11-29',url='/writing/example/',title='<script>bad</script>',title_en='"unsafe"'))
        self.assertNotIn('<script>',html)
        self.assertIn('&lt;script&gt;',html)
        self.assertIn('&quot;unsafe&quot;',html)
