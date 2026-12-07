import asyncio,functools,threading,http.server,sys
from playwright.async_api import async_playwright
root=sys.argv[1] if len(sys.argv)>1 else '/home/claude/hoshi'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=root))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}");pg=await ctx.new_page()
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        async def r(x):
            if x.request.url.startswith(base):return await x.continue_()
            await x.abort()
        await pg.route('**/*',r);await pg.goto(base+'index.html');await pg.wait_for_timeout(4000);J=pg.evaluate
        print(await J("[typeof stats.pt,stats.pt,typeof got,got.length,state,at]"))
        await J("stats.pt=99999;saveStats&&saveStats()");await pg.wait_for_timeout(300)
        box=await pg.locator('#pack').bounding_box();y=box['y']+box['height']*.12
        await pg.mouse.move(box['x']+box['width']*.12,y);await pg.mouse.down()
        for i in range(1,21):
            await pg.mouse.move(box['x']+box['width']*(.12+.8*i/20),y);await pg.wait_for_timeout(40)
        await pg.mouse.up();await pg.wait_for_timeout(6000)
        print('after tear',await J("[state,at,got.length,got.slice()]"))
        for k in range(6):
            before=await J("at");await pg.touchscreen.tap(196,430);await pg.wait_for_timeout(1500)
            print('tap',k,before,'->',await J("[at,state]"))
        print('pt',await J("stats.pt"),'again hidden',await J("$('again').hidden"))
        for k in range(3):
            await J("document.getElementById('again').click()");await pg.wait_for_timeout(2500)
            print('again',k,await J("[stats.pt,state,at,got.length]"))
            await pg.wait_for_timeout(500)
        print(errs);await b.close()
asyncio.run(main())
