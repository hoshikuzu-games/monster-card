import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/user/monster-card/hate'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
S='/tmp/claude-0/s/329869043495/scratchpad/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    pg=b.new_context(viewport={'width':393,'height':852},has_touch=True).new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    J=pg.evaluate
    pg.route('**/*firebase*/**',lambda r:r.abort());pg.route('**/googleapis.com/**',lambda r:r.abort())
    pg.goto(base);pg.wait_for_timeout(800)
    pg.screenshot(path=S+'h1.png')
    pg.click('#pickb');pg.wait_for_timeout(100)
    print(J("[HATE.S.picked,HATE.S.dust]"))
    # bot: simulate days
    r=J("""()=>{const H=HATE;H.reset();H.skip();const ev=[];let t=0;const mark={};const T=()=>(t/3600).toFixed(2)+'h';
 const dt=30;for(;t<15*86400;t+=dt){
  // active: pick every 10s equivalent 3 picks
  for(let i=0;i<8;i++)H.pick();
  // buy greedily
  for(let k=0;k<40;k++){const S=H.S;let did=0;
   if(S.flags.obs&&!S.tele&&S.dust>=600){H.buildTele();did=1}
   else if(S.flags.i3&&S.dust>=H.bagCost()&&S.bags<(S.flags.obs&&!S.tele?13:Math.min(40,S.hands+4))){H.buyBag();did=1}
   else if(S.flags.hand&&!(S.flags.obs&&!S.tele)&&S.dust>=H.handCost()&&S.hands<60&&(S.bags>=Math.min(S.hands/1.2+1,14))){H.buyHand();did=1}
   else if(S.flags.obs&&!S.tele&&S.dust>=600){H.buildTele();did=1}
   else if(S.flags.lens&&S.light>=H.lensCost()&&S.lens<12){H.buyLens();did=1}
   if(!did)break}
  H.skip();
  if(H.S.tele&&t%900<dt){H.S.gazeAt=0;H.gaze()}
  H.adv(dt-1,1);
  if(H.S.light>=H.dawnNeed()){const old=window.confirm;window.confirm=()=>true;H.dawn();window.confirm=old;H.skip();ev.push('dawn'+H.S.dawnAll+' '+T())}
  const S=H.S;for(const [k,c] of [['mio',S.flags.mio],['hand',S.flags.hand],['obs',S.flags.obs],['tele',S.tele]]){if(c&&!mark[k]){mark[k]=1;ev.push(k+' '+T())}}
  if(S.dawnAll>=6)break}
 return ev.join('\\n')+'\\nend '+T()+' dawn='+H.S.dawnAll+' '+JSON.stringify({d:H.S.dust,b:H.S.bags,h:H.S.hands,cap:H.cap(),tele:H.S.tele,picked:H.S.picked,fl:Object.keys(H.S.flags).join()})}""")
    print(r,errs[:3])
