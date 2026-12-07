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
        ctx=await b.new_context(viewport={'width':375,'height':720},device_scale_factor=2,has_touch=True,is_mobile=True); await ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch{}"); pg=await ctx.new_page()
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
        await J("document.querySelectorAll('.toast').forEach(t=>t.remove());document.querySelector('#tabs [data-tab=shop]').click()"); await W(1500); await J("document.querySelectorAll('.lvup,.toast').forEach(t=>t.remove());scrollTo(0,0)"); await pg.screenshot(path='shop.png')
        await pg.click('#romentry'); await W(2500); await pg.screenshot(path='title.png')
        await J("document.querySelector('#romance [data-a=new]').click()"); await W(700); await pg.screenshot(path='card.png'); await W(1800)
        await pg.mouse.click(180,650); await W(900); await pg.mouse.click(180,650); await W(200); await pg.mouse.click(180,650); await W(1500); await pg.screenshot(path='talk.png')
        for n in range(10):
            if await J("!!document.querySelector('#romance .rchoice.on')"): break
            await pg.mouse.click(180,650); await W(900)
        await pg.screenshot(path='choice.png'); await pg.click('#romance .rchoice button >> nth=0'); await W(1800); await pg.screenshot(path='react.png')
        shots=set()
        async def shot(n):
            try: await pg.screenshot(path=n,timeout=90000,animations='disabled')
            except Exception as x: print('shotfail',n,flush=True)
        AUTO="""([strategy,seen,tag])=>new Promise(res=>{let n=0;const f=()=>{const r=document.getElementById('romance');if(!r)return res('gone');if(r.querySelector('.rresult'))return res('res');if(++n>2500)return res('stuck '+JSON.stringify(romance.S&&[romance.S.day,romance.S.cur]));
          const i=r.querySelector('.rbar i');if(i){if(tag=='a'&&!seen.includes('mini'))return res('mini');const s=r.querySelector('.rbar s'),b=r.querySelector('.rmini button');const x=parseFloat(i.style.left),l=parseFloat(s.style.left),w=parseFloat(s.style.width);if(!b.disabled&&(x>=l&&x<=l+w||n%200==0))b.click();return setTimeout(f,15)}
          if(r.querySelector('.rchoice.on')){const b=[...r.querySelectorAll('.rchoice>button')],d=romance.S.day;if(!b.length)return setTimeout(f,50);if(d==8&&b[0].textContent.includes('付き合って'))b[strategy=='friend'?2:strategy=='wait'?1:0].click();else{let i=Math.random()*b.length|0;if(strategy=='best'){const t=['星、好き','雨がやんだら','公園','昼の月','話、聞くよ','また来る','明るい星','もっと聞き','練習台','明かりの少ない','手作り','傘に'];const k=b.findIndex(x=>t.some(v=>x.textContent.includes(v)));i=k>=0?k:0}b[i].click()}return setTimeout(f,60)}
          if(r.querySelector('.rcard.on'))return setTimeout(f,150);const g=r.dataset.bg;if(tag=='a'&&g&&!seen.includes(g)&&!r.querySelector('.rbox.off'))return res('bg:'+g);r.querySelector('.rbox')?.click();setTimeout(f,30)};f()})"""
        async def auto(strategy,tag):
            for k in range(30):
                st=await J(AUTO,[strategy,list(shots),tag]); print('..',tag,strategy,st,flush=True)
                if st=='res': return
                if st=='mini': shots.add('mini'); await shot('mini.png')
                elif st.startswith('bg:'):
                    g=st[3:]; shots.add(g); await J("romance.S.done&&romance.S.done()"); await W(300); await shot(f'bg_{g}.png')
                else: return
        pt0=await J("stats.pt")
        await auto('best','a'); await W(500); await shot('res.png')
        print(await J("JSON.stringify([stats.romance,stats.pt,stats.fav,romance.S&&{l:romance.S.l,t:romance.S.t,s:romance.S.s}])"),pt0,sorted(shots))
        for st_ in ['friend','wait','rand']:
            await J("document.querySelector('#romance .rresult button').click()"); await W(300); await J("document.querySelector('#romance [data-a=new]').click()"); await W(300)
            await auto(st_,'b'); print(st_,await J("JSON.stringify([Object.keys(stats.romance.ends),stats.pt,document.querySelector('.rresult b')?.textContent])"))
        # 中断と再開、回想
        await J("document.querySelector('#romance .rresult button').click()"); await J("document.querySelector('#romance [data-a=new]').click()"); await W(2200); await J("document.querySelector('#romance .rx').click()"); await W(500); await shot('title2.png')
        await J("document.querySelector('#romance [data-a=cont]').click()"); await W(2200); print('cont',await J("JSON.stringify([romance.S.day,romance.S.cur])"))
        await J("document.querySelector('#romance .rx').click()"); await J("document.querySelector('#romance [data-a=album]').click()"); await W(500); await shot('album.png')
        await J("document.querySelector('#romance .ralbum .got').click()"); await W(2000)
        for n in range(60):
            if await J("!!document.querySelector('#romance .ralbum')"): break
            await J("document.querySelector('#romance .rbox')?.click()"); await W(300)
        print('replay back',await J("!!document.querySelector('#romance .ralbum')"))
        await J("document.querySelector('#romance .ralbum .back').click();document.querySelector('#romance [data-a=close]').click()"); await W(500); print('closed',await J("[!document.getElementById('romance'),document.documentElement.style.overflow]"))
        await pg.reload(); await W(5000); print('persist',await J("JSON.stringify(stats.romance)"))
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
