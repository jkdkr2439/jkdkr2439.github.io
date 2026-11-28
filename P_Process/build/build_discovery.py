"""Project published Writing and Research records into a cross-site discovery view."""
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import unicodedata

from P_Process.validation.site import front_matter

BASE = '/canvas/D_Display/platform/discovery'

class PlainText(HTMLParser):
    def __init__(self):
        super().__init__(); self.parts=[]; self.skip=0
    def handle_starttag(self, tag, attrs):
        if tag in {'script','style'}: self.skip+=1
    def handle_endtag(self, tag):
        if tag in {'script','style'}: self.skip=max(0,self.skip-1)
    def handle_data(self, value):
        if not self.skip: self.parts.append(value)

def plain(value):
    parser=PlainText(); parser.feed(value)
    return re.sub(r'\s+', ' ', ' '.join(parser.parts)).strip()

def search_terms(value):
    # The client uses AND terms, not phrase positions: keep every distinct word
    # while avoiding repeated paragraphs and duplicate bilingual vocabulary.
    value=unicodedata.normalize('NFD',value).lower().replace('đ','d')
    value=''.join(c for c in value if not unicodedata.combining(c))
    return ' '.join(dict.fromkeys(re.findall(r'\w+',value)))

def records(root, destination):
    result=[]
    books=json.loads((root/'D_Data/manifests/books.json').read_text(encoding='utf-8'))
    chapters={slug for book in books.values() for slug in book.get('chapters',[])}
    for source in sorted((root/'D_Data/content/posts').glob('*.md')):
        meta=front_matter(source); slug=re.sub(r'^\d{4}-\d{2}-\d{2}-','',source.stem)
        published=destination/'writing'/slug/'index.html'
        if meta.get('published') is False or not published.is_file(): continue
        english=root/'D_Data/content/english'/f'{slug}.md'
        text=plain(published.read_text(encoding='utf-8'))
        if english.is_file(): text+=' '+plain(english.read_text(encoding='utf-8').split('---',2)[-1])
        result.append(dict(url=f'/writing/{slug}/',title=str(meta['title']),title_en=str(meta.get('title_en',meta['title'])),date=str(meta.get('date',source.name[:10]))[:10],kind='article',latest=slug not in chapters,summary=str(meta.get('excerpt_text',meta.get('seo_description',''))),text=text))
    catalog=json.loads((root/'D_Data/research/catalog.json').read_text(encoding='utf-8'))
    for paper in catalog['papers']:
        slug=paper['slug']
        if not (destination/'papers'/slug/'index.html').is_file(): continue
        text=' '.join(plain(p.read_text(encoding='utf-8')) for p in (root/'D_Data/research'/slug).glob('content-*.html'))
        result.append(dict(url=f'/papers/{slug}/',title=paper['title']['vi'],title_en=paper['title']['en'],date=paper['date'],kind='paper',latest=True,summary=paper['description']['vi'],text=text))
    for item in result: item['text']=search_terms(item['text'])
    return sorted(result,key=lambda item:(item['date'],item['url']),reverse=True)

def card(item):
    kind='Nghiên cứu' if item['kind']=='paper' else 'Bài viết'
    return f'<li class="discovery-item" data-kind="{item["kind"]}" data-url="{escape(item["url"])}"><p class="discovery-meta"><time datetime="{escape(item["date"])}">{escape(item["date"])}</time> · {kind}</p><a href="{escape(item["url"])}" data-vi="{escape(item["title"],quote=True)}" data-en="{escape(item["title_en"],quote=True)}">{escape(item["title"])}</a></li>'

def search_form():
    return '<form class="discovery-form" role="search" action="/search/" method="get"><label for="site-query" data-vi="Tìm trong thư viện" data-en="Search the library">Tìm trong thư viện</label><div class="discovery-input"><input id="site-query" name="q" type="search" maxlength="160" placeholder="Tên bài, chủ đề, từ khóa…" autocomplete="off"><button type="submit" data-vi="Tìm" data-en="Search">Tìm</button></div></form>'

def build_discovery(root:Path,destination:Path):
    items=records(root,destination)
    latest=[item for item in items if item['latest']][:6]
    home='<section class="site-discovery" id="site-discovery">'+search_form()+'<div class="discovery-heading"><h2 data-vi="Bài viết mới nhất" data-en="Latest writing">Bài viết mới nhất</h2><a href="/search/" data-vi="Xem tất cả →" data-en="View all →">Xem tất cả →</a></div><ul class="discovery-latest">'+''.join(card(i) for i in latest)+'</ul></section>'
    index=destination/'index.html'
    index.write_text(index.read_text(encoding='utf-8').replace('<!-- SITE_DISCOVERY -->',home),encoding='utf-8')
    folder=destination/'search'; folder.mkdir(exist_ok=True)
    (folder/'index.json').write_text(json.dumps(items,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
    body=search_form()+'<div class="discovery-filters"><label for="search-kind">Loại nội dung / Type</label><select id="search-kind"><option value="all">Tất cả / All</option><option value="article">Bài viết / Articles</option><option value="paper">Nghiên cứu / Papers</option></select></div><p id="search-status" role="status" aria-live="polite">'+str(len(items))+' bài trong thư viện.</p><noscript><p>Bật JavaScript để lọc kết quả; toàn bộ danh sách vẫn đọc được bên dưới.</p></noscript><ul id="search-results">'+''.join(card(i) for i in items)+'</ul>'
    (folder/'index.html').write_text(f'''<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Tìm kiếm · Danh Nghĩa Hệ</title><meta name="description" content="Tìm bài viết và nghiên cứu của Kevin T.N bằng tiếng Việt và tiếng Anh."><link rel="canonical" href="https://jkdkr2439.github.io/search/"><meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'none'; form-action 'self'"><link rel="stylesheet" href="{BASE}/discovery.css"><link rel="icon" href="/favicon.svg"></head><body class="search-page"><header><a href="/">Danh · Nghĩa · Hệ</a><nav><a href="/writing/">Bài viết</a><a href="/papers/">Nghiên cứu</a></nav></header><main><h1>Tìm kiếm thư viện</h1><p class="search-intro">Bài viết, bản dịch và nghiên cứu. Tìm bằng tiếng Việt có dấu, không dấu hoặc tiếng Anh.</p>{body}</main><script type="module" src="{BASE}/search.mjs"></script></body></html>''',encoding='utf-8')
