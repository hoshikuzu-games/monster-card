import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);ctx=b.new_context(viewport={'width':393,'height':700},device_scale_factor=2,has_touch=True,is_mobile=True);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:200]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    S='/tmp/claude-0/s/329869043495/scratchpad/shots/'
    J("document.getElementById('tut')?.remove()");J("for(let i=0;i<40;i++)own[i]=3;saveOwn()")
    J("ADV.open()");pg.wait_for_function("document.querySelector('#adv .atitle')",timeout=120000)
    J("document.querySelector('#adv [data-a=go]')?.click()");pg.wait_for_timeout(1500)
    J("document.querySelector('#adv .ahud').style.display='none'")
    def shot(n,js,w=3500):
        J(js);pg.wait_for_timeout(w);pg.screenshot(path=S+n)
    shot('t1.png',"ADV.tod=.34;const P=ADV.state.P;P.x=-105;P.z=160;P.face=3.3;const e=ADV.debug.spawnEnemy('wolf',P.x-1.2,P.z-4,8);e.stag=99;e.face=0.4;ADV.debug.dist=5.5;ADV.debug.yaw=0.25;ADV.debug.pitch=.18")
    shot('t2.png',"for(const e of [...ADV.state.ens])ADV.debug.kill(e);ADV.tod=.75;const P=ADV.state.P;P.x=-90;P.z=110;P.face=3.0;const e=ADV.debug.spawnEnemy('golem',P.x+1.5,P.z-6,16);e.stag=99;e.face=0.1;ADV.debug.dist=7;ADV.debug.yaw=-0.1;ADV.debug.pitch=.18",4500)
    shot('t3.png',"for(const e of [...ADV.state.ens])ADV.debug.kill(e);ADV.tod=.93;const P=ADV.state.P;P.x=-133;P.z=139;P.face=2.4;ADV.debug.dist=6.5;ADV.debug.yaw=-0.6;ADV.debug.pitch=.25",4500)
    print(errs[:4]);b.close()
