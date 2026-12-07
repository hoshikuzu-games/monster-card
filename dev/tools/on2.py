import sys,asyncio,functools,threading,http.server,json
sys.path.insert(0,'/home/claude/tools'); import mockfb
from playwright.async_api import async_playwright
root='/home/claude/hoshi'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=root));threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/';fb=mockfb.start();fbu=f'http://127.0.0.1:{fb.server_port}'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
        errs=[];pages=[]
        for k,uid in enumerate(['aaa','bbb']):
            ctx=await b.new_context(viewport={'width':320,'height':568});await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}");pg=await ctx.new_page()
            pg.on('pageerror',lambda e,u=uid:errs.append(u+str(e)[:200]))
            async def route(r):
                if r.request.url.startswith(base) or r.request.url.startswith(fbu) or r.request.url.startswith('data:'): await r.continue_()
                else: await r.abort()
            await pg.route('**/*',route);await pg.goto(base+'index.html',timeout=90000,wait_until='domcontentloaded');await pg.wait_for_function("typeof FPS!=='undefined'",timeout=90000);await pg.wait_for_timeout(1500)
            await pg.evaluate(f"FB.db='{fbu}';net.tok='t';net.exp=Date.now()+1e8;net.me.uid='{uid}';net.me.name='テスト{k}';own[{[98,61][k]}]=3;own[5]=1;saveOwn()")
            pages.append(pg)
        A,B=pages;E=lambda pg,s:asyncio.wait_for(pg.evaluate(s),40)
        tap=lambda pg,txt:E(pg,f"[...document.querySelectorAll('#fps main button')].find(b=>b.textContent.includes('{txt}')).click()")
        for pg in pages: await E(pg,"FPS.open('net')")
        for pg in pages: await E(pg,"FPS.open('net')")
        await tap(A,'ランダム');await tap(B,'ランダム')
        for k in range(8):
            await A.wait_for_timeout(3000);print(json.dumps({k:v for k,v in mockfb.DB.items()},ensure_ascii=False)[:500]);print(await E(A,"JSON.stringify([!!FPS.net,FPS.net&&Object.keys(FPS.net.q||{}),!!FPS.state,document.querySelector('#fps main')?.textContent.slice(0,60)])"),await E(B,"JSON.stringify([!!FPS.net,FPS.net&&Object.keys(FPS.net.q||{}),FPS.net&&FPS.net.busy,!!FPS.state,document.querySelector('#fps main')?.textContent.slice(0,60)])"),flush=True)
            if await E(A,"!!FPS.state") and await E(B,"!!FPS.state"): break
        print('random matched',flush=True);await A.wait_for_timeout(2500)
        await E(B,"document.querySelector('#fps .pz').click()");await B.wait_for_timeout(500);await E(B,"document.querySelector('#fps .menu .quit').click()")
        await A.wait_for_function("FPS.state.over",timeout=30000);await A.wait_for_timeout(1500)
        for pg in pages: print(await E(pg,"JSON.stringify([stats.guns.on,document.querySelector('#fps .menu h3')?.textContent])"))
        # 途中で閉じると次回負け
        await E(A,"FPS.close();FPS.open('net');stats.guns.on.pend=1;FPS.close();FPS.open('rank')");await A.wait_for_timeout(800);print('pend',await E(A,"JSON.stringify(stats.guns.on)"))
        print('left rooms',list(mockfb.DB.get('fpsRooms',{}).keys()),'queue',mockfb.DB.get('fpsQueue'))
        print('errors',len(errs),errs[:6])
        await b.close()
asyncio.run(main())
