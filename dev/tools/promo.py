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
        print(await J("JSON.stringify(C.map((c,i)=>[i,c[0],c[2],c[1]]).filter(([i,n,r,e])=>IMG[e]&&!FRIEND[e]&&['XR','UR','SSR','LR'].includes(r)))"))
        await J("window.NF=C.map((c,i)=>i).filter(i=>IMG[C[i][1]]&&!FRIEND[C[i][1]]&&['XR','UR','SSR'].includes(C[i][2]));const art=NF.map(i=>IMG[C[i][1]]);let k=0;for(const e in FRIEND)if(IMG[e])IMG[e]=art[k++%art.length]")
        await J("stats.pt=20000;for(const i of NF)own[i]=3;saveStats();saveOwn()")
        await J("net.me.name='ほしくず';net.me.uid='t';FPS.open()"); await pg.wait_for_timeout(700)
        print(await J("[...document.querySelectorAll('#fps nav button')].map(b=>b.dataset.p+':'+b.textContent).join()"))
        await J("const g=FPS.G();g.pick=NF[0];g.diff=1;[...document.querySelectorAll('#fps nav button')].find(b=>b.textContent.includes('対戦')).click()")
        await pg.wait_for_timeout(1200); await pg.screenshot(path='promo/online.png')
        await J("document.querySelector('#fps nav button[data-p=go]').click()"); await pg.wait_for_timeout(500)
        await J("FPS.start()"); await pg.wait_for_timeout(3000)
        place="(()=>{const s=FPS.state,P=s.api.P;P.hp=9999;const es=s.ents.filter(e=>e!==P).sort((a,b)=>(a.team===P.team)-(b.team===P.team));es.forEach((o,k)=>{o.inv=0;const d=[4.4,6.8,8.2,7.6,10.5][k],a=P.yaw+[0.03,-.24,.22,.25,-.2][k];o.x=P.x+Math.sin(a)*d;o.z=P.z-Math.cos(a)*d;o.alive=true;o.cd=3;o.slow=99;o.react=-3})})()"
        for n in range(4):
            await J(place); await pg.wait_for_timeout(700+n*350); await pg.screenshot(path=f'promo/game{n}.png')
        await J("FPS.close()")
        # pages
        await J("window.I=NF.find(i=>C[i][2]==='XR')??NF[0];own[I]=200;lv[I]=10;aw[I]=7;stats.kira={};saveOwn();saveStats();setTab('book')"); await pg.wait_for_timeout(600)
        P="document.querySelector('#detail .zpanel')"
        see="document.querySelector('#detail').scrollTop+="+P+".getBoundingClientRect().top-12"
        await J("document.querySelectorAll('.toast').forEach(t=>t.remove());showDetail(I)"); await pg.wait_for_timeout(5000)
        await J("document.querySelectorAll('.toast').forEach(t=>t.remove())"); await J(see); await pg.wait_for_timeout(400); await (await pg.query_selector('#detail .zpanel')).screenshot(path='promo/aw.png')
        await J("aw[I]=10;stats.god={...stats.god,[I]:3};redetail(I)"); await pg.wait_for_timeout(5000)
        await J("document.querySelectorAll('.toast').forEach(t=>t.remove())"); await J(see); await pg.wait_for_timeout(400); await (await pg.query_selector('#detail .zpanel')).screenshot(path='promo/god.png')
        print(await J("C[I][0]"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
