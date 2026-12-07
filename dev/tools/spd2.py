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
        print('spd',await J("(()=>{stats.xp={};const a=bStats(MIOC,cpow(MIOC));stats.xp={[MIOC]:55};const b=bStats(MIOC,cpow(MIOC));return JSON.stringify([a,b,NETV,Math.max(...C.map((c,i)=>i===MIOC?0:bStats(i,c[3]).spd))])})()"))
        await J("stats.xp={};own[MIOC]=1;saveStats();upDone()")
        await J("setTab('battle');(()=>{const n={...NPCS[0]};n.foes=npcTeam(n);bDeck(n)})()"); await W(2500); await J("(()=>{const x=[...document.querySelectorAll('.bstat')].map(e=>e.parentElement).find(d=>+d.dataset.i===MIOC)||document.querySelector('.bstat').parentElement;x.scrollIntoView({block:'center'})})()"); await W(800); await pg.screenshot(path='s2.png',timeout=90000); print('deck',await J("[...document.querySelectorAll('.bstat')].map(e=>e.textContent).slice(0,3).join('|')"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
