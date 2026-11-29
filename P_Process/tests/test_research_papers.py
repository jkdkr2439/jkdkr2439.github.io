import hashlib
from html.parser import HTMLParser
import json
import re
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

    def test_working_papers_preserve_complete_structure_and_originals(self):
        expected={'not-acceleration':(16,2,4,10),'institutional-viability':(17,8,2,51)}
        for slug,(refs,tables,figures,sections) in expected.items():
            folder=ROOT/'D_Data/research'/slug
            receipt=json.loads((folder/'import-receipt.json').read_text(encoding='utf-8'))
            authored=receipt['authored_content']
            self.assertEqual((authored['bibliography_entries'],authored['tables'],authored['figures'],authored['sections']),(refs,tables,figures,sections))
            html=(folder/'content-en.html').read_text(encoding='utf-8')
            self.assertIn('id="abstract"',html)
            self.assertIn('id="reference-audit"',html)
            self.assertNotIn('katex-error',html)
            self.assertNotIn('data-reference-type="ref">??',html)
            self.assertEqual(len(json.loads((folder/'reference-audit.json').read_text(encoding='utf-8'))),refs)
            with zipfile.ZipFile(folder/'source-and-verification.zip') as z:
                self.assertEqual(hashlib.sha256(z.read('original/main.tex')).hexdigest(),receipt['source_sha256'])
                self.assertEqual(z.read('original/main.pdf'),(folder/'paper-en.pdf').read_bytes())
            for filename,sha in receipt['asset_hashes'].items():self.assertEqual(hashlib.sha256((folder/filename).read_bytes()).hexdigest(),sha)

    def test_english_only_routes_are_honest_and_assets_resolve(self):
        from P_Process.build.build_papers import build_papers
        with tempfile.TemporaryDirectory() as tmp:
            dest=Path(tmp);build_papers(ROOT,dest)
            for slug in ['not-acceleration','institutional-viability']:
                folder=dest/'papers'/slug;html=(folder/'index.html').read_text(encoding='utf-8')
                self.assertIn('<html lang="en">',html)
                self.assertIn('Original PDF',html)
                self.assertNotIn('href="en.html"',html)
                self.assertFalse((folder/'en.html').exists())
                self.assertTrue((folder/'reference-audit.json').is_file())
                self.assertTrue(any((folder/'figures').glob('*.svg')))

    def test_bilingual_working_paper_switches_and_downloads(self):
        from P_Process.build.build_papers import build_papers
        with tempfile.TemporaryDirectory() as tmp:
            dest=Path(tmp);build_papers(ROOT,dest)
            folder=dest/'papers/attention-agency-free-will'
            for lang,filename in [('vi','index.html'),('en','en.html')]:
                text=(folder/filename).read_text(encoding='utf-8')
                self.assertIn(f'<html lang="{lang}">',text)
                locales={code:(href,current) for href,code,current in re.findall(r'<a class="locale" href="([^"]+)" lang="([^"]+)"( aria-current="page")?>',text)}
                self.assertEqual(set(locales),{'vi','en'})
                self.assertEqual(locales[lang][1],' aria-current="page"')
                for href,_ in locales.values():
                    self.assertTrue((folder/('index.html' if href=='./' else href)).is_file())
                self.assertIn(f'<a href="paper-{lang}.pdf" download>',text)
                self.assertNotIn('href="#reference-audit"',text)
                content=(ROOT/'D_Data/research/attention-agency-free-will'/f'content-{lang}.html').read_text(encoding='utf-8')
                audit=Audit();audit.feed(content)
                self.assertEqual(audit.sections,10)
                self.assertEqual(audit.paragraphs,52)
                self.assertEqual(content.split('id="references"')[1].count('<p>'),4)
