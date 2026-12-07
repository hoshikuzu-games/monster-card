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
        print('tbl',await J("JSON.stringify(RANKS.concat('SECRET').map(r=>{const i=C.findIndex(c=>c[2]===r);stats.xp={...stats.xp,[i]:55};const o=[r,clvOf(i),lvPow(i),bStats(i,cpow(i)).hp-bStats(i,C[i][3]).hp];stats.xp[i]=0;return o}))"))
        await J("const i=C.findIndex(c=>c[2]==='N');own[i]=60;stats.xp={...stats.xp,[i]:55};saveStats();upDone();showDetail(i)"); await W(6000)
        await J("document.querySelector('#detail .clvbox').scrollIntoView({block:'center'})"); await W(500); await pg.screenshot(path='l1.png',timeout=90000)
        await J("document.querySelector('#detail')?.remove()"); await W(5000)
        await J("own[MIOC]=60;stats.xp={...stats.xp,[MIOC]:55};saveStats();upDone();showDetail(MIOC)"); await W(7000)
        await J("document.querySelector('#detail .clvbox').scrollIntoView({block:'center'})"); await W(600); await pg.screenshot(path='l2.png',timeout=90000)
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
