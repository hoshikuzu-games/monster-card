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
        await J("(()=>{const k={},k2={};for(let i=0;i<98;i++)if(i%8){own[i]=9;k[i]=6;k2[i]=3}own[0]=9;saveOwn();stats.kira=k;stats.kira2=k2;stats.bookGrid=true;stats.bookKind=0;saveStats()})()")
        await pg.reload(timeout=90000,wait_until='domcontentloaded'); await pg.wait_for_function("typeof bestTeam!=='undefined'",timeout=90000); await pg.wait_for_timeout(3000)
        c=await ctx.new_cdp_session(pg); L={}
        c.on('LayerTree.layerTreeDidChange',lambda e: L.update(l=e.get('layers') or L.get('l',[])))
        await c.send('LayerTree.enable')
        async def stat(n):
            await pg.wait_for_timeout(1500)
            l=[x for x in L.get('l',[]) if x.get('drawsContent')]
            print(n,'layers',len(l),'MB@3x',round(sum(x['width']*x['height'] for x in l)*9*4/1e6),'anims',await J("document.getAnimations().filter(a=>a.playState==='running').length"),flush=True)
        await pg.click('#tabs button[data-tab=book]'); await pg.wait_for_timeout(1000)
        N="[$('book').querySelectorAll('.c').length,$('book').querySelectorAll('img').length,$('book').children.length,document.querySelectorAll('img').length,$('gal').children.length]"
        await J("$('booktabs').scrollIntoView()"); await stat('normal'); print(await J(N))
        for k in [2,1,0,2,1,0,2]:
            await pg.click(f'#booktabs button[data-k="{k}"]'); await stat('kind%d'%k); print(await J(N))
        await pg.screenshot(path='m_kk.png')
        mx=0
        for y in range(16):
            await J("scrollBy(0,600)"); await pg.wait_for_timeout(300); mx=max(mx,(await J(N))[0])
        await stat('scrolled'); print('max cards',mx,await J(N)); await pg.screenshot(path='m_mid.png')
        await J("$('booktabs').scrollIntoView()"); await pg.wait_for_timeout(900); print('back',await J(N)); await pg.screenshot(path='m_top.png')
        r=await J("(()=>{const r=$('book').querySelector('.c[data-i]').getBoundingClientRect();return [r.left+30,r.top+60]})()")
        await pg.touchscreen.tap(*r); await pg.wait_for_timeout(1200); print('detail',await J("!!document.getElementById('detail')"))
        await J("document.getElementById('detail')?.remove()"); await pg.click('#bookmode'); await pg.wait_for_timeout(1200); print('gallery',await J(N)); await pg.screenshot(path='m_gal.png')
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
