import asyncio,functools,threading,http.server
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}");pg=await ctx.new_page()
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        async def r(x):
            if x.request.url.startswith(base):return await x.continue_()
            await x.abort()
        await pg.route('**/*',r);await pg.goto(base+'index.html');await pg.wait_for_timeout(3500);J=pg.evaluate
        print(await J("[typeof GFX,['setTab','reveal','koFx','hitFx','levelUp'].map(n=>[n,typeof window[n],!!(window[n]&&window[n].__gfx)])]"))
        print(await J("(async()=>{audio();const o=[];for(const k of Object.keys(SE).filter(k=>k.startsWith('x_'))){const b=await loadSe(k);o.push(k+':'+(b?b.duration.toFixed(2):'NG'))}return o.join(' ')})()"))
        await J("document.querySelector('#tabs button[data-tab=shop]').click()");await pg.wait_for_timeout(120);await pg.screenshot(path='g1.png')
        await J("GFX.rarity('UR')");await pg.wait_for_timeout(260);await pg.screenshot(path='g2.png')
        await J("GFX.rarity('SSR')");await pg.wait_for_timeout(200);await pg.screenshot(path='g3.png')
        print(errs);await b.close()
asyncio.run(main())
