import functools,threading,http.server,base64
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
O='/tmp/claude-0/s/329869043495/scratchpad/shots/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True,device_scale_factor=2);pg=ctx.new_page();J=pg.evaluate
    pg.goto(base+'index.html');pg.wait_for_timeout(3500);J("document.getElementById('tut')?.remove()")
    pg.screenshot(path=O+'p1.png')
    J("(()=>{const i=C.findIndex(c=>c[1]==='119');own[i]=1;showDetail(i)})()");pg.wait_for_timeout(1200);pg.screenshot(path=O+'p2.png')
    J("document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape'}));document.querySelectorAll('.close,.dclose,[data-close]').forEach(b=>b.click())");pg.wait_for_timeout(500)
    J("STAR3D.open()");pg.wait_for_timeout(2500);fr=pg.frames[-1];fr.click('#go');pg.wait_for_timeout(500)
    fr.evaluate("G.S.own=5;G.S.sel=4;G.S.stars=3.3e9;G.S.disc=[0,1,2];G.hold=true");pg.wait_for_timeout(2500)
    fr.evaluate("document.getElementById('radio').classList.remove('on')");pg.screenshot(path=O+'p3.png')
    h=f'''<body style="margin:0;width:1200px;height:675px;background:radial-gradient(circle at 50% 0,#4a2aa0,#0a0a28 72%);font-family:-apple-system,'Hiragino Sans',sans-serif;color:#fff;position:relative;overflow:hidden">
<div style="position:absolute;left:60px;top:80px;width:520px"><div style="color:#8eefff;letter-spacing:.35em;font-size:20px">FREE GACHA GAME</div><div style="font-size:84px;font-weight:900;line-height:1.05;background:linear-gradient(90deg,#fff,#ffd27a 55%,#ff9ae6);-webkit-background-clip:text;color:transparent">ほしくず<br>召喚録</div><div style="font-size:26px;font-weight:700;margin-top:18px;line-height:1.5">フレンドがカードになる、<br>ガチャ×バトル×宇宙。</div><div style="font-size:17px;margin-top:16px;color:#ffe9a8;line-height:1.8">120種以上のカード ／ 凸ルーム対戦 ／ FPS ／ 冒険<br>パック工場 ／ 3D宇宙回収 STELLAR HARVEST<br>ミオとおしゃべり ／ 登録なし・無料</div></div>'''
    for i,(f,x,y,r) in enumerate([('p1',540,70,-5),('p2',740,40,2),('p3',940,90,6)]):
        h+=f'<div style="position:absolute;left:{x-0}px;top:{y+20}px;width:250px;height:540px;border-radius:30px;border:5px solid #fff;overflow:hidden;box-shadow:0 10px 40px #000a;transform:rotate({r}deg);background:#000"><img src="data:image/png;base64,{base64.b64encode(open(O+f+".png","rb").read()).decode()}" style="width:100%;height:100%;object-fit:cover;object-position:top"></div>'
    h+='</body>'
    pg2=b.new_page(viewport={'width':1200,'height':675});pg2.set_content(h);pg2.wait_for_timeout(600);pg2.screenshot(path='/home/user/monster-card/dev/tools/vid/tweet_game.png')
