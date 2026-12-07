import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:200]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    S='/tmp/claude-0/s/329869043495/scratchpad/shots/'
    J("document.getElementById('tut')?.remove()")
    J("own[0]=5;stats.pt=8373;saveOwn();saveStats();setTab('book');book()");pg.wait_for_timeout(3000)
    pg.add_style_tag(content='[class*=toast],[id*=toast],[class*=ach]{display:none!important}')
    J("showDetail(0)");pg.wait_for_timeout(1200)
    J("document.querySelector('#detail .buyrow').scrollIntoView({block:'center'})");pg.wait_for_timeout(500)
    pg.screenshot(path=S+'buyn.png')
    print(J("[...document.querySelectorAll('#detail .dbuy')].map(b=>b.dataset.n+':'+b.textContent+(b.disabled?'(x)':''))"))
    for n in ['10','max']:
        for k in range(2):J(f"document.querySelector('#detail .dbuy[data-n=\"{n}\"]').click()");pg.wait_for_timeout(300)
        pg.wait_for_timeout(800);print(n,J("[own[0],stats.pt]"))
    print(errs);b.close()
