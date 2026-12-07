import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:200]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    O='/tmp/claude-0/s/329869043495/scratchpad/shots/'
    J("document.getElementById('tut')?.remove()")
    print('locked',J("document.querySelector('#autodraw').innerText.replace(/\\n/g,' ')"))
    J("stats.pt=2000000;saveStats();showModes()");J("document.querySelector('#autodraw button').click()");pg.wait_for_timeout(300)
    print('bought',J("[stats.pt,stats.autoBuy,stats.autoOn]"))
    n0=J("Object.values(own).reduce((a,b)=>a+b,0)");pg.wait_for_timeout(3100)
    print('3s',J("[stats.autoN,Object.values(own).reduce((a,b)=>a+b,0)-%d,stats.pt]"%n0),J("document.querySelector('#autodraw').innerText.replace(/\\n/g,' ')"))
    pg.screenshot(path=O+'auto1.png')
    J("document.querySelector('#tabs [data-tab=shop]')?.click()");pg.wait_for_timeout(2100);print('other tab',J("stats.autoN"))
    J("document.querySelector('#tabs [data-tab=gacha]')?.click()")
    import time;t=time.time();J("stats.autoT=Date.now()-3600e3");pg.wait_for_timeout(1500);print('1h',J("stats.autoN"),J("document.querySelector('.autopop')?.innerText.replace(/\\n/g,' ')"))
    pg.screenshot(path=O+'auto2.png');J("document.querySelector('.autopop button').click()")
    J("stats.autoT=Date.now()-7*864e5");t=time.time()
    for k in range(40):
        pg.wait_for_timeout(500)
        if J("!!document.querySelector('.autopop')"):break
    print('1week',J("stats.autoN"),round(time.time()-t,1),'s',errs)
    J("location.reload()");pg.wait_for_timeout(3500);print('reload',J("[stats.autoBuy,stats.autoOn,stats.autoN]"),errs)
    b.close()
