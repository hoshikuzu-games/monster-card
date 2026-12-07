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
        await J("stats.pt=50000;stats.skip=0;saveStats();setTab('gacha')"); await pg.wait_for_timeout(500)
        await J("[...document.querySelectorAll('.pchip')].find(b=>b.classList.contains('kiraup')).click()"); await pg.wait_for_timeout(1500); await pg.screenshot(path='a.png')
        await J("[...document.querySelectorAll('.pchip')].find(b=>b.classList.contains('kkiraup')).click()"); await pg.wait_for_timeout(1500); await pg.screenshot(path='b.png')
        print(await J("JSON.stringify([packNow(),packCost(10),['normal','premium','kiraup','kkiraup'].map(k=>{let c=[0,0,0];for(let n=0;n<40000;n++)c[kiraRoll(k,false)]++;return c.map(v=>(v/400).toFixed(1))}),(()=>{let c=[0,0,0];for(let n=0;n<40000;n++)c[kiraRoll('kkiraup',true)]++;return c.map(v=>(v/400).toFixed(1))})()])"))
        pt=await J("stats.pt"); await J("$('auto').click()")
        await pg.wait_for_timeout(1000)
        for n in range(60):
            if await J("state==='done'"): break
            await pg.wait_for_timeout(1000); await J("document.getElementById('show')?.click()")
        print('open',await J("JSON.stringify([state,got.length,kiraAt,stats.pt])"),pt)
        await pg.screenshot(path='c.png')
        await J("setTab('rates');rates()"); await pg.wait_for_timeout(500); await J("[...document.querySelectorAll('#table small b')].find(e=>e.textContent.includes('キラキラアップ'))?.scrollIntoView()"); await pg.wait_for_timeout(300); await pg.screenshot(path='d.png')
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
