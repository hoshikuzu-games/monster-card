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
        ctx=await b.new_context(viewport={'width':375,'height':720},device_scale_factor=3,has_touch=True,is_mobile=True); await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}"); pg=await ctx.new_page()
        errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
        async def route(r):
            if r.request.url.startswith(base) or r.request.url.startswith('data:'): await r.continue_()
            else: await r.abort()
        await pg.route('**/*',route)
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(5000)
        J=pg.evaluate
        await J("window.NF=C.map((c,i)=>i).filter(i=>IMG[C[i][1]]&&!FRIEND[C[i][1]]&&['XR','UR','SSR'].includes(C[i][2]));stats.pt=50000;own[0]=3;saveStats();saveOwn()")
        await pg.click('#tabs button[data-tab=shop]'); await pg.wait_for_timeout(1200)
        async def buy(k,t=700):
            q=f'#shelves .sbuy[data-k={k}]'
            await J(f"document.querySelector('{q}').scrollIntoView({{block:'center'}})")
            await J(f"document.querySelector('{q}').click();document.querySelector('{q}').click()"); await pg.wait_for_timeout(t)
            print(k,await J("JSON.stringify([stats.pt,stats.charm||0,$('bubble').textContent.slice(0,12)])"))
        await buy('charm'); await buy('kuji',500); await pg.wait_for_timeout(2300); await buy('bpotion')
        # 画像用: ミオの表情
        async def mio(fav,code,n):
            await J(f"scrollTo(0,0);stats.fav={fav};stats.love.got=mio.tier()*0+14;saveStats();document.querySelectorAll('.toast,.lvup').forEach(t=>t.remove());mio.face('{code}',60000);clearTimeout(clerk.idle);clearTimeout(clerk.blink);$('bubble').classList.add('hide')")
            await pg.wait_for_timeout(1300); await (await pg.query_selector('#store .scene')).screenshot(path=n+'.png')
        await mio(0,'o,1,e','m1'); await mio(0,'a,1,x','m2'); await mio(0,'s,2,h','m3'); await mio(0,'y,2,z','m4'); await mio(0,'t,2,k','m5')
        # 銃ガチャ
        await J("FPS.open();FPS.gachaShow([{id:'t9',t:'snipe',r:4,a:[['power',30],['rapid',20],['mag',40]],n:'流星の針'}],'銃ガチャ')")
        await pg.wait_for_timeout(300); await J("document.querySelector('#fps .gskip').click()"); await pg.wait_for_timeout(4000); await pg.screenshot(path='gun.png')
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
