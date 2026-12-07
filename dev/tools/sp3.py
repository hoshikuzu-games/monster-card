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
        async def run(name,cards,shots,limit):
            await J("stats.queue=%s;stats.skip=false;showSkip();build()"%cards); await pg.wait_for_timeout(700)
            await J("void $('auto').click()"); k=0; last=None
            for i in range(limit):
                await pg.wait_for_timeout(1000)
                v=await J("[state,at,got.length,inSpace(),!!document.querySelector('.autohint'),$('msg').textContent.slice(0,24)]")
                if i in shots: await pg.screenshot(path='%s%02d.png'%(name,i))
                if v!=last: print(name,i,v); last=v
                if state_end(v,i): break
        def state_end(v,i): return v[0]=='ready' and i>8
        lr=await J("C.findIndex(c=>c[2]==='LR'&&IMG[c[1]])")
        sec=await J("SECRET")
        await run('A','[1]',{},40)
        await run('K','[%d]'%sec,{3,12,14},40)
        await J("stats.mode=10;stats.pt=99999")
        await run('T','[1,2,3,4,5,6,7,8,9,%d]'%lr,{4,12,20,30,38,44},90)
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
