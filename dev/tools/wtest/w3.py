import functools,threading,http.server,time,json
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
S='/tmp/claude-0/s/329869043495/scratchpad/shots/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:200]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    J("document.getElementById('tut')?.remove()");J("for(let i=0;i<40;i++)own[i]=3;saveOwn();stats.adv=null")
    J("ADV.open()");pg.wait_for_function("document.querySelector('#adv .atitle')",timeout=300000)
    J("document.querySelector('#adv [data-a=go]')?.click()");pg.wait_for_timeout(5000)
    def skip(n=40):
        for i in range(n):
            if J("document.querySelector('#adv .atalk').hidden"):break
            if J("document.querySelectorAll('#adv .advch button').length"):break
            J("ADV.debug.press('act')");pg.wait_for_timeout(150)
    skip();J("ADV.tod=.4")
    T=json.loads(J("JSON.stringify(ADV.debug.TOWNS)"))
    t=T[0];J(f"ADV.debug.tp({t['x']+2},{t['z']+6});ADV.debug.dist=70;ADV.debug.pitch=1.0;ADV.debug.yaw=3.9");pg.wait_for_timeout(6000);pg.screenshot(path=S+'w3_townaerial.png')
    J("ADV.debug.dist=11.5;ADV.debug.pitch=.5")
    # to elder
    J(f"ADV.debug.tp({t['x']-6},{t['z']+7});ADV.state.P.face=Math.PI")
    pg.wait_for_timeout(2500)
    J("ADV.debug.press('act')");pg.wait_for_timeout(1500)
    skip()
    print(J("document.querySelector('#adv .atalk p').textContent+' | '+[...document.querySelectorAll('#adv .advch button')].map(b=>b.textContent)"))
    t0=time.time();J("document.querySelector('#adv .advch button')?.click()");pg.wait_for_timeout(3000)
    print('equip',J("JSON.stringify(ADV.state.A.eq)+' ms='+ADV.state.A.ms"),round(time.time()-t0,1))
    J("ADV.debug.yaw=0");pg.wait_for_timeout(2500);pg.screenshot(path=S+'w3_equip1.png')
    # smith
    J(f"ADV.state.A.ms=3;ADV.debug.tp({t['x']-5},{t['z']-6.5});ADV.state.P.face=Math.PI");pg.wait_for_timeout(2500)
    J("ADV.debug.press('act')");pg.wait_for_timeout(1200)
    skip()
    J("document.querySelector('#adv .advch button')?.click()");pg.wait_for_timeout(4000);pg.screenshot(path=S+'w3_equip2.png')
    print(J("JSON.stringify(ADV.state.A.eq)+' ms='+ADV.state.A.ms"))
    J("ADV.debug.giveSet([['a',4],['h',3],['w',5],['s',3]],1)");pg.wait_for_timeout(5000);pg.screenshot(path=S+'w3_equip3.png')
    J("ADV.debug.giveSet([['a',2],['h',1]],1)");
    print(errs[:5]);b.close()
