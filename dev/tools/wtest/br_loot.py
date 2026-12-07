import asyncio,functools,threading,http.server
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);ctx=await b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}");pg=await ctx.new_page()
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        async def r(x):
            if x.request.url.startswith(base):return await x.continue_()
            await x.abort()
        await pg.route('**/*',r);await pg.goto(base+'index.html');await pg.wait_for_timeout(4000);J=pg.evaluate
        await J("for(let i=0;i<40;i++)own[i]=1;FPS.open()");await pg.wait_for_timeout(800)
        await J("FPS.G().mode=2");await J("FPS.start()")
        await pg.wait_for_timeout(6000)
        print(await J("(()=>{const s=FPS.state;return [s.ents.length,s.map.g.length,s.br&&s.br.mode,s.me.x|0,s.me.z|0,s.ents.filter(e=>e.alive).length]})()"))
        print('loot',await J("(()=>{const s=FPS.state;return [s.loot.length,s.loot.filter(l=>l.k==='gun').length]})()"))
        print('pick',await J("""(async()=>{const s=FPS.state,m=s.me,l=s.loot.find(x=>x.k==='hp'),a=s.loot.find(x=>x.k==='ar');m.hp=40;m.x=l.x;m.z=l.z;await new Promise(r=>setTimeout(r,500));const h=m.hp;m.x=a.x;m.z=a.z;await new Promise(r=>setTimeout(r,500));return [h,m.arm,s.loot.length]})()"""))
        print('air',await J("""(async()=>{const s=FPS.state;s.br.mode='wait';s.br.t=.01;await new Promise(r=>setTimeout(r,600));const had=!!s.air;s.air&&(s.air.t=.05);await new Promise(r=>setTimeout(r,900));return [had,!!s.air,s.loot.filter(l=>l.k==='gun'&&l.g.r>=2).length]})()"""))
        await J("document.querySelector('.fgame .jp').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))");await pg.wait_for_timeout(250)
        print('jump',await J("[FPS.state.me.jy,FPS.state.me.vy]"))
        await J("document.querySelector('.fgame .pr').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))");await pg.wait_for_timeout(1500)
        print('prone',await J("[FPS.state.me.stance,FPS.state.me.eyeH]"));await pg.screenshot(path='br2.png',timeout=150000)
        # ゾーンを縮めて外に出す
        await J("(()=>{const b=FPS.state.br;b.r=5;b.cx=5;b.cz=5})()");await pg.wait_for_timeout(5000)
        print('hp',await J("[FPS.state.me.hp,FPS.state.me.max,FPS.state.ents.filter(e=>e.alive).length]"))
        await J("FPS.state.ents.forEach(e=>{if(e.team===1)e.hp=0.1})");await pg.wait_for_timeout(8000)
        print('over',await J("[FPS.state.over,FPS.state.ents.filter(e=>e.alive).length]"),errs);await pg.screenshot(path='br3.png',timeout=150000);await b.close()
asyncio.run(main())
