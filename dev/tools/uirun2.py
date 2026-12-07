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
        pg.on('pageerror',lambda e:(errs.append(str(e)[:200]),print('PAGEERR',str(e.stack)[:500],flush=True)))
        pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
        async def route(r):
            if r.request.url.startswith(base) or r.request.url.startswith('data:'): await r.continue_()
            else: await r.abort()
        await pg.route('**/*',route)
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(6000)
        J=pg.evaluate
        pre=sys.argv[2]
        await J("(()=>{for(let i=0;i<99;i+=3)own[i]=2;saveOwn();stats.pt=12345;saveStats()})()")
        clr="document.querySelectorAll('.toast,.achpop').forEach(e=>e.remove())"
        async def shot(n,w=1200):
            await pg.wait_for_timeout(w); await pg.screenshot(path=pre+n+'.png')
        await pg.click('[data-tab=battle]'); await shot('battle')
        await pg.click('[data-tab=look]'); await shot('look')
        await J("stats.look={...stats.look,bg:'sunset'};applyLook()"); await shot('rates')
        await J("stats.look={...stats.look,bg:'night'};applyLook()")
        await pg.click('[data-tab=gacha]'); await J("window.scrollTo(0,999)"); await shot('gacha')
        await J("scrollTo(0,0)"); await pg.click('#shopbtn'); await shot('book')
        await pg.reload(timeout=90000,wait_until='domcontentloaded'); await pg.wait_for_function("typeof bestTeam!=='undefined'",timeout=90000); await pg.wait_for_timeout(3000)
        await pg.click('[data-tab=battle]'); await J("(()=>{bStart(withDiff(NPCS2[0]),bestTeam(Object.keys(own).map(Number),cpow))})()"); await shot('ach',9000)
        print(await J("[document.documentElement.className,getComputedStyle(document.getElementById('tabs')).visibility]"))
        await pg.reload(timeout=90000,wait_until='domcontentloaded'); await pg.wait_for_function("typeof bestTeam!=='undefined'",timeout=90000); await pg.wait_for_timeout(3000)
        await J("(()=>{stats.unlocked={10:1};stats.paid={10:1};stats.mode=10;stats.skip=true;setTab('gacha');build();void startRip()})()")
        for k in range(40):
            if await J("state")=='done': break
            await pg.mouse.click(10,400); await pg.wait_for_timeout(500)
        await J(clr); await shot('set',2500)
        await J("(()=>{stats.skip=false;stats.mode=1;build();void startRip()})()"); await shot('deck',5000)
        print(await J("[state,document.documentElement.className,getComputedStyle(document.getElementById('tabs')).visibility]"))
        await pg.click('[data-tab=gacha]',timeout=1000) if False else None
        await shot('detail',100)
        print('errors',len(errs),errs[:10])
        await b.close()
import sys
asyncio.run(main())
