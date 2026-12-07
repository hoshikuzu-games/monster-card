import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852})
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3000);J=pg.evaluate
    J("document.getElementById('tut')?.remove()");J("(()=>{for(let i=0;i<C.length;i++)own[i]=1})()")
    J("BIG.open()");J("document.querySelector('#detail [data-t=wk]').click()");pg.wait_for_timeout(400)
    print(J("document.querySelector('.bhero').outerHTML.replace(/data:image[^\"]+/g,'IMG')"))
    print(J("[...document.querySelectorAll('.bhero, .bhero *')].map(e=>e.tagName+'.'+e.className+':'+getComputedStyle(e).display+':'+Math.round(e.getBoundingClientRect().width)).join(' | ')"))
    J("document.querySelector('#detail [data-t=col]').click()");pg.wait_for_timeout(300)
    print(J("[...document.querySelectorAll('.bbonus *')].map(e=>e.tagName+'.'+e.className+':'+getComputedStyle(e).height+':'+getComputedStyle(e).display).join(' | ')"))
    b.close()
