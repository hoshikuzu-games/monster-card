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
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:200]))
        async def r(x):
            if x.request.url.startswith(base):return await x.continue_()
            await x.abort()
        await pg.route('**/*',r);await pg.goto(base+'index.html');await pg.wait_for_timeout(3500);J=pg.evaluate
        await J("for(let i=0;i<40;i++)own[i]=1;FPS.open()");await pg.wait_for_timeout(600)
        await J("[...document.querySelectorAll('#fps nav button')].find(b=>b.textContent==='お絵描き').click()");await pg.wait_for_timeout(500)
        print('pal',await J("[!!document.querySelector('#fps .fcpick input[type=color]'),document.querySelectorAll('#fps .ftools button').length,[...document.querySelectorAll('#fps .fseg button')].map(b=>b.textContent).filter(t=>/ネオン|ミリタリー/.test(t)).join()]"))
        await J("[...document.querySelectorAll('#fps .fseg button')].find(b=>b.textContent==='ネオン').click()");await pg.wait_for_timeout(400)
        print('neon',await J("document.querySelectorAll('#fps .ftools button').length"))
        await pg.screenshot(path='cp.png',timeout=150000)
        await J("[...document.querySelectorAll('#fps nav button')].find(b=>b.textContent==='出撃').click()");await pg.wait_for_timeout(300)
        await J("FPS.G().mode=2");await J("FPS.start()");await pg.wait_for_timeout(5000)
        print('hud',await J("[!!document.querySelector('.fgame .ds'),!!document.querySelector('.fgame .stam'),FPS.state.me.stam]"))
        # クレートの前に置いて前進
        print('climb',await J("""(async()=>{const s=FPS.state,m=s.me,g=s.map.g,CSZ=2;let f=null;
          for(let r=3;r<g.length-3&&!f;r++)for(let c=3;c<g[0].length-4;c++){if(g[r][c]==='B'&&g[r][c-1]==='.'&&g[r][c-2]==='.'&&g[r][c+1]==='.'&&g[r][c-3]==='.'){f=[c,r];break}}
          m.x=(f[0]-1)*CSZ+1;m.z=f[1]*CSZ+1;m.yaw=Math.PI/2;m.vy=0;m.jy=0;s.br.t=1e9;s.keys.KeyW=true;const out=[];const st=m.stam;
          for(let i=0;i<14;i++){await new Promise(r=>setTimeout(r,100));out.push(+m.jy.toFixed(2))}s.keys.KeyW=false;return [f,out.join(','),st,m.stam|0,!!m.clm,m.x.toFixed(1)]})()"""))
        print('dash',await J("""(async()=>{const s=FPS.state,m=s.me;m.jy=0;m.x=300;m.z=300;m.stam=100;let x0=m.x,z0=m.z;s.keys.KeyW=true;await new Promise(r=>setTimeout(r,800));const d1=Math.hypot(m.x-x0,m.z-z0);x0=m.x;z0=m.z;document.querySelector('.fgame .ds').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));await new Promise(r=>setTimeout(r,800));const d2=Math.hypot(m.x-x0,m.z-z0);const st=m.stam;m.stam=3;await new Promise(r=>setTimeout(r,500));s.keys.KeyW=false;return [d1.toFixed(2),d2.toFixed(2),st|0,!!m.dash,!!m.tired,m.stam.toFixed(1)]})()"""))
        print(errs);await b.close()
asyncio.run(main())
