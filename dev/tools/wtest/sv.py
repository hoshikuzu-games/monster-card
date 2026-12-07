import asyncio,functools,threading,http.server,json
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);ctx=await b.new_context(viewport={'width':393,'height':852},device_scale_factor=1.5,has_touch=True,is_mobile=True);await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}");pg=await ctx.new_page()
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:200]))
        db={}
        async def r(x):
            u=x.request.url
            if u.startswith(base):return await x.continue_()
            if 'signUp' in u:return await x.fulfill(json={'idToken':'t','refreshToken':'r','localId':'me1','expiresIn':'3600'})
            if 'firebasedatabase' in u:
                path=u.split('.app/')[1].split('.json')[0]
                if x.request.method=='PUT':db[path]=x.request.post_data;return await x.fulfill(json=json.loads(x.request.post_data))
                return await x.fulfill(json=None)
            await x.abort()
        await pg.route('**/*',r);await pg.goto(base+'index.html');await pg.wait_for_timeout(4000);J=pg.evaluate
        await J("for(let i=0;i<30;i++)own[i]=1;FPS.open()");await pg.wait_for_timeout(800)
        await J("FPS.G().mode=1;FPS.G().map=0;FPS.G().diff=0");await pg.evaluate("FPS.start()")
        for k in range(60):
            await pg.wait_for_timeout(2500)
            w=await J("(()=>{const s=FPS.state;return s&&s.sv?[s.sv.w,s.sv.pend,s.ents.filter(e=>e.team===1&&e.alive).length,s.ents.length]:null})()")
            if w and w[0]>=1:break
        print('wave',w);await pg.screenshot(path='sv1.png',timeout=150000)
        # 敵を全滅させて次のWAVEへ
        await J("FPS.state.ents.filter(e=>e.team===1).forEach(e=>{e.alive=false;e.fall=1})")
        for k in range(60):
            await pg.wait_for_timeout(2500)
            w=await J("(()=>{const s=FPS.state;return [s.sv.w,s.sv.pend,s.ents.filter(e=>e.team===1&&e.alive).length,s.ents.length]})()")
            if w[0]>=2:break
        print('wave2',w);await pg.screenshot(path='sv2.png',timeout=150000)
        # プレイヤーを3回倒す
        for k in range(80):
            r_=await J("(()=>{const s=FPS.state;if(s.over)return 'over';const P=s.me;if(P.alive){P.hp=1;P.max=Math.max(P.max,1)}else P.resp=Math.min(P.resp,.05);return P.d})()")
            if r_=='over':break
            await pg.wait_for_timeout(1500)
        await pg.wait_for_timeout(4000);print('end',r_,await J("[FPS.G().sbest,FPS.G().sk]"));await pg.screenshot(path='sv3.png',timeout=150000)
        print('db',list(db),errs);await b.close()
asyncio.run(main())
