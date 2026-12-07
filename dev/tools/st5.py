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
        ctx=await b.new_context(viewport={'width':375,'height':720},device_scale_factor=2,has_touch=True,is_mobile=True); await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}"); pg=await ctx.new_page()
        errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
        async def route(r):
            if r.request.url.startswith(base) or r.request.url.startswith('data:'): await r.continue_()
            else: await r.abort()
        await pg.route('**/*',route)
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(5000)
        J=pg.evaluate
        await J("stats.pt=50000;stats.fav=20;own[0]=5;saveStats();saveOwn()")
        await pg.click('#tabs button[data-tab=shop]'); await pg.wait_for_timeout(3500); el=await pg.query_selector('#store .scene'); await el.screenshot(path='z.png')
        await J("say('いつものですか？ ふふ。')"); await pg.wait_for_timeout(200); await el.screenshot(path='z2.png')
        print(await J("$('mhole').getAttribute('ry')"))
        await J("$('shelves').querySelector('.kuji').scrollIntoView()"); await pg.wait_for_timeout(500); await pg.screenshot(path='z3.png')
        await J("Math.random=()=>0.5;document.querySelector('[data-k=kuji]').click();document.querySelector('[data-k=kuji]').click()"); await pg.wait_for_timeout(500); await pg.screenshot(path='z4.png')
        await J("setTab('gacha')"); await pg.wait_for_timeout(300); await J("document.documentElement.classList.add('lite');setTab('shop');storeEnter()"); await pg.wait_for_timeout(800); await el.screenshot(path='z5.png')
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
