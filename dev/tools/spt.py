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
        await J("(()=>{stats.unlocked={3:1,5:1,10:1,30:1};stats.paid={3:1,5:1,10:1,30:1};stats.pt=100000;saveStats();setTab('set')})()")
        await pg.wait_for_timeout(500); await pg.screenshot(path='s1.png')
        await pg.click('[data-spd="2"]'); await pg.click('[data-turn="1"]')
        print(await J("[stats.set.spd,stats.set.turn]"))
        async def run(mode,spd,turn,tap,limit):
            await J("(()=>{stats.set={...stats.set,spd:%d,turn:%d};stats.mode=%d;stats.skip=false;setTab('gacha');build()})()"%(spd,turn,mode))
            await pg.wait_for_timeout(800); await J("void startRip()"); t0=time.time(); first=None; lastat=0
            while time.time()-t0<limit:
                s=await J("[state,at,got.length]")
                if s[0]=='done': break
                if s[1]>0 and first is None: first=time.time()
                if tap or (s[0]=='open' and s[1]==0): await pg.mouse.click(187,430)
                await pg.wait_for_timeout(250)
            e=time.time(); s=await J("[state,at,got.length]")
            print('mode',mode,'spd',spd,'turn',turn,'tap',tap,s,'intro',round((first or e)-t0,1),'cards',round(e-(first or e),1),flush=True)
        await run(10,0,1,False,80)
        await run(10,2,1,False,80)
        await run(30,2,1,False,100)
        await run(1,2,0,False,25)
        await pg.wait_for_timeout(1000)
        print('after', await J("(async()=>{const a=performance.now(),b=realNow();await new Promise(r=>setTimeout(r,500));return[Math.round(performance.now()-a),Math.round(realNow()-b),state]})()"))
        # 切った時のキラ
        for tier in (1,2):
            await J("(()=>{stats.set={...stats.set,spd:0,turn:0};window.kiraRoll=()=>%d;stats.mode=1;stats.skip=false;setTab('gacha');build()})()"%tier)
            await pg.wait_for_timeout(900)
            b=await J("(()=>{const r=$('pack').getBoundingClientRect();return[r.left,r.top,r.width,seam()]})()")
            y=b[1]+b[3]+90
            await pg.mouse.move(b[0]+8,y);await pg.mouse.down();await pg.mouse.move(b[0]+b[2]-4,y+3,steps=14);await pg.mouse.up()
            t0=time.time()
            while time.time()-t0<60:
                if await J("!!document.querySelector('#show .cutcard')"): break
                await pg.mouse.click(5,300) if await J("state==='open'&&at===0") else None
                await pg.wait_for_timeout(300)
            await pg.wait_for_timeout(2000); await pg.screenshot(path='cut%d.png'%tier)
            print(tier,await J("[state,(document.getElementById('big')||{}).className,[...document.querySelectorAll('#big .half')].map(h=>h.className+':'+h.querySelectorAll(':scope>.kfx').length),document.querySelectorAll('#big>.kfx').length]"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
