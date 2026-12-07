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
        async def run(name,pick,shots,n=60,step=450):
            await J("stats.mode=1;stats.skip=false;stats.queue=[%s];showSkip();build()"%pick); await pg.wait_for_timeout(700)
            await J("void burst()"); last=None;after=0
            for i in range(n):
                await pg.wait_for_timeout(step)
                if i<shots: await pg.screenshot(path='%s%02d.png'%(name,i))
                v=await J("[state,at,inSpace(),!!$('show').querySelector('#big,.lrhold')?.onclick,$('msg').textContent.slice(0,16)]")
                if v!=last: print(name,i,v); last=v
                if v[3]: break
            await pg.wait_for_timeout(2500); await pg.screenshot(path=name+'z.png')
        await run('U',"C.findIndex(c=>c[2]==='UR'&&IMG[c[1]])",34)
        await pg.wait_for_timeout(9000); print('stays',await J("[state,!!$('show').querySelector('#big'),!!document.querySelector('.autohint')]"))
        await J("void $('show').querySelector('#big').onclick()"); await pg.wait_for_timeout(1500); print('tap',await J("state"))
        await run('N',"1",0)
        for r in ('SSR','LR','XR'):
            await run(r[0]+'q',"C.findIndex(c=>c[2]==='%s')"%r,0,90)
        await run('K',"SECRET",0)
        await J("void $('show').querySelector('#big').onclick()"); await pg.wait_for_timeout(8000); await pg.screenshot(path='Kk.png'); print('secret',await J("[state,!!document.querySelector('.enthroned')]"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
