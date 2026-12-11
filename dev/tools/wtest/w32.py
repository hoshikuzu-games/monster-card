import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/user/monster-card/star3d'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
O='/home/user/monster-card/dev/tools/vid/tweet_stellar.png'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':1200,'height':675});J=pg.evaluate
    pg.goto(base);pg.wait_for_timeout(1500);pg.click('#go');pg.wait_for_timeout(800)
    J("G.S.own=5;G.S.sel=4;G.S.stars=3.3e9;G.S.disc=[0,1,2];G.S.cr=1e8;G.cam.rotation.y=.4;G.hold=true")
    pg.wait_for_timeout(2500)
    J("document.querySelectorAll('.hud,.btn,#radio,#stick,#joy').forEach(e=>e.style.display='none');document.getElementById('frame').style.background='radial-gradient(ellipse at 30% 50%,#000d 0,transparent 70%),radial-gradient(ellipse at 50% 50%,transparent 55%,#000a 100%)'")
    J("""(()=>{const d=document.createElement('div');d.style.cssText='position:fixed;left:70px;top:50%;transform:translateY(-50%);z-index:9;font-family:-apple-system,"Hiragino Sans",sans-serif';d.innerHTML='<div style="font-size:15px;letter-spacing:.5em;color:#8eefff;opacity:.9">STAR3D 一人称・宇宙回収</div><div style="font-size:84px;font-weight:900;letter-spacing:.06em;line-height:1.05;background:linear-gradient(90deg,#fff,#9ae8ff 50%,#ff9ae6);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 0 22px #6af8)">STELLAR<br>HARVEST</div><div style="margin-top:18px;font-size:28px;font-weight:700;color:#fff;text-shadow:0 2px 10px #000">10垓の星を、ぜんぶ刈る。</div><div style="margin-top:10px;font-size:17px;color:#ffe9a8;text-shadow:0 2px 8px #000">スキルツリー ／ 最大4人マルチ ／ 超新星・彗星・天体探索</div><div style="margin-top:22px;font-size:15px;color:#cfe;opacity:.85">ほしくず召喚録 ─ バトルタブから</div>';document.body.append(d)})()""")
    pg.wait_for_timeout(600);pg.screenshot(path=O);print('ok')
