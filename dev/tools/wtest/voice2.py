import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    J("stats.clerk='m'");J("document.querySelector('#tabs [data-tab=shop]').click()");pg.wait_for_timeout(2500);J("document.getElementById('tut')?.remove()")
    J("(()=>{window.__log=[];const ov=window.__voice;window.__voice=function(t){ov(t);window.__log.push(String(t).slice(0,12)+' => '+window.__vstat)};return 1})()")
    print(J("stats.clerk"),J("document.querySelector('#bubble')?.textContent"))
    print(J("typeof mio.act+' '+mio.act.toString().slice(0,200)"))
    for a in ['talk','praise','stare','pat']:
        try:J(f"mio.act('{a}')")
        except Exception as e:print('err',a,str(e)[:100])
        pg.wait_for_timeout(1500)
    print(J("window.__log"),errs)
    b.close()
