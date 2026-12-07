import asyncio,functools,threading,http.server
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);ctx=await b.new_context(viewport={'width':852,'height':393},has_touch=True,is_mobile=True);await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}");pg=await ctx.new_page()
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        async def r(x):
            if x.request.url.startswith(base):return await x.continue_()
            await x.abort()
        await pg.route('**/*',r);await pg.goto(base+'index.html');await pg.wait_for_timeout(4000);J=pg.evaluate
        await J("for(let i=0;i<40;i++)own[i]=1;FPS.open()");await pg.wait_for_timeout(800)
        await J("FPS.G().mode=2");await J("FPS.start()")
        await pg.wait_for_timeout(3000)
        await J("FPS.state.br.t=0")
        c=await ctx.new_cdp_session(pg);await c.send('Profiler.enable');await c.send('Profiler.start')
        await pg.wait_for_timeout(15000)
        pr=(await c.send('Profiler.stop'))['profile']
        import collections;self={};dt=pr['timeDeltas'];ids=pr['samples'];nm={n['id']:(n['callFrame']['functionName'],n['callFrame']['lineNumber']) for n in pr['nodes']}
        for i,d in zip(ids,dt):self[nm[i]]=self.get(nm[i],0)+d
        for k,v in sorted(self.items(),key=lambda x:-x[1])[:12]:print(k,round(v/1000))
        print(await J("(()=>{const s=FPS.state;return [s.ents.length,s.map.g.length,s.br&&s.br.mode,s.me.x|0,s.me.z|0,s.ents.filter(e=>e.alive).length]})()"))
        print(errs);await b.close()
asyncio.run(main())
