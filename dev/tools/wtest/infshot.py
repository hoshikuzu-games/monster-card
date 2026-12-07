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
    J("document.getElementById('tut')?.remove()");pg.add_style_tag(content='#inc .icard{display:none!important}')
    J("document.querySelector('#tabs [data-tab=inc]').click()");pg.wait_for_timeout(800)
    J("(()=>{const S=INC.state;S.pk=1e290;S.run=1e290;S.all=1e290;S.st=1e100;S.stAll=1e100;S.sn=1e40;INC.calc()})()")
    for i in range(10):J(f"INC.buyGen({i},'max')")
    pg.wait_for_timeout(1500);J("document.querySelector('#inc [data-t=inf]').click()");pg.wait_for_timeout(700)
    pg.screenshot(path='/tmp/claude-0/s/329869043495/scratchpad/shots/hi_ready.png')
    J("document.querySelector('#inc .iinf .igo').click()");pg.wait_for_timeout(300);J("document.querySelector('#inc .idlg .igo').click()");pg.wait_for_timeout(1500)
    J("INC.state.ip=60");pg.wait_for_timeout(400);J("document.querySelector('#inc [data-t=inf]').click()");pg.wait_for_timeout(500)
    J("document.querySelector('#inc .ilist').scrollTop=330");pg.wait_for_timeout(400)
    pg.screenshot(path='/tmp/claude-0/s/329869043495/scratchpad/shots/hi_shop.png');print(errs[:1])
    b.close()
