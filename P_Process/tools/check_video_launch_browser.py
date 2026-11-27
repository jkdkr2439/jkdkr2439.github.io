"""Visual and interaction checks against a locally built artifact."""
import functools,json,threading
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[2]
SITE=Path('D:/Work/blog-video-catalog-preview')
OUT=ROOT/'O_Output/reports/video-catalog-browser';OUT.mkdir(parents=True,exist_ok=True)
class Handler(SimpleHTTPRequestHandler):
    def log_message(self,*args):pass
    def copyfile(self,source,outputfile):
        try:super().copyfile(source,outputfile)
        except (ConnectionAbortedError,ConnectionResetError,BrokenPipeError):pass
server=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(SITE)))
threading.Thread(target=server.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}'
errors=[];checks=[]
with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome')
    page=browser.new_page(viewport={'width':1440,'height':1000})
    page.on('pageerror',lambda error:errors.append(str(error)))
    page.goto(base);page.wait_for_selector('.destination[data-module-id="media"]')
    assert page.locator('.destination').count()==3
    assert page.locator('header .connect-link').count()==3
    assert page.locator('.site-banner .connect-link').count()==3
    assert page.locator('.site-banner').bounding_box()['y']<50
    assert page.locator('.connect-link img').first.bounding_box()['width']>=32
    assert page.locator('main .connect-frame').count()==0
    page.screenshot(path=str(OUT/'home-desktop.png'),full_page=True)
    page.locator('.destination[data-module-id="media"]').click();page.wait_for_selector('.video-card')
    assert page.locator('.video-card').count()==24
    assert page.locator('.read-link').count()==13
    page.screenshot(path=str(OUT/'catalog-desktop.png'))
    page.locator('#video-search').fill('phat giao')
    assert page.locator('.video-card:visible').count()==1
    page.locator('[data-language="en"]').click()
    assert page.locator('h1').inner_text()=='Videos'
    assert page.locator('.video-card:visible').count()==1
    page.locator('#video-search').fill('zzzz-no-result');assert page.locator('#empty').is_visible()
    page.locator('#clear-search').click();assert page.locator('.video-card:visible').count()==24
    page.screenshot(path=str(OUT/'catalog-english.png'))
    page.locator('[data-language="vi"]').click()
    page.locator('.video-card[data-video-id="vOKmKu-snh8"] .read-link').click();page.wait_for_selector('#essay-en')
    assert len(page.locator('#essay-vi').inner_text())>5000
    assert len(page.locator('#essay-en').inner_text())>5000
    page.screenshot(path=str(OUT/'essay-desktop.png'))
    for width in (360,390,1920):
        page.set_viewport_size({'width':width,'height':900})
        for route,label in [('/','home'),('/media/','catalog'),('/writing/llm-quan-nuoc/','essay')]:
            page.goto(base+route)
            if label=='home':page.wait_for_selector('.destination[data-module-id="media"]')
            elif label=='catalog':page.wait_for_selector('.video-card')
            else:page.wait_for_selector('#essay-en')
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),(width,route,'horizontal overflow')
            checks.append({'width':width,'route':route,'no_horizontal_overflow':True})
            page.screenshot(path=str(OUT/f'{label}-{width}.png'))
    nojs=browser.new_context(java_script_enabled=False,viewport={'width':390,'height':900})
    fallback=nojs.new_page();fallback.goto(base+'/media/')
    assert fallback.locator('.video-card').count()==24
    assert fallback.locator('.read-link').count()==13
    fallback.goto(base+'/writing/llm-quan-nuoc/');assert fallback.locator('#essay-en').count()==1
    # All desktop blocks share a start and height, including late sections.
    page.set_viewport_size({'width':1440,'height':1000})
    data=json.loads((ROOT/'D_Data/platform/media/videos.json').read_text(encoding='utf-8'))
    for video in data['videos']:
        if not video['article_slug']:continue
        response=page.goto(base+f'/writing/{video["article_slug"]}/')
        assert response.status==200
        if video['youtube_id']!='AYM8COBU5j4':
            assert len(page.locator('#essay-en').inner_text())>1000
            assert len(page.locator('#essay-vi').inner_text())>1000
            await_fonts = page.evaluate('document.fonts.ready.then(() => true)')
            mismatch=page.evaluate('''() => {
              const a=[...document.querySelectorAll('#essay-vi .article-body > *')];
              const b=[...document.querySelectorAll('#essay-en .article-body > *')];
              if(a.length!==b.length)return ['count'];
              return a.flatMap((node,i)=>{
                const x=node.getBoundingClientRect(),y=b[i].getBoundingClientRect();
                return Math.abs(x.top-y.top)>1 || Math.abs(x.height-y.height)>1 ? [i] : [];
              });
            }''')
            assert not mismatch,(video['article_slug'],mismatch)
        else:assert page.locator('.parallel-en').count()>0
    page.goto(base+'/writing/zero-sum-khong-thoi-gian/')
    page.locator('#essay-vi h2',has_text='12.').scroll_into_view_if_needed()
    page.evaluate("window.scrollTo(0,document.querySelectorAll('#essay-vi .article-body h2')[11].getBoundingClientRect().top+scrollY-90)")
    page.screenshot(path=str(OUT/'zero-sum-aligned-section-12.png'))
    fallback.goto(base+'/writing/zero-sum-khong-thoi-gian/')
    fallback.set_viewport_size({'width':1440,'height':1000})
    a=fallback.locator('#essay-vi h2',has_text='12.').bounding_box()
    b=fallback.locator('#essay-en h2',has_text='12.').bounding_box()
    assert abs(a['y']-b['y'])<1
    browser.close()
server.shutdown()
assert not errors,errors
(OUT/'checks.json').write_text(json.dumps({'status':'passed','catalog_videos':24,'article_links':13,'new_bilingual_articles':12,'no_javascript_catalog':True,'page_errors':errors,'viewports':checks},indent=2),encoding='utf-8')
print('Browser checks passed; screenshots:',OUT)
