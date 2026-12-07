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
    O='/tmp/claude-0/s/329869043495/scratchpad/shots/'
    J("document.getElementById('tut')?.remove()");pg.add_style_tag(content='#inc .icard{display:none!important}')
    J("document.querySelector('#tabs [data-tab=inc]').click()");pg.wait_for_timeout(800)
    J("(()=>{const S=INC.state;S.inf=1;S.ip=0})()")
    J("document.querySelector('#inc [data-t=inf]').click()");pg.wait_for_timeout(500)
    J("document.querySelector('#inc [data-open]').click()");pg.wait_for_timeout(900)
    for k in range(3):J("document.querySelector('#inc .trzoom [data-z=in]').click()")
    pg.wait_for_timeout(300);pg.screenshot(path=O+'itap0.png')
    # tap near (not exactly on) the j=0 node of branch 1
    bb=pg.locator('#inc .trfull circle[data-b="1"][data-j="0"]').bounding_box();print(bb)
    pg.touchscreen.tap(bb['x']+bb['width']/2,bb['y']+bb['height']/2);pg.wait_for_timeout(400)
    print('info1',J("document.querySelector('#inc .trinfo').innerText.replace(/\\n/g,' / ')"))
    bb=pg.locator('#inc .trfull circle[data-b="2"][data-j="1"]').bounding_box();print(bb)
    pg.touchscreen.tap(bb['x']+bb['width']/2+bb['width']*.6,bb['y']+bb['height']/2);pg.wait_for_timeout(400);pg.screenshot(path=O+'itap1.png')
    print('info2',J("document.querySelector('#inc .trinfo').innerText.replace(/\\n/g,' / ')"),errs)
    b.close()
