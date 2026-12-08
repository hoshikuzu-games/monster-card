import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':393,'height':852});J=pg.evaluate
    pg.goto(base+'index.html');pg.wait_for_timeout(3000);J("document.getElementById('tut')?.remove()");J("document.querySelector('[data-tab=shop]').click()");pg.wait_for_timeout(1500)
    pg.wait_for_timeout(9000);J("(()=>{const s=document.querySelector('#store .scene');delete s.dataset.mouth;document.querySelector('#store .emotes').innerHTML='<i class=x>💢</i>';s.dataset.face='angry';s.dataset.mo='mPout'})()");pg.wait_for_timeout(400)
    pg.locator('#store .scene').screenshot(path='/tmp/claude-0/s/329869043495/scratchpad/shots/ang.png')
    print(J("[...document.querySelectorAll('#store .mio3 img.on')].map(i=>i.className+' '+i.style.left+','+i.style.top+','+i.style.width)"))
    print(J("(()=>{const i=document.querySelector('#store .mio3 .e-half');return i.naturalWidth+'x'+i.naturalHeight+' '+i.style.cssText})()"))
    b.close()
