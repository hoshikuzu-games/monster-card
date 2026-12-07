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
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(8000)
        print('boot left:',await pg.evaluate("!!document.querySelector('#boot')"))
        await pg.screenshot(path='top.png')
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(6000)
        J=pg.evaluate
        idx=await J("C.findIndex(c=>c[2]==='UR'&&IMG[c[1]])")
        await J("stats.queue=[%d];stats.skip=false;showSkip();build()"%idx); await pg.wait_for_timeout(800)
        await J("void $('auto').click()")
        n=0
        for k in range(40):
            await pg.wait_for_timeout(450)
            if await J("inSpace()"):
                await pg.screenshot(path='S%02d.png'%n); n+=1
            if n>8 and await J("at>=got.length&&!!$('show').querySelector('#big')?.onclick"): break
        await pg.wait_for_timeout(2500); await pg.screenshot(path='Sz.png')
        print(n,await J("[!!SPACE.active,state,$('msg').textContent,at,got.length]"))
        for k in range(30):
            await pg.wait_for_timeout(1000)
            v=await J("[state,inSpace(),document.querySelector('.autohint')?.textContent||'',$('result').childElementCount]")
            print(k,v)
            if k==3: await pg.screenshot(path='Sa.png')
            if v[0] not in ('open','done'): break
        await J("stats.queue=[1];stats.skip=true;showSkip();build()"); await pg.wait_for_timeout(500); await J("void burst()"); await pg.wait_for_timeout(1500)
        print('result',await J("state"))
        await pg.mouse.move(180,500); await pg.mouse.down()
        for x in (220,270,320,360,372):
            await pg.mouse.move(x,500); await pg.wait_for_timeout(30)
        await pg.mouse.up(); await pg.wait_for_timeout(1500)
        print('after swipe on result',await J("[state,!!document.querySelector('.kickblock'),!!document.querySelector('.autohint')]"))
        await J("stats.queue=[1];stats.skip=true;showSkip();build()"); await pg.wait_for_timeout(500); await J("void burst()"); await pg.wait_for_timeout(1500)
        await pg.mouse.click(180,640); await pg.wait_for_timeout(7000)
        print('touched stays',await J("[state,!!document.querySelector('#detail')]"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
