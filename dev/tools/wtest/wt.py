import re,sys,asyncio,functools,threading,http.server
from playwright.async_api import async_playwright
root='/home/claude/hoshi'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=root))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
maps=[int(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else list(range(8))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
        ctx=await b.new_context(viewport={'width':393,'height':852},device_scale_factor=1,has_touch=True,is_mobile=True);await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}");pg=await ctx.new_page()
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
        async def route(r):
            if r.request.url.startswith(base) or r.request.url.startswith('data:'):await r.continue_()
            else:await r.abort()
        await pg.route('**/*',route);await pg.goto(base+'index.html');await pg.wait_for_timeout(4000);J=pg.evaluate
        await J("stats.pt=20000;for(const i of [0,5,20,40,58,61,86,90,98])own[i]=3;saveStats();saveOwn()")
        await J("FPS.open();const g=FPS.G();g.list=[{id:'gx',t:'ar',r:3,a:[['boom',20]],n:'テスト',d:1}];g.eq=['gx',''];g.diff=1")
        for m in maps:
            await J(f"FPS.close();FPS.open();FPS.G().map={m};FPS.start()")
            await pg.wait_for_timeout(1500)
            await J("(()=>{const s=FPS.state;s.count=0;const P=s.api.P;P.inv=9;s.ents.forEach(o=>{if(o!==P){o.slow=99;o.cd=99}})})()")
            await pg.wait_for_timeout(1200)
            await pg.screenshot(path=f'm{m}.png',timeout=150000)
            print('map',m,await J("FPS.state?FPS.state.map.n:null"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
