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
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
        async def route(r):
            if r.request.url.startswith(base) or r.request.url.startswith('data:'):await r.continue_()
            else:await r.abort()
        await pg.route('**/*',route);await pg.goto(base+'index.html');await pg.wait_for_timeout(4000);J=pg.evaluate
        print(await J("[SECRET,SECRET2,C[SECRET2],cpow(SECRET),cpow(SECRET2),C.length,bookN(),FRIEND['100']]"))
        print('rolls',await J("(()=>{let a=0,b=0;const o=Math.random;for(let k=0;k<2000000;k++){const x=secretPick();if(x===SECRET)a++;else if(x===SECRET2)b++}return[a,b]})()"))
        print('forced',await J("(()=>{const o=Math.random;Math.random=()=>0.000012;const r=[drawPack('normal'),draw()];Math.random=o;return r})()"))
        print('friendIds has K',await J("typeof friendIds!=='undefined'?friendIds.includes(SECRET2):null"))
        await J("own[SECRET2]=1;stats.pt=99999;saveStats();saveOwn();setTab('book');book()");await pg.wait_for_timeout(800)
        await J("showDetail(SECRET2)");await pg.wait_for_timeout(800);await pg.screenshot(path='kk1.png',timeout=150000)
        await J("document.getElementById('detail')?.remove();document.querySelector('#detail')&&0")
        # 開封演出を通す
        await J("setTab('gacha')");await pg.wait_for_timeout(300)
        await J("got=[SECRET2,0,1];state='open';stats.skip=0;at=0;kiraAt=[0,0,0];newIds=new Set([SECRET2]);cutKind=null;next()");await pg.wait_for_timeout(2500);await pg.screenshot(path='kk2.png',timeout=150000)
        for k in range(4):
            await J("(document.querySelector('#show')||document.body).click()");await pg.wait_for_timeout(1500)
        await pg.wait_for_timeout(4000);await pg.screenshot(path='kk3.png',timeout=150000)
        print(errs);await b.close()
asyncio.run(main())
