import functools,threading,http.server,time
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
    t=time.time();J("ADV.open()");pg.wait_for_function("document.querySelector('#adv .atitle')",timeout=300000);print('load',round(time.time()-t,1),'s')
    pg.screenshot(path=S+'w1_title.png')
    J("document.querySelector('#adv [data-a=go]')?.click()");pg.wait_for_timeout(9000);pg.screenshot(path=S+'w1_intro.png')
    print(J("[ADV.state.P.x,ADV.state.P.z,ADV.state.A.ms,JSON.stringify(ADV.debug.TOWNS.map(t=>[t.x,t.z])),JSON.stringify(ADV.debug.START),ADV.debug.gh(ADV.state.P.x,ADV.state.P.z)]"))
    print(errs[:5]);b.close()
