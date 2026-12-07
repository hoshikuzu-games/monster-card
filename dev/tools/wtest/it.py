import sys,asyncio,functools,threading,http.server
from playwright.async_api import async_playwright
root='/home/claude/hoshi'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=root))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
        ctx=await b.new_context(viewport={'width':393,'height':852},device_scale_factor=1,has_touch=True,is_mobile=True);await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}");pg=await ctx.new_page()
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
        async def route(r):
            if r.request.url.startswith(base) or r.request.url.startswith('data:'):await r.continue_()
            else:await r.abort()
        await pg.route('**/*',route);await pg.goto(base+'index.html');await pg.wait_for_timeout(4000);J=pg.evaluate
        await J("stats.pt=20000;for(const i of [0,5,20,40,58,61,86,90,98])own[i]=3;saveStats();saveOwn()")
        await J("FPS.open();const g=FPS.G();g.list=[{id:'gx',t:'ar',r:3,a:[],n:'テスト',d:1}];g.eq=['gx',''];g.diff=1;g.map=2;g.auto=0")
        await J("FPS.start()");await pg.wait_for_timeout(1500)
        await J("(()=>{const s=FPS.state;s.count=0;const P=s.api.P;P.inv=9;s.ents.forEach(o=>{if(o!==P){o.slow=99;o.cd=99;o.inv=0}});const es=s.ents.filter(e=>e.team===1);es.forEach((o,k)=>{const a=P.yaw+[0.0,.12,-.1][k],d=[8,9,10][k];o.x=P.x+Math.sin(a)*d;o.z=P.z-Math.cos(a)*d;o.hp=o.max;o.alive=true;o.react=-9});s.ents.forEach(o=>{if(!o.me)o.gn=0})})()")
        print('before',await J("(()=>{const s=FPS.state;return s.ents.filter(e=>e.team===1).map(e=>[Math.round(e.hp),Math.round(Math.hypot(e.x-s.api.P.x,e.z-s.api.P.z))])})()"))
        # グレネードを撃つ（Gキー）。軌道を確認
        print('P',await J("(()=>{const s=FPS.state,P=s.api.P;return [P.x,P.z,P.yaw,P.pitch,s.ents.filter(e=>e.team===1).map(e=>[e.x.toFixed(1),e.z.toFixed(1)])]})()"))
        await pg.keyboard.press('KeyG')
        for k in range(14):
            await pg.wait_for_timeout(150);print(await J("FPS.state.gr.filter(g=>g.own.me).map(g=>[+g.x.toFixed(1),+g.y.toFixed(1),+g.z.toFixed(1),+g.t.toFixed(2)])"))
        print('gr',await J("FPS.state.gr.map(g=>[+g.x.toFixed(1),+g.y.toFixed(1),+g.z.toFixed(1)])"),await J("FPS.state.api.P.gn"))
        await pg.screenshot(path='it1.png',timeout=150000)
        h0=await J("FPS.state.ents.filter(e=>e.team===1).map(e=>Math.round(e.hp))")
        for k in range(60):
            await pg.wait_for_timeout(500)
            r=await J("(()=>{const s=FPS.state;return [s.gr.length,s.ents.filter(e=>e.team===1).map(e=>Math.round(e.hp)),s.shake]})()")
            if k%3==0:print(k,r)
            if r[0]==0:break
        await pg.screenshot(path='it2.png',timeout=150000)
        # ポーション
        await J("FPS.state.api.P.hp=40");await pg.keyboard.press('KeyH');await pg.wait_for_timeout(1500)
        print('potion',await J("(()=>{const P=FPS.state.api.P;return [Math.round(P.hp),P.po,P.heal]})()"))
        # ウルト
        await J("FPS.state.ul=100");await pg.wait_for_timeout(200);await pg.screenshot(path='it3.png',timeout=150000)
        await pg.keyboard.press('KeyE');await pg.wait_for_timeout(600)
        print('ult',await J("[FPS.state.ult,FPS.state.ul]"));await pg.screenshot(path='it4.png',timeout=150000)
        # 敵がグレネードを投げるか
        await J("(()=>{const s=FPS.state;s.ent=0;s.ents.forEach(o=>{if(o.team===1){o.slow=0;o.cd=0}})})()")
        await pg.wait_for_timeout(8000)
        print('bot gren',await J("FPS.state.ents.map(e=>[e.name,e.gn,e.po])"),await J("FPS.state.score"))
        print('errors',len(errs),errs[:10]);await b.close()
asyncio.run(main())
