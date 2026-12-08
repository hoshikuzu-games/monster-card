import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
S='/tmp/claude-0/s/329869043495/scratchpad/shots/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True,device_scale_factor=2);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
    pg.goto(base+'index.html');pg.wait_for_timeout(3000);J=pg.evaluate
    J("document.getElementById('tut')?.remove()")
    J("document.querySelector('[data-tab=shop]').click()");pg.wait_for_timeout(1500)
    sc=pg.locator('#store .scene')
    print(J("!!document.querySelector('#store .mio3')"))
    states={'n':{},'speak':{'mouth':'2'},'joy':{'face':'joy','mo':'mSmile'},'wink':{'face':'wink','mo':'mSmile'},'wide':{'face':'wide','mo':'mO'},'angry':{'face':'angry','mo':'mPout'},'shy':{'face':'shy','blush':'2'},'wet':{'face':'wet','mo':'mSmile'},'soft':{'face':'soft'},'blink':{'eye':'shut'},'angry2':{'face':'angry','mo':'mPout','blush':'1','eye':'shut'},'look':{'look':'l'}}
    for k,v in states.items():
        J("(v=>{const s=document.querySelector('#store .scene');for(const a of ['face','mo','mouth','blush','eye','look'])delete s.dataset[a];Object.assign(s.dataset,v)})("+__import__('json').dumps(v)+")")
        pg.wait_for_timeout(300);sc.screenshot(path=S+f'shop_{k}.png')
    print(errs[:5]);b.close()
