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
        print(await J("[R.N[1],R.LR[1],Object.values(R).reduce((a,v)=>a+v[1],0).toFixed(2),!!use3d()]"))
        await J("stats.queue=[82];stats.skip=false;showSkip();build()"); await pg.wait_for_timeout(1000)
        await J("void $('auto').click()")
        n=0
        for k in range(150):
            await pg.wait_for_timeout(250)
            st=await J("[!!document.querySelector('.lr3d'),!!document.querySelector('.lrhold'),!!document.querySelector('.lrhold.veil'),$('msg').textContent]")
            if st[0] and n<2: await pg.screenshot(path='L%d.png'%n); n+=1
            if st[1]: break
        for k in range(14):
            await pg.screenshot(path='L%d.png'%(2+k)); await pg.wait_for_timeout(350)
            if 'タップで次へ' in await J("$('msg').textContent") and await J("!!document.querySelector('.lrhold')"): break
        await pg.wait_for_timeout(2500); await pg.screenshot(path='Lz.png')
        print('count',2+k+1,await J("[$('msg').textContent,!!document.querySelector('.lrhold .d3'),!!document.querySelector('.rtags')]"))
        bx=await pg.locator('.lrhold').bounding_box(); x,y=bx['x']+bx['width']/2,bx['y']+bx['height']/2
        await pg.mouse.move(x,y); await pg.mouse.down(); await pg.mouse.move(x+80,y,steps=5); await pg.mouse.up(); await pg.wait_for_timeout(800)
        print('after drag',await J("state"))
        await pg.mouse.click(x,y); await pg.wait_for_timeout(2500)
        print('after tap',await J("[state,!!document.querySelector('.urdim'),$('new').children.length]"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
