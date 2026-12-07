import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:200]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    S='/tmp/claude-0/s/329869043495/scratchpad/shots/'
    J("document.getElementById('tut')?.remove()");J("for(let i=0;i<40;i++)own[i]=3;saveOwn()")
    t=__import__('time').time();J("ADV.open()");pg.wait_for_timeout(9000);print('open',__import__('time').time()-t)
    J("document.querySelector('#adv [data-a=go]')?.click()");pg.wait_for_timeout(2000)
    J("ADV.tod=.33;ADV.state.P.x=-140;ADV.state.P.z=128;ADV.state.P.face=0;ADV.debug.dist=3.2;ADV.debug.pitch=.15;ADV.debug.yaw=0.5")
    J("document.querySelector('#adv .ahud').style.display='none'")
    pg.wait_for_timeout(4000);pg.screenshot(path=S+'h_front.png')
    J("ADV.debug.yaw=3.6");pg.wait_for_timeout(3000);pg.screenshot(path=S+'h_back.png')
    J("ADV.debug.yaw=1.2;ADV.debug.press('atk')");pg.wait_for_timeout(500);pg.screenshot(path=S+'h_atk.png')
    J("ADV.state.P.x=-139.8;ADV.state.P.z=139.9;ADV.debug.yaw=2.51;ADV.debug.dist=5;ADV.debug.pitch=.2");pg.wait_for_timeout(3500);pg.screenshot(path=S+'h_npc.png')
    J("ADV.state.P.x=-128.3;ADV.state.P.z=127.3;ADV.debug.yaw=0;ADV.debug.dist=4");pg.wait_for_timeout(3500);pg.screenshot(path=S+'h_mio.png')
    print(J("ADV.state.P.g.userData.J.body.geometry.index.count/3"),errs[:5]);b.close()
