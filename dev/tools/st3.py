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
        ctx=await b.new_context(viewport={'width':375,'height':720},has_touch=True,is_mobile=True); await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}"); pg=await ctx.new_page()
        errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
        async def route(r):
            if r.request.url.startswith(base) or r.request.url.startswith('data:'): await r.continue_()
            else: await r.abort()
        await pg.route('**/*',route)
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(5000)
        J=pg.evaluate
        await J("stats.pt=50000;saveStats()")
        await pg.click('#tabs button[data-tab=shop]'); await pg.wait_for_timeout(900)
        for k in range(2):
            q='#shelves .sbuy[data-k=tSR]'
            try:
                await pg.tap(q,timeout=20000); print('tap1'); await pg.tap(q,timeout=20000); print('tap2')
            except Exception as ex: print(str(ex)[:300])
            await pg.wait_for_timeout(1500)
            print(await J("JSON.stringify([state,p,stats.queue,stats.pt,document.querySelector('#tabs button.on').dataset.tab])"))
            await pg.screenshot(path=f'st_gacha{k}.png')
            await pg.tap('#tabs button[data-tab=shop]',timeout=20000); await pg.wait_for_timeout(900)
        await J("own[0]=9;stats.kiraUp=1;saveStats();setTab('gacha')")
        await J("$('skip')&&0")
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
