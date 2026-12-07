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
        await J("own[98]=3;own[5]=1;saveOwn();stats.guns={ck:{98:23,5:12},on:{rate:1260,win:12,lose:3,kill:35,got:2}};saveStats()")
        await J("setTab('book')"); await pg.wait_for_timeout(500); await J("showDetail(98)"); await pg.wait_for_timeout(1500); await pg.screenshot(path='k1.png')
        await J("document.getElementById('detail').remove();stats.bookGrid=true;saveStats();book()"); await pg.wait_for_timeout(800); await J("document.querySelector('#book .c[data-i=\"98\"]')?.scrollIntoView({block:'center'})"); await pg.wait_for_timeout(900); await pg.screenshot(path='k2.png')
        await J("document.querySelectorAll('.toast').forEach(t=>t.remove());const w=document.createElement('div');w.id='tw';w.style.cssText='position:fixed;inset:0;z-index:99;background:#112;padding:40px;display:grid;grid-template-columns:140px 140px;gap:20px;align-content:start';w.append(card(98),card(5));document.body.append(w)"); await pg.wait_for_timeout(700); await pg.screenshot(path='k3.png')
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
