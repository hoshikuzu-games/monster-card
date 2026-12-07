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
        W=pg.wait_for_timeout
        await J("window.X=C.findIndex(c=>c[0].includes('ゼノヴィア'));own[X]=60;own[MIOC]=60;lv[X]=10;aw[X]=6;lv[MIOC]=10;aw[MIOC]=10;stats.god={...stats.god,[MIOC]:2};stats.pt=50000;saveStats();upDone();setTab('book');book()")
        await pg.set_viewport_size({'width':780,'height':390}); await W(9000)
        await J("window.NM=n=>C.findIndex(c=>c[0]===n);for(const n of ['瑠紀','まん','ひヨ','ゆっすぃ','いっぴの','らて','青色インク','ほろ'])own[NM(n)]=30;saveStats();upDone()")
        for n,v in (('x1',"NM('ミオ')"),('x2',"NM('ミーアキャット')")):
            await J("document.querySelector('#detail')?.remove();showDetail(%s)"%v); await W(500); await J("document.querySelector('.totsubtn').click()"); await W(3000)
            await pg.screenshot(path=n+'.png',timeout=90000)
        await J("document.querySelector('#detail')?.remove();setTab('book');book()"); await W(1500)
        await pg.set_viewport_size({'width':390,'height':780}); await W(800); await J("document.querySelector('[data-view=book]').scrollIntoView()"); await pg.screenshot(path='x5.png',timeout=90000)
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
