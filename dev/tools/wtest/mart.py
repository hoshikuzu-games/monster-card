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
    J("stats.pt=200000;count('spent',6000)");
    J("document.querySelector('#tabs [data-tab=shop]').click()");pg.wait_for_timeout(1500)
    print(errs);print(J("typeof mClick"),J("!!document.getElementById('mart2')"))
    print(J("[...document.querySelectorAll('#shelves section h4')].map(h=>h.textContent)"))
    print(J("[disc(),rankOf()]") if False else J("document.querySelector('#mcard .mcard').innerText.slice(0,120)"))
    print(J("[...document.querySelectorAll('#shelves .sbuy')].slice(0,6).map(b=>b.textContent+'/'+b.dataset.price)"))
    J("document.querySelectorAll('.tut,#tut,#guide,[id*=tutor]').forEach(e=>e.remove());document.querySelectorAll('div').forEach(d=>{if(/パックを開ける/.test(d.textContent)&&d.children.length<8&&getComputedStyle(d).position==='fixed')d.remove()})");pg.screenshot(path='mart1.png',full_page=True)
    # sale buy
    J("document.querySelector('.mbtn[data-m^=sale]').click()");pg.wait_for_timeout(200);J("document.querySelector('.mbtn[data-m^=sale]').click()");pg.wait_for_timeout(500)
    print('sale',J("[stats.pt,stats.mart.sale,stats.mart.st,quests&&1]") if False else J("[stats.pt,stats.mart.sale,stats.mart.st]"))
    # kuji10
    J("document.querySelector('.mbtn[data-m=k10]').click()");pg.wait_for_timeout(200);J("document.querySelector('.mbtn[data-m=k10]').click()");pg.wait_for_timeout(600)
    print('k10',J("[stats.pt,document.getElementById('kujiwin')?.innerText,JSON.stringify(stats.mart.q)]"))
    J("document.getElementById('kujiwin')?.click()");pg.wait_for_timeout(500)
    print(J("[...document.querySelectorAll('#mquest .mbtn')].map(b=>b.textContent)"))
    J("document.querySelectorAll('#mquest .mbtn.go').forEach(b=>{b.click()})");pg.wait_for_timeout(500)
    print(J("[...document.querySelectorAll('#mquest .mbtn')].map(b=>b.textContent)"),errs)
    pg.screenshot(path='mart2.png',full_page=True);b.close()
