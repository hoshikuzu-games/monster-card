import json,re
s=open('/home/claude/tools/fps/fps_pre_world.js',encoding='utf-8').read()
W='/home/claude/tools/fps/world/'
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a[:70],s.count(a));s=s.replace(a,b)
# 1) マップと世界の絵
i=s.index("const MAPS=[{n:'星の市街地'");j=s.index("const HGT={'#':3.2,P:5.2,B:1.15},CS=2;")+len("const HGT={'#':3.2,P:5.2,B:1.15},CS=2;")
old=s[i:j];k=old.index("\nconst HGT=");arr=old[:k].rstrip();assert arr.endswith("]}];")
arr=arr.replace("{n:'星の市街地',","{n:'星の市街地',st:'city',").replace("{n:'月面クレーター基地',","{n:'月面クレーター基地',st:'moon',")
new=json.load(open(W+'newmaps.json',encoding='utf-8'))
arr=arr[:-2]+",\n "+",\n ".join(json.dumps(m,ensure_ascii=False,separators=(',',':')) for m in new)+"];\n"
s=s[:i]+arr+open(W+'world_tex.js',encoding='utf-8').read()+s[j:]
# 2) シェーダー（霧の距離を地図ごとに）
rep("precision mediump float;uniform sampler2D s;","precision mediump float;uniform vec2 fg;uniform sampler2D s;")
rep("clamp((fd-10.)/46.,0.,.85)*fk","clamp((fd-fg.x)/fg.y,0.,.85)*fk")
rep("['M','cam','tint','fog','fk','flashy']","['M','cam','tint','fog','fk','flashy','fg']")
rep("Object.values(A).forEach(a=>gl.enableVertexAttribArray(a));","Object.values(A).forEach(a=>gl.enableVertexAttribArray(a));const LT=STY[map.st||'city'].lt;gl.uniform2f(U.fg,STY[map.st||'city'].fg[0],STY[map.st||'city'].fg[1]);")
# 3) 地形の作り
rep("const geo={'#':[],P:[],B:[],f:[],sh:[]},spawns=[[],[]];","const geo={f:[],sh:[]},spawns=[[],[]];")
rep("const o=geo[k],vr=k==='B'?1:h/3.2,","const o=geo[k]||(geo[k]=[]),vr=h<2?1:h/3.2,")
rep("const T={wall:tex(wallTex(map),true),P:tex(wallTex({...map,wall:'#6b5ca8'}),true),B:tex(crateTex(map),true),f:tex(floorTex(map),true),\n  sky:tex(skyTex(map),false),","const T={f:tex(worldTex(map,'f'),true),\n  sky:tex(skyTex2(map),false),")
rep("const M3={'#':mesh(geo['#']),P:mesh(geo.P),B:mesh(geo.B),f:mesh(geo.f),sh:mesh(geo.sh),sky:null};","const M3={f:mesh(geo.f),sh:mesh(geo.sh),sky:null};for(const k of Object.keys(geo))if(!M3[k])M3[k]=mesh(geo[k]);const USED=Object.keys(geo).filter(k=>k!=='f'&&k!=='sh');for(const k of USED)T[k]=tex(worldTex(map,k),true);")
# 空は1周に1回、なめらかに貼る
a=s.index("const sky=[];for(let k=0;k<32;k++){");b=s.index("\n",a);line=s[a:b]
line2=line.replace("k<32","k<48").replace("k/32*Math.PI*2","k/48*Math.PI*2").replace("(k+1)/32*Math.PI*2","(k+1)/48*Math.PI*2").replace("(k+1)/32*2","(k+1)/48").replace("k/32*2","k/48")
assert line2!=line;s=s[:a]+line2+s[b:]
rep("for(let i=0;i<sky.length;i+=6){const k=Math.floor(i/36);sky[i+3]=sky[i+3]-(k>=16?1:0)}M3.sky=mesh(sky);","M3.sky=mesh(sky);")
# 描画
rep("draw(M3.f,T.f);draw(M3['#'],T.wall);draw(M3.P,T.P);draw(M3.B,T.B);","draw(M3.f,T.f,LT);for(const k of USED)draw(M3[k],T[k],LT);")
rep("const fogc=hex(map.sky[1]);","const fogc=hex(STY[map.st||'city'].fog);")
rep("mini.fillStyle=grid[r][c]==='B'?'#a87c46':'#8d97c4'","mini.fillStyle=HC[grid[r][c]]||'#8d97c4'")
rep("  gl.blendFunc(gl.SRC_ALPHA,gl.ONE);\n  for(const p of s.fx)","  itemsDraw();\n  gl.blendFunc(gl.SRC_ALPHA,gl.ONE);\n  for(const p of s.fx)")
# 4) アイテム
rep("count:on?3.5:0,goal:on?WINK:12}","count:on?3.5:0,goal:on?WINK:12,gr:[],ul:0,ult:0,wx:[]}")
rep('<button type="button" class="au"></button>','<button type="button" class="au"></button><button type="button" class="gn"><span>💣</span>グレネード<b>2</b></button><button type="button" class="po"><span>🧪</span>ポーション<b>2</b></button><button type="button" class="ul"><span>0%</span></button>')
rep("hurt:99,inv:0,fall:0}","hurt:99,inv:0,fall:0,gn:2,po:2,heal:0,gcd:0}")
rep("inv:1.6,fall:0,path:[],reload:0,slow:0,","inv:1.6,fall:0,path:[],reload:0,slow:0,gn:2,po:2,heal:0,")
rep("return false;dmg=Math.round(dmg);if(!v.remote)v.hp-=dmg;","return false;dmg=Math.round(dmg);if(from.me&&!v.me)s.ul=Math.min(100,s.ul+dmg*.25);if(!v.remote)v.hp-=dmg;")
rep("if(from.me){sfx('ko',.8,200);","if(from.me){s.ul=Math.min(100,s.ul+12);sfx('ko',.8,200);")
rep("if(v.me){se('down',1);","if(v.me){s.ult=0;se('down',1);")
rep("hurt(o,e,st.dmg*fall*(head?1.5:1)*(crit?2:1)*(e.me?1:e.team?s.diff.dmg:.6),","hurt(o,e,st.dmg*fall*(head?1.5:1)*(crit?2:1)*(e.me?(s.ult>0?1.5:1):e.team?s.diff.dmg:.6),")
rep("w.ammo--;e.cd=1/w.s.rps;","if(!(e.me&&s.ult>0))w.ammo--;e.cd=1/w.s.rps/(e.me&&s.ult>0?1.6:1);")
rep("e.target.closest('.menu,.pz,.rl,.sw,.zm,.au,.jp,.cr,.pr')","e.target.closest('.menu,.pz,.rl,.sw,.zm,.au,.jp,.cr,.pr,.gn,.po,.ul')")
rep("tap('.rl',()=>P.alive&&reload(P));","tap('.rl',()=>P.alive&&reload(P));tap('.gn',myThrow);tap('.po',drink);tap('.ul',ultimate);")
rep("if(e.code==='KeyQ')swap();","if(e.code==='KeyQ')swap();if(e.code==='KeyG')myThrow();if(e.code==='KeyE')ultimate();if(e.code==='KeyH')drink();")
rep("e.cd-=dt;e.inv-=dt;e.hurt+=dt;","e.cd-=dt;e.inv-=dt;e.hurt+=dt;e.gcd-=dt;if(e.heal>0&&e.alive){const h=Math.min(e.heal,45*dt);e.heal-=h;e.hp=Math.min(e.max,e.hp+h)}")
rep("  if(P.alive&&!s.over&&s.count<=0){const k=s.keys;","  itemsUpdate(dt);\n  if(P.alive&&!s.over&&s.count<=0){const k=s.keys;")
rep("sp=5.2*(1+(w.s.a.speed||0)/100)*(s.zoom?.5:1)*","sp=5.2*(1+(w.s.a.speed||0)/100)*(s.ult>0?1.22:1)*(P.heal>0?.85:1)*(s.zoom?.5:1)*")
rep("let mx=0,mz=0;","let mx=0,mz=0;botItems(e,t,d,vis,dt);\n")
rep("function hud(dt){","function hud(dt){itemHud();")
rep(" // ── 経路探索 ──",open(W+'items.js',encoding='utf-8').read()+" // ── 経路探索 ──")
rep("3対3のチーム戦・先に12回倒すか3分で決着（相手はCPU）。勝利","3対3のチーム戦・先に12回倒すか3分で決着（相手はCPU）。<br>💣グレネード2個・🧪ポーション2個（HP回復）・倒すほどウルトがたまり、満タンで8秒パワーアップ！（試合中に復活すると補充）<br>勝利")
open('/home/claude/tools/fps/fps.js','w',encoding='utf-8').write(s)
css=open('/home/claude/tools/fps/fps_pre_world.css',encoding='utf-8').read()+"\n"+open(W+'items.css',encoding='utf-8').read()
open('/home/claude/tools/fps/fps.css','w',encoding='utf-8').write(css)
print('ok',len(s))
