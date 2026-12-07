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
        sim="(()=>{const c={n:0,l:0};for(let k=0;k<100000;k++){const i=draw();if(i===RUKI)c.n++;if(i===RUKIL)c.l++;const j=drawPack('premium');if(j===RUKI)c.n++;if(j===RUKIL)c.l++}return c})()"
        print('idx',await J("[RUKI,RUKIL,C.length,bookN(),all('LR'),poolOf('LR'),NETV]"))
        print('before',await J(sim))
        await J("(()=>{own[RUKI]=9999;stats.queue=[RUKI,RUKI,1];setTab('book');book();showDetail(RUKI)})()"); await pg.wait_for_timeout(800)
        await J("document.querySelector('.ruki').scrollIntoView({block:'center'})"); await pg.screenshot(path='r1.png')
        await J("rukiPromote()"); print('9999',await J("!!stats.ruki"))
        await J("(()=>{document.querySelector('#detail').remove();stats.bookGrid=1;book();document.querySelector('#book').scrollIntoView()})()"); await pg.wait_for_timeout(800); await pg.screenshot(path='r2.png')
        await J("(()=>{own[RUKI]=10000;showDetail(RUKI)})()"); await pg.wait_for_timeout(500)
        await J("document.querySelector('.ruki button').click()"); await pg.wait_for_timeout(1500); await pg.screenshot(path='r3.png')
        print('after',await J("[stats.ruki,own[RUKI],own[RUKIL],stats.queue.includes(RUKI),poolOf('LR'),poolOf('N').includes(RUKI),bookN()]"))
        print('draws',await J(sim))
        await pg.reload(); await pg.wait_for_timeout(6000)
        print('reload',await J("[stats.ruki,own[RUKIL]]"))
        await J("setTab('rates')"); await pg.wait_for_timeout(500)
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
