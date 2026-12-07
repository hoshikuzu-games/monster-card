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
    J("ADV.open()");pg.wait_for_timeout(9000);J("document.querySelector('#adv [data-a=go]')?.click()");pg.wait_for_timeout(2000)
    J("ADV.tod=.33;ADV.state.P.x=-150;ADV.state.P.z=110");pg.wait_for_timeout(2500)
    J("window.__w=ADV.state.world;ADV.state.P.face=2.2")
    J("document.querySelector('#adv .ahud').style.display='none'")
    pg.dispatch_event('.avc','wheel',{'deltaY':-2000}) if False else None
    for n in range(12):J("dispatchEvent(new WheelEvent('wheel',{deltaY:300}))")
    pg.wait_for_timeout(2000);pg.screenshot(path=S+'r_close.png')
    pg.keyboard.press('KeyJ');pg.wait_for_timeout(350);pg.screenshot(path=S+'r_close_atk.png')
    print(errs[:5]);b.close()
