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
        ctx=await b.new_context(viewport={'width':375,'height':720},device_scale_factor=1,has_touch=True,is_mobile=True); await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}"); pg=await ctx.new_page()
        errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
        async def route(r):
            if r.request.url.startswith(base) or r.request.url.startswith('data:'): await r.continue_()
            else: await r.abort()
        await pg.route('**/*',route)
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(5000)
        J=pg.evaluate
        await J("stats.pt=20000;for(const i of [0,5,20,40,58,61,86,90,98])own[i]=3;saveStats();saveOwn()")
        await J("FPS.open()"); await pg.wait_for_timeout(500)
        print(await J("(()=>{const t=performance.now();FPS.start();return [performance.now()-t,!!FPS.state,document.querySelector('#fps').className]})()"), errs[:5], flush=True)
        for k in range(5):
            print(await asyncio.wait_for(J("new Promise(r=>{const t=Date.now();requestAnimationFrame(()=>requestAnimationFrame(()=>r([Date.now()-t,FPS.state&&Math.round(FPS.state.t),FPS.state&&FPS.state.score+''])))})"),25),errs[:5],flush=True)
        await asyncio.wait_for(pg.screenshot(path='g1.png'),30); print('shot')
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
