import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import tempfile
import unittest
import zipfile

ROOT=Path(__file__).resolve().parents[2]
class Audit(HTMLParser):
    def __init__(self):
        super().__init__();self.ids=[];self.links=[];self.math=0;self.labs=[];self.sections=0;self.paragraphs=0
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='a' and a.get('href','').startswith('#'):self.links.append(a['href'][1:])
        if 'math' in a.get('class','').split():self.math+=1
        if 'data-lab' in a:self.labs.append(a['data-lab'])
        if tag=='section' and 'level1' in a.get('class',''):self.sections+=1
        if tag=='p':self.paragraphs+=1

class ResearchTest(unittest.TestCase):
    def test_complete_snapshots_and_original_downloads(self):
        source=ROOT/'D_Data/research/information-interaction-decision'
        receipt=json.loads((source/'import-receipt.json').read_text(encoding='utf-8'))
        for lang in ['vi','en']:
            text=(source/f'content-{lang}.html').read_text(encoding='utf-8');a=Audit();a.feed(text)
            self.assertEqual(len(a.ids),len(set(a.ids)))
            self.assertFalse(set(a.links)-set(a.ids))
            self.assertEqual(a.math,receipt['languages'][lang]['math'])
            self.assertEqual(a.paragraphs,receipt['languages'][lang]['paragraphs'])
            self.assertEqual(a.sections,29)
            self.assertEqual(set(a.labs),{'parity','decision','conflict','robust','age','timing'})
            self.assertEqual(hashlib.sha256((source/f'paper-{lang}.pdf').read_bytes()).hexdigest(),receipt['files'][f'paper-{lang}.pdf'])
        with zipfile.ZipFile(source/'source-and-verification.zip') as z:
            for name in z.namelist():self.assertEqual(hashlib.sha256(z.read(name)).hexdigest(),receipt['files'][name])
    def test_public_routes_and_offline_math(self):
        from P_Process.build.build_papers import build_papers
        with tempfile.TemporaryDirectory() as tmp:
            dest=Path(tmp);build_papers(ROOT,dest)
            for name in ['index.html','information-interaction-decision/index.html','information-interaction-decision/en.html']:
                html=(dest/'papers'/name).read_text(encoding='utf-8')
                self.assertIn('<main id="main"',html)
                self.assertNotIn('cdn.jsdelivr',html)
            self.assertTrue((dest/'papers/sitemap.xml').is_file())
