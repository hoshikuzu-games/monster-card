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
        async def run(name,pick,shots,n=90):
            await J("stats.mode=1;stats.skip=false;stats.queue=[%s];showSkip();build()"%pick); await pg.wait_for_timeout(700)
            await J("void burst()"); last=None
            for i in range(n):
                await pg.wait_for_timeout(500)
                if i in shots: await pg.screenshot(path='%s%02d.png'%(name,i))
                v=await J("[state,inSpace(),!!standing,!!$('show').querySelector('#big,.lrhold')?.onclick&&!document.body.classList.contains('charging'),$('msg').textContent.slice(0,16)]")
                if v!=last: print(name,i,v); last=v
                if v[3] and i>5: break
            await pg.wait_for_timeout(2000); await pg.screenshot(path=name+'z.png')
        await J("stats.look={...stats.look,space:'random'};applyLook()")
        await run('L',"C.findIndex(c=>c[2]==='LR')",set(),120)
        await run('X',"C.findIndex(c=>c[2]==='XR')",set())
        await run('K',"SECRET",set())
        await J("void $('show').querySelector('#big').onclick()"); await pg.wait_for_timeout(8000); print('secret',await J("[state,!!document.querySelector('.enthroned'),!!standing]"))
        await run('N',"1",{5})
        await pg.mouse.move(180,500); await pg.mouse.down()
        for x2 in (220,270,320,360,372):
            await pg.mouse.move(x2,500); await pg.wait_for_timeout(30)
        await pg.mouse.up(); await pg.wait_for_timeout(1500)
        print('swipe',await J("[state,inSpace(),$('pack').style.opacity,$('pack').style.transform]"))
        await J("stats.mode=10;stats.unlocked={10:true};stats.paid={10:true};build()"); await pg.wait_for_timeout(500); await J("void burst()"); await pg.wait_for_timeout(5000); await pg.screenshot(path='ten.png')
        print('ten',await J("[state,at,got.length]"))
        await pg.set_viewport_size({'width':393,'height':750})
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
