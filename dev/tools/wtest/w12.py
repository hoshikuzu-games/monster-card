import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);ctx=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);ctx.add_init_script("try{localStorage.setItem('hoshi_tut','1')}catch(e){}");pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));J=pg.evaluate
    pg.goto(base+'index.html');pg.wait_for_timeout(4000)
    J("for(let i=0;i<40;i++)own[i]=1;FPS.open()");pg.wait_for_timeout(800);J("FPS.G().mode=2");J("FPS.start()");pg.wait_for_timeout(8000)
    js="""(async()=>{const s=FPS.state,g=s.map.g,CS=2;const solidAt=e=>{const r=.42,H=(x,z)=>{const c=(g[Math.floor(z/CS)]||'')[Math.floor(x/CS)];return c===undefined||c==='#'||c==='B'||c==='P'};return H(e.x-r,e.z-r)||H(e.x+r,e.z-r)||H(e.x-r,e.z+r)||H(e.x+r,e.z+r)};
    let wc=null;for(let r=50;r<250&&!wc;r++)for(let c=50;c<250;c++)if(g[r][c]==='#'&&g[r][c+1]==='#'&&g[r+1][c]==='#'&&g[r+1][c+1]==='#'){wc=[c,r];break}
    const m=s.me,bot=s.ents.find(e=>!e.me&&e.alive);m.x=(wc[0]+1)*CS;m.z=(wc[1]+1)*CS;bot.x=(wc[0]+1)*CS;bot.z=(wc[1]+1)*CS;const before=[solidAt(m),solidAt(bot)];
    await new Promise(r=>setTimeout(r,700));return {before,after:[solidAt(m),solidAt(bot)],pos:[m.x|0,m.z|0]}})()"""
    print(J(js),errs[:3]);b.close()
