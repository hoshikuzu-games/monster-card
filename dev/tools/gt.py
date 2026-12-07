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
        await J("stats.pt=50000;saveStats();FPS.open();[...document.querySelectorAll('#fps nav button')].find(b=>b.dataset.p==='gacha').click()")
        await pg.wait_for_timeout(1200); await pg.screenshot(path='g0.png')
        mk="[{id:'t1',t:'snipe',r:4,a:[['power',30],['rapid',20],['mag',40]],n:'流星の針'}]"
        # 時間を止めて各場面を撮る
        async def shot(name,ms):
            await pg.wait_for_timeout(ms); await pg.screenshot(path=name+'.png')
        await J("FPS.gachaShow("+mk+",'銃ガチャ')")
        await shot('g1',900); await shot('g2',900); 
        await pg.wait_for_selector('#fps .gstage.open',timeout=20000); await shot('g3',250)
        await pg.wait_for_selector('#fps .gstage.reveal',timeout=20000); await shot('g4',200); await shot('g5',3000)
        await J("document.querySelector('#fps .gok').click()"); await pg.wait_for_timeout(500)
        print('single closed',await J("!document.querySelector('#fps .gfx')"))
        pt=await J("stats.pt"); await J("FPS.pull(10)"); await pg.wait_for_timeout(800)
        await J("document.querySelector('#fps .gfx').click()")
        await pg.wait_for_selector('#fps .gstage.reveal',timeout=20000); await shot('g6',2500)
        for n in range(14):
            if not await J("!!document.querySelector('#fps .gfx')"): break
            await pg.wait_for_timeout(1500); await J("document.querySelector('#fps .gfx')?.click()")
        await shot('g7',900)
        print('ten',await J("JSON.stringify([!!document.querySelector('#fps .gfx'),document.querySelectorAll('#fps .fres .fgun').length])"),pt-await J("stats.pt"))
        await J("document.querySelector('#fps .fres .fgo').click()"); await J("FPS.pull(10)"); await pg.wait_for_timeout(500); await J("document.querySelector('#fps .gskip').click()"); await pg.wait_for_timeout(500)
        print('skip',await J("document.querySelectorAll('#fps .fres .fgun').length"))
        await J("document.querySelector('#fps .fres .fgo').click()"); await J("FPS.pull(1)"); await pg.wait_for_timeout(300); await J("document.querySelector('#fps .gskip').click()"); await shot('g8',2200)
        await J("document.querySelector('#fps .gok').click()")
        await pg.set_viewport_size({'width':720,'height':375}); await J("FPS.gachaShow("+mk+",'銃ガチャ')"); await shot('l1',1500); await J("document.querySelector('#fps .gskip').click()"); await shot('l2',3000)
        await J("FPS.close()"); await pg.wait_for_timeout(2500)
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
