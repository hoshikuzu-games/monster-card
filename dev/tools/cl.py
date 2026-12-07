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
        ctx=await b.new_context(viewport={'width':375,'height':720},device_scale_factor=2,has_touch=True,is_mobile=True); await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1');if(!localStorage.getItem('hoshi2')){localStorage.setItem('hoshi2',JSON.stringify({own:{0:5,5:12,60:2},lv:{5:2},used:{5:8},aw:{}}))}}catch{}"); pg=await ctx.new_page()
        errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
        async def route(r):
            if r.request.url.startswith(base) or r.request.url.startswith('data:'): await r.continue_()
            else: await r.abort()
        await pg.route('**/*',route)
        await pg.goto(base+'index.html'); await pg.wait_for_timeout(5000)
        J=pg.evaluate
        print('init',await J("JSON.stringify([stats.xp,clvOf(0),clvOf(5),clvOf(60),cpow(0),C[0][3],cost(0),[1,2,3,5,6,9,10,14,15,5050].map(n=>{const o=stats.xp;stats.xp={0:n};const l=clvOf(0);stats.xp=o;return l})])"))
        print('own',await J("JSON.stringify([own[0],own[5],lv[5],used[5]])"))
        # 開封
        await J("stats.skip=1;stats.queue=[0,0,0,0,0];stats.pack='normal';stats.unlocked[5]=1;stats.mode=5;stats.pt=1000;saveStats();build()"); await pg.wait_for_timeout(800)
        before=await J("JSON.stringify([stats.xp[0]||0,clvOf(0),cpow(0),bStats(0,cpow(0)).hp,got.length])")
        await J("$('auto').click()")
        for n in range(60):
            if await J("state==='done'"): break
            await pg.wait_for_timeout(1000); await J("document.getElementById('show')?.click()")
        await pg.wait_for_timeout(1500)
        print('open',before,await J("JSON.stringify([state,got,stats.xp[0],clvOf(0),cpow(0),bStats(0,cpow(0)).hp,openNote,document.querySelectorAll('#new .rlv').length])"))
        await J("document.querySelectorAll('.toast').forEach(t=>t.remove());scrollTo(0,0)"); await pg.screenshot(path='a.png')
        await J("stats.xp={...stats.xp,0:120,5:20,60:5000};saveStats();setTab('book')"); await pg.wait_for_timeout(500)
        await J("showDetail(0)"); await pg.wait_for_timeout(1200); await J("document.querySelectorAll('.toast').forEach(t=>t.remove());document.querySelector('#detail .clvbox').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(400); await pg.screenshot(path='b.png')
        await J("document.getElementById('detail').remove();const w=document.createElement('div');w.id='tw';w.style.cssText='position:fixed;inset:0;z-index:99;background:#112;padding:30px;display:grid;grid-template-columns:140px 140px;gap:20px;align-content:start';w.append(card(0),card(5),card(60),card(1));document.body.append(w)"); await pg.wait_for_timeout(500); await pg.screenshot(path='c.png')
        print('big',await J("JSON.stringify([clvOf(60),cpow(60),bStats(60,cpow(60)).hp,myPower(),cost(60)])"))
        # オンライン対戦の読み込みで力が削られないこと
        print('net',await J("(()=>{document.getElementById('tw').remove();stats.xp[0]=500;const team=[0,5,60,1,2,3].map(i=>[i,cpow(i)]);netStart({role:'h',code:'123456'},{seed:5,host:{name:'a',team,bag:{}},guest:{name:'b',team,bag:{}}});return JSON.stringify([team.map(t=>t[1]),bt.team.me.map(f=>f.pw),bt.team.foe.map(f=>f.max)])})()"))
        await pg.reload(); await pg.wait_for_timeout(5000); print('reload',await J("JSON.stringify([stats.xp[0],clvOf(0),own[0]])"))
        await J("FPS.open()"); await pg.wait_for_timeout(500); await J("FPS.start()"); await pg.wait_for_timeout(2000); print('fps',await J("JSON.stringify(FPS.state.ents.map(e=>e.max))"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
