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
        await pg.click('#trial button[data-n="SECRET"]')
        for k in range(60):
            await pg.wait_for_timeout(500)
            if await J("!!document.querySelector('#big')?.onclick&&state==='open'"): break
        print('big',await J("[document.querySelector('#big').dataset.r,$('msg').textContent]"))
        await J("window.log=[];$('big')")
        # 演出の途中を止めて撮る
        await J("window.T0=performance.now();void document.querySelector('#big').onclick()")
        await pg.wait_for_timeout(900); await pg.screenshot(path='q0.png')
        print(await J("[!!document.querySelector('.kickblock'),$('msg').textContent,[...$('new').children].map(e=>e.dataset.r)]"))
        for n,t in (('q1',1700),):
            pass
        for k in range(14):
            await pg.wait_for_timeout(250); await pg.screenshot(path='f%d.png'%k)
        await pg.wait_for_timeout(9000); await pg.screenshot(path='q3.png')
        print(await J("[!!document.querySelector('.kickblock'),$('msg').textContent,[...$('new').children].map(e=>e.dataset.r+' '+e.className),own[SECRET],$('num').textContent]"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
