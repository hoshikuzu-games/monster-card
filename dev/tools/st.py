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
        await J("stats.pt=50000;own[0]=3;own[5]=4;saveStats();saveOwn()")
        await pg.click('#tabs button[data-tab=shop]'); await pg.wait_for_timeout(900); await pg.screenshot(path='st_a.png')
        await pg.wait_for_timeout(2500); await pg.screenshot(path='st_b.png')
        for w in (375,320):
            await pg.set_viewport_size({'width':w,'height':720}); await pg.wait_for_timeout(300)
            print(w,await J("JSON.stringify([document.documentElement.scrollWidth,[...document.querySelectorAll('#tabs button')].map(b=>[b.scrollWidth,b.clientWidth])])"))
        await pg.screenshot(path='st_320.png')
        await pg.set_viewport_size({'width':375,'height':720})
        async def buy(k,t=700):
            q=f'#shelves .sbuy[data-k={k}]'
            await J(f"document.querySelector('{q}').scrollIntoView({{block:'center'}})")
            await pg.click(q); await pg.click(q); await pg.wait_for_timeout(t)
            print(k,await J("JSON.stringify([stats.pt,stats.charm,stats.charmB,stats.charmA,stats.kiraUp,stats.fav,stats.bag,stats.kira?.[clerk.card],stats.kira2?.[clerk.card],clerk.card,$('bubble').textContent])"))
        for k in ['charm','charmb','charma','kup','km1','km2','gcoffee','gbento','bpotion']: await buy(k)
        await buy('kuji',500); await pg.screenshot(path='st_kuji.png'); await pg.wait_for_timeout(2200)
        await J("scrollTo(0,500)"); await pg.wait_for_timeout(300); await pg.screenshot(path='st_c.png')
        await J("scrollTo(0,document.body.scrollHeight)"); await pg.wait_for_timeout(300); await pg.screenshot(path='st_d.png')
        await J("scrollTo(0,0)"); await pg.click('#clerktap'); await pg.wait_for_timeout(450); await pg.screenshot(path='st_tap.png')
        await J("document.querySelector('#store .scene').classList.add('blink')"); await pg.wait_for_timeout(200); await pg.screenshot(path='st_blink.png')
        print('charm merge',await J("(()=>{const a=[stats.charm,stats.charmB];own[0]=50;merge(0,0);return JSON.stringify([a,stats.charm,stats.charmB])})()"))
        await buy('tSR',1500)
        print('after ticket',await J("JSON.stringify([state,p,stats.queue,document.querySelector('#tabs button.on').dataset.tab,$('msg').textContent])"))
        print('kup open',await J("stats.kiraUp"))
        await pg.screenshot(path='st_gacha.png')
        await pg.click('#tabs button[data-tab=gacha]'); await pg.wait_for_timeout(300)
        await J("$('shopbtn').click()"); await pg.wait_for_timeout(700); print('btn',await J("document.querySelector('#tabs button.on').dataset.tab"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
