import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');ctx=b.new_context(viewport={'width':393,'height':852},device_scale_factor=2,has_touch=True,is_mobile=True);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:200]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    S='/tmp/claude-0/s/329869043495/scratchpad/shots/'
    J("document.getElementById('tut')?.remove()")
    J("""for(let i=0;i<30;i++){own[i]=60}stats.kira={...stats.kira,1:20,2:20,3:12};stats.kira2={...stats.kira2,1:8,2:8,3:5};for(let i=10;i<16;i++)lv[i]=LVMAX;for(let i=14;i<16;i++)aw[i]=AWMAX;stats.bulkfx='all';stats.bulkm='all';saveOwn();saveStats();setTab('book');book()""")
    pg.wait_for_timeout(5000)
    pg.add_style_tag(content='[class*=toast],[id*=toast],[class*=ach]{display:none!important}')
    J("bulkOpen()");pg.wait_for_timeout(600)
    pg.locator('#detail .dbox').screenshot(path=S+'tw_dlg.png')
    J("document.querySelector('#detail .dmerge').click()");pg.wait_for_timeout(9000)
    J("document.querySelector('.bfxskip')?.click()");pg.wait_for_timeout(1500)
    pg.locator('#detail .dbox').screenshot(path=S+'tw_res.png')
    b.close()
