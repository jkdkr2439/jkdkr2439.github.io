"""Build a crawlable Media catalog from canonical records; no network at build time."""
from html import escape
import json
from pathlib import Path
from P_Process.validation.video_catalog import validate_video_catalog

def bilingual(vi,en,tag='span',extra=''):
    return f'<{tag} data-vi="{escape(vi,quote=True)}" data-en="{escape(en,quote=True)}" {extra}>{escape(vi)}</{tag}>'

def build_media(root:Path,destination:Path):
    failures=validate_video_catalog(root)
    if failures:raise ValueError('; '.join(failures))
    data=json.loads((root/'D_Data/platform/media/videos.json').read_text(encoding='utf-8'))
    social=json.loads((root/'D_Data/platform/connect/links.json').read_text(encoding='utf-8'))
    icons=[]
    for link in social['links']:
        vi,en=link['label']['vi'],link['label']['en']
        icons.append(f'<a class="connect-link" href="{escape(link["url"])}" target="_blank" rel="noopener noreferrer" aria-label="{escape(vi)}" title="{escape(vi)}" data-label-vi="{escape(vi)}" data-label-en="{escape(en)}"><img src="/canvas/D_Display/platform/connect/icons/{link["id"]}.svg" width="22" height="22" alt=""></a>')
    cards=[]
    videos=sorted((v for v in data['videos'] if v['catalog_status']=='published'),key=lambda v:v['observed_order'])
    for v in videos:
        title=v['youtube_title'];vi=v.get('display_title',{}).get('vi') or title;en=v.get('display_title',{}).get('en') or title
        url=escape(v['youtube_url']);s=v['duration_seconds'];duration=''
        if s is not None:
            label=f'{s//3600}:{s%3600//60:02}:{s%60:02}' if s>=3600 else f'{s//60}:{s%60:02}'
            duration=f'<span class="duration">{label}</span>'
        reading=''
        if v.get('article_slug'):
            reading=bilingual('Đọc bài · VI / EN','Read essay · VI / EN','a',f'class="read-link" href="/writing/{v["article_slug"]}/"')
        cards.append(f'''<article class="video-card" data-video-id="{v['youtube_id']}" data-search="{escape(' '.join([title,vi,en]),quote=True)}">
<a class="thumbnail" href="{url}" target="_blank" rel="noopener noreferrer" aria-label="{escape(title,quote=True)}"><img src="/canvas/{escape(v['thumbnail_local'])}" alt="" width="720" height="405" loading="lazy" decoding="async">{duration}</a>
<h2>{bilingual(vi,en,'a',f'href="{url}" target="_blank" rel="noopener noreferrer"')}</h2>
<div class="video-actions">{bilingual('Xem trên YouTube ↗','Watch on YouTube ↗','a',f'class="watch-link" href="{url}" target="_blank" rel="noopener noreferrer"')}{reading}</div></article>''')
    template=(root/'D_Display/platform/media/catalog.html').read_text(encoding='utf-8')
    html=template.replace('<!-- SOCIAL_LINKS -->',''.join(icons)).replace('<!-- VIDEO_CARDS -->','\n'.join(cards)).replace('<!-- VIDEO_COUNT -->',str(len(videos)))
    page=destination/'media/index.html';page.parent.mkdir(parents=True,exist_ok=True);page.write_text(html,encoding='utf-8')
    (page.parent/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://jkdkr2439.github.io/media/</loc></url></urlset>',encoding='utf-8')
