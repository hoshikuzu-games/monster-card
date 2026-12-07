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
        print(await J("C.slice(-7).map((c,k)=>{const i=C.length-7+k;return [i,c[0],c[2],c[3],!!IMG[c[1]],FRIEND[c[1]].x||'-']})"))
        print(await J("[C.length,NETV,poolOf('UR').length,poolOf('SSR').length,poolOf('SR').length,friendIds.length,document.querySelectorAll('#tabs').length]"))
        await J("(()=>{const w=document.createElement('div');w.id='tt';w.style.cssText='position:fixed;inset:0;z-index:999999;background:#111;display:grid;grid-template-columns:repeat(3,1fr);gap:8px;padding:8px;align-content:start';for(let i=C.length-7;i<C.length;i++){own[i]=1;w.append(card(i))}document.body.append(w)})()")
        await pg.wait_for_timeout(1200); await pg.screenshot(path='s1.png')
        await J("(()=>{document.getElementById('tt').remove();setTab('book');book();showDetail(C.findIndex(c=>c[0]==='暴君ディオニス'))})()"); await pg.wait_for_timeout(1000); await pg.screenshot(path='s2.png')
        await J("showDetail(C.findIndex(c=>c[0]==='ひヨ'))"); await pg.wait_for_timeout(1000); await pg.screenshot(path='s3.png')
        print(await J("(()=>{const got=new Set();for(let k=0;k<30000;k++){const i=draw();if(i>=C.length-7)got.add(C[i][0])}return [...got]})()"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
