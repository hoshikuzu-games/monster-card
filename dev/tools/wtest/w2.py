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
    J("document.querySelector('#adv [data-a=go]')?.click()");pg.wait_for_timeout(2500)
    D="ADV.debug"
    print(J(f"JSON.stringify([...{D}.TOWNS,...{D}.SHR,...{D}.LMS].map(o=>[o.n,Math.round({D}.rawH(o.x,o.z)*10)/10,Math.round({D}.gh(o.x,o.z)*10)/10]))"))
    # skip talk
    J("ADV.state.talkQ=null;document.querySelector('#adv .atalk').hidden=true")
    def go(x,z,name,yaw=None,wait=3500):
        J(f"ADV.tod=.4;ADV.debug.tp({x},{z});ADV.state.P.face=0");
        if yaw is not None: J(f"ADV.debug.yaw={yaw}")
        pg.wait_for_timeout(wait);pg.screenshot(path=S+name+'.png')
    T=json.loads(J(f"JSON.stringify({D}.TOWNS)"));
    go(T[0]['x']+2,T[0]['z']+10,'w2_town0')
    L=json.loads(J(f"JSON.stringify({D}.LMS)"))
    for k in (1,0,8,10):
        l=L[k];go(l['x'],l['z']+14,f'w2_lm{k}',yaw=3.14)
    print(J("[ADV.state.A.lm,ADV.state.A.vt]"),errs[:5]);b.close()
