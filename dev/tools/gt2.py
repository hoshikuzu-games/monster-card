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
        mk="[{id:'t1',t:'ar',r:3,a:[['power',30],['rapid',20],['mag',40]],n:'流星の針'}]"
        await J("window.ST=window.setTimeout;stats.pt=50000;FPS.open()"); await pg.wait_for_timeout(500)
        await J("window.setTimeout=()=>0;FPS.gachaShow("+mk+",'銃ガチャ');const s=document.querySelector('#fps .gstage');s.classList.add('landed','open');document.querySelector('#fps .gfx').style.setProperty('--c','#ffd23d')")
        await pg.wait_for_timeout(1500); await J("document.getAnimations().forEach(a=>{if(a.animationName==='gbeam'){a.pause();a.currentTime=800}})"); await pg.wait_for_timeout(300); await pg.screenshot(path='o1.png')
        await J("window.setTimeout=window.ST;document.querySelector('#fps .gfx').remove()")
        await J("FPS.gachaShow("+mk+",'銃ガチャ');document.querySelector('#fps .gskip').click()"); await pg.wait_for_timeout(3500); await pg.screenshot(path='o2.png')
        await J("document.querySelector('#fps .gok').click()")
        await pg.set_viewport_size({'width':720,'height':375}); await J("FPS.gachaShow("+mk+",'銃ガチャ')"); await pg.wait_for_timeout(1200); await pg.screenshot(path='l1.png'); await J("document.querySelector('#fps .gskip').click()"); await pg.wait_for_timeout(3500); await pg.screenshot(path='l2.png')
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
