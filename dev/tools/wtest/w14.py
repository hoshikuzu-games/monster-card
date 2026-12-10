import functools,threading,http.server,sys
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/';O='/tmp/claude-0/s/329869043495/scratchpad/'+sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    ctx=b.new_context(viewport={'width':393,'height':852},device_scale_factor=1,has_touch=True,is_mobile=True);ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch(e){}");pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]));J=pg.evaluate
    pg.goto(base+'index.html');pg.wait_for_timeout(3000);J("document.getElementById('tut')?.remove()")
    J("INC.open()");pg.wait_for_timeout(400)
    J("(()=>{const S=INC.state;S.pk=5e9;S.run=5e9;S.all=5e9;S.ia=5e9;S.g=S.g.map((x,i)=>i<6?[40,25,12,6,3,1][i]:0);S.st=120;S.inf=5;S.et=1;S.ip=40;S.ie=3e4;S.asc=3;INC.calc()})()")
    for t in ['gen','up','sh','inf','et','tree']:
        pg.click(f'#inc .itabs [data-t={t}]');pg.wait_for_timeout(700)
        if t=='tree':
            pg.wait_for_timeout(500)
        pg.screenshot(path=O+f'_{t}.png')
        if t=='tree':
            pg.evaluate("document.querySelector('#inc .trfull [data-x]')?.click()")
    print(errs[:3]);b.close()
