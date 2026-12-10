import functools,threading,http.server,json
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    ctx=b.new_context(viewport={'width':393,'height':852});pg=ctx.new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    J=pg.evaluate
    pg.goto(base+'index.html');pg.wait_for_timeout(3000)
    J("document.getElementById('tut')?.remove()")
    J("INC.open()");pg.wait_for_timeout(500)
    J("(()=>{const S=INC.state;S.inf=5;S.ip=100;S.ie=50000;S.itn[8][0]=1;S.itn[0][0]=1;S.itn[1][2]=1;S.run=5;INC.calc()})()")
    pg.click('#inc .itabs [data-t=et]');pg.wait_for_timeout(800)
    pg.screenshot(path='/tmp/claude-0/s/329869043495/scratchpad/et1.png')
    print(J("document.querySelector('#inc .iet p').textContent.slice(0,120)"))
    pg.click('#inc .iet .igo');pg.wait_for_timeout(300);pg.click('#inc .idlg .igo');pg.wait_for_timeout(1200)
    print(J("(()=>{const S=INC.state;return JSON.stringify({et:S.et,ep:S.ep,inf:S.inf,ip:S.ip,ie:S.ie,i81:S.itn[8][0],i0:S.itn[0][0]})})()"))
    # buy tree: give ep, open tree
    J("INC.state.ep=100;INC.state.et=3");pg.click('#inc .iet ~ .ilab .ibtn, #inc [data-open]');pg.wait_for_timeout(800)
    pg.screenshot(path='/tmp/claude-0/s/329869043495/scratchpad/et2.png')
    pg.click('#inc .trfull [data-all]');pg.wait_for_timeout(500)
    print(J("INC.state.etn.map(a=>a.filter(x=>x).length).join(',')"),J("INC.state.ep"))
    pg.screenshot(path='/tmp/claude-0/s/329869043495/scratchpad/et3.png')
    # inf tab still works
    pg.click('#inc .trfull [data-x]');pg.click('#inc .itabs [data-t=inf]');pg.wait_for_timeout(600)
    print(J("document.querySelector('#inc .iinf:not(.iet) h3').textContent"),errs[:3])
    b.close()
