import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True,device_scale_factor=2);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:200]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    J("document.getElementById('tut')?.remove()")
    print(J("(()=>{const r=[];for(const k of ['117','118']){const i=C.findIndex(c=>c[1]===k);r.push([i,C[i],!!IMG[k],FRIEND[k]])}return [C.length,r]})()"),errs)
    O='/tmp/claude-0/s/329869043495/scratchpad/shots/'
    for k in ['119','120','121']:
        J("(()=>{const i=C.findIndex(c=>c[1]==='%s');own[i]=(own[i]||0)+1;showDetail(i)})()"%k);pg.wait_for_timeout(1200)
        pg.screenshot(path=O+'fr_'+k+'.png')
        J("document.querySelectorAll('.close,.dclose,[data-close]').forEach(b=>b.click())");J("document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape'}))");pg.wait_for_timeout(500)
    print(errs)
    b.close()
