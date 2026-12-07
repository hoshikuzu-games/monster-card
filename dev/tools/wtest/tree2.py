import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    J("document.getElementById('tut')?.remove()");J("document.querySelector('#tabs [data-tab=inc]').click()");pg.wait_for_timeout(800)
    J("(()=>{const S=INC.state;S.pk=1e30;S.run=1e30;S.all=1e30;INC.calc()})()")
    J("for(let i=0;i<10;i++)INC.buyGen(i,'max')");c0=J("INC.M.cps")
    J("document.querySelector('#inc [data-t=tree]').click()");pg.wait_for_timeout(1200)
    pg.screenshot(path='t2a.png')
    J("document.querySelector('#inc [data-all]').click()");pg.wait_for_timeout(700)
    print(J("INC.state.tn.map(a=>a.reduce((x,y)=>x+y,0))"),J("INC.M.cps/%s"%c0),errs)
    J("(()=>{const c=document.querySelector('#inc .trn.ok')||document.querySelector('#inc .trn.av');c.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,pointerId:1,clientX:5,clientY:5}));c.dispatchEvent(new PointerEvent('pointerup',{bubbles:true,pointerId:1}))})()");pg.wait_for_timeout(700)
    J("document.querySelector('#inc .trmap').scrollIntoView()");pg.wait_for_timeout(400);pg.screenshot(path='t2b.png',full_page=False)
    J("(()=>{const S=INC.state;S.pk=1e290;S.all=1e290;INC.calc()})()")
    for _ in range(12):
        J("document.querySelector('#inc [data-all]').click()");pg.wait_for_timeout(150)
    print(J("INC.state.tn.map(a=>a.reduce((x,y)=>x+y,0))"),errs)
    pg.screenshot(path='t2c.png');b.close()
