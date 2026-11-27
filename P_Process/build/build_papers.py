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
<title>{escape(title)} | Danh Nghĩa Hệ</title><meta name="description" content="{escape(title)} — Kevin T.N. · Full text, proofs, and interactive companions.">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'none'; form-action 'none'">
<link rel="canonical" href="https://jkdkr2439.github.io{url}"><link rel="icon" href="/favicon.svg"><link rel="stylesheet" href="{BASE}/fonts.css"><link rel="stylesheet" href="{BASE}/paper.css"><link rel="stylesheet" href="{BASE}/vendor/katex.min.css">
<meta property="og:title" content="{escape(title)}"><meta property="og:type" content="article"><meta property="og:url" content="https://jkdkr2439.github.io{url}">
</head><body><a class="skip" href="#main">{'Tới nội dung' if lang=='vi' else 'Skip to content'}</a>{body}<script type="module" src="{BASE}/paper.mjs"></script></body></html>'''

def build_papers(root:Path,destination:Path):
    data=json.loads((root/'D_Data/research/catalog.json').read_text(encoding='utf-8'))
    mount=destination/'papers';mount.mkdir(parents=True,exist_ok=True);cards=[];urls=['/papers/']
    for paper in data['papers']:
        slug=paper['slug'];source=root/'D_Data/research'/slug;folder=mount/slug;folder.mkdir(parents=True,exist_ok=True)
        for filename in ['paper-vi.pdf','paper-en.pdf','source-and-verification.zip','import-receipt.json']:
            shutil.copy2(source/filename,folder/filename)
        for lang in ['vi','en']:
            vi=lang=='vi';filename='index.html' if vi else 'en.html';url=f'/papers/{slug}/'+('' if vi else filename);urls.append(url)
            content=(source/f'content-{lang}.html').read_text(encoding='utf-8')
            parser=Headings();parser.feed(content)
            toc=''.join(f'<a href="#{escape(key)}">{escape(text)}</a>' for key,text in parser.items)
            nav=f'''<header class="topbar"><a class="brand" href="/">Danh · Nghĩa · Hệ</a><nav><a href="/papers/">{'Nghiên cứu' if vi else 'Research'}</a><a class="locale" href="./" lang="vi" {'aria-current="page"' if vi else ''}>VI</a><a class="locale" href="en.html" lang="en" {'' if vi else 'aria-current="page"'}>EN</a></nav></header>'''
            controls=f'''<div class="reader-tools"><details class="toc"><summary>{'Mục lục · Toàn văn' if vi else 'Contents · Full text'}</summary><nav>{toc}</nav></details><a href="paper-{lang}.pdf">PDF ↗</a><a href="source-and-verification.zip">{'Mã nguồn & kiểm chứng' if vi else 'Source & verification'} ↓</a><label class="placement">{'Đồ thị' if vi else 'Figures'} <select id="placement"><option value="side">{'Bên phải' if vi else 'Alongside'}</option><option value="below">{'Dưới đoạn' if vi else 'Below text'}</option></select></label></div>'''
            intro=f'''<main id="main" class="paper-shell"><div class="paper-intro"><p class="eyebrow">{'NGHIÊN CỨU · TOÀN VĂN' if vi else 'RESEARCH · FULL TEXT'}</p><h1>{escape(paper['title'][lang])}</h1><p class="subtitle">{escape(paper['subtitle'][lang])}</p><p class="byline">Kevin T.N. · {'Nhà nhận thức luận' if vi else 'Epistemologist'} · 28.11.2026 · {'Ấn bản' if vi else 'Edition'} 1.0</p><p>{escape(paper['description'][lang])}</p><nav class="experiment-links">'''+''.join(f'<a href="#lab-{key}">{label}</a>' for key,label in ( [('parity','Can thiệp'),('decision','Một bit'),('conflict','Xung đột'),('timing','Truyền tin'),('robust','Độ bền'),('age','Tuổi dữ liệu')] if vi else [('parity','Intervention'),('decision','One bit'),('conflict','Conflicts'),('timing','Transmission'),('robust','Robustness'),('age','Data age')]))+'</nav></div>'
            body=nav+controls+intro+f'<article class="manuscript">{content}</article></main><footer class="paper-footer">Kevin T.N. · <a href="/papers/">'+('Các công trình' if vi else 'Research catalog')+'</a></footer>'
            (folder/filename).write_text(shell(paper['title'][lang],body,lang,url),encoding='utf-8')
        cards.append(f'''<article class="paper-card"><p class="eyebrow">01 / 28.11.2026 / 1.0</p><h2><a href="{slug}/">{escape(paper['title']['vi'])}</a></h2><p class="english-title">{escape(paper['title']['en'])}</p><p>{escape(paper['description']['vi'])}</p><nav><a href="{slug}/">Đọc tiếng Việt →</a><a href="{slug}/en.html">Read in English →</a><a href="{slug}/paper-vi.pdf">PDF Việt</a><a href="{slug}/paper-en.pdf">English PDF</a></nav></article>''')
    catalog='<header class="topbar"><a class="brand" href="/">Danh · Nghĩa · Hệ</a><a href="/media/">Video →</a></header><main id="main" class="catalog"><p class="eyebrow">KEVIN T.N. / RESEARCH</p><h1>Nghiên cứu</h1><p class="subtitle">Công trình, chứng minh và các mô hình để tự khám phá.</p>'+''.join(cards)+'</main>'
    (mount/'index.html').write_text(shell('Nghiên cứu · Research',catalog,'vi','/papers/'),encoding='utf-8')
    (mount/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>https://jkdkr2439.github.io'+url+'</loc></url>' for url in urls)+'</urlset>',encoding='utf-8')
