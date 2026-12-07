import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:(m.type=='error' or m.text.startswith('surfNet')) and errs.append(m.text[:200]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    S='/tmp/claude-0/s/329869043495/scratchpad/shots/'
    J("document.getElementById('tut')?.remove()");J("for(let i=0;i<40;i++)own[i]=3;saveOwn()")
    J("window.__t0=performance.now();ADV.open()")
    pg.wait_for_function("document.querySelector('#adv .atitle')",timeout=120000);print('open ms',J("performance.now()-__t0"))
    print('tris',J("[...(()=>{const m=new Map();ADV.state.world&&0;return m})()]"))
    J("document.querySelector('#adv [data-a=go]')?.click()");pg.wait_for_timeout(1500)
    J("ADV.tod=.4;ADV.state.P.x=-150;ADV.state.P.z=110;ADV.state.P.face=0.5;ADV.debug.dist=3;ADV.debug.pitch=.12;ADV.debug.yaw=0.5;document.querySelector('#adv .ahud').style.display='none'")
    pg.wait_for_timeout(3500);pg.screenshot(path=S+'q_knight.png')
    J("ADV.debug.yaw=1.4;ADV.debug.press('atk')");pg.wait_for_timeout(450);pg.screenshot(path=S+'q_atk.png')
    for t,dz,d in [('wolf',3,4),('crab',3.5,5),('golem',5,8)]:
        J(f"for(const e of [...ADV.state.ens])ADV.debug.kill(e);const P=ADV.state.P;P.x=-150;P.z=110;const e=ADV.debug.spawnEnemy('{t}',P.x+1.2,P.z-{dz},3);e.st='idle';e.stag=99;e.face=0.6;ADV.debug.dist={d}+{dz};ADV.debug.yaw=0.15;ADV.debug.pitch=.15")
        pg.wait_for_timeout(3000);pg.screenshot(path=S+f'q_{t}.png')
    J("for(const e of [...ADV.state.ens])ADV.debug.kill(e)");pg.wait_for_timeout(800)
    J("const P=ADV.state.P;P.x=-131.6;P.z=127.1;ADV.debug.yaw=1.5708;ADV.debug.dist=2.6;ADV.debug.pitch=.05");pg.wait_for_timeout(3000);pg.screenshot(path=S+'q_mio.png')
    J("const P=ADV.state.P;P.x=-141.9;P.z=140.2;ADV.debug.yaw=2.51;ADV.debug.dist=3.2;ADV.debug.pitch=.05");pg.wait_for_timeout(3000);pg.screenshot(path=S+'q_elder.png')
    print(errs[:9]);b.close()
