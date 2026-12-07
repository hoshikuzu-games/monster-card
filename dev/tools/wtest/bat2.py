import asyncio,functools,threading,http.server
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
        async def r(x):
            if x.request.url.startswith(base):return await x.continue_()
            await x.abort()
        await pg.route('**/*',r);await pg.goto(base+'index.html');await pg.wait_for_timeout(3500);J=pg.evaluate
        await J("for(let i=0;i<C.length;i++)own[i]=1")
        await J("""()=>{setTab('battle')}""");await pg.wait_for_timeout(500)
        await J("""()=>{const o=Math.random;const mine=[];for(let i=0;i<C.length&&mine.length<TEAM;i+=Math.floor(C.length/TEAM))mine.push(i);BQ=0;bStart(NPCS[0],mine);bt.field=FIELDS[0];showField();bt.fsay=0;abIn('me')}""")
        await pg.wait_for_timeout(2500)
        print("R",errs,await J("[bt.field?.n,!!document.querySelector(\".bfield\"),document.querySelector(\"#bfull\")?1:0]"));await b.close()
asyncio.run(main())
