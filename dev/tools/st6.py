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
        ctx=await b.new_context(viewport={'width':375,'height':720},device_scale_factor=2,has_touch=True,is_mobile=True); await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}"); pg=await ctx.new_page()
        errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
        async def route(r):
            if r.request.url.startswith(base) or r.request.url.startswith('data:'): await r.continue_()
            else: await r.abort()
        await pg.route('**/*',route)
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(5000)
        J=pg.evaluate
        await J("stats.pt=50000;own[0]=5;saveStats();saveOwn()")
        await pg.click('#tabs button[data-tab=shop]'); await pg.wait_for_timeout(4000); el=await pg.query_selector('#store .scene'); await el.screenshot(path='y1.png')
        await pg.screenshot(path='y0.png')
        await J("clearTimeout(clerk.blink);const v=document.querySelector('#store .scene');v.dataset.eye='shut'"); await pg.wait_for_timeout(300); await el.screenshot(path='y2.png')
        await J("clearInterval(clerk.type);const w=document.querySelector('#store .scene');w.dataset.eye='';w.dataset.look='r';mouth(.9)"); await pg.wait_for_timeout(300); await el.screenshot(path='y3.png')
        seen=await J("new Promise(r=>{const v=document.querySelector('#store .scene'),s=new Set();new MutationObserver(()=>s.add(v.dataset.eye+'/'+v.dataset.mouth)).observe(v,{attributes:true});blinkLater();say('いらっしゃいませ！');setTimeout(()=>r([...s].join(',')),9000)})"); print(seen)
        for k in ['charm','charmb','charma','kup','km1','km2','gcoffee','bpotion','kuji']:
            await J(f"(()=>{{const b=document.querySelector('#shelves .sbuy[data-k={k}]');b.click();b.click()}})()"); await pg.wait_for_timeout(250)
        print(await J("JSON.stringify([stats.pt,stats.charm,stats.charmB,stats.charmA,stats.kiraUp,stats.fav,stats.bag,stats.kira?.[0],stats.kira2?.[0]])"))
        await pg.wait_for_timeout(2500)
        await J("scrollTo(0,560)"); await pg.wait_for_timeout(300); await pg.screenshot(path='y4.png')
        await pg.set_viewport_size({'width':320,'height':640}); await J("scrollTo(0,0)"); await pg.wait_for_timeout(500); await pg.screenshot(path='y5.png')
        print(await J("document.documentElement.scrollWidth"))
        await pg.reload(timeout=90000,wait_until='domcontentloaded'); await pg.wait_for_function("typeof bestTeam!=='undefined'",timeout=90000); await pg.wait_for_timeout(1500)
        print('reload',await J("JSON.stringify([stats.pt,stats.charmB,stats.fav])"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
