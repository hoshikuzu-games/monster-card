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
        print(await J("(()=>{let n=0;for(let k=0;k<3000000;k++)if(secretRoll())n++;return [SECRET_RATE,n/3000000,!!IMG[C[SECRET][1]],C[SECRET][0]]})()"))
        await J("(()=>{own[SECRET]=1;const w=document.createElement('div');w.id='tt';w.style.cssText='position:fixed;inset:0;z-index:999999;background:#111;display:grid;grid-template-columns:repeat(3,1fr);gap:8px;padding:8px;align-content:start';w.append(card(SECRET));document.body.append(w)})()")
        await pg.wait_for_timeout(1200); await pg.screenshot(path='u1.png')
        await J("(()=>{document.getElementById('tt').remove();setTab('book');book();showDetail(SECRET)})()"); await pg.wait_for_timeout(6000); await pg.screenshot(path='u2.png')
        await J("(()=>{document.getElementById('detail').remove();setTab('rates');rates()})()"); await pg.wait_for_timeout(500)
        print(await J("document.body.innerText.match(/ゆーでぃ[^\\n]*/g)"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
