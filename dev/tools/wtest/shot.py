import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True,device_scale_factor=2);pg=ctx.new_page()
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    J("document.getElementById('tut')?.remove()");J("document.querySelector('#tabs [data-tab=inc]').click()");pg.wait_for_timeout(800)
    J("(()=>{const S=INC.state;S.pk=1e45;S.run=1e45;S.all=1e45;INC.calc()})()")
    J("for(let i=0;i<10;i++)INC.buyGen(i,'max')")
    J("document.querySelector('#inc [data-t=tree]').click()");pg.wait_for_timeout(1000)
    for _ in range(3):J("document.querySelector('#inc [data-all]').click()");pg.wait_for_timeout(300)
    pg.wait_for_timeout(2500)
    pg.evaluate("document.querySelectorAll('.banner,#banner,[class*=ban]').forEach(e=>{if(e.id!=='tabs')e.style.display='none'})")
    el=pg.query_selector('#inc .trwrap');el.screenshot(path='/home/claude/tools/vid/tree_map.png');b.close()
