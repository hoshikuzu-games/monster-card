import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append((str(e)+' | '+(e.stack or ''))[:900]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:200]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    import time,random
    J("document.getElementById('tut')?.remove()")
    J("for(let i=0;i<40;i++)own[i]=1");J("FPS.open()");pg.wait_for_timeout(500);J("FPS.G().mode=2");pg.wait_for_timeout(800);J("FPS.start()");pg.wait_for_timeout(3000)
    print('started',J("!!document.querySelector('.fgame')"),errs[:2])
    last=None;t0=time.time()
    for k in range(160):
        pg.wait_for_timeout(500)
        tm=J("document.querySelector('.fgame .tm')?.textContent")
        if k%3==0:
            J("(()=>{const f=document.querySelector('.fgame .fire');if(f){f.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,pointerId:7}));setTimeout(()=>f.dispatchEvent(new PointerEvent('pointerup',{bubbles:true,pointerId:7})),200)}})()")
        for key in random.sample(['w','a','s','d'],1):pg.keyboard.down(key);pg.wait_for_timeout(150);pg.keyboard.up(key)
        if errs:print('ERR at',round(time.time()-t0),'s tm',tm);break
        if k%20==0:print(round(time.time()-t0),'s',tm)
    print(errs[:3]);print(J("(()=>{const s=FPS.state;return JSON.stringify({dead:s.dead,paused:s.paused,last:performance.now()-s.last,me:[s.me.hp,s.me.alive,s.me.x|0,s.me.z|0],keys:Object.keys(s).filter(k=>typeof s[k]!=='object').map(k=>k+'='+String(s[k]).slice(0,20))})})()"))
    pg.screenshot(path='/tmp/claude-0/s/329869043495/scratchpad/shots/br.png')
    b.close()
