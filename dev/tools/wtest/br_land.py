import asyncio,functools,threading,http.server
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);ctx=await b.new_context(viewport={'width':852,'height':393},has_touch=True,is_mobile=True);await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}");pg=await ctx.new_page()
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        async def r(x):
            if x.request.url.startswith(base):return await x.continue_()
            await x.abort()
        await pg.route('**/*',r);await pg.goto(base+'index.html');await pg.wait_for_timeout(4000);J=pg.evaluate
        await J("for(let i=0;i<40;i++)own[i]=1;FPS.open()");await pg.wait_for_timeout(800)
        await J("FPS.G().mode=2");await J("FPS.start()")
        await pg.wait_for_timeout(6000)
        print(await J("(()=>{const s=FPS.state;return [s.ents.length,s.map.g.length,s.br&&s.br.mode,s.me.x|0,s.me.z|0,s.ents.filter(e=>e.alive).length]})()"))
        await pg.screenshot(path='br1.png',timeout=150000)
        await pg.wait_for_timeout(500);await pg.screenshot(path='br_land.png',timeout=150000);print(errs);await b.close()
asyncio.run(main())
