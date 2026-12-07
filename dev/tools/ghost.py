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
        ctx=await b.new_context(viewport={'width':375,'height':720},has_touch=True,is_mobile=True); await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}"); pg=await ctx.new_page()
        errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
        async def route(r):
            if r.request.url.startswith(base) or r.request.url.startswith('data:'): await r.continue_()
            else: await r.abort()
        await pg.route('**/*',route)
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(5000)
        J=pg.evaluate
        await J("(()=>{for(let i=0;i<99;i++)own[i]=20;saveOwn();stats.skip=true;stats.look={...(stats.look||{}),box:'capsule'};stats.own_looks=stats.own_looks||{};saveStats()})()")
        await pg.reload(timeout=90000,wait_until='domcontentloaded'); await pg.wait_for_function("typeof bestTeam!=='undefined'",timeout=90000); await pg.wait_for_timeout(4000)
        await J("(()=>{capsule=true;$('pack').dataset.box='capsule';stats.skip=true;COST&&0;build()})()")
        cdp=await ctx.new_cdp_session(pg)
        async def touch(pts):
            await cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':pts[0][0],'y':pts[0][1]}]})
            for x,y in pts[1:]:
                await pg.wait_for_timeout(16); await cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x,'y':y}]})
            await cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
        async def center():
            await J("scrollTo(0,0)"); return await J("(()=>{const r=$('pack').getBoundingClientRect();return [r.left+r.width/2,r.top+200,r.top+seam(),r.left]})()")
        ST="[state,[...document.querySelectorAll('dialog[open],#modal:not([hidden]),#zoom:not([hidden]),#detail:not([hidden]),#view3d')].map(e=>e.id||e.tagName),document.body.innerText.includes('指で回せます')]"
        fx2=await J("FXS.find(f=>f[0]!=='tear')[0]")
        for fx in ['tear',fx2]:
            for kind in ['tap','swipe','double']:
                await J(f"(()=>{{stats.fx='{fx}';stats.fxOwn=stats.fxOwn||{{}};stats.fxOwn['{fx}']=1;saveStats();build()}})()"); await pg.wait_for_timeout(900)
                x,y,sy,l=await center()
                if kind=='tap': await touch([(x,y)])
                elif kind=='swipe': await touch([(l+20+k*14,sy) for k in range(18)])
                else:
                    await touch([(l+20+k*14,sy) for k in range(18)]); await pg.wait_for_timeout(120); await touch([(x,y)])
                await pg.wait_for_timeout(900)
                print(fx,kind,await J(ST),flush=True)
                await pg.screenshot(path=f'g_{fx}_{kind}.png')
                await pg.keyboard.press('Escape'); await J("document.querySelectorAll('.zoom,#zoom,.detail').forEach(e=>e.remove?.())")
                await pg.reload(timeout=90000,wait_until='domcontentloaded'); await pg.wait_for_function("typeof bestTeam!=='undefined'",timeout=90000); await pg.wait_for_timeout(2500)
                await J("(()=>{capsule=true;$('pack').dataset.box='capsule';stats.skip=true})()")
        # normal tap on a result card must still open details
        await J("(()=>{stats.fx='tear';build()})()"); await pg.wait_for_timeout(900)
        await J("startRip()"); await pg.wait_for_timeout(1200)
        r=await J("(()=>{const r=$('new').children[4].getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
        await touch([(r[0],r[1])]); await pg.wait_for_timeout(900); print('normal tap',await J(ST)); await pg.screenshot(path='g_normal.png')
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
