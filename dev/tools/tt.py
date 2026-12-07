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
        await J("window.PI=r=>C.findIndex(c=>c[2]===r);own[MIOC]=40;own[PI('N')]=400;own[PI('XR')]=9;own[PI('SR')]=30;stats.pt=50000;saveStats();upDone();setTab('book');book()")
        await J("showDetail(MIOC)"); await W(9000); await J("document.querySelector('#detail').remove();showDetail(MIOC)"); await W(1500)
        await pg.screenshot(path='t0.png',timeout=90000)
        print('detail',await J("[!!document.querySelector('.totsubtn'),getComputedStyle(document.querySelector('#detail .merge')).display]"))
        await J("document.querySelector('.totsubtn').scrollIntoView({block:'center'})"); await W(300); await pg.screenshot(path='t1.png',timeout=90000)
        await J("document.querySelector('.totsubtn').click()"); await W(250); await pg.screenshot(path='t2.png',timeout=90000); await W(1800); await pg.screenshot(path='t3.png',timeout=90000)
        st="JSON.stringify([document.querySelector('#detail').className,document.querySelector('#detail .tnum')?.textContent,own[MIOC],aw[MIOC]||0,!!document.getElementById('zfx')])"
        print('room',await J(st))
        await J("window._r=Math.random;Math.random=()=>0.001;document.querySelector('#detail .dmerge').click();setTimeout(()=>Math.random=_r,50)"); await W(8000); print('merged',await J(st))
        await J("document.getElementById('zfx')?.click()"); await W(1500)
        await J("stats.xp={};own[MIOC]=60;stats.fuse={...stats.fuse};document.querySelector('#detail').scrollTop=0"); await W(300)
        for n in range(3):
            await J("document.querySelector('#detail .dmerge')?.click()"); await W(7000); await J("document.getElementById('zfx')?.click()"); await W(1200)
        print('after',await J(st)); await J("document.querySelector('#detail').scrollTop=0"); await pg.screenshot(path='t4.png',timeout=90000)
        await J("document.querySelector('#detail').scrollTop=9999"); await W(300); await pg.screenshot(path='t5.png',timeout=90000)
        await J("[...document.querySelectorAll('#detail .tface')].find(b=>!b.classList.contains('on')).click()"); await W(1200); print('switch',await J("[document.querySelector('#detail').dataset.totsu,document.querySelector('#detail .tbig span+span').textContent.slice(0,12)]"))
        await J("document.querySelector('#detail .tback').click()"); await W(800); print('back',await J("[!!document.querySelector('#detail'),document.querySelector('#detail').classList.contains('totsu'),!!document.querySelector('.totsubtn')]"))
        await J("document.querySelector('#detail .dclose').click()"); await W(300); await J("showDetail(MIOC)"); await W(500); print('reopen',await J("[document.querySelector('#detail').classList.contains('totsu')]"))
        # max level -> awakening / god pages
        await J("const i=PI('XR');window.X=i;own[i]=200;saveStats();document.querySelector('#detail').remove()")
        r=await J("(()=>{const s=String(vlv);return s.slice(0,200)})()"); print(r)
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
