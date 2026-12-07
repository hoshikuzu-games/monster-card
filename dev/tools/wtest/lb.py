import asyncio,functools,threading,http.server
from playwright.async_api import async_playwright
root='/home/claude/hoshi'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=root))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
        ctx=await b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}");pg=await ctx.new_page()
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        async def route(r):
            if r.request.url.startswith(base) or r.request.url.startswith('data:'):await r.continue_()
            else:await r.abort()
        await pg.route('**/*',route);await pg.goto(base+'index.html');await pg.wait_for_timeout(4000);J=pg.evaluate
        await J("stats.pt=20000;for(const i of [0,5,20])own[i]=3;saveStats();saveOwn()")
        await J("FPS.open();document.querySelector('#fps nav button[data-p=go]').click()");await pg.wait_for_timeout(600);await pg.screenshot(path='lb.png')
        await J("FPS.G().map=4;FPS.start()");await pg.wait_for_timeout(1500)
        await J("FPS.state.count=0");await pg.set_viewport_size({'width':852,'height':393});await pg.wait_for_timeout(2500);await pg.screenshot(path='land.png',timeout=150000)
        print(errs);await b.close()
asyncio.run(main())
