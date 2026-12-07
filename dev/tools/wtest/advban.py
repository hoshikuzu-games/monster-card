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
    J("document.getElementById('tut')?.remove()")
    print(J("(()=>{const b=document.querySelector('.fpsbanner');return b?b.closest('[data-view]')?.dataset.view:'none'})()"))
    J("setTab('battle');bMenu()");pg.wait_for_timeout(800)
    J("document.querySelector('.advbanner')?.scrollIntoView({block:'center'})");pg.wait_for_timeout(500)
    pg.screenshot(path='/tmp/claude-0/s/329869043495/scratchpad/shots/advban.png');print(J("!!document.querySelector('.advbanner')"));b.close()
