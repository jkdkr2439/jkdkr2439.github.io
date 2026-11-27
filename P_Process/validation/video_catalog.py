"""Fail closed on broken catalog identities, media or bilingual article links."""
import json,re
from pathlib import Path

def validate_video_catalog(root:Path)->list[str]:
    errors=[]
    try:data=json.loads((root/'D_Data/platform/media/videos.json').read_text(encoding='utf-8'))
    except (OSError,ValueError):return ['video catalog is missing or invalid']
    if data.get('version')!=1 or not isinstance(data.get('videos'),list):return ['invalid video catalog version/list']
    ids=set();orders=set()
    for v in data['videos']:
        vid=v.get('youtube_id','')
        if not re.fullmatch(r'[A-Za-z0-9_-]{11}',vid) or vid in ids:errors.append(f'{vid}: invalid or duplicate video id')
        ids.add(vid)
        if v.get('youtube_url')!=f'https://www.youtube.com/watch?v={vid}':errors.append(f'{vid}: URL mismatch')
        if not isinstance(v.get('youtube_title'),str) or not v['youtube_title'].strip():errors.append(f'{vid}: missing title')
        order=v.get('observed_order')
        if type(order) is not int or order<1 or order in orders:errors.append(f'{vid}: invalid order')
        orders.add(order)
        duration=v.get('duration_seconds')
        if duration is not None and (type(duration) is not int or duration<=0):errors.append(f'{vid}: invalid duration')
        if v.get('catalog_status') not in ['published','hidden','unavailable']:errors.append(f'{vid}: invalid status')
        thumb=v.get('thumbnail_local','')
        if not re.fullmatch(r'D_Data/media/assets/images/video-catalog/[A-Za-z0-9_-]{11}/cover\.jpg',thumb) or not (root/thumb).is_file():errors.append(f'{vid}: missing or invalid thumbnail')
        slug=v.get('article_slug')
        if slug:
            if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',slug):errors.append(f'{vid}: invalid article slug');continue
            posts=list((root/'D_Data/content/posts').glob(f'????-??-??-{slug}.md'))
            if len(posts)!=1:errors.append(f'{vid}: article target must resolve once');continue
            source=posts[0].read_text(encoding='utf-8')
            en=root/f'D_Data/content/english/{slug}.md'
            if not en.is_file() and 'parallel-en' not in source:errors.append(f'{vid}: missing English article')
            if en.is_file() and f'slug_key: {slug}' not in en.read_text(encoding='utf-8'):errors.append(f'{vid}: wrong translation pairing')
    return errors
