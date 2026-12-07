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
        async def shot(n,w=1200):
            await pg.wait_for_timeout(w); await pg.screenshot(path='b_'+n+'.png')
        print('tut first',await J("!!document.getElementById('tut')"))
        await shot('tut1')
        for k in range(2): await pg.click('#tut .tnext_')
        await shot('tut3',500)
        await pg.click('#tut .tnext_'); await pg.click('#tut .tnext_'); print('closed',await J("[!!document.getElementById('tut'),localStorage.hoshi_tut]"))
        await J("(()=>{for(let i=0;i<99;i+=2)own[i]=2;saveOwn();stats.pt=12345;saveStats()})()")
        await pg.reload(timeout=90000,wait_until='domcontentloaded'); await pg.wait_for_function("typeof bestTeam!=='undefined'",timeout=90000); await pg.wait_for_timeout(3000)
        print('tut again',await J("!!document.getElementById('tut')"))
        await pg.click('[data-tab=set]'); await pg.click('#tutbtn'); print('from settings',await J("!!document.getElementById('tut')")); await pg.click('#tut .tskip')
        await J("(()=>{setTab('battle');bStart(withDiff(NPCS2[0]),bestTeam(Object.keys(own).map(Number),cpow))})()")
        await shot('vs',2500); await shot('main',9000)
        await pg.click('#bfull .cmd.fight'); await shot('moves',900)
        await pg.click('#bfull .cmd.move >> nth=0'); await shot('turn',1700); 
        await pg.wait_for_function("bt&&!bt.busy",timeout=60000); await shot('after',800)
        await pg.click('#bfull .cmd.swap'); await shot('swap',800); await pg.click('#bfull .cmd.back')
        await pg.click('#bfull .cmd.item'); await shot('item',800); await pg.click('#bfull .cmd.back')
        await J("(()=>{bt.gauge.me=100;bCommand()})()"); await shot('sp',800)
        await pg.click('#bfull .cmd.run'); await shot('run',600); await pg.click('#bfull .cmd.run'); await shot('end',5000)
        await pg.set_viewport_size({'width':320,'height':568}); await J("(()=>{setTab('battle');bStart(withDiff(NPCS2[0]),bestTeam(Object.keys(own).map(Number),cpow))})()"); await shot('small',12000)
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
