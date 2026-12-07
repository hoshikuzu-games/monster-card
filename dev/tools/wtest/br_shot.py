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
        await J("""(()=>{const s=FPS.state,m=s.me,l=s.loot.find(x=>x.k==='gun'&&x.g.r>=2);m.x=l.x-5;m.z=l.z;m.yaw=Math.PI/2*1;s.br.mode='wait';s.br.t=.01;s.count=0;const g=s.loot.filter(x=>Math.hypot(x.x-m.x,x.z-m.z)<12).length;return g})()""")
        await pg.wait_for_timeout(1500)
        for yw in [-1.5707,1.5707,0,3.14]:
            await J("y=>{FPS.state.me.yaw=y}",yw);await pg.wait_for_timeout(300);await pg.screenshot(path='lt%d.png'%int(yw*10),timeout=150000)
        await b.close()
asyncio.run(main())
