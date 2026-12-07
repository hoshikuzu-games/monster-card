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
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(6000)
        J=pg.evaluate
        await J("(()=>{const ids=['SSR','R','N'].map(r=>C.findIndex(c=>c[2]===r));ids.push(C.findIndex(c=>c[2]==='UR'),1,2);window.K=ids;for(const i of ids)own[i]=3;stats.kira={[ids[1]]:2,[ids[2]]:1,[ids[3]]:1};stats.kira2={[ids[2]]:1,[ids[3]]:1};const w=document.createElement('div');w.id='kt';w.style.cssText='position:fixed;inset:0;z-index:99;background:#0b0920;display:grid;grid-template-columns:repeat(3,1fr);gap:12px;padding:14px;align-content:start';[[0,0],[0,1],[0,2],[3,0],[3,1],[3,2],[2,0],[2,1],[2,2]].forEach(([a,t])=>{const c=card(ids[a]);kiraSkin(c,t);w.append(c)});document.body.append(w)})()")
        await pg.wait_for_timeout(1200); await pg.screenshot(path='k1.png')
        await J("(()=>{document.getElementById('kt').remove();setTab('book');showDetail(K[3])})()")
        await J("(()=>{document.querySelectorAll('#detail .d3').forEach(d=>kiraSkin(d,2))})()")
        await pg.wait_for_timeout(1500); await pg.screenshot(path='k2.png')
        await J("(()=>{document.querySelectorAll('#detail .d3').forEach(d=>kiraSkin(d,1))})()")
        await pg.wait_for_timeout(800); await pg.screenshot(path='k3.png')
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
