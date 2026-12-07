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
        await J("(()=>{const c=document.createElement('canvas');c.width=360;c.height=220;const x=c.getContext('2d');x.strokeStyle='#2b2f45';x.lineWidth=10;x.strokeRect(40,70,230,50);x.strokeRect(230,120,40,60);localStorage.hoshi_gunart=JSON.stringify({gx:c.toDataURL()})})()")
        await J("FPS.open();const g=FPS.G();g.list=[{id:'gx',t:'ar',r:3,a:[['boom',20]],n:'テスト',d:1}];g.eq=['gx',''];g.diff=1")
        await pg.wait_for_timeout(500); await J("document.querySelector('#fps nav button[data-p=go]').click()"); await pg.wait_for_timeout(700); await pg.screenshot(path='h0.png')
        await J("FPS.start()"); await pg.wait_for_timeout(2500); await pg.screenshot(path='h1.png')
        place="(()=>{const s=FPS.state,P=s.api.P;const es=s.ents.filter(e=>e!==P);es.forEach((o,k)=>{o.inv=0;const d=[4,6.5,9,7,11][k],a=P.yaw+[0.02,-.3,.25,.2,-.12][k];o.x=P.x+Math.sin(a)*d;o.z=P.z-Math.cos(a)*d;o.alive=true;o.cd=3;o.slow=99;o.react=-3})})()"
        await J(place); await pg.wait_for_timeout(300); await pg.screenshot(path='h2.png'); await pg.wait_for_timeout(1500); await pg.screenshot(path='h3.png')
        await J("(()=>{const s=FPS.state,P=s.api.P;P.hp=9999;s.ents.forEach(o=>{if(o!==P){o.cd=0;o.slow=0}})})()")
        await pg.wait_for_timeout(2500); await pg.screenshot(path='h4.png')
        res=await J("new Promise(r=>{let n=0;const s=FPS.state;const f=()=>{if(++n<60)requestAnimationFrame(f);else r(JSON.stringify([Math.round(s.t),s.score,s.ents.map(e=>[Math.round(e.x),Math.round(e.z),Math.round(e.hp),e.k,e.d])]))};f()})"); print(res)
        await pg.set_viewport_size({'width':720,'height':375}); await pg.wait_for_timeout(2500); await pg.screenshot(path='h5.png')
        await pg.set_viewport_size({'width':375,'height':720}); await J("FPS.G().map=1;FPS.start&&0"); await J("FPS.state&&FPS.close();FPS.open();FPS.start()"); await pg.wait_for_timeout(2500); await pg.screenshot(path='h6.png')
        for n in range(6): await J("FPS.close();FPS.open();FPS.start()"); await pg.wait_for_timeout(300)
        print('restart ok',await J("!!FPS.state"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
