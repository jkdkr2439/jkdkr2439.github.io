"""Compose complete bilingual research pages from local, audited snapshots."""
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path
import shutil

BASE='/canvas/D_Display/platform/papers'

class Headings(HTMLParser):
    def __init__(self):
        super().__init__();self.current=None;self.heading=False;self.items=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='section' and 'level1' in a.get('class',''):self.current=a.get('id')
        if tag=='h1' and self.current:self.heading=True;self.items.append([self.current,''])
    def handle_data(self,data):
        if self.heading:self.items[-1][1]+=data
    def handle_endtag(self,tag):
        if tag=='h1':self.heading=False

def shell(title,body,lang,url):
    return f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)} | Danh Nghĩa Hệ</title><meta name="description" content="{escape(title)} — Kevin T.N. · Complete research manuscripts, figures and source downloads.">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'none'; form-action 'none'">
<link rel="canonical" href="https://jkdkr2439.github.io{url}"><link rel="icon" href="/favicon.svg"><link rel="stylesheet" href="{BASE}/fonts.css"><link rel="stylesheet" href="{BASE}/paper.css"><link rel="stylesheet" href="{BASE}/vendor/katex.min.css">
<meta property="og:title" content="{escape(title)}"><meta property="og:type" content="article"><meta property="og:url" content="https://jkdkr2439.github.io{url}">
</head><body><a class="skip" href="#main">{'Tới nội dung' if lang=='vi' else 'Skip to content'}</a>{body}<script type="module" src="{BASE}/paper.mjs"></script></body></html>'''

def build_papers(root:Path,destination:Path):
    data=json.loads((root/'D_Data/research/catalog.json').read_text(encoding='utf-8'))
    mount=destination/'papers';mount.mkdir(parents=True,exist_ok=True);cards=[];urls=['/papers/']
    for index,paper in enumerate(data['papers'],1):
        slug=paper['slug'];source=root/'D_Data/research'/slug;folder=mount/slug;folder.mkdir(parents=True,exist_ok=True)
        languages=paper.get('languages',['vi','en']);default=paper.get('default_language','vi')
        for filename in [*(f'paper-{lang}.pdf' for lang in languages),'source-and-verification.zip','import-receipt.json',*paper.get('downloads',[])]:
            shutil.copy2(source/filename,folder/filename)
        if (source/'figures').is_dir():shutil.copytree(source/'figures',folder/'figures',dirs_exist_ok=True)
        for lang in languages:
            vi=lang=='vi';filename='index.html' if lang==default else f'{lang}.html';url=f'/papers/{slug}/'+('' if lang==default else filename);urls.append(url)
            content=(source/f'content-{lang}.html').read_text(encoding='utf-8')
            parser=Headings();parser.feed(content)
            toc=''.join(f'<a href="#{escape(key)}">{escape(text)}</a>' for key,text in parser.items)
            nav=f'''<header class="topbar"><a class="brand" href="/">Danh · Nghĩa · Hệ</a><nav><a href="/papers/">{'Nghiên cứu' if vi else 'Research'}</a><a class="locale" href="./" lang="vi" {'aria-current="page"' if vi else ''}>VI</a><a class="locale" href="en.html" lang="en" {'' if vi else 'aria-current="page"'}>EN</a></nav></header>'''
            controls=f'''<div class="reader-tools"><details class="toc"><summary>{'Mục lục · Toàn văn' if vi else 'Contents · Full text'}</summary><nav>{toc}</nav></details><a href="paper-{lang}.pdf" download>PDF ↗</a><a href="source-and-verification.zip">{'Mã nguồn & kiểm chứng' if vi else 'Source & verification'} ↓</a><label class="placement">{'Đồ thị' if vi else 'Figures'} <select id="placement"><option value="side">{'Bên phải' if vi else 'Alongside'}</option><option value="below">{'Dưới đoạn' if vi else 'Below text'}</option></select></label></div>'''
            intro=f'''<main id="main" class="paper-shell"><div class="paper-intro"><p class="eyebrow">{'NGHIÊN CỨU · TOÀN VĂN' if vi else 'RESEARCH · FULL TEXT'}</p><h1>{escape(paper['title'][lang])}</h1><p class="subtitle">{escape(paper['subtitle'][lang])}</p><p class="byline">Kevin T.N. · {'Nhà nhận thức luận' if vi else 'Epistemologist'} · 28.11.2026 · {'Ấn bản' if vi else 'Edition'} 1.0</p><p>{escape(paper['description'][lang])}</p><nav class="experiment-links">'''+''.join(f'<a href="#lab-{key}">{label}</a>' for key,label in ( [('parity','Can thiệp'),('decision','Một bit'),('conflict','Xung đột'),('timing','Truyền tin'),('robust','Độ bền'),('age','Tuổi dữ liệu')] if vi else [('parity','Intervention'),('decision','One bit'),('conflict','Conflicts'),('timing','Transmission'),('robust','Robustness'),('age','Data age')]))+'</nav></div>'
            if paper.get('format')=='working-paper':
                locale_links=''.join(
                    f'<a class="locale" href="{"./" if code==default else code+".html"}" lang="{code}"'
                    + (' aria-current="page"' if code==lang else '') + f'>{code.upper()}</a>'
                    for code in languages
                ) if len(languages)>1 else '<span>English manuscript</span>'
                nav=f'<header class="topbar"><a class="brand" href="/">Danh · Nghĩa · Hệ</a><nav><a href="/papers/">{"Nghiên cứu" if vi else "Research"}</a>{locale_links}</nav></header>'
                pdf_label=('PDF tiếng Việt' if vi else 'Original PDF')
                audit_link=('<a href="#reference-audit">'+('Kiểm tra tài liệu tham khảo' if vi else 'Reference audit')+'</a>') if any(key=='reference-audit' for key,_ in parser.items) else ''
                controls=f'<div class="reader-tools"><details class="toc"><summary>{"Mục lục · Toàn văn" if vi else "Contents · Full text"}</summary><nav>{toc}</nav></details><a href="paper-{lang}.pdf" download>{pdf_label} ↗</a><a href="source-and-verification.zip">{"Bản thảo & hồ sơ" if vi else "Source archive"} ↓</a>{audit_link}</div>'
                links=''.join(f'<a href="#{escape(x["id"])}">{escape(x["label"])}</a>' for x in paper.get('figure_links',[]))
                status=paper['status'][lang] if isinstance(paper['status'],dict) else paper['status']
                intro=f'<main id="main" class="paper-shell"><div class="paper-intro"><p class="eyebrow">{"BẢN THẢO NGHIÊN CỨU · TOÀN VĂN" if vi else "WORKING PAPER · FULL TEXT"}</p><h1>{escape(paper["title"][lang])}</h1><p class="subtitle">{escape(paper["subtitle"][lang])}</p><p class="byline">{escape(paper["author"])} · {escape(paper["date"])} · {"Ấn bản web" if vi else "Web edition"} {escape(paper["edition"])}</p><p>{escape(paper["description"][lang])}</p><p class="publication-status">{escape(status)}</p><nav class="experiment-links">{links}</nav></div>'
            citation=f"{paper['author']} ({paper['date'][:4]}). {paper['title'][lang]}. Danh Nghĩa Hệ, {paper['publication_id']}, v{paper['edition']}. https://jkdkr2439.github.io{url}"
            (folder/f'citation-{lang}.txt').write_text(citation+'\n',encoding='utf-8')
            release=f'''<aside class="paper-release"><p>{'Mã bài' if vi else 'Publication ID'}: <strong>{escape(paper['publication_id'])}</strong> · {'Phiên bản' if vi else 'Version'} {escape(paper['edition'])} · {'Tự xuất bản' if vi else 'Independent publication'}</p><details><summary>{'Trích dẫn bài này' if vi else 'Cite this work'}</summary><p>{escape(citation)}</p><a href="citation-{lang}.txt" download>{'Tải trích dẫn' if vi else 'Download citation'} (.txt)</a></details></aside>'''
            body=nav+controls+intro+release+f'<article class="manuscript">{content}</article></main><footer class="paper-footer">Kevin T.N. · <a href="/papers/">'+('Các công trình' if vi else 'Research catalog')+'</a></footer>'
            (folder/filename).write_text(shell(paper['title'][lang],body,lang,url),encoding='utf-8')
        cardnav=''.join(f'<a href="{slug}/'+('' if lang==default else f'{lang}.html')+f'">'+('Đọc tiếng Việt →' if lang=='vi' else 'Read in English →')+'</a>'+f'<a href="{slug}/paper-{lang}.pdf">PDF {lang.upper()}</a>' for lang in languages)
        cards.append(f'''<article class="paper-card"><p class="eyebrow">{escape(paper['publication_id'])} / {escape(paper['date'])} / {escape(paper['edition'])}</p><h2><a href="{slug}/">{escape(paper['title']['vi'])}</a></h2><p class="english-title">{escape(paper['title']['en'])}</p><p>{escape(paper['description']['vi'])}</p><nav>{cardnav}</nav></article>''')
    catalog='<header class="topbar"><a class="brand" href="/">Danh · Nghĩa · Hệ</a><a href="/media/">Video →</a></header><main id="main" class="catalog"><p class="eyebrow">KEVIN T.N. / RESEARCH</p><h1>Nghiên cứu</h1><p class="subtitle">Công trình, chứng minh và các mô hình để tự khám phá.</p>'+''.join(cards)+'</main>'
    (mount/'index.html').write_text(shell('Nghiên cứu · Research',catalog,'vi','/papers/'),encoding='utf-8')
    (mount/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>https://jkdkr2439.github.io'+url+'</loc></url>' for url in urls)+'</urlset>',encoding='utf-8')
