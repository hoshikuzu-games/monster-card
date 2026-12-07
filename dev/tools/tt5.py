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
        W=pg.wait_for_timeout
        await J("window.X=C.findIndex(c=>c[0].includes('ゼノヴィア'));own[X]=60;own[MIOC]=60;lv[X]=10;aw[X]=6;lv[MIOC]=10;aw[MIOC]=10;stats.god={...stats.god,[MIOC]:2};stats.pt=50000;saveStats();upDone();setTab('book');book()")
        await W(9000)
        res=await J("""(async()=>{const out=[];const box=document.createElement('div');box.id='sheet';box.style.cssText='position:fixed;inset:0;z-index:9999999;background:#d0f;overflow:auto;display:flex;flex-wrap:wrap;gap:4px;padding:4px';document.body.append(box);
        for(let i=0;i<C.length;i++){const e=C[i][1];if(!IMG[e])continue;const r=await TOTSU_CUT(e);if(!r){out.push([i,C[i][0],C[i][2],'fail']);continue}out.push([i,C[i][0],C[i][2],r.soft?'soft':'ok',+r.frac.toFixed(2)]);const w=document.createElement('div');w.style.cssText='position:relative;width:74px;height:100px;background:#d0f';r.gray.style.cssText='position:absolute;inset:0;width:100%;height:100%;object-fit:cover';w.append(r.gray);const l=document.createElement('small');l.style.cssText='position:absolute;left:0;top:0;font-size:9px;background:#000;color:#fff';l.textContent=i;w.append(l);box.append(w)}
        return JSON.stringify(out)})()""")
        open('cut.json','w').write(res)
        await W(500); await pg.set_viewport_size({'width':1000,'height':900}); await W(500); await pg.screenshot(path='sheet.png',timeout=90000)
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
