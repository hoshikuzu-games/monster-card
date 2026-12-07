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
        pg.set_default_timeout(90000)
        async def shot(n):
            try: await pg.screenshot(path=n,timeout=90000)
            except Exception: print('shotfail',n)
        AUTO="""([strategy,seen,tag])=>new Promise(res=>{let n=0;const f=()=>{const r=document.getElementById('romance');if(!r)return res('gone');if(r.querySelector('.rresult'))return res('res');if(++n>2500)return res('stuck '+JSON.stringify(romance.S&&[romance.S.day,romance.S.cur]));
          const i=r.querySelector('.rbar i');if(i){if(tag=='a'&&!seen.includes('mini'))return res('mini');const s=r.querySelector('.rbar s'),b=r.querySelector('.rmini button');const x=parseFloat(i.style.left),l=parseFloat(s.style.left),w=parseFloat(s.style.width);if(!b.disabled&&(x>=l&&x<=l+w||n%200==0))b.click();return setTimeout(f,15)}
          const mm=r.querySelector('.rmem');if(mm){if(mm.classList.contains('go'))mm.querySelector('.mclose').click();return setTimeout(f,200)}const mg=r.querySelector('.mgo');if(mg){window.nmm=(window.nmm||0)+1;mg.click();return setTimeout(f,200)}if(r.querySelector('.rchoice.on')){const b=[...r.querySelectorAll('.rchoice>button')],d=romance.S.day;if(!b.length)return setTimeout(f,50);if(d==8&&b[0].textContent.includes('付き合って'))b[strategy=='friend'?2:strategy=='wait'?1:0].click();else{let i=Math.random()*b.length|0;if(strategy=='best'){const t=['星、好き','雨がやんだら','公園','昼の月','話、聞くよ','また来る','明るい星','もっと聞き','練習台','明かりの少ない','手作り','傘に'];const k=b.findIndex(x=>t.some(v=>x.textContent.includes(v)));i=k>=0?k:0}b[i].click()}return setTimeout(f,60)}
          if(r.querySelector('.rcard.on'))return setTimeout(f,150);const g=r.dataset.bg;if(tag=='a'&&g&&!seen.includes(g)&&!r.querySelector('.rbox.off'))return res('bg:'+g);r.querySelector('.rbox')?.click();setTimeout(f,30)};f()})"""
        for strat in ('best','rand'):
            await J("stats.fav=0;stats.romance={ends:{},cur:null,clear:0};stats.set={...stats.set,lite:true};saveStats();romance.close();romance.open();document.querySelector('#romance [data-a=new]').click()"); await W(1900)
            for k in range(4):
                st=await J(AUTO,[strat,[],'b']); print('full',strat,st,await J("JSON.stringify([window.nmm,Object.keys(stats.romance.mem||{}),Object.keys(stats.romance.ends)])"),flush=True)
                if st=='res': break
        print('errors',len(errs),errs[:10])
        await b.close()
asyncio.run(main())
