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
        await J("(()=>{for(let i=0;i<99;i++)if(i%4!==1)own[i]=500;own[98]=500;lv[98]=5;saveOwn();stats.bookGrid=false;saveStats()})()")
        await pg.reload(timeout=90000,wait_until='domcontentloaded'); await pg.wait_for_function("typeof bestTeam!=='undefined'",timeout=90000); await pg.wait_for_timeout(3000)
        await pg.click('#tabs button[data-tab=book]'); await pg.wait_for_timeout(1800); await pg.screenshot(path='z_gal.png')
        await J("$('galwrap').scrollIntoView({block:'end'});scrollBy(0,120)"); await pg.wait_for_timeout(800); await pg.screenshot(path='z_gal2.png')
        await pg.click('#bookmode'); await pg.wait_for_timeout(600); await J("$('booktabs').scrollIntoView()"); await pg.wait_for_timeout(700); await pg.screenshot(path='z_grid.png')
        S="JSON.stringify([own[98],lv[98],aw[98]||0,godOf(98)])"
        await J("showDetail(98)"); await pg.wait_for_timeout(900); await J("document.querySelector('#detail .zpanel').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(600); await pg.screenshot(path='z_panel.png')
        await J("Math.random=()=>0"); await pg.click('#detail .dmerge'); await pg.wait_for_selector('#zfx',timeout=20000); await J("document.getAnimations().filter(a=>a.effect?.target?.closest?.('#zfx')).forEach(a=>{a.pause();a.currentTime=2000})"); await pg.screenshot(path='z_ok.png'); print('ok',await J(S))
        await pg.click('#zfx'); await pg.wait_for_timeout(1500); print('closed',await J("[!document.getElementById('zfx'),!!document.getElementById('detail')]"))
        await J("Math.random=()=>.999"); await pg.click('#detail .dmerge'); await pg.wait_for_selector('#zfx',timeout=20000); await J("document.getAnimations().filter(a=>a.effect?.target?.closest?.('#zfx')).forEach(a=>{a.pause();a.currentTime=1800})"); await pg.screenshot(path='z_ng.png'); print('ng',await J(S)); await pg.wait_for_timeout(5000); print('auto closed',await J("!document.getElementById('zfx')"))
        await J("(()=>{lv[98]=10;aw[98]=9;redetail(98);Math.random=()=>0})()"); await pg.wait_for_timeout(600); await pg.click('#detail .daw'); await pg.wait_for_selector('#zfx',timeout=20000); await J("document.getAnimations().filter(a=>a.effect?.target?.closest?.('#zfx')).forEach(a=>{a.pause();a.currentTime=2000})"); await pg.screenshot(path='z_aw.png'); await pg.click('#zfx'); await pg.wait_for_timeout(1500)
        await pg.wait_for_timeout(2500); print(await J("JSON.stringify([...document.querySelector('#detail .dgod').getBoundingClientRect().toJSON?[document.querySelector('#detail .dgod').getBoundingClientRect().toJSON()]:[], document.getAnimations().filter(a=>a.playState==='running'&&a.effect.target.closest?.('#detail')).map(a=>(a.animationName||'js')+':'+a.effect.target.className)])")); await J("document.querySelector('#detail .dgod').click()"); await pg.wait_for_selector('#zfx',timeout=20000); await J("document.getAnimations().filter(a=>a.effect?.target?.closest?.('#zfx')).forEach(a=>{a.pause();a.currentTime=2000})"); await pg.screenshot(path='z_god.png'); print('god',await J(S)); await pg.click('#zfx'); await pg.wait_for_timeout(1200)
        await J("document.querySelector('#detail .zpanel').scrollIntoView({block:'start'})"); await pg.wait_for_timeout(900); await pg.screenshot(path='z_panel2.png')
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
