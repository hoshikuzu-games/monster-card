import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True,device_scale_factor=2);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:200]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    J("document.getElementById('tut')?.remove()")
    print(J("!!document.getElementById('bigbtn')"),errs)
    J("(()=>{for(let i=0;i<C.length;i++)own[i]=1;stats.pt=50000;stats.packs=700;saveStats()})()")
    pg.screenshot(path='b0.png')
    J("document.getElementById('bigbtn').click()");pg.wait_for_timeout(800);pg.screenshot(path='b1.png')
    J("document.querySelector('[data-k=spin]').click()");pg.wait_for_timeout(2500);pg.screenshot(path='b2a.png');pg.wait_for_timeout(2600);pg.screenshot(path='b2.png');J("document.querySelector('.bres')?.click()");pg.screenshot(path='b2.png')
    for t in ['train','col','wk','ti']:
        J(f"document.querySelector('#detail [data-t={t}]').click()");pg.wait_for_timeout(500);pg.screenshot(path=f'b_{t}.png')
    J("document.querySelector('#detail [data-t=train]').click()");pg.wait_for_timeout(300)
    J("document.querySelector('#detail .bbtn[data-k^=\"t:\"]').click()");pg.wait_for_timeout(300)
    print(J("BIG.state().tr"),J("BIG.colBonus()"),J("BIG.starCard()"),J("cpow(%s)"%J("+Object.keys(BIG.state().tr)[0]||0")),errs)
    J("BIG.spawnStar()");pg.wait_for_timeout(500);pg.screenshot(path='b_star.png')
    b.close()
