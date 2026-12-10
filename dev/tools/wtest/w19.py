import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
S='/tmp/claude-0/s/329869043495/scratchpad/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);pg=ctx.new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    J=pg.evaluate
    pg.goto(base+'index.html');pg.wait_for_timeout(3000)
    J("document.getElementById('tut')?.remove()")
    J("INC.open()");pg.wait_for_timeout(500)
    J("(()=>{const S=INC.state;S.run=1e13;S.pk=1e13;INC.calc()})()")
    pg.tap('#inc .itabs [data-t=sh]');pg.wait_for_timeout(1500)
    pg.screenshot(path=S+'asc1.png')
    for sel in ['.iasc .igo']:
        r=J("(s=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();const t=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);return [r.x,r.y,r.width,r.height,e.disabled,t&&t.className,t===e,innerHeight]})('#inc .iasc .igo')")
        print(r)
    # does button node survive over time?
    J("window.__b=document.querySelector('#inc .iasc .igo')");pg.wait_for_timeout(1500)
    print('same node',J("window.__b===document.querySelector('#inc .iasc .igo')"))
    try:
        pg.tap('#inc .iasc .igo',timeout=3000);pg.wait_for_timeout(300)
        print('dlg',J("!!document.querySelector('#inc .idlg')"))
    except Exception as e: print('tap fail',str(e)[:300])
    print(errs[:3])
