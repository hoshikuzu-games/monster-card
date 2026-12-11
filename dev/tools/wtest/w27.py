import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/user/monster-card/star3d'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
S='/tmp/claude-0/s/329869043495/scratchpad/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport={'width':393,'height':852},has_touch=True).new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    J=pg.evaluate
    pg.goto(f'http://127.0.0.1:{srv.server_port}/');pg.wait_for_timeout(800);pg.click('#go');pg.wait_for_timeout(600)
    J("G.S.unl=5")
    for s in range(1,6):
        J(f"G.stage({s})");pg.wait_for_timeout(700)
        # aim at nearest object
        J("""(()=>{let b=null,bd=1e18;for(const p of G.P){const d=(p.x-G.pl.x)**2+(p.y-G.pl.y)**2+(p.z-G.pl.z)**2;if(d<bd){bd=d;b=p}}
          const dx=b.x-G.pl.x,dy=b.y-G.pl.y,dz=b.z-G.pl.z;G.pl.yaw=Math.atan2(-dx,-dz);G.pl.pitch=Math.atan2(dy,Math.hypot(dx,dz))})()""")
        pg.wait_for_timeout(300);pg.screenshot(path=S+f'f{s}.png')
        J("G.act(true)");pg.wait_for_timeout(2500);J("G.act(false)")
        print(s,J("[G.pl.bag,G.remain,G.S.stars]"))
    print(errs[:4])
