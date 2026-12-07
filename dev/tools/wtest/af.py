import asyncio,functools,threading,http.server
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);ctx=await b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}");pg=await ctx.new_page()
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:200]))
        async def r(x):
            if x.request.url.startswith(base):return await x.continue_()
            await x.abort()
        await pg.route('**/*',r);await pg.goto(base+'index.html');await pg.wait_for_timeout(3500);J=pg.evaluate
        await J("for(let i=0;i<40;i++)own[i]=1;FPS.open()");await pg.wait_for_timeout(600)
        await J("stats.pt=5000;const G=FPS.G();for(let i=0;i<30;i++)G.list.push(FPS.newGun(null,i%5<2?0:i%5,null))");
        await J("[...document.querySelectorAll('#fps nav button')].find(b=>b.textContent==='武器庫').click()");await pg.wait_for_timeout(700)
        T=lambda:J("[...document.querySelectorAll('#fps .atools button')].map(b=>b.textContent+(b.classList.contains('on')?'*':'')).join('|')")
        print(await T())
        async def click(t):
            await J("(t)=>{[...document.querySelectorAll('#fps .atools button')].find(b=>b.textContent.startsWith(t)).click()}",t) if False else await J("[...document.querySelectorAll('#fps .atools button')].find(b=>b.textContent.startsWith(%r)).click()"%t);await pg.wait_for_timeout(500)
        N=lambda:J("[document.querySelector('#fps .fnote').textContent,FPS.G().list.length,stats.pt]")
        await click('新しい順');print(await N())
        await click('ライトマシンガン');print(await N())
        await click('全部');await click('🗑');print(await T())
        pass
        await pg.screenshot(path='arm1.png',timeout=150000)
        pass
        await J("[...document.querySelectorAll('#fps .atools .fgo')].forEach(b=>{b.click();b.click()})");await pg.wait_for_timeout(600)
        print(await N())
        print(errs);await b.close()
asyncio.run(main())
