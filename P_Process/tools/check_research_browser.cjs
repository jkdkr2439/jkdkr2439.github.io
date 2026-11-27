const {chromium}=require(process.argv[2]);
const fs=require('node:fs');
let base=process.argv[3]||'http://127.0.0.1:8768';
const out=process.argv[4];
(async()=>{
let server;
if(process.argv[5]){
 const path=require('node:path'),http=require('node:http'),root=path.resolve(process.argv[5]);
 server=http.createServer((req,res)=>{let name=decodeURIComponent(req.url.split('?')[0]);if(name.endsWith('/'))name+='index.html';const file=path.resolve(root,'.'+name);if(!file.startsWith(root+path.sep)){res.writeHead(403);return res.end();}const types={'.html':'text/html; charset=utf-8','.mjs':'text/javascript','.js':'text/javascript','.json':'application/json','.css':'text/css','.svg':'image/svg+xml','.woff2':'font/woff2','.pdf':'application/pdf'};fs.readFile(file,(err,data)=>{if(err){res.writeHead(404);return res.end();}res.setHeader('Content-Type',types[path.extname(file)]||'application/octet-stream');res.end(data);});});
 await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));base='http://127.0.0.1:'+server.address().port;
}
const browser=await chromium.launch({channel:'chrome',headless:true});const page=await browser.newPage({viewport:{width:1440,height:1000}});const errors=[];page.on('pageerror',e=>errors.push(e.message));page.on('response',r=>{if(r.status()>=400)errors.push(`${r.status()} ${r.url()}`);});
const report=[];
for(const lang of ['vi','en']){
 await page.goto(base+'/papers/information-interaction-decision/'+(lang==='en'?'en.html':''));await page.waitForSelector('.lab[data-ready=true]');await page.evaluate(()=>document.fonts.ready);
 const result=await page.evaluate(()=>({ready:document.querySelectorAll('.lab[data-ready=true]').length,math:document.querySelectorAll('.katex').length,overflow:document.documentElement.scrollWidth>innerWidth,sections:document.querySelectorAll('section.level1').length}));
 if(result.ready!==6||result.overflow)throw Error(JSON.stringify(result));report.push({lang,...result});
 await page.locator('#lab-robust input[data-key=epsilon]').fill('1');await page.locator('#lab-robust input[data-key=epsilon]').dispatchEvent('input');if(!await page.locator('#lab-robust .result').evaluate(el=>el.classList.contains('warning')))throw Error('certificate did not fail');
 await page.locator('#lab-robust [data-do=reset]').click();if(await page.locator('#lab-robust .result').evaluate(el=>el.classList.contains('warning')))throw Error('reset failed');
 await page.locator('#lab-decision [data-do=step]').click();if(await page.locator('#lab-decision input').inputValue()!=='2')throw Error('step failed');
 await page.locator('#lab-parity [data-do=play]').click();await page.waitForTimeout(950);await page.locator('#lab-parity [data-do=play]').click();
 await page.locator('#lab-robust').scrollIntoViewIfNeeded();await page.screenshot({path:out+'/desktop-'+lang+'.png'});
 await page.selectOption('#placement','below');if(await page.locator('.reading-pair').first().evaluate(el=>getComputedStyle(el).display)!=='block')throw Error('below layout failed');await page.selectOption('#placement','side');
 await page.setViewportSize({width:390,height:844});await page.locator('#lab-age').scrollIntoViewIfNeeded();await page.screenshot({path:out+'/mobile-'+lang+'.png'});
 const mobile=await page.evaluate(()=>({overflow:document.documentElement.scrollWidth>innerWidth,layout:getComputedStyle(document.querySelector('.reading-pair')).display}));if(mobile.overflow||mobile.layout!=='block')throw Error(JSON.stringify(mobile));report.push({lang,mobile});await page.setViewportSize({width:1440,height:1000});
}
await page.goto(base+'/');await page.waitForSelector('a[href="/papers/"]');await page.goto(base+'/papers/');await page.screenshot({path:out+'/catalog.png'});
if(errors.length)throw Error(errors.join('\n'));fs.writeFileSync(out+'/browser.json',JSON.stringify({ok:true,report,errors},null,2));await browser.close();if(server)server.close();console.log(JSON.stringify({ok:true,report}));
})().catch(e=>{console.error(e);process.exit(1);});
