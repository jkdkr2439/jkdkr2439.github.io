"""Explicit importer for the author's two November 2026 working papers.

The source PDFs/TeX remain unchanged. The web edition corrects bibliography
metadata only and adds clearly identified editorial figures/audit notes.
Run with --source (vortex-orbit) --staging (audited metadata/figures).
Pandoc and KaTeX are import-time dependencies, not deployment dependencies.
"""
import argparse
import hashlib
from html import escape
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import zipfile
from bs4 import BeautifulSoup

ROOT=Path(__file__).resolve().parents[2]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def group(s,start):
    """Read a balanced TeX brace group (captions include nested math)."""
    depth=0
    for i in range(start,len(s)):
        if s[i]=='{' and (i==0 or s[i-1]!='\\'):depth+=1
        elif s[i]=='}' and (i==0 or s[i-1]!='\\'):
            depth-=1
            if depth==0:return s[start+1:i],i+1
    raise ValueError('Unbalanced TeX group')
def command(s,name):
    m=re.search(r'\\'+name+r'\s*\{',s)
    return group(s,m.end()-1)[0] if m else ''
def texescape(s):
    return ''.join({'&':r'\&','%':r'\%','#':r'\#','_':r'\_','$':r'\$'}.get(c,c) for c in s)

def prepare(tex,refs,institution):
    keys=[r['key'] for r in refs];lookup={r['key']:r for r in refs}
    bibliography=r'\section*{References}\label{references}'+'\n'+r'\begin{enumerate}'+'\n'
    for r in refs:
        bibliography+=r'\item\hypertarget{bib-'+r['key']+r'}{} '+texescape(r['authors'])+'. '+r'\textit{'+texescape(r['title'])+'}. '+texescape(r['venue'])+'. '+r'\url{'+r['url']+'}.\n'
    bibliography+=r'\end{enumerate}'
    tex=re.sub(r'\\begin\{thebibliography\}.*?\\end\{thebibliography\}',lambda _:bibliography,tex,flags=re.S)
    def cite(m):
        mode=m[1];out=[]
        for key in m[2].split(','):
            key=key.strip();r=lookup[key];label=(r['label'] or f'[{keys.index(key)+1}]').replace('et al.','et al. ')
            if institution:
                label=re.sub(r'\(([^)]+)\)',r' (\1)',label)
            out.append(r'\hyperlink{bib-'+key+'}{'+texescape(label)+'}')
        return '; '.join(out)
    tex=re.sub(r'\\(citep|citet|cite)\{([^}]+)\}',cite,tex)
    tex=tex.replace(r'\tableofcontents','').replace(r'\maketitle','')
    tex=tex.replace(r'\begin{abstract}',r'\section*{Abstract}').replace(r'\end{abstract}','')
    # Y is the author's left-aligned X column; Pandoc cannot resolve it.
    tex=re.sub(r'(\\begin\{tabularx\}\{\\textwidth\}\{p\{[^}]+\})Y\}',r'\1X}',tex)
    # Repeated print-page headers should appear once in a continuous web table.
    tex=re.sub(r'(\\endfirsthead).*?\\endhead',r'\\endhead',tex,flags=re.S)
    part_count=0
    def part(m):
        nonlocal part_count
        part_count+=1
        return r'\section*{Part '+str(part_count)+': '+m[1]+'}'
    tex=re.sub(r'\\part\{([^}]+)\}',part,tex)
    # Pandoc has no TikZ or algorithmic renderer. Preserve both captions and
    # every algorithm step through explicit equivalents before conversion.
    if institution:
        count=0
        def figure(m):
            nonlocal count
            count+=1;name=['institutional-pathways','institutional-resilience'][count-1]
            caption=command(m[0],'caption');label=command(m[0],'label') or 'fig:resilience'
            return '\n'+r'\begin{figure}\includegraphics{figures/'+name+'.svg}'+r'\caption{'+caption+'}'+r'\label{'+label+'}'+r'\end{figure}'+'\n'
        tex=re.sub(r'\\begin\{figure\}.*?\\end\{figure\}',figure,tex,flags=re.S)
        assert count==2
        def algorithm(m):
            s=m[0];caption=command(s,'caption')
            s=re.sub(r'^.*?\\begin\{algorithmic\}\[1\]','',s,flags=re.S)
            s=s[:s.index(r'\end{algorithmic}')]
            s=re.sub(r'\\Require',r'\\item \\textbf{Input:}',s)
            s=re.sub(r'\\Ensure',r'\\item \\textbf{Output:}',s)
            s=re.sub(r'\\State',r'\\item',s)
            s=re.sub(r'\\Return',r'\\textbf{Return:}',s)
            s=re.sub(r'\\If\{([^}]+)\}',lambda q:r'\item\textbf{If} '+q[1]+r':\begin{enumerate}',s)
            s=re.sub(r'\\For\{([^}]+)\}',lambda q:r'\item\textbf{For} '+q[1]+r':\begin{enumerate}',s)
            s=s.replace(r'\EndIf',r'\end{enumerate}').replace(r'\EndFor',r'\end{enumerate}')
            return r'\subsection*{Algorithm 1: '+caption+'}\n'+r'\begin{enumerate}'+s+r'\end{enumerate}'
        tex=re.sub(r'\\begin\{algorithm\}.*?\\end\{algorithm\}',algorithm,tex,flags=re.S)
    else:
        tex=re.sub(r'\\includegraphics(?:\[[^]]*\])?\{(?:[^}]*[/\\])?(fig_[^}.]+)\.pdf\}',r'\\includegraphics{figures/\1.svg}',tex)
    return tex

def convert(source,refs,pandoc,katex,institution):
    original=source.read_text(encoding='utf-8')
    aux=source.with_suffix('.aux').read_text(encoding='utf-8')
    labels=dict(re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]*)\}',aux))
    tex=prepare(original,refs,institution)
    with tempfile.TemporaryDirectory(prefix='vortex-import-') as tmp:
        p=Path(tmp)/'main.tex';p.write_text(tex,encoding='utf-8')
        result=subprocess.run([str(pandoc),str(p),'-f','latex','-t','html5','--mathjax','--section-divs'],capture_output=True,encoding='utf-8',check=True)
    # Unknown LaTeX must be investigated, never silently discarded.
    if result.stderr.strip():print(result.stderr)
    soup=BeautifulSoup(result.stdout,'html.parser')
    expected_tables=len(re.findall(r'\\begin\{(?:tabularx|tabular|longtable)\}',original))
    if len(soup.find_all('table'))!=expected_tables:raise ValueError(f'Table mismatch: {len(soup.find_all("table"))}/{expected_tables}')
    numbers=re.findall(r'\\contentsline\s*\{section\}\{\\numberline\s*\{([^}]+)\}',aux)
    sec=0
    for section in soup.select('section.level1'):
        heading=section.find('h1',recursive=False)
        if heading and 'unnumbered' not in section.get('class',[]):
            heading.insert(0,numbers[sec]+'. ');sec+=1
    if sec!=len(numbers):raise ValueError(f'Section mismatch {sec}/{len(numbers)}')
    for el in soup.select('div[id]'):
        if el['id'] in labels:
            strong=el.find('strong')
            if strong:strong.string=re.sub(r'\d+(?:\.\d+)*',labels[el['id']],strong.get_text(),count=1)
    # Pandoc gives native HTML tables and their original captions.
    for i,fig in enumerate(soup.find_all('figure'),1):
        fig['class']=['publication-figure'];img=fig.find('img')
        caption=fig.find('figcaption')
        if img:
            img.attrs={k:v for k,v in img.attrs.items() if k not in ['style','width','height']}
            img['loading']='lazy';img['alt']=caption.get_text(' ',strip=True) if caption else 'Research figure'
            if not fig.get('id'):fig['id']=f'figure-{i}'
            link=soup.new_tag('a',href=img['src']);img.wrap(link)
            download=soup.new_tag('a',href=img['src'].replace('.svg','.pdf'));download['class']='figure-download';download.string='Open vector PDF ↗';fig.append(download)
        if caption:caption.insert(0,f'Figure {i}. ')
    for a in soup.select('a[data-reference]'):
        key=a['data-reference']
        if key not in labels:raise ValueError('Unknown reference '+key)
        a.string='('+labels[key]+')' if a.get('data-reference-type')=='eqref' else labels[key]
    maths=soup.select('.math');payload=[]
    for el in maths:
        raw=el.get_text();keys=re.findall(r'\\label\{([^}]+)\}',raw)
        for key in keys:
            anchor=soup.new_tag('span',id=key);anchor['class']='equation-anchor';el.insert_before(anchor)
        raw=re.sub(r'\\label\{[^}]+\}','',raw)
        # DeclareMathOperator is not expanded by all Pandoc versions.
        raw=raw.replace(r'\argmin',r'\operatorname*{arg\,min}').replace(r'\argmax',r'\operatorname*{arg\,max}')
        if len(keys)==1 and keys[0] in labels:raw=raw[:-2]+r'\tag{'+labels[keys[0]]+'}'+raw[-2:]
        payload.append({'tex':raw[2:-2],'display':'display' in el['class']})
    result=subprocess.run(['node',str(ROOT/'P_Process/tools/render_research_math.cjs'),str(katex)],input=json.dumps(payload),capture_output=True,encoding='utf-8')
    if result.returncode:
        Path('D:/Work/vortex-blog-publication/math-debug.json').write_text(json.dumps(payload),encoding='utf-8')
        raise ValueError(result.stderr)
    for el,html in zip(maths,json.loads(result.stdout)):
        el.clear();el.append(BeautifulSoup(html,'html.parser'))
    return soup,original,tex

def audit_html(refs,institution):
    note=('The proposed Institutional Viability Index is not an empirically validated predictor. The survival companion uses the manuscript\'s hypothetical annual hazards, not country data. Official data portals are candidate sources; no downloaded release is implied.' if institution else 'These figures reproduce the project\'s stored analysis outputs; this publication audit does not independently replicate every upstream measurement or establish the proposed condensate interpretation. The 12–17 eV interval remains conditional on the Newtonian-excess construction. The morphology/environment grouping is exploratory, not a blind causal test.')
    erratum='' if institution else '<p><strong>Vikhlinin et al. (2006):</strong> a <a href="https://doi.org/10.1088/0004-637X/799/1/113">2015 erratum</a> corrects the temperature-profile equation. The relevant <code>round11_census.py</code> pipeline reads published sample/mass tables; no use of that equation was found there. This is a scoped code check, not a complete reanalysis.</p>'
    rows=''.join('<tr><td><a href="#bib-'+r['key']+'">'+escape(r['key'])+'</a></td><td>'+escape(r['note'])+'</td><td><a href="'+escape(r.get('evidence_url',r['url']),quote=True)+'">Source record ↗</a></td></tr>' for r in refs)
    return '<section class="level1 editorial-audit" id="reference-audit"><h1>Publication and reference audit</h1><p class="eyebrow">EDITORIAL NOTE · 28 NOVEMBER 2026</p><p>The manuscript above is complete. Bibliography metadata and links have been corrected in this web edition. The downloadable PDF is the unchanged author manuscript and retains its original references. Source files and a change record are included in the archive.</p><p>'+note+'</p>'+erratum+'<p>All '+str(len(refs))+' bibliography entries were checked for identity and bibliographic metadata against publisher, DOI, author-archive or official institutional records. This does not certify that every claim is supported by its citation, and is not peer review.</p><p><a href="reference-audit.json">Machine-readable reference audit ↓</a> · <a href="reference-audit.md">Audit notes ↓</a></p><div class="table-scroll"><table><thead><tr><th>Reference</th><th>Check / change</th><th>Evidence</th></tr></thead><tbody>'+rows+'</tbody></table></div></section>'

def survival_companion():
    return '''<aside class="editorial-companion" id="survival-companion" data-survival>
<p class="eyebrow">EDITORIAL COMPANION · HYPOTHETICAL EXAMPLE</p><h3>Conditional risk accumulates over the horizon</h3>
<figure class="publication-figure"><a href="figures/institutional-survival.svg"><img src="figures/institutional-survival.svg" loading="lazy" alt="Survival at years one, two and three is 95%, 87.4%, and 76.912%, given conditional hazards of 5%, 8%, and 12%."/></a><figcaption>Companion figure. The manuscript’s worked example; these are assumed hazards, not estimates for an institution.</figcaption><a class="figure-download" href="figures/institutional-survival.pdf">Open vector PDF ↗</a></figure>
<p>Change the conditional annual hazards to inspect the arithmetic. Each hazard is conditional on survival up to that year. The displayed warning threshold is illustrative, not calibrated.</p>
<div class="survival-controls"><label>Year 1 (%) <input type="range" min="0" max="100" value="5" step="1" data-year="0"><output>5%</output></label><label>Year 2 (%) <input type="range" min="0" max="100" value="8" step="1" data-year="1"><output>8%</output></label><label>Year 3 (%) <input type="range" min="0" max="100" value="12" step="1" data-year="2"><output>12%</output></label></div>
<p class="survival-result" aria-live="polite">3-year survival: 76.912% · cumulative exit risk: 23.088%.</p><button type="button" data-reset-survival>Reset example</button><p class="survival-note">The static figure above preserves the original example; the controls update the figures in this result panel.</p></aside>'''

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--source',type=Path,required=True);ap.add_argument('--staging',type=Path,required=True);ap.add_argument('--pandoc',type=Path,required=True);ap.add_argument('--katex',type=Path,required=True);a=ap.parse_args()
    audited=json.loads((a.staging/'references-audited.json').read_text(encoding='utf-8'))
    for slug,institution in [('not-acceleration',False),('institutional-viability',True)]:
        source=a.source/'paper'/('satire_viability/main.tex' if institution else 'main.tex')
        refs=audited[slug];dest=ROOT/'D_Data/research'/slug;dest.mkdir(parents=True,exist_ok=True)
        soup,original,converted=convert(source,refs,a.pandoc,a.katex,institution)
        authored_counts={'words':len(soup.get_text(' ',strip=True).split()),'sections':len(soup.select('section.level1')),'math':len(soup.select('.math')),'tables':len(soup.find_all('table')),'figures':len(soup.find_all('figure')),'paragraphs':len(soup.find_all('p')),'bibliography_entries':len(refs)}
        if institution:
            anchor=next((h.parent for h in soup.select('section > h1') if 'Illustrative Mathematical Example' in h.get_text()),None)
            if not anchor:raise ValueError('Missing illustrative example section')
            anchor.append(BeautifulSoup(survival_companion(),'html.parser'))
        soup.append(BeautifulSoup(audit_html(refs,institution),'html.parser'))
        ids=[e['id'] for e in soup.select('[id]')]
        broken=[a['href'] for a in soup.select('a[href^="#"]') if a['href'][1:] not in ids]
        if broken:raise ValueError('Broken anchors '+str(broken))
        if len(ids)!=len(set(ids)):raise ValueError('Duplicate anchors')
        (dest/'content-en.html').write_text(str(soup),encoding='utf-8')
        shutil.copy2(source.with_suffix('.pdf'),dest/'paper-en.pdf')
        (dest/'reference-audit.json').write_text(json.dumps(refs,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        audit=BeautifulSoup(audit_html(refs,institution),'html.parser').get_text('\n',strip=True)
        (dest/'reference-audit.md').write_text('# Publication and reference audit\n\n'+audit+'\n',encoding='utf-8')
        figures=dest/'figures';figures.mkdir(exist_ok=True)
        prefix='institutional-' if institution else 'fig_'
        for p in (a.staging/'figs').glob(prefix+'*'):
            if p.suffix in ['.svg','.png','.pdf']:shutil.copy2(p,figures/p.name)
        receipt={'source_project':'vortex-orbit','edition':'2026-11-28','source_sha256':digest(source),'original_pdf_sha256':digest(source.with_suffix('.pdf')),'files':{'paper-en.pdf':digest(dest/'paper-en.pdf')},'languages':{'en':{'sections':len(soup.select('section.level1')),'math':len(soup.select('.math')),'paragraphs':len(soup.find_all('p'))}},'authored_content':authored_counts,'audit_scope':'Bibliography identity and metadata; selected erratum/code trace; no independent complete scientific replication. Original PDF unchanged.'}
        with zipfile.ZipFile(dest/'source-and-verification.zip','w',zipfile.ZIP_DEFLATED) as z:
            for p in [source,source.with_suffix('.pdf'),source.with_suffix('.aux')]:z.write(p,'original/'+p.name)
            z.writestr('web-import.tex',converted)
            z.write(dest/'reference-audit.json','reference-audit.json')
            z.write(dest/'reference-audit.md','reference-audit.md')
            z.write(Path(__file__),'tools/import_vortex_papers.py')
            z.write(ROOT/'P_Process/tools/render_research_math.cjs','tools/render_research_math.cjs')
            generator=a.staging/('render_institutions.py' if institution else 'render_astro.py')
            z.write(generator,'figures/'+generator.name)
            for p in figures.iterdir():z.write(p,'figures/'+p.name)
            if not institution:
                for p in (a.source/'scripts').glob('*.py'):z.write(p,'project/scripts/'+p.name)
                for p in (a.source/'results').glob('*'):
                    if p.suffix in ['.json','.npz','.txt']:z.write(p,'project/results/'+p.name)
                for p in (a.source/'data/lensing/rar').glob('*'):
                    if p.is_file():z.write(p,'project/data/lensing/rar/'+p.name)
                for rel in ['data/sparc/SPARC_Lelli2016c.mrt','paper/figs.py','paper/numbers.json','AUDIT.md','REPORT.md']:
                    p=a.source/rel
                    if p.is_file():z.write(p,'project/'+rel)
                z.writestr('README.txt','Original manuscript preserved. Web bibliography corrections are in reference-audit.json. Figure reproduction uses stored project results, not a full raw-data reanalysis. Edit ROOT and FIG in figures/render_astro.py to the extracted project and desired output folder. Python dependencies: numpy, scipy, matplotlib. Large raw upstream catalogues are not bundled.\n')
            else:z.writestr('README.txt','Original manuscript preserved. Web bibliography corrections are in reference-audit.json. The figure generator uses conceptual trajectories and the stated hypothetical hazards, not empirical institution data. Run figures/render_institutions.py with numpy and matplotlib installed.\n')
        receipt['asset_hashes']={p.relative_to(dest).as_posix():digest(p) for p in dest.rglob('*') if p.is_file() and p.name!='import-receipt.json'}
        (dest/'import-receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(slug,json.dumps(authored_counts),flush=True)

if __name__=='__main__':main()
