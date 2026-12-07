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
        print(await J("[SECRET,C.length,C[SECRET],bookN(),RANKS.join(), $('num').textContent, !!document.querySelector('#book [data-r=SECRET]'), $('table').textContent.includes('ゆーでぃ')]"))
        print('normal rolls secret hits:',await J("(()=>{let n=0;for(let k=0;k<20000;k++)if(drawPack('normal')===SECRET||drawPack('premium')===SECRET)n++;return n})()"))
        print('forced:',await J("(()=>{const o=Math.random;Math.random=()=>5e-8;const a=[draw(),...Object.keys(PACKS).map(k=>drawPack(k)),drawPack('normal',4)];Math.random=()=>2e-7;const b=drawPack('normal');Math.random=o;return [a,b===SECRET]})()"))
        await J("stats.queue=[SECRET];stats.pack='normal';stats.skip=false;showSkip();build()")
        await pg.wait_for_timeout(800)
        print('got',await J("got"))
        await J("$('auto').click()")
        for k,t in enumerate((7000,5000,5000,6000)):
            await pg.wait_for_timeout(t); await pg.screenshot(path=f's{k}.png')
        print(await J("[own[SECRET],stats.pt,$('msg').textContent,state]"))
        await J("document.querySelector('#big')?.click()"); await pg.wait_for_timeout(2500); await pg.screenshot(path='res.png')
        await J("setTab('book')"); await pg.wait_for_timeout(2000); await pg.screenshot(path='bk0.png'); await J("$('rackjump').scrollIntoView()"); await pg.wait_for_timeout(1500); await pg.screenshot(path='bk.png')
        await J("stats.bookView='list';bookView()"); await pg.wait_for_timeout(500); await pg.screenshot(path='bl.png')
        await J("showDetail(SECRET)"); await pg.wait_for_timeout(1500); await pg.screenshot(path='dt.png')
        print(await J("[$('num').textContent,!!document.querySelector('#detail .dbuy'),$('table').textContent.includes('ゆーでぃ'),(rates(),$('table').textContent.includes('0.00001%')),kinds()]"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
