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
        print(await J("(()=>{const i=C.length-1;return [i,C[i],FRIEND['93'],C.length,NETV,poolOf('SR').includes(i)]})()"))
        await J("(()=>{const i=C.length-1;const w=document.createElement('div');w.id='tt';w.style.cssText='position:fixed;inset:0;z-index:999999;background:#111;display:grid;grid-template-columns:repeat(3,1fr);gap:8px;padding:8px;align-content:start';own[i]=1;w.append(card(i));document.body.append(w)})()")
        await pg.wait_for_timeout(1200); await pg.screenshot(path='y1.png')
        await J("(()=>{document.getElementById('tt').remove();setTab('book');book();showDetail(C.length-1)})()"); await pg.wait_for_timeout(5000); await pg.screenshot(path='y2.png')
        await J("(()=>{document.getElementById('detail').remove();own[1]=own[2]=own[3]=own[4]=own[5]=1;setTab('battle');bStart(NPCS[0],[93,1,2,3,4,5]);BQ=20;void vsIntro(bt)})()"); await pg.wait_for_timeout(4000); await pg.screenshot(path='y3.png')
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
