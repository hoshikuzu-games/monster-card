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
        await J("setTab('gacha');build()"); await W(800); await pg.screenshot(path='g.png',timeout=90000)
        print('order',await J("[...$('shop').children].map(e=>e.id||e.className).join()"))
        await J("window.PI=r=>C.findIndex(c=>c[2]===r);for(const r of RANKS.concat('SECRET'))own[PI(r)]=1;stats.pt=50000;saveStats();upDone();setTab('book');book()")
        await J("showDetail(PI('LR'))"); await W(2500); await pg.screenshot(path='d.png',timeout=90000)
        await J("showDetail(PI('LR'))"); await W(500); await J("document.querySelector('#detail .rpbtn').click()")
        for k in range(24):
            await W(2500)
            st=await J("[REPLAY.on,at,$('msg').textContent,!!document.querySelector('.lrhold'),!!document.querySelector('.lrhold')?.onclick,!!$('big')?.onclick]")
            print(k,st,flush=True)
            if not st[0]: break
            if st[4] or st[5] or 'タップ' in st[2]:
                await pg.screenshot(path='r_LR.png',timeout=90000)
                await pg.mouse.click(187,330); await W(2000)
        print('LR',await J("JSON.stringify([REPLAY.on,state,!!document.getElementById('detail'),!!document.querySelector('.urdim,#glass,.lrhold')])"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
