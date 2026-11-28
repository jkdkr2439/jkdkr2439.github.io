"""Fail closed on missing or changed imported research content."""
import hashlib
import json
from pathlib import Path
from html.parser import HTMLParser

class References(HTMLParser):
    def __init__(self):
        super().__init__();self.ids=[];self.links=[];self.math=0;self.sections=0;self.paragraphs=0;self.labs=[];self.images=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='a' and a.get('href','').startswith('#'):self.links.append(a['href'][1:])
        if 'math' in a.get('class','').split():self.math+=1
        if tag=='section' and 'level1' in a.get('class',''):self.sections+=1
        if tag=='p':self.paragraphs+=1
        if 'data-lab' in a:self.labs.append(a['data-lab'])
        if tag=='img':self.images.append(a.get('src',''))

def validate_research(root:Path):
    failures=[]
    try:
        catalog=json.loads((root/'D_Data/research/catalog.json').read_text(encoding='utf-8'))
        for paper in catalog['papers']:
            folder=root/'D_Data/research'/paper['slug']
            receipt=json.loads((folder/'import-receipt.json').read_text(encoding='utf-8'))
            for lang in paper.get('languages',['vi','en']):
                text=(folder/f'content-{lang}.html').read_text(encoding='utf-8');parsed=References();parsed.feed(text)
                if len(parsed.ids)!=len(set(parsed.ids)):failures.append(f'{lang}: duplicate anchors')
                if set(parsed.links)-set(parsed.ids):failures.append(f'{lang}: broken section references')
                for image in parsed.images:
                    if not image.startswith(('https://','http://','data:','/')) and not (folder/image).is_file():failures.append(f'{paper["slug"]}: missing figure {image}')
                for key in ['math','sections','paragraphs']:
                    if getattr(parsed,key)!=receipt['languages'][lang][key]:failures.append(f'{lang}: imported {key} count changed')
                expected_labs=paper.get('companions',['parity','decision','conflict','robust','age','timing'])
                if set(parsed.labs)!=set(expected_labs):failures.append(f'{paper["slug"]}/{lang}: companion set mismatch')
                filename=f'paper-{lang}.pdf'
                if hashlib.sha256((folder/filename).read_bytes()).hexdigest()!=receipt['files'][filename]:failures.append(f'{lang}: original PDF changed')
            if not (folder/'source-and-verification.zip').is_file():failures.append('missing reproducibility archive')
            for filename,digest in receipt.get('asset_hashes',{}).items():
                if hashlib.sha256((folder/filename).read_bytes()).hexdigest()!=digest:failures.append(f'{paper["slug"]}: changed asset {filename}')
    except (ValueError,KeyError,OSError) as e:failures.append(str(e))
    return failures
