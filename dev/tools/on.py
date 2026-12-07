import sys,asyncio,functools,threading,http.server,json
sys.path.insert(0,'/home/claude/tools'); import mockfb
from playwright.async_api import async_playwright
root='/home/claude/hoshi'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=root));threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/';fb=mockfb.start();fbu=f'http://127.0.0.1:{fb.server_port}'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
        errs=[];pages=[]
        for k,uid in enumerate(['aaa','bbb']):
            ctx=await b.new_context(viewport={'width':320,'height':568});await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}");pg=await ctx.new_page()
            pg.on('pageerror',lambda e,u=uid:errs.append(u+str(e)[:200]))
            async def route(r):
                if r.request.url.startswith(base) or r.request.url.startswith(fbu) or r.request.url.startswith('data:'): await r.continue_()
                else: await r.abort()
            await pg.route('**/*',route);await pg.goto(base+'index.html',timeout=90000,wait_until='domcontentloaded');await pg.wait_for_function("typeof FPS!=='undefined'",timeout=90000);await pg.wait_for_timeout(1500)
            await pg.evaluate(f"FB.db='{fbu}';net.tok='t';net.exp=Date.now()+1e8;net.me.uid='{uid}';net.me.name='テスト{k}';own[{[98,61][k]}]=3;own[5]=1;saveOwn()")
            pages.append(pg)
        A,B=pages;E=lambda pg,s:asyncio.wait_for(pg.evaluate(s),40)
        tap=lambda pg,txt:E(pg,f"[...document.querySelectorAll('#fps main button')].find(b=>b.textContent.includes('{txt}')).click()")
        for pg in pages: await E(pg,"FPS.open('net')")
        await A.screenshot(path='o0.png')
        await tap(A,'部屋を作る');await A.wait_for_function("document.querySelector('.fcode')",timeout=30000);await A.screenshot(path='o1.png')
        code=await E(A,"document.querySelector('.fcode').textContent")
        await E(B,f"document.querySelector('.fjoin input').value='{code}';document.querySelector('.fjoin button').click()")
        for pg in pages: await pg.wait_for_function("FPS.state&&FPS.state.on",timeout=40000)
        print('started',code,flush=True)
        for pg in pages: await pg.wait_for_function("FPS.state.count<=0",timeout=90000)
        info="(()=>{const s=FPS.state;return JSON.stringify({sc:s.score,me:[Math.round(s.me.x),Math.round(s.me.z),Math.round(s.me.hp),s.me.d],foe:s.ents[1]&&[Math.round(s.ents[1].x),Math.round(s.ents[1].z),Math.round(s.ents[1].hp),s.ents[1].d,s.ents[1].name],t:Math.round(s.t),over:s.over})})()"
        print('A',await E(A,info));print('B',await E(B,info))
        place=lambda pg,x,z,yaw,fire:E(pg,f"(()=>{{const s=FPS.state;if(!s||s.over)return;const P=s.me;if(P.alive){{P.x={x};P.z={z};P.yaw={yaw};P.pitch=-.08;P.inv=0;s.keys.Space={fire}}}}})()")
        # 村の開けた場所で向かい合う
        row=await E(A,"(()=>{const g=FPS.state.map.g;for(let r=1;r<g.length-1;r++)for(let c=2;c<10;c++)if([0,1,2,3].every(k=>!'#PB'.includes(g[r][c+k])))return [c*2+1,r*2+1]})()")
        x,z=row
        for it in range(90):
            if it==16: await E(B,'FPS.state.me.d=4')
            await place(A,x,z,1.5708,1);await place(B,x+6,z,-1.5708,0);await A.wait_for_timeout(700)
            if it==4: await A.screenshot(path='o2.png');await B.screenshot(path='o3.png');print('A',await E(A,info));print('B',await E(B,info),flush=True)
            if it%15==14: print(it,await E(A,info),await E(B,"JSON.stringify([FPS.state.score,FPS.state.me.d,Math.round(FPS.state.me.hp)])"),flush=True)
            if await E(A,"FPS.state.over"): break
        await A.wait_for_timeout(3000)
        print('A',await E(A,info));print('B',await E(B,info))
        await A.screenshot(path='o4.png');await B.screenshot(path='o5.png')
        for pg in pages: print(await E(pg,"JSON.stringify([stats.guns.on,stats.guns.ck,stats.pt,document.getElementById('fpstitle')?.textContent])"))
        print('DB',json.dumps(mockfb.DB.get('fpsRank'),ensure_ascii=False))
        await E(A,"document.querySelector('#fps .menu .quit').click()");await A.wait_for_timeout(2000);await A.screenshot(path='o6.png')
        await E(A,"FPS.close();setTab('book')");await A.wait_for_timeout(1500);await A.screenshot(path='o7.png')
        await E(A,"setTab('battle');bRank()");await A.wait_for_timeout(1500);await A.screenshot(path='o8.png')
        # ランダム対戦と降参
        await E(B,"FPS.close()")
        for pg in pages: await E(pg,"FPS.open('net')")
        await tap(A,'ランダム');await tap(B,'ランダム')
        for pg in pages: await pg.wait_for_function("FPS.state&&FPS.state.on",timeout=60000)
        print('random matched',flush=True);await A.wait_for_timeout(2500)
        await E(B,"document.querySelector('#fps .pz').click()");await B.wait_for_timeout(500);await E(B,"document.querySelector('#fps .menu .quit').click()")
        await A.wait_for_function("FPS.state.over",timeout=30000);await A.wait_for_timeout(1500)
        for pg in pages: print(await E(pg,"JSON.stringify([stats.guns.on,document.querySelector('#fps .menu h3')?.textContent])"))
        # 途中で閉じると次回負け
        await E(A,"FPS.close();FPS.open('net');stats.guns.on.pend=1;FPS.close();FPS.open('rank')");await A.wait_for_timeout(800);print('pend',await E(A,"JSON.stringify(stats.guns.on)"))
        print('left rooms',list(mockfb.DB.get('fpsRooms',{}).keys()),'queue',mockfb.DB.get('fpsQueue'))
        print('errors',len(errs),errs[:6])
        await b.close()
asyncio.run(main())
