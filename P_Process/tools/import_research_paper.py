"""Explicit, repeatable LaTeX import. Pandoc/BeautifulSoup are import-only tools.

The release builder consumes the checked-in HTML snapshot, never a remote tool.
Original TeX and PDFs remain byte-identical in the downloadable source archive.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import zipfile
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[2]
SLUG = 'information-interaction-decision'

def expand(path):
    text = path.read_text(encoding='utf-8')
    def include(m):
        p = path.parent / m[1]
        if not p.suffix: p = p.with_suffix('.tex')
        return expand(p)
    return re.sub(r'\\input\{([^}]+)\}', include, text)

def convert(source, aux, pandoc, lang, katex):
    tex = expand(source / f'paper-{lang}.tex')
    aux_text=(aux/f'paper-{lang}.aux').read_text(encoding='utf-8')
    labels = dict(re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]*)\}', aux_text))
    bibkeys = re.findall(r'\\bibitem\{([^}]+)\}', tex)
    tex = re.sub(r'\\begin\{thebibliography\}\{[^}]+\}', r'\\section*{'+('Tài liệu tham khảo' if lang=='vi' else 'References')+r'}\n\\begin{enumerate}', tex)
    tex = tex.replace(r'\end{thebibliography}', r'\end{enumerate}')
    tex = re.sub(r'\\bibitem\{([^}]+)\}', lambda m: r'\item \hypertarget{bib-'+m[1]+r'}{}', tex)
    tex = re.sub(r'\\cite\{([^}]+)\}', lambda m: ', '.join(r'\hyperlink{bib-'+key+r'}{['+str(bibkeys.index(key)+1)+']}' for key in m[1].split(',')), tex)
    with tempfile.TemporaryDirectory(prefix='research-import-') as tmp:
        p=Path(tmp)/'expanded.tex'; p.write_text(tex,encoding='utf-8')
        run=subprocess.run([str(pandoc),str(p),'-f','latex','-t','html5','--mathjax','--section-divs'],capture_output=True,encoding='utf-8',check=True)
    if run.stderr.strip(): raise ValueError(run.stderr)
    soup=BeautifulSoup(run.stdout,'html.parser')
    # Restore the exact PDF numbering, including section-scoped theorem numbers.
    for el in soup.select('div[id]'):
        if el['id'] in labels:
            strong=el.find('strong')
            if strong:
                strong.string=re.sub(r'\d+(?:\.\d+)*',labels[el['id']],strong.get_text(),count=1)
    for math in soup.select('.math'):
        raw=math.get_text()
        keys=re.findall(r'\\label\{([^}]+)\}',raw)
        for key in keys:
            anchor=soup.new_tag('span',id=key); anchor['class']='equation-anchor'; math.insert_before(anchor)
        raw=re.sub(r'\\label\{[^}]+\}', '',raw)
        # Pandoc converts align into aligned; explicit tags preserve PDF numbering.
        if keys and len(keys)==1 and keys[0] in labels:
            raw=raw[:-2]+r'\tag{'+labels[keys[0]]+'}'+raw[-2:]
        math.string=raw
    for a in soup.select('a[data-reference]'):
        key=a['data-reference']
        if key not in labels: raise ValueError('Unknown reference '+key)
        a.string=('('+labels[key]+')') if a.get('data-reference-type')=='eqref' else labels[key]
    # Use section numbers from the actual LaTeX aux, not Pandoc's theorem counter.
    numbers=re.findall(r'\\contentsline\s*\{section\}\{\\numberline\s*\{([^}]+)\}',aux_text)
    sec=0
    for section in soup.select('section.level1'):
        heading=section.find(['h1'],recursive=False)
        if not heading or 'unnumbered' in section.get('class',[]): continue
        number=numbers[sec];sec+=1
        heading.insert(0,number+'. ')
    if sec!=len(numbers):raise ValueError('Section numbering does not match LaTeX aux')
    if lang=='vi':
        for el in soup.select('.proof > p > em:first-child'):
            if el.get_text()=='Proof.':el.string='Chứng minh.'
    ids={n['id'] for n in soup.select('[id]')}
    broken=[a['href'] for a in soup.select('a[href^="#"]') if a['href'][1:] not in ids]
    if broken: raise ValueError('Missing anchors '+str(broken))
    # An audit of paragraph/math/theorem counts makes accidental losses visible.
    maths=soup.select('.math')
    payload=[{'tex':el.get_text()[2:-2], 'display':'display' in el['class']} for el in maths]
    rendered=subprocess.run(['node',str(ROOT/'P_Process/tools/render_research_math.cjs'),str(katex)],input=json.dumps(payload),capture_output=True,encoding='utf-8',check=True)
    for el,html in zip(maths,json.loads(rendered.stdout)):
        el.clear();el.append(BeautifulSoup(html,'html.parser'))
    # Place each companion beside its actual argument, not in a detached gallery.
    targets={'decision':'cor:onebit','conflict':'thm:conflict','robust':'thm:heterogeneous','age':'eq:age','timing':'B-eq:example'}
    for kind,key in targets.items():
        el=soup.find(id=key)
        if not el: raise ValueError('Missing companion anchor '+key)
        if el.name=='span': el=el.find_parent('p')
        pair=soup.new_tag('div');pair['class']='reading-pair';el.wrap(pair)
        copy=soup.new_tag('div');copy['class']='reading-copy';el.wrap(copy)
        aside=soup.new_tag('aside');aside['class']='lab';aside['data-lab']=kind;aside['id']='lab-'+kind
        pair.append(aside)
    examples=[el for el in soup.select('div.example') if 'reset' in el.get_text()]
    if not examples: raise ValueError('Missing reset example')
    el=examples[0];pair=soup.new_tag('div');pair['class']='reading-pair';el.wrap(pair)
    copy=soup.new_tag('div');copy['class']='reading-copy';el.wrap(copy)
    aside=soup.new_tag('aside');aside['class']='lab';aside['data-lab']='parity';aside['id']='lab-parity';pair.append(aside)
    return str(soup), {'sections':len(soup.select('section.level1')),'math':len(maths),'paragraphs':len(soup.select('p')),'references':len(soup.select('a[data-reference]')),'bibliography_entries':len(bibkeys)}

def main():
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--aux',type=Path,required=True);p.add_argument('--pandoc',type=Path,required=True);p.add_argument('--katex',type=Path,required=True);a=p.parse_args()
    dest=ROOT/'D_Data/research'/SLUG;dest.mkdir(parents=True,exist_ok=True)
    receipt={'source_project':'Mathematical-Systems-Paper/revision-01','edition':'2026-11-28','files':{},'languages':{}}
    for lang in ['vi','en']:
        html,counts=convert(a.source,a.aux,a.pandoc,lang,a.katex)
        (dest/f'content-{lang}.html').write_text(html,encoding='utf-8');receipt['languages'][lang]=counts
        shutil.copy2(a.source/f'paper-{lang}.pdf',dest/f'paper-{lang}.pdf')
    with zipfile.ZipFile(dest/'source-and-verification.zip','w',zipfile.ZIP_DEFLATED) as z:
        for f in sorted(a.source.rglob('*')):
            if f.is_file() and f.suffix in {'.tex','.py','.lean','.json','.md','.log'}:
                relative=f.relative_to(a.source).as_posix();z.write(f,relative)
                receipt['files'][relative]=hashlib.sha256(f.read_bytes()).hexdigest()
    for f in dest.glob('*.pdf'):receipt['files'][f.name]=hashlib.sha256(f.read_bytes()).hexdigest()
    (dest/'import-receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(receipt['languages']))

if __name__=='__main__':main()
