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
    J("document.getElementById('tut')?.remove()");J("for(let i=0;i<40;i++)own[i]=3;saveOwn()")
    J("ADV.open()");pg.wait_for_timeout(6000);J("document.querySelector('#adv [data-a=go]')?.click()");pg.wait_for_timeout(1000)
    print(J("JSON.stringify([ADV.state.paused,ADV.state.tod,!!document.querySelector('#adv .amodal')])"));pg.wait_for_timeout(2000);print(J("ADV.state.tod"))
    J("(()=>{const s=ADV.debug.SHR[1],P=ADV.state.P;P.x=s.x;P.z=s.z+9})()");pg.wait_for_timeout(6000)
    print(J("JSON.stringify(ADV.state.ens.filter(e=>e.boss).map(e=>[e.name,e.hp,e.cd,e.busy,e.dash,e.x|0,e.z|0]))"),J("JSON.stringify([ADV.state.P.hp,ADV.state.P.inv,ADV.state.P.x|0,ADV.state.P.z|0])"))
    print(errs[:5]);b.close()
