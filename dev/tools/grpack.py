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
        await pg.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}")
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(6000)
        J=pg.evaluate
        await J("(()=>{stats.unlocked={3:1,5:1,10:1,30:1};stats.paid={3:1,5:1,10:1,30:1};stats.pt=100000;saveStats()})()")
        async def run(kind,mode,box,how):
            await J("(()=>{document.querySelector('#detail')?.remove();stats.look={...stats.look,space:'%s',box:'%s'};applyLook();stats.mode=%d;stats.skip=false;setTab('gacha');build();if(machine){machine=false;document.getElementById('machine').hidden=true;$('pack').classList.remove('away')}})()"%(kind,box,mode))
            await pg.wait_for_timeout(700)
            if how=='button': await J("void startRip()")
            else:
                b=await J("(()=>{const r=$('pack').getBoundingClientRect();return[r.left,r.top,r.width,seam()]})()")
                y=b[1]+(b[3]+90 if how=='cut' else b[3]-8)
                await pg.mouse.move(b[0]+8,y);await pg.mouse.down();await pg.mouse.move(b[0]+b[2]-4,y+3,steps=14);await pg.mouse.up()
            t0=time.time()
            while time.time()-t0<75:
                s=await J("[state,at,got.length,$('msg').textContent.slice(0,20),!!document.querySelector('.omen')]")
                if s[0]=='done': break
                if s[0]=='open': await pg.mouse.click(187,430)
                await pg.wait_for_timeout(350)
            s=await J("[state,document.body.classList.contains('inspace'),document.documentElement.classList.contains('locked'),$('new').children.length]")
            print(kind,mode,box,how,s,'errs',len(errs),round(time.time()-t0),flush=True)
        await J("R.GR[1]=1e9;setQueue(packNow(),[])")
        await J("(()=>{setTab('gacha');build();})()"); await pg.wait_for_timeout(700); await J("void startRip()")
        t0=time.time(); n=0
        while time.time()-t0<110:
            s=await J("[state,at,got.map(i=>C[i][2]).join(),$('big')?.dataset.r||'',document.querySelector('.rank')?.dataset.r||'']")
            if s[0]=='done': break
            if (s[3]=='GR' or s[4]=='GR') and n<3:
                await pg.wait_for_timeout(1500); await pg.screenshot(path='p%d.png'%n,timeout=90000); n+=1
            if s[0]=='open': await pg.mouse.click(187,430)
            await pg.wait_for_timeout(600)
        print(s,'shots',n,flush=True)
        await pg.wait_for_timeout(1500); await pg.screenshot(path='p9.png',timeout=90000)
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
