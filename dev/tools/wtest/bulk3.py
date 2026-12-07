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
    J("""for(let i=0;i<30;i++){own[i]=60}stats.kira={...stats.kira,1:20,2:20,3:12};stats.kira2={...stats.kira2,1:8,2:8,3:5};for(let i=10;i<16;i++)lv[i]=LVMAX;for(let i=14;i<16;i++)aw[i]=AWMAX;stats.bulkfx='none';saveOwn();saveStats();setTab('book');book()""")
    pg.wait_for_timeout(800)
    print('btn',J("$('bulk').textContent"))
    J("bulkOpen()");pg.wait_for_timeout(500);pg.screenshot(path=S+'bulk_all.png')
    print('modes',J("[...document.querySelectorAll('.bmb')].map(b=>b.textContent+(b.classList.contains('on')?'*':''))"))
    for m in ['all','aw','god']:
        J(f"document.querySelector('.bmb[data-m={m}]').click()");pg.wait_for_timeout(300)
        if m=='god':pg.screenshot(path=S+'bulk_god.png')
        print(m,J("document.querySelector('#detail p').textContent"))
        J("document.querySelector('#detail .dmerge').click()");pg.wait_for_timeout(5000)
        print(' res',J("document.querySelector('#detail h3')?.textContent+' | '+document.querySelector('#detail p')?.textContent+' | '+[...document.querySelectorAll('#detail li em')].slice(0,4).map(e=>e.textContent)"))
        if m=='all':pg.screenshot(path=S+'bulk_res.png')
        J("document.querySelector('#detail .dclose')?.click()");pg.wait_for_timeout(300);J("bulkOpen()");pg.wait_for_timeout(300)
    print('kira lv',J("JSON.stringify([stats.klv[1],stats.klv[2],lv[1],aw[10],stats.god?.[14]])"))
    print('btn',J("$('bulk').textContent"))
    print(errs)
    b.close()
