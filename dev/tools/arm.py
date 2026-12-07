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
        W=pg.wait_for_timeout
        async def shot(n): await pg.screenshot(path=n,timeout=90000)
        await J("stats.pt=90000;saveStats();FPS.open()"); await W(300)
        tab="[...document.querySelectorAll('#fps nav button')].find(b=>b.dataset.p==='arm').click()"
        await J(tab); await W(1200); await shot('a0.png'); print('empty',await J("[document.querySelectorAll('.awall').length,document.querySelectorAll('.ahook[data-id]').length]"))
        for i in range(2):
            await J("FPS.pull(10)"); await W(300); await J("document.querySelector('#fps .gskip').click()"); await W(300); await J("document.querySelector('#fps .fres .fgo').click()"); await W(200)
        await J(tab); await W(1500); await shot('a1.png'); print('walls',await J("document.querySelector('.abar span').textContent"))
        await J("document.querySelectorAll('.awall')[0].querySelectorAll('.ahook[data-id]')[2].click()"); await W(900); await shot('a2.png'); print('sel',await J("document.querySelector('.aname').textContent"))
        r=await J("(()=>{const r=document.querySelector('.aview').getBoundingClientRect();return[r.x,r.y,r.width,r.height]})()")
        y=r[1]+200; await pg.mouse.move(300,y); await pg.mouse.down(); await pg.mouse.move(200,y,steps=5); await W(600); await shot('a3.png'); await pg.mouse.move(60,y,steps=4); await pg.mouse.up(); await W(900); await shot('a4.png'); print('after swipe',await J("[document.querySelector('.abar span').textContent,document.querySelector('.aname').textContent]"))
        await J("document.querySelectorAll('.abar button')[1].click()"); await W(700); await J("(()=>{const h=[...document.querySelectorAll('.awall')].map(w=>w);})()")
        # 装備・引き直し・売却
        await J("(()=>{const w=[...document.querySelectorAll('.awall')].find(p=>p.style.transform.includes('rotateY(0deg)'));w.querySelector('.ahook[data-id]').click()})()"); await W(300)
        name=await J("document.querySelector('.aname').textContent"); await J("document.querySelector('.adet .fact button').click()"); await W(500)
        print('equip',name,await J("JSON.stringify([stats.fps?.eq,[...document.querySelectorAll('.adet .fact button')].map(b=>b.textContent),document.querySelector('.abar span').textContent,document.querySelector('.aname').textContent])"))
        await J("document.querySelector('.aview').scrollIntoView()"); await shot('a5.png')
        await J("document.querySelector('#fps').scrollTop=9999"); await W(300); await shot('a6.png')
        n0=await J("document.querySelector('#fps .fnote').textContent")
        await J("const b=[...document.querySelectorAll('.adet .fact button')][3];b.click();document.querySelectorAll('.adet .fact button')[3].click()"); await W(600); print('sell',n0,'->',await J("document.querySelector('#fps .fnote').textContent"))
        await pg.set_viewport_size({'width':720,'height':375}); await J(tab); await W(700); await shot('a7.png')
        await J("FPS.close()"); await W(500)
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
