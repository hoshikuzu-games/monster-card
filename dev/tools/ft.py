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
        await pg.click('#tabs button[data-tab=battle]'); await pg.wait_for_timeout(600); await pg.screenshot(path='f0.png')
        await pg.click('.fpsbanner'); await pg.wait_for_timeout(1200); await pg.screenshot(path='f1.png')
        await pg.click('#fps nav button[data-p=gacha]'); await pg.wait_for_timeout(300); await pg.screenshot(path='f2.png')
        await J("(()=>{const b=document.querySelectorAll('#fps main .fgo')[1];b.click();b.click()})()"); await pg.wait_for_timeout(1500); await pg.screenshot(path='f3.png')
        await pg.click('#fps .fres>.fgo'); await pg.click('#fps nav button[data-p=draw]'); await pg.wait_for_timeout(300)
        r=await J("JSON.stringify(document.querySelector('#fps .fpad canvas').getBoundingClientRect())"); import json; r=json.loads(r)
        async def stroke(pts):
            await pg.mouse.move(r['x']+pts[0][0]*r['width']/360,r['y']+pts[0][1]*r['height']/220); await pg.mouse.down()
            for p in pts[1:]: await pg.mouse.move(r['x']+p[0]*r['width']/360,r['y']+p[1]*r['height']/220,steps=4)
            await pg.mouse.up()
        await stroke([(30,90),(250,90),(320,130),(280,160),(250,120),(210,120),(200,180),(170,175),(180,120),(60,115),(30,90)])
        await stroke([(100,100),(220,100)])
        await pg.screenshot(path='f4.png')
        await J("(()=>{const b=document.querySelector('#fps main .fgo.gold');b.click();b.click()})()"); await pg.wait_for_timeout(1200); await pg.screenshot(path='f5.png')
        print(await J("JSON.stringify([stats.pt,stats.guns.list.length,stats.guns.eq,Object.keys(JSON.parse(localStorage.hoshi_gunart)).length,JSON.parse(localStorage.hoshi_gunart)[stats.guns.eq[0]]?.length])"))
        await pg.click('#fps .fres>.fgo'); await pg.click('#fps nav button[data-p=arm]'); await pg.wait_for_timeout(500); await pg.screenshot(path='f6.png')
        await J("(()=>{const b=document.querySelectorAll('#fps .fgun.row')[1].querySelectorAll('.fact button')[1];b.click()})()")
        await pg.click('#fps nav button[data-p=go]'); await pg.wait_for_timeout(500); await pg.screenshot(path='f7.png')
        print('eq',await J("JSON.stringify(stats.guns.eq)"))
        await J("document.querySelector('#fps main>.fgo').click()"); await pg.wait_for_timeout(2500); await pg.screenshot(path='g1.png')
        await J("(()=>{const P=FPS.state.api.P,s=FPS.state;const o=s.ents.find(e=>e.team===1);o.x=P.x+Math.sin(P.yaw)*5;o.z=P.z-Math.cos(P.yaw)*5;o.inv=0;o.alive=true})()"); await pg.wait_for_timeout(400); await pg.screenshot(path='g2.png')
        for k in range(4):
            await pg.wait_for_timeout(5000); print(await J("(()=>{const s=FPS.state;return JSON.stringify([Math.round(s.t),s.score,s.ents.map(e=>[Math.round(e.x),Math.round(e.z),Math.round(e.hp),e.k])])})()")); await pg.screenshot(path=f'g{3+k}.png')
        cdp=await ctx.new_cdp_session(pg)
        before=await J("JSON.stringify([FPS.state.api.P.x,FPS.state.api.P.z,FPS.state.api.P.yaw])")
        await J("Object.assign(FPS.state.api.P,{alive:true,hp:500})")
        async def T(t,pts): await cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y,'id':i} for x,y,i in pts]})
        await T('touchStart',[(90,520,1)]); await T('touchMove',[(90,470,1)]); await T('touchStart',[(90,470,1),(300,300,2)]); await T('touchMove',[(90,470,1),(240,300,2)]); await pg.wait_for_timeout(900); await pg.screenshot(path='g7.png'); await T('touchEnd',[])
        print('touch',before,await J("JSON.stringify([FPS.state.api.P.x,FPS.state.api.P.z,FPS.state.api.P.yaw])"))
        await J("document.querySelector('#fps .pz').click()"); await pg.wait_for_timeout(500); await pg.screenshot(path='g8.png')
        await J("document.querySelector('#fps .menu .fgo').click()"); await J("FPS.state.score[0]=11;FPS.state.t=.2"); await pg.wait_for_timeout(2500); await pg.screenshot(path='g9.png')
        print('end',await J("JSON.stringify([stats.pt,stats.guns.w,stats.guns.l,stats.guns.k])"))
        await pg.set_viewport_size({'width':720,'height':375}); await J("document.querySelector('#fps .menu .fgo').click()"); await pg.wait_for_timeout(3000); await pg.screenshot(path='gl.png')
        await J("document.querySelector('#fps .pz').click()"); await J("document.querySelector('#fps .menu .quit').click()"); await pg.wait_for_timeout(500); await pg.click('#fps .fx'); await pg.wait_for_timeout(300)
        print('closed',await J("JSON.stringify([!!document.getElementById('fps'),document.documentElement.classList.contains('fpson'),FPS.state])"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
