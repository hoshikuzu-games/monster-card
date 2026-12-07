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
        before=await J("JSON.stringify([stats.pt,Object.values(own).reduce((a,b)=>a+b,0),JSON.stringify(stats.xp),got])")
        for r in ['N','SSR','GR','XR','LR','SECRET','SR','UR','R']:
            await J("showDetail(PI('%s'))"%r); await W(500)
            await J("document.querySelector('#detail .rpbtn').click()")
            seen=''
            for k in range(60):
                await W(700)
                s=await J("[REPLAY.on,$('big')?.dataset.r||'',!!$('big')?.onclick,$('msg').textContent]")
                if s[1] and s[2] and 'タップ' in s[3]: seen=s[1];break
            if r in ('GR','XR'): await pg.screenshot(path='r_%s.png'%r,timeout=90000)
            if r=='SECRET':
                await W(2500); seen=await J("$('big')?.dataset.r||''")
                await J("document.getElementById('rpclose').click()")
            else:
                await J("$('big')?.onclick?.()")
            await W(1500)
            print(r,'seen',seen,await J("JSON.stringify([REPLAY.on,state,!!document.getElementById('detail'),!!document.getElementById('rpclose'),document.documentElement.classList.contains('locked'),!document.querySelector('[data-view=book]').classList.contains('off'),!!document.querySelector('.urdim,#glass')])"),flush=True)
        print('unchanged',before==await J("JSON.stringify([stats.pt,Object.values(own).reduce((a,b)=>a+b,0),JSON.stringify(stats.xp),got])"))
        await J("showDetail(PI('LR'))"); await J("document.querySelector('#detail .rpbtn').click()"); await W(300); await J("document.getElementById('rpclose').click()"); await W(6000)
        print('abort',await J("JSON.stringify([REPLAY.on,state,!!document.querySelector('.urdim,#glass,#rpclose'),document.documentElement.classList.contains('locked')])"))
        await J("document.getElementById('detail')?.remove();setTab('gacha');build()"); await W(800)
        await J("void startRip()")
        for k in range(60):
            await W(700)
            s=await J("state")
            if s=='done':break
            if s=='open': await pg.mouse.click(187,430)
        print('normal open',s)
        await J("document.getElementById('detail')?.remove()")
        await pg.click('#tabs [data-tab=shop]'); await W(2500)
        await J("stats.pt=9000;saveStats();shopDraw()"); await W(300)
        await J("document.querySelector('[data-k=kuji]').scrollIntoView({block:'center'})"); y0=await J("scrollY")
        await J("(()=>{const b=()=>document.querySelector('[data-k=kuji]');b().click();b().click()})()"); await W(900); await pg.screenshot(path='k1.png',timeout=90000)
        await W(3500); await pg.screenshot(path='k2.png',timeout=90000)
        print('kuji',y0,await J("[scrollY,!!$('kujiwin'),Math.round($('store').querySelector('.scene').getBoundingClientRect().top),$('store').innerText.slice(0,120)]"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
