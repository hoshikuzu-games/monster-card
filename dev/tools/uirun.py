import re,sys,subprocess,asyncio,functools,threading,http.server
from playwright.async_api import async_playwright
root=sys.argv[1]
s=open(root+'/index.html',encoding='utf-8').read()
for i,m in enumerate(re.finditer(r'<script(?![^>]*src)[^>]*>(.*?)</script>',s,re.S)):
    open(f's{i}.js','w').write(m.group(1))
    r=subprocess.run(['node','--check',f's{i}.js'],capture_output=True,text=True); print('script',i,r.returncode,r.stderr[:500])
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=root))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
        pg=await b.new_page(viewport={'width':375,'height':720})
        errs=[]
        pg.on('pageerror',lambda e:(errs.append(str(e)[:200]),print('PAGEERR',str(e.stack)[:500],flush=True)))
        pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
        async def route(r):
            if r.request.url.startswith(base) or r.request.url.startswith('data:'): await r.continue_()
            else: await r.abort()
        await pg.route('**/*',route)
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(6000)
        J=pg.evaluate
        pre=sys.argv[2]
        await J("(()=>{for(let i=0;i<99;i+=3)own[i]=2;saveOwn();stats.pt=12345;saveStats()})()")
        for tab in ['gacha','battle','book','ach','rates','look','set']:
            await J("(()=>{document.querySelectorAll('.toast,.achpop').forEach(e=>e.remove());try{setTab('%s')}catch(e){};scrollTo(0,0)})()"%tab)
            await pg.wait_for_timeout(2500 if tab=='gacha' else 1200); await pg.screenshot(path=pre+tab+'.png')
        await J("(()=>{setTab('battle');bDeck(withDiff(NPCS2[0]))})()"); await pg.wait_for_timeout(1000); await pg.screenshot(path=pre+'deck.png')
        await J("(()=>{setTab('book');showDetail(3)})()"); await pg.wait_for_timeout(1000); await pg.screenshot(path=pre+'detail.png')
        print(await J("[document.getElementById('tabs').outerHTML.slice(0,900),[...document.body.children].map(e=>e.tagName+'#'+e.id+'.'+e.className).join(' ')]"))
        print('errors',len(errs),errs[:10])
        await b.close()
import sys
asyncio.run(main())
