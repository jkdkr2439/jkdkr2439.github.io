"""Explicit import of the reviewed ISM release and Discovery working paper.

Preserve original manuscripts/PDFs. Adapt headings and renderer directives only.
Run this importer manually; the site builder consumes its audited snapshots.
"""
from pathlib import Path
import hashlib, html, importlib.util, json, re, shutil, subprocess, sys
from bs4 import BeautifulSoup

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from P_Process.validation.research import References

def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('--ism',type=Path,required=True)
    p.add_argument('--ism-archive',type=Path,required=True)
    p.add_argument('--discovery',type=Path,required=True)
    p.add_argument('--pandoc',required=True)
    a=p.parse_args()
    for slug,source,manuscript,pdf in [
        ('ipo-system-mapping',a.ism,'paper/manuscript.md','paper/ipo-system-mapping.pdf'),
        ('discovery-mechanisms',a.discovery,'If_You_Want_to_Compete_with_Discovery_Loop.md','output/pdf/If_You_Want_to_Compete_with_Discovery_Loop.pdf')]:
        target=ROOT/'D_Data/research'/slug;target.mkdir(parents=True,exist_ok=True)
        figures=target/'figures';figures.mkdir(exist_ok=True)
        text=(source/manuscript).read_text(encoding='utf-8')
        # Title, subtitle and author/date are supplied by the reading-page header.
        body=text[text.index('### Abstract'):]
        if slug=='ipo-system-mapping':
            body=re.sub(r'^### ', '# ',body,flags=re.M)
            for f in (source/'paper/figures').glob('*.svg'):shutil.copy2(f,figures/f.name)
            shutil.copy2(a.ism_archive,target/'source-and-verification.zip')
        else:
            body=body.replace('### Abstract','# Abstract',1)
            body=re.sub(r'^## ', '# ',body,flags=re.M)
            body=re.sub(r'^### ', '## ',body,flags=re.M)
            body=body.replace('<!-- page -->','')
            body=re.sub(r'^:::equation (.+)$',lambda m:'<div class="math display"><code>'+html.escape(m[1])+'</code></div>',body,flags=re.M)
            spec=importlib.util.spec_from_file_location('discovery_paper',source/'build_paper.py')
            module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            from reportlab.graphics import renderSVG
            data=json.loads((source/'mechanism_checks.json').read_text(encoding='utf-8'))
            for name,drawing in [('loop',module.loop()),('selection',module.selection(data))]:
                svg=renderSVG.drawToString(drawing).replace('Sans-Bold','Arial').replace('Sans','Arial')
                (figures/f'{name}.svg').write_text(svg,encoding='utf-8')
                alt={'loop':'Represent, combine, screen, test, observe, and revise.','selection':'Initial expected information per cost unit: e0 = 0; e1 = 0.5; e2 = 0.5.'}[name]
                body=body.replace('<!-- figure: '+name+' -->',f'![{alt}](figures/{name}.svg)')
            subprocess.run(['git','archive','--format=zip','--output='+str(target/'source-and-verification.zip'),'HEAD'],cwd=source,check=True)
            shutil.copy2(source/'mechanism_checks.json',target/'mechanism_checks.json')
        rendered=subprocess.run([a.pandoc,'--from=gfm','--to=html5','--section-divs','--wrap=none'],input=body,text=True,encoding='utf-8',capture_output=True,check=True).stdout
        soup=BeautifulSoup(rendered,'html.parser')
        for image in soup.select('img'):
            image['id']='fig-'+Path(image['src']).stem
            figure=soup.new_tag('figure');figure['class']='publication-figure'
            parent=image.parent
            if parent.name=='p' and len(parent.contents)==1:parent.replace_with(figure);figure.append(image)
            else:image.wrap(figure)
            link=soup.new_tag('a',href=image['src']);link['class']='figure-download';link.string='Open original figure ↗';figure.append(link)
        for table in soup.select('table'):
            wrapper=soup.new_tag('div');wrapper['class']='table-scroll';table.wrap(wrapper)
        # Check every non-directive source prose paragraph survived conversion.
        original_blocks=re.split(r'\n\s*\n',body)
        plain=soup.get_text(' ',strip=True)
        checked=0
        for block in original_blocks:
            if block.startswith(('#','|','```','<','!')):continue
            clean=re.sub(r'[*`]', '',block)
            clean=' '.join(clean.split())
            if clean and 'https://' not in clean:
                assert re.sub(r'\s+','',clean) in re.sub(r'\s+','',plain),(slug,clean[:100]);checked+=1
        resources=f'<aside class="paper-release"><p><a href="https://github.com/jkdkr2439/{slug}">Public GitHub repository ↗</a> · <a href="manuscript.md" download>Original Markdown ↓</a></p></aside>'
        (target/'content-en.html').write_text((resources+str(soup)).rstrip()+'\n',encoding='utf-8')
        shutil.copy2(source/manuscript,target/'manuscript.md')
        shutil.copy2(source/pdf,target/'paper-en.pdf')
        parsed=References();parsed.feed((target/'content-en.html').read_text(encoding='utf-8'))
        receipt={'source_project':slug,'edition':'2026-12-05','source_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=source,text=True).strip(),'import_notes':'Original PDF and manuscript preserved. Heading levels adapted; Discovery renderer directives converted to visible equations and its original vector figures. No translation or new research claims added.','prose_blocks_checked':checked,'languages':{'en':{k:getattr(parsed,k) for k in ['math','sections','paragraphs']}},'files':{'paper-en.pdf':digest(target/'paper-en.pdf'),'manuscript.md':digest(target/'manuscript.md')},'asset_hashes':{f.relative_to(target).as_posix():digest(f) for f in target.rglob('*') if f.is_file() and f.name!='import-receipt.json'}}
        (target/'import-receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(slug,receipt['languages'], 'prose blocks:',checked)

if __name__=='__main__':main()
