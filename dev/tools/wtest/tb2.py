import asyncio,functools,threading,http.server
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport={'width':393,'height':852},device_scale_factor=2,has_touch=True,is_mobile=True);await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}");pg=await ctx.new_page()
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        async def r(x):
            await (x.continue_() if x.request.url.startswith(base) else x.abort())
        await pg.route('**/*',r);await pg.goto(base+'index.html');await pg.wait_for_timeout(3500)
        await pg.screenshot(path='tb0.png');await pg.evaluate("FPS.open()");await pg.wait_for_timeout(800);print(await pg.evaluate("document.querySelector('meta[name=viewport]').content"));await pg.evaluate("FPS.close()");print(await pg.evaluate("document.querySelector('meta[name=viewport]').content"));await pg.tap('[data-tab=inc]');await pg.wait_for_timeout(600)
        print(await pg.evaluate("!!document.getElementById('inc')"),errs);await b.close()
asyncio.run(main())
