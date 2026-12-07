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
        await pg.click('#trial button[data-n="SECRET"]')
        for k in range(60):
            await pg.wait_for_timeout(500)
            if await J("!!document.querySelector('#big')?.onclick&&state==='open'"): break
        print('big',await J("[document.querySelector('#big').dataset.r,$('msg').textContent]"))
        await J("window.log=[];$('big')")
        # 演出の途中を止めて撮る
        await J("document.querySelector('#big').onclick()")
        await pg.wait_for_timeout(900); await pg.screenshot(path='q0.png')
        print(await J("[!!document.querySelector('.kickblock'),$('msg').textContent,[...$('new').children].map(e=>e.dataset.r)]"))
        for n,t in (('q1',1700),):
            pass
        await J("window.P=setInterval(()=>{const a=document.getAnimations().filter(a=>a.effect?.target?.parentElement===$('new')&&a.effect.getTiming().duration===1050)[0];if(a){clearInterval(P);window.A=a;a.playbackRate=.05}},20)")
        await J("new Promise(r=>{const t=setInterval(()=>{if(window.A){clearInterval(t);r()}},50)})")
        await J("A.pause();A.currentTime=720"); await pg.wait_for_timeout(500); await pg.screenshot(path='q1.png')
        await J("A.playbackRate=1;A.play()"); await J("new Promise(r=>{const t=setInterval(()=>{if(document.querySelector('.kickword')){clearInterval(t);setTimeout(r,200)}},20)})"); await pg.screenshot(path='q2.png')
        await pg.wait_for_timeout(5000); await pg.screenshot(path='q3.png')
        print(await J("[!!document.querySelector('.kickblock'),$('msg').textContent,[...$('new').children].map(e=>e.dataset.r+' '+e.className),own[SECRET],$('num').textContent]"))
        # 10連とスキップ
        for skip in ('false','true'):
            await J("document.querySelector('#trial').classList.remove('off');build();stats.mode=10;stats.unlocked={10:true};stats.paid={10:true};stats.skip=%s;stats.queue=[1,2,3,4,SECRET,5,6,7,8,9];showSkip();build()"%skip)
            await pg.wait_for_timeout(500); await J("burst()")
            for k in range(200):
                if await J("state==='done'&&!document.querySelector('.kickblock')"): break
                await pg.wait_for_timeout(400); await J("state!=='done'&&document.querySelector('#big')?.onclick?.()")
            await pg.wait_for_timeout(1500); await pg.screenshot(path='m%s.png'%skip)
            print(skip,await J("[got.length,$('new').children.length,[...$('new').children].map(e=>e.dataset.r).join(),$('msg').textContent]"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
