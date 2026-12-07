import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True,device_scale_factor=2);pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:200]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J=pg.evaluate
    O='/tmp/claude-0/s/329869043495/scratchpad/shots/'
    J("document.getElementById('tut')?.remove()");pg.add_style_tag(content='#inc .icard{display:none!important}')
    # old save with ipu -> refund
    J("localStorage.setItem('hoshi_inc',JSON.stringify({v:1,pk:5,run:5,all:1e200,g:[],ip:3,inf:1,ipu:{ig:2,aa:1},tn:[[1,1]],rs:{rp:{lv:3,end:0}}}))")
    J("document.querySelector('#tabs [data-tab=inc]').click()");pg.wait_for_timeout(800)
    print('mig',J("[INC.state.ip,JSON.stringify(INC.state.ipu),INC.state.ia,INC.state.itn.length,INC.state.itn[0].length]"),errs)
    J("(()=>{const S=INC.state;S.pk=1e290;S.run=1e290;S.st=1e100;S.stAll=1e100;S.sn=1e40;INC.calc()})()")
    for i in range(10):J(f"INC.buyGen({i},'max')")
    pg.wait_for_timeout(1200);J("document.querySelector('#inc [data-t=inf]').click()");pg.wait_for_timeout(500)
    J("document.querySelector('#inc .iinf .igo').click()");pg.wait_for_timeout(300);J("document.querySelector('#inc .idlg .igo').click()");pg.wait_for_timeout(1200)
    print('after',J("(()=>{const S=INC.state;return [S.inf,S.ip,S.st,S.sn,S.pk,S.run,S.all,S.ia,S.tn[0][0],JSON.stringify(S.rs),S.g.reduce((a,b)=>a+b,0)]})()"),errs)
    pg.screenshot(path=O+'hi_ittab.png')
    J("document.querySelector('#inc [data-open]').click()");pg.wait_for_timeout(900)
    pg.screenshot(path=O+'it_map.png')
    # buy first node of branch 0 via tapping svg node
    J("INC.state.ip=500");pg.wait_for_timeout(600)
    n=pg.locator('#inc .trfull circle[data-b="0"][data-j="0"]');bb=n.bounding_box();pg.mouse.click(bb['x']+bb['width']/2,bb['y']+bb['height']/2);pg.wait_for_timeout(400)
    print('info',J("document.querySelector('#inc .trinfo').innerText.replace(/\\n/g,' / ')"))
    J("document.querySelector('#inc .trinfo [data-buy]').click()");pg.wait_for_timeout(400)
    print('bought',J("[INC.state.itn[0][0],INC.state.ip]"),errs)
    c0=J("INC.M.base")
    J("document.querySelector('#inc .trfull [data-all]').click()");pg.wait_for_timeout(800)
    print('buyall',J("[INC.state.itn.map(a=>a.reduce((x,y)=>x+y,0)).join(','),INC.state.ip]"),errs)
    pg.screenshot(path=O+'hi_itmap.png')
    J("document.querySelector('#inc .trfull [data-x]').click()");pg.wait_for_timeout(300)
    # normal tree still works
    J("document.querySelector('#inc [data-t=tree]').click()");pg.wait_for_timeout(900)
    print('normal tree',J("document.querySelector('#inc .trfull .trtop').innerText"),J("document.querySelectorAll('#inc .trfull circle[data-j]').length"),errs)
    pg.screenshot(path=O+'nt_map.png')
    J("document.querySelector('#inc .trfull [data-x]').click()");pg.wait_for_timeout(300)
    # memory keep: give tree + research then inf with memory nodes owned
    J("(()=>{const S=INC.state;for(let j=0;j<5;j++)S.itn[7][j]=1;S.itn[8][2]=1;S.tn[0][0]=1;S.rs={rp:{lv:2,end:0}};S.run=1e290;S.pk=1e290})()");pg.wait_for_timeout(2500)
    print('autoinf+keep',J("[INC.state.inf,INC.state.tn[0][0],JSON.stringify(INC.state.rs)]"),errs)
    J("INC.close()");J("document.querySelector('#tabs [data-tab=inc]').click()");pg.wait_for_timeout(600)
    print('reload',J("[INC.state.inf,INC.state.itn.map(a=>a.reduce((x,y)=>x+y,0)).join(',')]"),errs)
    b.close()
