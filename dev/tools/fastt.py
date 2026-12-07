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
        import time
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(6000)
        J=pg.evaluate
        await J("(()=>{stats.unlocked={3:1,5:1,10:1,30:1};stats.paid={3:1,5:1,10:1,30:1};stats.pt=100000;saveStats()})()")
        await J("(()=>{window.seenAt=[];const n=next;window.next=function(){seenAt.push([at,state]);return n.apply(this,arguments)}})()")
        async def run(mode,spd,turn,tap):
            await J("(()=>{stats.set={...stats.set,spd:%d,turn:%d};stats.mode=%d;stats.skip=false;setTab('gacha');build();seenAt=[]})()"%(spd,turn,mode))
            await pg.wait_for_timeout(700); await J("void startRip()"); t0=time.time(); first=None; ats=set(); taps=0
            while time.time()-t0<100:
                s=await J("[state,at,got.length,$('show').hidden]")
                if s[0]=='done': break
                if s[0]=='open' and not s[3] and s[1]>0:
                    if first is None: first=time.time()
                    ats.add(s[1])
                    if tap: await pg.mouse.click(12,640); taps+=1
                else:
                    if s[0]=='open': await pg.mouse.click(12,640)
                await pg.wait_for_timeout(120)
            n=await J("seenAt.map(x=>x[0])")
            s=await J("[state,at,got.length]")
            print('mode',mode,'spd',spd,'turn',turn,'tap',tap,s,'cards',round(time.time()-(first or t0),1),'taps',taps,'calls',len(n),'order_ok',n==list(range(len(n))),n[:6],flush=True)
        await run(10,0,0,True)
        await run(10,0,1,False)
        await run(10,2,1,False)
        await run(10,2,1,False)
        await run(5,1,1,False)
        await run(30,2,1,False)
        await run(1,0,0,True)
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
