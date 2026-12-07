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
        pg=await b.new_page(viewport={'width':375,'height':720})
        errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
        async def route(r):
            if r.request.url.startswith(base) or r.request.url.startswith('data:'): await r.continue_()
            else: await r.abort()
        await pg.route('**/*',route)
        import time
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(6000)
        J=pg.evaluate
        await J("(()=>{window.kiraRoll=(()=>{let n=0;return()=>[2,1,0][n++<5?n%3:0]})();stats.unlocked={3:1,5:1};stats.paid={3:1,5:1};stats.pt=100000;stats.mode=5;stats.skip=true;saveStats();setTab('gacha');build()})()")
        await J("void startRip()")
        for k in range(60):
            if await J("state")=='done': break
            await pg.mouse.click(187,430); await pg.wait_for_timeout(500)
        await pg.wait_for_timeout(1500); await pg.screenshot(path='k4.png')
        await J("(()=>{stats.mode=1;stats.skip=false;build()})()"); await pg.wait_for_timeout(500)
        await J("void startRip()")
        for k in range(60):
            s=await J("[state,!!document.querySelector('#show .kfx')]")
            if s[0]=='done' or s[1]: break
            await pg.wait_for_timeout(500)
        await pg.wait_for_timeout(2500); await pg.screenshot(path='k5.png'); print(await J("[state,!!document.querySelector('#show .kfx'),!!document.querySelector('#new .kfx')]"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
