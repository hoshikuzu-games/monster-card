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
        pg=await b.new_page(viewport={'width':375,'height':720})
        errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
        async def route(r):
            if r.request.url.startswith(base) or r.request.url.startswith('data:'): await r.continue_()
            else: await r.abort()
        await pg.route('**/*',route)
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(8000)
        print('boot left:',await pg.evaluate("!!document.querySelector('#boot')"))
        await pg.screenshot(path='top.png')
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(6000)
        J=pg.evaluate
        print(await J("[Math.max(...C.map(c=>c[3])),C.filter(c=>c[3]>=120).map(c=>c[0]),RANKS.join(),Object.values(R).reduce((a,v)=>a+v[1],0),C[82],R.LR,ACH.length]"))
        print('LR% in 200k',await J("(()=>{let n=0;for(let k=0;k<200000;k++)if(C[drawPack('normal')][2]==='LR')n++;return n/2000})()"))
        await J("stats.queue=[82];stats.pack='normal';stats.skip=false;showSkip();build()"); await pg.wait_for_timeout(1200); await pg.screenshot(path='l0.png')
        await J("$('auto').click()"); seen=[]
        for k in range(60):
            await pg.wait_for_timeout(500)
            t=await J("[$('msg').textContent,document.querySelector('.rank')?.textContent||'',document.querySelector('#big')?.dataset.r||'']")
            if not seen or seen[-1]!=t: seen.append(t)
            if t[1]=='LR': await pg.screenshot(path='l1.png')
            if 'タップで次へ' in t[0]: break
        print(seen); await pg.wait_for_timeout(1500); await pg.screenshot(path='l2.png')
        await J("next()"); await pg.wait_for_timeout(2000)
        await J("setTab('book')"); await J("$('rackjump').scrollIntoView()"); await pg.wait_for_timeout(1800); await pg.screenshot(path='l3.png')
        await J("rates();setTab('rates')"); await pg.wait_for_timeout(500); await pg.screenshot(path='l4.png')
        print(await J("[innerWidth,document.documentElement.scrollWidth,$('num').textContent]"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
