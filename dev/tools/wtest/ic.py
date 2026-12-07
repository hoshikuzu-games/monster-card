import functools,threading,http.server,base64,io
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3000)
    print(pg.evaluate("['89','70','74','73','97'].map(k=>IMG[k].length)"),errs)
    pg.evaluate("document.body.innerHTML=['89','70','74','73','97'].map(k=>`<img src='${IMG[k]}' style='width:75px;height:75px'>`).join('')");pg.screenshot(path='ic.png',clip={'x':0,'y':0,'width':393,'height':100});b.close()
