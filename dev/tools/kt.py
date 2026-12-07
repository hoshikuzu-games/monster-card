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
        await J("(()=>{for(let i=0;i<99;i+=1)if(i%3!==1)own[i]=20;own[98]=30;saveOwn();stats.kira={98:12,0:9};stats.kira2={98:4};stats.bookGrid=true;stats.bookKind=0;saveStats()})()")
        await pg.reload(timeout=90000,wait_until='domcontentloaded'); await pg.wait_for_function("typeof bestTeam!=='undefined'",timeout=90000); await pg.wait_for_timeout(3000)
        await pg.click('#tabs button[data-tab=book]'); await pg.wait_for_timeout(1500); await J("$('book').scrollIntoView()"); await pg.wait_for_timeout(700); await pg.screenshot(path='k_grid.png')
        await J("showDetail(98)"); await pg.wait_for_timeout(1500); await pg.screenshot(path='k_d0.png')
        await J("document.querySelector('#detail .merge').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(500); await pg.screenshot(path='k_m0.png')
        S="JSON.stringify([own[98],varN(98,0),varN(98,1),varN(98,2),vlv(98,0),vlv(98,1),vlv(98,2),cpow(98),stats.kira[98],stats.kira2[98]])"
        print('before',await J(S))
        await J("Math.random=()=>0")
        await pg.click('#detail .mtab[data-k="1"]'); await pg.wait_for_timeout(400); await pg.click('#detail .dmerge'); await pg.wait_for_timeout(5000); print('kira merge',await J(S))
        await J("document.querySelector('#detail .merge').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(500); await pg.screenshot(path='k_m1.png')
        await pg.click('#detail .mtab[data-k="0"]'); await pg.wait_for_timeout(400); await pg.click('#detail .dmerge'); await pg.wait_for_timeout(5000); print('normal merge',await J(S))
        await pg.click('#detail .dclose')
        await J("bookGo(1)"); await pg.wait_for_timeout(800); print('bulk1',await J("[$('bulk').textContent,mergeable().length,varN(0,0),varN(0,1),vlv(0,0),vlv(0,1)]"))
        await J("$('bulk').click()"); await pg.wait_for_timeout(600); await pg.click('#detail .dmerge'); await pg.wait_for_timeout(5000); print('bulk kira',await J("[varN(0,0),varN(0,1),vlv(0,0),vlv(0,1),own[0]]"))
        await J("document.getElementById('detail')?.remove();$('book').scrollIntoView()"); await pg.wait_for_timeout(700); await pg.screenshot(path='k_kk.png')
        await J("bookGo(0);stats.bookGrid=false;bookView();window.scrollTo(0,0)"); await pg.wait_for_timeout(1500); await pg.screenshot(path='k_gal.png')
        await pg.reload(timeout=90000,wait_until='domcontentloaded'); await pg.wait_for_function("typeof bestTeam!=='undefined'",timeout=90000); await pg.wait_for_timeout(2000); print('after reload',await J(S))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
