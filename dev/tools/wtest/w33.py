import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
S='/tmp/claude-0/s/329869043495/scratchpad/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport={'width':393,'height':852},has_touch=True).new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(base+'index.html');pg.wait_for_timeout(3000);pg.evaluate("document.getElementById('tut')?.remove()")
    print([x.text_content() for x in pg.query_selector_all('#tabs button')])
    pg.screenshot(path=S+'tab0.png')
    pg.click('#tabs [data-tab=star]');pg.wait_for_timeout(2500)
    print('iframe',pg.evaluate("!!document.querySelector('iframe')"),errs)
    pg.screenshot(path=S+'tab1.png')
