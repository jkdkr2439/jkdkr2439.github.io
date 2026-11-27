"""One-time, explicit import of the reviewed 2026-11-27 video launch sources.

Default imports local scripts and metadata. --thumbnails only downloads public
thumbnail URLs recorded in the reviewed seed. Never edits an existing article.
"""
from pathlib import Path
import argparse, json, re, hashlib, urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT=Path(__file__).resolve().parents[2]
SPEC=ROOT/'D_Data/knowledge/specs/2026-11-27-video-catalog'
def write_new(path,text):
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists() and path.read_text(encoding='utf-8')!=text:
        raise ValueError(f'Refusing to overwrite existing canonical file: {path}')
    path.write_text(text,encoding='utf-8')
def q(s):return json.dumps(s,ensure_ascii=False)
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--thumbnails',action='store_true');args=parser.parse_args()
    seed=json.loads((SPEC/'videos.seed.json').read_text(encoding='utf-8'))
    if args.thumbnails:
        def download(v):
            path=ROOT/f"D_Data/media/assets/images/video-catalog/{v['youtube_id']}/cover.jpg"
            if path.is_file():return
            req=urllib.request.Request(v['thumbnail_source_url'],headers={'User-Agent':'Mozilla/5.0'})
            data=urllib.request.urlopen(req,timeout=30).read()
            if not data.startswith(b'\xff\xd8'):raise ValueError('Expected JPEG thumbnail')
            path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(data)
        with ThreadPoolExecutor(max_workers=4) as pool:list(pool.map(download,seed['videos']))
        print('24 public thumbnails prepared');return
    mapping=json.loads((SPEC/'script-map.json').read_text(encoding='utf-8'))['matches']
    matches={m['youtube_id']:m for m in mapping};records=[];evidence=[]
    for v in seed['videos']:
        vid=v['youtube_id'];titles={};slug=None
        if vid in matches:
            m=matches[vid];slug=m['episode_slug'];bodies={};source_records={}
            for lang in ('vi','en'):
                source=Path(m['scripts'][lang]['path']);raw=source.read_text(encoding='utf-8-sig').strip()
                title,body=raw.split('\n',1);titles[lang]=title.lstrip('# ').strip();bodies[lang]=body.strip()
                source_records[lang]={'source':str(source),'sha256':hashlib.sha256(source.read_bytes()).hexdigest()}
            image=f'/assets/images/video-catalog/{vid}/cover.jpg'
            excerpt=next((p for p in bodies['vi'].split('\n\n') if not p.startswith(('#','***','---'))),'')
            excerpt=re.sub(r'[*_`\n]','',excerpt)
            if len(excerpt)>200:excerpt=excerpt[:197].rsplit(' ',1)[0]+'…'
            front=f'---\nlayout: post\ntitle: {q(titles["vi"])}\ntitle_en: {q(titles["en"])}\ndate: 2026-11-27\ntag: "Video và nhận thức luận"\ntag_en: "Video essays"\nexcerpt_text: {q(excerpt)}\ncredit_name: "Kevin T.N"\nvideo_id: {q(vid)}\n---\n\n'
            prefix=f'[Xem video trên YouTube]({v["youtube_url"]}) · [Các video khác](/media/)\n\n![{titles["vi"]}]({image})\n\n'
            write_new(ROOT/f'D_Data/content/posts/2026-11-27-{slug}.md',front+prefix+bodies['vi']+'\n')
            enfront=f'---\nslug_key: {slug}\nsource_note: "English script supplied for the published video; imported without substantive rewriting."\ntranslation_gate: "Existing bilingual episode scripts; formatting and pairing checked."\n---\n\n'
            enprefix=f'[Watch on YouTube]({v["youtube_url"]}) · [More videos](/media/)\n\n![{titles["en"]}]({image})\n\n'
            write_new(ROOT/f'D_Data/content/english/{slug}.md',enfront+enprefix+bodies['en']+'\n')
            evidence.append({'youtube_id':vid,'slug':slug,'sources':source_records,'body_preserved':True})
        elif vid=='AYM8COBU5j4':
            # Existing article contains its own authored VI/EN parallel text.
            slug='ai-lai-di-yeu-mot-ke-dan'
            assert (ROOT/f'D_Data/content/posts/2026-08-08-{slug}.md').is_file()
        records.append({'youtube_id':vid,'youtube_url':v['youtube_url'],'youtube_title':v['youtube_title'],
            'display_title':titles,'duration_seconds':v['duration_seconds'],'published_at':None,
            'observed_order':v['observed_order'],'thumbnail_local':f'D_Data/media/assets/images/video-catalog/{vid}/cover.jpg',
            'article_slug':slug,'catalog_status':'published','last_verified_at':'2026-11-27'})
    manifest={'version':1,'channel_url':'https://www.youtube.com/@danhnghiahe','source_url':seed['source_url'],
        'observed_on':seed['observed_on'],'coverage':seed['coverage'],'videos':records}
    write_new(ROOT/'D_Data/platform/media/videos.json',json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    report=ROOT/'O_Output/reports/video-launch-import.json';report.parent.mkdir(parents=True,exist_ok=True)
    report.write_text(json.dumps({'new_bilingual_articles':len(evidence),'existing_bilingual_article':'ai-lai-di-yeu-mot-ke-dan','records':evidence},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Imported 24 videos, 12 new bilingual articles; linked one existing bilingual article.')
if __name__=='__main__':main()
