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
        await J("(()=>{for(let i=0;i<99;i+=2)own[i]=2;saveOwn();stats.pt=12345;saveStats()})()")
        clr="document.querySelectorAll('.toast,.achpop').forEach(e=>e.remove())"
        async def shot(n,w=1500):
            await pg.wait_for_timeout(w); await pg.screenshot(path='g_'+n+'.png')
        await pg.wait_for_timeout(3000); await J(clr); await shot('gacha')
        await J("scrollTo(0,430)"); await shot('gacha2',600)
        await pg.click('[data-tab=battle]'); await shot('battle')
        await pg.click('[data-tab=ach]'); await J(clr); await shot('ach')
        await pg.click('[data-tab=rates]'); await shot('rates')
        await J("(()=>{setTab('battle');bStart(withDiff(NPCS2[0]),bestTeam(Object.keys(own).map(Number),cpow))})()"); await J(clr); await shot('fight',10000)
        await pg.get_by_text('たたかう').click(); await shot('moves',900)
        print(await J("getComputedStyle(document.getElementById('hud')).visibility"))
        await pg.reload(timeout=90000,wait_until='domcontentloaded'); await pg.wait_for_function("typeof bestTeam!=='undefined'",timeout=90000); await pg.wait_for_timeout(3000)
        await J("(()=>{stats.skip=false;stats.mode=1;setTab('gacha');build();void startRip()})()"); await shot('open',4000)
        print(await J("getComputedStyle(document.getElementById('hud')).visibility"))
        await pg.set_viewport_size({'width':320,'height':640}); await pg.reload(timeout=90000,wait_until='domcontentloaded'); await pg.wait_for_function("typeof bestTeam!=='undefined'",timeout=90000); await pg.wait_for_timeout(5000); await J("(()=>{stats.pt=999999;saveStats()})()"); await shot('small',1500)
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
