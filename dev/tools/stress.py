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
        pg.on('pageerror',lambda e:(errs.append(str(e)[:200]),print('PAGEERR',str(e.stack)[:700],flush=True)))
        pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
        async def route(r):
            if r.request.url.startswith(base) or r.request.url.startswith('data:'): await r.continue_()
            else: await r.abort()
        await pg.route('**/*',route)
        import random,time
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(6000)
        J=pg.evaluate
        await J("(()=>{stats.unlocked={3:1,5:1,10:1,30:1};stats.paid={3:1,5:1,10:1,30:1};stats.pt=100000;stats.look={...stats.look,space:'star'};saveStats();setTab('gacha');build()})()")
        state="[state,ripping,at,got.length,document.body.className,document.documentElement.className,$('msg').textContent,!!document.querySelector('#show #big'),$('show').hidden,stats.mode,!!document.getElementById('space'),document.querySelectorAll('.omen,.kickblock,.urdim,#detail,#spanel').length]"
        modes=[1,3,5,10,30]
        async def mash(sec,swipe=True):
            end=time.time()+sec
            while time.time()<end:
                x,y=random.randint(5,370),random.randint(60,715)
                r=random.random()
                if swipe and r<.2:
                    await pg.mouse.move(x,y);await pg.mouse.down();await pg.mouse.move(random.choice([3,372]),y+random.randint(-40,40),steps=3);await pg.mouse.up()
                else: await pg.mouse.click(x,y)
                await pg.wait_for_timeout(random.randint(10,90))
        t_all=time.time(); it=0
        while time.time()-t_all<430:
            it+=1
            await J("(()=>{document.querySelector('#detail')?.remove();if(state==='done')build();setTab('gacha');if(state==='ready'&&!ripping&&p===0){stats.mode=%d;stats.skip=false;build()}})()"%random.choice(modes))
            await pg.wait_for_timeout(random.choice([0,50,300]))
            r=random.random()
            if r<.5: await J("startRip()")
            else:
                b=await J("(()=>{const r=$('pack').getBoundingClientRect();return[r.left,r.top,r.width]})()")
                await pg.mouse.move(b[0]+5,b[1]+45);await pg.mouse.down();await pg.mouse.move(b[0]+b[2],b[1]+48,steps=8);await pg.mouse.up()
            await mash(random.choice([1,3,6]))
            # 後はやさしくタップして終わりまで進める
            last=None;since=time.time();begin=time.time()
            while True:
                s=await J(state)
                if s[0]=='done' or (s[0]=='ready' and not s[1]): break
                key=str(s)
                if key!=last: last=key;since=time.time()
                if time.time()-since>14:
                    print('STUCK it',it,s,flush=True); await pg.screenshot(path='stuck.png'); break
                if time.time()-begin>60: print('slow',s,flush=True);break
                await pg.mouse.click(187,500); await pg.wait_for_timeout(250)
            if 'STUCK' and time.time()-since>14 and s[0]!='done': break
            s=await J(state)
            if s[0]=='ready' and ('inspace' in s[4] or 'locked' in s[5]): 
                await pg.wait_for_timeout(1500); s=await J(state)
                if s[0]=='ready' and not s[1] and ('inspace' in s[4] or 'locked' in s[5]): print('BAD ready',it,s,flush=True); await pg.screenshot(path='stuck.png'); break
        print('iterations',it)
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
