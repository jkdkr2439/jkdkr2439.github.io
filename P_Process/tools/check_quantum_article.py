"""Check the composed reading edition, including math, bilingual rows and published-video link."""
import argparse
import functools
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import json
from pathlib import Path
import threading
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]

class Handler(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
    def copyfile(self,source,outputfile):
        try: super().copyfile(source,outputfile)
        except (ConnectionAbortedError,ConnectionResetError,BrokenPipeError): pass

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--site',type=Path,required=True)
    args=parser.parse_args()
    out=ROOT/'O_Output/reports/quantum-article-browser'
    out.mkdir(parents=True,exist_ok=True)
    server=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(args.site)))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    base=f'http://127.0.0.1:{server.server_port}'
    path='/writing/hieu-lam-can-ban-luong-tu/'
    errors=[];checks=[]
    try:
        with sync_playwright() as p:
            browser=p.chromium.launch(channel='chrome')
            page=browser.new_page(viewport={'width':1440,'height':1000})
            page.on('pageerror',lambda err:errors.append(str(err)))
            assert page.goto(base+path).status==200
            page.evaluate('document.fonts.ready')
            assert page.locator('.video-release-note a').count()==1
            assert page.locator('.video-release-note a').get_attribute('href')=='https://www.youtube.com/watch?v=YU3Ll9LFHmg'
            assert page.locator('#essay-vi .article-body h2').count()==25
            assert page.locator('#essay-en .article-body h2').count()==25
            assert page.locator('math').count()==34
            assert page.locator('.essay-equation').count()==20
            assert 'Vẫn là xác suất' in page.locator('#essay-vi').inner_text()
            assert 'Still probability' in page.locator('#essay-en').inner_text()
            assert page.locator('meta[property="og:image"]').get_attribute('content')=='https://jkdkr2439.github.io/writing/assets/images/hieu-lam-can-ban-luong-tu/thumbnail-vi.png'
            assert page.locator('meta[name="twitter:card"]').get_attribute('content')=='summary_large_image'
            broken=page.locator('.article-body img').evaluate_all('(imgs)=>imgs.filter(x=>!x.complete||!x.naturalWidth).map(x=>x.src)')
            assert not broken,broken
            for script in page.locator('script[type="application/ld+json"]').all():
                json.loads(script.inner_text())
            for width in (1440,390,360):
                page.set_viewport_size({'width':width,'height':1000})
                page.goto(base+path)
                page.evaluate('document.fonts.ready')
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),width
                if width==1440:
                    mismatches=page.evaluate('''() => {
                        const a=[...document.querySelectorAll('#essay-vi .article-body > *')];
                        const b=[...document.querySelectorAll('#essay-en .article-body > *')];
                        if(a.length!==b.length)return ['count'];
                        return a.flatMap((el,i)=>{const x=el.getBoundingClientRect(),y=b[i].getBoundingClientRect();
                          return Math.abs(x.top-y.top)>1||Math.abs(x.height-y.height)>1?[i]:[]});
                    }''')
                    assert not mismatches,mismatches
                page.screenshot(path=str(out/f'article-{width}.png'))
                page.locator('#essay-vi h2',has_text='16.').scroll_into_view_if_needed()
                page.screenshot(path=str(out/f'interference-{width}.png'))
                # Check a genuinely wide equation is internally scrollable without page overflow.
                page.locator('#essay-vi .essay-equation').nth(2).scroll_into_view_if_needed()
                page.screenshot(path=str(out/f'marginalization-{width}.png'))
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
                page.locator('.video-reading-nav a[href="#essay-en"]').click()
                assert page.url.endswith('#essay-en')
                checks.append({'width':width,'overflow':False,'math_present':True,'language_link':True})
            # Existing published essays still get the bilingual view and no new pending banner.
            page.goto(base+'/writing/zero-sum-khong-thoi-gian/')
            assert page.locator('#essay-en').count()==1
            assert page.locator('.video-release-note').count()==0
            nojs=browser.new_context(java_script_enabled=False,viewport={'width':390,'height':900})
            fallback=nojs.new_page();fallback.goto(base+path)
            assert fallback.locator('#essay-en').count()==1
            assert fallback.locator('math').count()==34
            browser.close()
    finally:
        server.shutdown()
    assert not errors,errors
    (out/'checks.json').write_text(json.dumps({'status':'passed','checks':checks,'page_errors':errors,'no_js':True,'published_article_regression':True},indent=2)+'\n',encoding='utf-8')
    print('Quantum article browser checks passed:',out)

if __name__=='__main__': main()
