import functools,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/hoshi'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    pg=b.new_context(viewport={'width':393,'height':852}).new_page()
    pg.goto(base+'index.html');pg.wait_for_timeout(2500)
    print(pg.evaluate("""()=>{COSMOS.open();const C=COSMOS,S=C.S,TI=C._tot();const ev=[];let t=0;const mark={};
 const dt=5,MAX=60*86400;
 while(t<MAX){C._bulk(dt);t+=dt;{let hi=-1;for(let ti=0;ti<6;ti++)if(C.unlocked(ti)&&S.col[ti]<TI[ti].N)hi=ti;if(hi>=0)C.collect(hi,C.tapOf(hi)*3*dt*0.5)}
  // buy loop
  for(let it=0;it<300;it++){let best=null,bc=Infinity;
   for(let ti=0;ti<6;ti++){if(!C.unlocked(ti)||S.col[ti]>=TI[ti].N)continue;
    for(let k=0;k<5;k++){const c=C.genCost(ti,k);const bene=[.4,4,40,400,4000][k]*C.G();const sc=c/(bene*TI[ti].V);if(c<=S.dust&&sc<bc){bc=sc;best=['g',ti,k,c]}}
    for(let j=0;j<3;j++){const c=C.upCost(ti,j);const sc=c/(TI[ti].V*(j==0?3:j==2?2:0.2))*1;if(c<=S.dust*0.5&&sc<bc*30&&j!=1){bc=Math.min(bc,sc);best=['u',ti,j,c]}}}
   if(!best)break;S.dust-=best[3];if(best[0]=='g')S.gen[best[1]][best[2]]++;else S.up[best[1]][best[2]]++}
  for(let ti=0;ti<6;ti++){const f=S.col[ti]/TI[ti].N;if(f>=.3&&!mark['a'+ti]){mark['a'+ti]=1;ev.push('t'+ti+' 30% '+(t/3600).toFixed(2)+'h')}if(S.done[ti]&&!mark['d'+ti]){mark['d'+ti]=1;ev.push('t'+ti+' done '+(t/3600).toFixed(2)+'h')}}
  if(S.done.every(x=>x))break}
 return ev.join('\\n')+'\\nend '+(t/86400).toFixed(2)+'d reachedAll='+S.done.every(x=>x)}"""))
