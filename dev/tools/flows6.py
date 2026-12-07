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
        async def run(kind,mode,box,how):
            await J("(()=>{document.querySelector('#detail')?.remove();stats.look={...stats.look,space:'%s',box:'%s'};applyLook();stats.mode=%d;stats.skip=false;setTab('gacha');build();if(machine){machine=false;document.getElementById('machine').hidden=true;$('pack').classList.remove('away')}})()"%(kind,box,mode))
            await pg.wait_for_timeout(700)
            if how=='button': await J("void startRip()")
            else:
                b=await J("(()=>{const r=$('pack').getBoundingClientRect();return[r.left,r.top,r.width,seam()]})()")
                y=b[1]+(b[3]+90 if how=='cut' else b[3]-8)
                await pg.mouse.move(b[0]+8,y);await pg.mouse.down();await pg.mouse.move(b[0]+b[2]-4,y+3,steps=14);await pg.mouse.up()
            await pg.wait_for_timeout(1200)
            d=await J("[state,ripping,!!free,p,$('msg').textContent.slice(0,30),$('pack').className,Math.round(zone()),Math.round(seam())]")
            if d[0]=='ready' and not d[1]: print('NOT STARTED',d,await J("[muted,ac?.state,sounding(),!!cand,start,!!fing,document.elementFromPoint(187,$('pack').getBoundingClientRect().top+90)?.id,Math.round($('pack').getBoundingClientRect().top)]"),flush=True); await pg.screenshot(path='cut.png'); return
            t0=time.time()
            while time.time()-t0<75:
                s=await J("[state,at,got.length,$('msg').textContent.slice(0,20),!!document.querySelector('.omen')]")
                if s[0]=='done': break
                if s[0]=='open': await pg.mouse.click(187,430)
                await pg.wait_for_timeout(350)
            s=await J("[state,document.body.classList.contains('inspace'),document.documentElement.classList.contains('locked'),$('new').children.length]")
            print(kind,mode,box,how,s,'errs',len(errs),round(time.time()-t0),flush=True)
        for args in [('earth',1,'pack','button'),('star',10,'pack','swipe'),('galaxy',5,'pack','button'),('blackhole',1,'pack','swipe'),('blackhole',1,'pack','swipe'),('galaxy',30,'pack','button'),('blackhole',10,'pack','cut'),('blackhole',10,'pack','cut')]:
            await run(*args)
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
