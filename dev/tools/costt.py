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
        print(await J("(()=>{const d={};C.forEach((c,i)=>{const k=cost(i);(d[k]||=[]).push(c[2])});return Object.entries(d).map(([k,v])=>k+':'+v.length)})()"))
        await J("(()=>{C.forEach((c,i)=>own[i]=1);saveOwn();setTab('battle');bDeck(withDiff(NPCS2[0]))})()")
        await pg.wait_for_timeout(1500)
        await pg.get_by_role('button',name='おまかせ').click(); await pg.wait_for_timeout(500)
        print(await J("[costLimit(),[...document.querySelectorAll('.bslot.on .cost')].map(e=>e.textContent),document.querySelector('.bcost').textContent,document.querySelector('.bbar .bgo').disabled]"))
        await pg.screenshot(path='c1.png')
        # 超えるカードは入らない
        await J("(()=>{document.querySelector('.bslot.on').click()})()")
        r=await J("(()=>{const d=[...document.querySelectorAll('.bdeck .c.overcost')];const n=document.querySelectorAll('.bslot.on').length;d[0]?.click();return[d.length,n,document.querySelectorAll('.bslot.on').length]})()"); print(r)
        await J("(()=>{showDetail(RUKI)})()"); await pg.wait_for_timeout(800); await pg.screenshot(path='c2.png')
        await J("(()=>{document.getElementById('detail')?.remove()})()")
        await pg.get_by_role('button',name='おまかせ').click(); await pg.wait_for_timeout(300); await J("document.querySelector('.bbar .bgo').click()"); await pg.wait_for_timeout(3000)
        print(await J("[bt.team.me.length,teamCost(bt.team.me.map(f=>f.i))]"))
        # 持ちカードが高コスト6枚だけの人
        await pg.reload(timeout=90000,wait_until='domcontentloaded'); await pg.wait_for_function("typeof bestTeam!=='undefined'",timeout=90000); await pg.wait_for_timeout(2000)
        print(await J("(()=>{own={};C.map((c,i)=>i).sort((a,b)=>cost(b)-cost(a)).slice(0,6).forEach(i=>own[i]=1);return[costLimit(),bestTeam(Object.keys(own).map(Number),cpow).length]})()"))
        await J("(()=>{towerBegin;setTab('battle');tw().run=null;bTower()})()"); await J("(()=>{C.forEach((c,i)=>own[i]=1);towerBegin()})()"); await pg.wait_for_timeout(800); print(await J("document.querySelector('.bcost')?.textContent"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
