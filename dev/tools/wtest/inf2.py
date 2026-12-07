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
    O='/tmp/claude-0/s/329869043495/scratchpad/shots/'
    J("document.getElementById('tut')?.remove()")
    J("document.querySelector('#tabs [data-tab=inc]').click()");pg.wait_for_timeout(800)
    J("document.querySelector('#inc [data-t=inf]').click()");pg.wait_for_timeout(600)
    pg.screenshot(path=O+'inf_locked.png');print('locked',errs)
    J("(()=>{const S=INC.state;S.pk=1e290;S.run=1e290;S.all=1e290;S.st=1e100;S.stAll=1e100;S.sn=1e40;S.tn[0][0]=1;INC.calc()})()")
    for i in range(10):J(f"INC.buyGen({i},'max')")
    pg.wait_for_timeout(1500);J("document.querySelector('#inc [data-t=inf]').click()");pg.wait_for_timeout(600)
    pg.screenshot(path=O+'inf_ready.png');print('ready',J("document.querySelector('#inc .iinf .igo').textContent"),errs)
    J("document.querySelector('#inc .iinf .igo').click()");pg.wait_for_timeout(400);pg.screenshot(path=O+'inf_dlg.png')
    J("document.querySelector('#inc .idlg .igo').click()");pg.wait_for_timeout(1200)
    print('after',J("(()=>{const S=INC.state;return [S.inf,S.ip,S.st,S.sn,S.pk,S.run,S.all,S.tn[0][0],S.g.reduce((a,b)=>a+b,0)]})()"),errs)
    pg.screenshot(path=O+'inf_after.png')
    c0=J("INC.M.cps")
    J("INC.state.ip=100");pg.wait_for_timeout(300);J("document.querySelector('#inc [data-t=inf]').click()");pg.wait_for_timeout(500)
    print('rows',J("document.querySelectorAll('#inc .ilist .irow').length"))
    for k in range(4):J("document.querySelectorAll('#inc .ilist .irow .ibtn')[0].click()")
    J("for(const b of document.querySelectorAll('#inc .ilist .irow .ibtn'))if(!b.disabled)b.click()")
    pg.wait_for_timeout(500);print('ipu',J("JSON.stringify(INC.state.ipu)"),J("INC.state.ip"),errs)
    pg.screenshot(path=O+'inf_shop.png',full_page=False)
    # autos: give run so ascend possible
    J("(()=>{const S=INC.state;S.run=1e40;S.pk=1e40})()");pg.wait_for_timeout(1500)
    print('autoasc',J("[INC.state.asc,INC.state.st,INC.state.run]"),errs)
    J("(()=>{const S=INC.state;S.run=1e290;S.pk=1e290})()");pg.wait_for_timeout(1600)
    print('autoinf',J("[INC.state.inf,INC.state.ip]"),errs)
    # persistence
    J("INC.close()");J("document.querySelector('#tabs [data-tab=inc]').click()");pg.wait_for_timeout(600);print('reload',J("[INC.state.inf,JSON.stringify(INC.state.ipu)]"),errs)
    J("document.querySelector('#inc .ihelp').click()");pg.wait_for_timeout(300);print('help',J("document.querySelector('#inc .ihb').innerHTML.includes('インフィニティ')"))
    b.close()
