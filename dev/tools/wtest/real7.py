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
    J("ADV.open()");pg.wait_for_function("document.querySelector('#adv .atitle')",timeout=120000)
    print('sw loaded',J("ADV.debug.sw"))
    J("document.querySelector('#adv [data-a=go]')?.click()");pg.wait_for_timeout(1500)
    J("document.querySelector('#adv .ahud').style.display='none'")
    J("ADV.tod=.4;const P=ADV.state.P;P.x=-105;P.z=160;P.face=0;ADV.debug.dist=7;ADV.debug.yaw=3.14;ADV.debug.pitch=.6;ADV.debug.pitch=.6")
    pg.wait_for_timeout(2500)
    print(J('JSON.stringify([ADV.state.paused,!!ADV.state.talkQ,ADV.state.P.st,document.querySelector("#adv .amodal")?1:0])'));pg.keyboard.press('KeyJ');pg.wait_for_timeout(50);print(J('JSON.stringify(ADV.state.P.atk)'))
    for k,w in enumerate([100,250,250]):
        pg.wait_for_timeout(w);pg.screenshot(path=S+f'sl{k}.png')
    print(J("JSON.stringify([ADV.state.P.atk&&ADV.state.P.atk.i,ADV.state.P.face])"))
    print(errs[:3]);b.close()
