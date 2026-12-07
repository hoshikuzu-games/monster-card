import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:200]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    J("stats.pt=500000");J("document.querySelector('#tabs [data-tab=shop]').click()");pg.wait_for_timeout(1500)
    print(errs,J("[...document.querySelectorAll('#shelves section h4')].map(h=>h.textContent)"))
    def c2(sel):
        pg.evaluate("s=>document.querySelector(s).click()",sel);pg.wait_for_timeout(150);pg.evaluate("s=>document.querySelector(s).click()",sel);pg.wait_for_timeout(500)
    def pop():
        J("document.getElementById('kujiwin')?.click()");pg.wait_for_timeout(300)
    pt=lambda:J("stats.pt")
    a=pt();c2(".mbtn[data-m='bag:大']");print('bag',a-pt(),J("document.getElementById('kujiwin')?.innerText"));pop()
    a=pt();pg.evaluate("s=>document.querySelector(s).click()","[data-m='bank:10000']");pg.wait_for_timeout(300);print('bank',a-pt(),J("stats.mart.bank"))
    J("stats.mart.bank.d='2020-1-1';");J("shopDraw()");print('interest',J("stats.mart.bank"))
    pg.evaluate("s=>document.querySelector(s).click()","[data-m='bank:out']");pg.wait_for_timeout(300);print('out',J("[stats.pt,stats.mart.bank.b]"))
    for i in range(5):pg.evaluate("s=>document.querySelector(s).click()","[data-m='jk:0']");pg.wait_for_timeout(200)
    print('jk',J("[stats.mart.jkw,stats.mart.jkl,stats.mart.jkr]"))
    pg.evaluate("s=>document.querySelector(s).click()","[data-m='don:10000']");pg.wait_for_timeout(300);print('don',J("stats.mart.don"));pop()
    for k in ['reg','kuji','shelf']:
        a=pt();c2(f".mbtn[data-m='up:{k}']");print('up',k,a-pt(),J("stats.mart.up"))
    print(J("[KUJI.map(k=>k[1]).join(','),[...document.querySelectorAll('#msale .sitem')].length,disc()]") if False else J("[KUJI.map(k=>k[1]).join(','),[...document.querySelectorAll('#msale .sitem')].length]"))
    J("document.querySelectorAll('div').forEach(d=>{if(getComputedStyle(d).position==='fixed'&&!d.id)d.remove()})")
    pg.screenshot(path='mart3.png',full_page=True);print(errs);b.close()
