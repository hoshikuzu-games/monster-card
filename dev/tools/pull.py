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
        for n,sk in enumerate((True,False)):
            await pg.goto(base+'index.html'); await pg.wait_for_timeout(6000)
            if sk: await pg.evaluate("document.querySelector('#skip').click()")
            else: await pg.evaluate("document.querySelector('#skip').click()")
            await pg.wait_for_timeout(500)
            box=await pg.locator('#pack').bounding_box()
            y=box['y']+box['height']*0.12
            await pg.mouse.move(box['x']+box['width']*0.12,y); await pg.mouse.down()
            for i in range(1,21):
                await pg.mouse.move(box['x']+box['width']*(0.12+0.8*i/20),y); await pg.wait_for_timeout(60)
            await pg.mouse.up(); await pg.wait_for_timeout(15000)
            await pg.screenshot(path=f'pull{n}.png')
            print(n,await pg.evaluate("[localStorage.hoshi2,JSON.parse(localStorage.hoshi2stats||'{}').skip,JSON.parse(localStorage.hoshi2stats||'{}').pt]"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
