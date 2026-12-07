p='/home/claude/tools/fps/fps_pre_world.js';s=open(p,encoding='utf-8').read()
if 'function brMap(' in s:
    print('already');raise SystemExit
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
# ── マップ生成 ──
rep("function startGame(on){const g=G(),surv=!on&&g.mode===1,map=MAPS[on?on.map:g.map],",r'''function brMap(){const N=160,g=Array.from({length:N},()=>Array(N).fill('.')),occ=Array.from({length:N},()=>Array(N).fill(0));
 const put=(c,r,k)=>{if(r>0&&c>0&&r<N-1&&c<N-1&&g[r][c]==='.')g[r][c]=k};
 for(let i=0;i<N;i++){g[0][i]=g[N-1][i]=g[i][0]=g[i][N-1]='#'}
 let tries=0,made=0;while(made<85&&tries++<900){const w=rnd(11)+8,h=rnd(9)+8,c0=rnd(N-w-8)+4,r0=rnd(N-h-8)+4;let ok=true;for(let r=r0-3;r<r0+h+3&&ok;r++)for(let c=c0-3;c<c0+w+3;c++)if(occ[r][c]){ok=false;break}if(!ok)continue;
  for(let r=r0-3;r<r0+h+3;r++)for(let c=c0-3;c<c0+w+3;c++)occ[r][c]=1;made++;
  for(let r=r0;r<r0+h;r++)for(let c=c0;c<c0+w;c++)if(r===r0||r===r0+h-1||c===c0||c===c0+w-1)g[r][c]='#';
  const dn=2+rnd(2);for(let k=0;k<dn;k++){const side=rnd(4),t=side<2?c0+2+rnd(w-5):r0+2+rnd(h-5);for(let o=0;o<2;o++){if(side===0)g[r0][t+o]='.';else if(side===1)g[r0+h-1][t+o]='.';else if(side===2)g[t+o][c0]='.';else g[t+o][c0+w-1]='.'}}
  for(let k=0;k<(w*h>>5);k++){const c=c0+2+rnd(w-4),r=r0+2+rnd(h-4);if(g[r][c]==='.')g[r][c]=Math.random()<.2?'P':'B'}}
 for(let k=0;k<650;k++){const c=rnd(N-8)+4,r=rnd(N-8)+4;if(occ[r][c])continue;const n=1+rnd(3),v=Math.random()<.5;for(let i=0;i<n;i++)put(v?c+i:c,v?r:r+i,'B')}
 for(let k=0;k<170;k++){const c=rnd(N-8)+4,r=rnd(N-8)+4;if(!occ[r][c])put(c,r,'P')}
 for(let k=0;k<48;k++){const c=rnd(N-30)+4,r=rnd(N-30)+4,len=5+rnd(9),v=Math.random()<.5;if(occ[r][c])continue;for(let i=0;i<len;i++){if(i===len>>1)continue;if(!occ[v?r:r+i][v?c+i:c])put(v?c+i:c,v?r:r+i,'#')}}
 const clear=(c,r)=>{for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)if(g[r+a][c+b]!=='.')return false;return true};
 const sp=(ch,n)=>{let m=0,t=0;while(m<n&&t++<4000){const c=rnd(N-8)+4,r=rnd(N-8)+4;if(clear(c,r)){g[r][c]=ch;m++}}};
 sp('a',14);sp('b',80);
 return{n:'バトルロイヤル島',sky:['#0b1c44','#4a8cc8','#f6c8a0'],floor:'#4d5e48',wall:'#9aa0ae',glow:'#ffd23d',g:g.map(r=>r.join(''))}}
function startGame(on){const g=G(),surv=!on&&g.mode===1,br=!on&&g.mode===2,map=br?brMap():MAPS[on?on.map:g.map],''')
rep("t:surv?1e9:180","t:surv||br?1e9:180")
rep('<button type="button" class="au"></button>','<button type="button" class="au"></button><button type="button" class="jp">ジャンプ</button><button type="button" class="cr">しゃがみ</button><button type="button" class="pr">伏せ</button>')
rep("if(!on)for(let k=0;k<2;k++)mk(take(m2.length?m2:pool),0,[botGun()]);","if(!on&&!br)for(let k=0;k<2;k++)mk(take(m2.length?m2:pool),0,[botGun()]);")
rep("if(!on&&!surv)for(let k=0;k<3;k++)mk(take(strong),1,[botGun()]);","if(!on&&!surv&&!br)for(let k=0;k<3;k++)mk(take(strong),1,[botGun()]);")
rep(" s.me=P;P.pitch=0;"," s.me=P;P.pitch=0;P.stance=0;P.jy=0;P.vy=0;P.eyeH=1.55;P.sh=1;")
rep("  s.ents.forEach(spawn);\n if(surv){","  if(br)for(let k=0;k<24;k++)mk(take(pool),1,[botGun(k%6===0?1:0)]);\n  s.ents.forEach(spawn);\n if(surv){")
rep("if(surv){s.sv={w:0,t:2.5,pend:true};s.goal=1e9;s.endNow=()=>endSurv()}",r'''if(surv){s.sv={w:0,t:2.5,pend:true};s.goal=1e9;s.endNow=()=>endSurv()}
 const ZONE={name:'ゾーン',team:2,k:0,me:false},BRP=[[45,30,150,2],[35,25,90,4],[30,22,52,7],[25,20,26,11],[20,20,6,16]];
 if(br){s.goal=1e9;const R0=Math.hypot(WX,WZ)*.62;s.br={ph:0,mode:'wait',t:BRP[0][0],tot:1,cx:WX*(.32+Math.random()*.36),cz:WZ*(.32+Math.random()*.36),r:R0,from:R0,to:R0,zt:0};s.endNow=()=>endBR(false);setTimeout(()=>{if(s.dead)return;center('<small>生き残れ！ 敵24人</small>',2200);fx.bars('#ffd23d',1800);fx.text('BATTLE ROYALE','#ffd23d',1800,40,'22%')},500)}
 function brStep(dt){const b=s.br;if(!b||s.over||s.count>0)return;b.t-=dt;b.zt-=dt;
  if(b.mode==='wait'){if(b.t<=0){b.mode='shrink';b.from=b.r;b.to=BRP[b.ph][2];b.tot=BRP[b.ph][1];b.t=b.tot;center('<small>ゾーン収縮開始！</small>',1500);fx.flash('#ff2040',150,.3)}}
  else if(b.mode==='shrink'){const k=1-Math.max(0,b.t)/b.tot;b.r=b.from+(b.to-b.from)*k;if(b.t<=0){b.r=b.to;b.ph++;if(b.ph<BRP.length){b.mode='wait';b.t=BRP[b.ph][0]}else b.mode='done'}}
  const dps=BRP[Math.min(b.ph,BRP.length-1)][3];
  for(const e of s.ents){if(!e.alive||e.remote)continue;if(Math.hypot(e.x-b.cx,e.z-b.cz)>b.r){e.hp-=e.max*dps/100*dt;e.hurt=0;if(e.me&&b.zt<=0){b.zt=.8;s.shake=Math.max(s.shake,.1);fx.flash('#ff0030',140,.25)}if(e.hp<=0)die(e,ZONE,false)}}}
 function endBR(win){if(s.over)return;s.over=true;countKills();const alive=s.ents.filter(e=>e.alive&&!e.me).length,rank=win?1:alive+1,pt=Math.round((win?400:Math.max(20,(26-rank)*9))+P.k*12);stats.pt+=pt;g.brw=(g.brw||0)+(win?1:0);g.brb=Math.min(g.brb||99,rank);upDone();se(win?'win':'lose',1.1);
  if(win){fx.flash('#ffd23d',300,.6);fx.text('WINNER WINNER!','#ffd23d',2000,40)}
  setTimeout(()=>{if(s.dead)return;const m=q('.menu');m.classList.remove('hide');m.innerHTML=`<div class="end ${win?'win':''}"><h3>${win?'WINNER WINNER!':'第'+rank+'位'}</h3><p class="sc">${win?'最後の1人になった！':'25人中 第'+rank+'位'} ・ ${P.k}キル</p><p>最高順位 第${g.brb}位 ・ 優勝 ${g.brw||0}回</p><p class="get">+${pt}pt</p><button type="button" class="fgo">もう一度</button><button type="button" class="quit">ロビーへ</button></div>`;m.querySelector('.fgo').onclick=()=>{stopGame();startGame()};title();m.querySelector('.quit').onclick=()=>{stopGame();lobby()}},win?900:1800)}
 function wp(e){const b=s.br;if(Math.hypot(e.x-b.cx,e.z-b.cz)>b.r-4)return{x:b.cx,z:b.cz};
  if(!e.wpt||e.wpt.t<=0||Math.hypot(e.wpt.x-e.x,e.wpt.z-e.z)<3){for(let k=0;k<12;k++){const a=Math.random()*6.283,r=Math.random()*b.r*.8,x=clamp(b.cx+Math.cos(a)*r,4,WX-4),z=clamp(b.cz+Math.sin(a)*r,4,WZ-4);if(walk(x/CS|0,z/CS|0)){e.wpt={x,z,t:25};break}}if(!e.wpt)e.wpt={x:b.cx,z:b.cz,t:5}}
  e.wpt.t-=.016;return e.wpt}
 // ── しゃがみ・ジャンプ・伏せ（ひとり用のみ） ──
 function setStance(n){if(on||!P.alive||s.over)return;P.stance=n;q('.cr').classList.toggle('on',n===1);q('.pr').classList.toggle('on',n===2)}
 function jump(){if(on||!P.alive||s.over||s.count>0)return;if(P.stance)setStance(0);if(P.jy<=hAt(P.x,P.z)+.03)P.vy=5.8}
 function stanceStep(dt){if(!P.alive||s.over)return;const gh=hAt(P.x,P.z);P.vy-=15*dt;P.jy+=P.vy*dt;if(P.jy<=gh){P.jy=gh;P.vy=0}
  if(!on){const k=s.keys;if(k.KeyC&&!P._c){P._c=1;setStance(P.stance===1?0:1)}if(!k.KeyC)P._c=0;if(k.KeyZ&&!P._z){P._z=1;setStance(P.stance===2?0:2)}if(!k.KeyZ)P._z=0;if(k.KeyV&&!P._v){P._v=1;jump()}if(!k.KeyV)P._v=0}
  P.eyeH+=([1.55,1.05,.5][P.stance]-P.eyeH)*Math.min(1,dt*12);P.sh=P.eyeH/1.55}
 if(on)['.jp','.cr','.pr'].forEach(x=>q(x).classList.add('hide'));''')
rep("const solid=(x,z,r=.42)=>hAt(x-r,z-r)||hAt(x+r,z-r)||hAt(x-r,z+r)||hAt(x+r,z+r);","const solid=(x,z,r=.42,hh=0)=>hAt(x-r,z-r)>hh||hAt(x+r,z-r)>hh||hAt(x-r,z+r)>hh||hAt(x+r,z+r)>hh;")
rep("function move(e,dx,dz){if(!solid(e.x+dx,e.z))e.x+=dx;if(!solid(e.x,e.z+dz))e.z+=dz}","function move(e,dx,dz){const hh=(e.jy||0)+.06;if(!solid(e.x+dx,e.z,.42,hh))e.x+=dx;if(!solid(e.x,e.z+dz,.42,hh))e.z+=dz}")
# 当たり判定(伏せ/ジャンプ)
rep("y=oy+dy*t;if(px*px+pz*pz>(.58+pad*t)**2||y<-pad*t||y>2.15+pad*t)return null;return{t,head:y>1.5}}","y=oy+dy*t-(e.jy||0),sh=e.sh||1;if(px*px+pz*pz>(.58+pad*t)**2||y<-pad*t||y>2.15*sh+pad*t)return null;return{t,head:y>1.5*sh}}")
rep("const st=w.s,ox=e.x,oy=1.55,oz=e.z;","const st=w.s,ox=e.x,oy=e.me?(P.eyeH||1.55)+(P.jy||0):1.55,oz=e.z;")
rep("const sp=st.spr*(e.me?(s.zoom?.25:1):1),","const sp=st.spr*(e.me?(s.zoom?.25:1)*[1,.75,.5][P.stance||0]*(P.jy>hAt(P.x,P.z)+.1?1.8:1):1),")
rep("eye=P.alive?1.55+bobv:","eye=P.alive?(P.eyeH||1.55)+(P.jy||0)+bobv:")
# 死亡・終了
rep("center(`<b>やられた</b><small>3秒で復帰</small>`,2800)","center(br?'<b>脱落…</b>':`<b>やられた</b><small>3秒で復帰</small>`,2800)")
rep("if(surv&&v.me&&v.d>=3)end()}}","if(surv&&v.me&&v.d>=3)end();if(br&&!s.over){if(v.me)endBR(false);else if(!s.ents.some(o=>o.team===1&&o.alive))endBR(true)}}}")
rep("if(surv&&e.team===1){if(e.fall>4)e.gone=1;continue}","if(br)continue;if(surv&&e.team===1){if(e.fall>4)e.gone=1;continue}")
rep("  for(const e of s.ents){e.flash=Math.max(0,e.flash-dt);","  brStep(dt);stanceStep(dt);\n  for(const e of s.ents){e.flash=Math.max(0,e.flash-dt);")
rep("const m=Math.min(1,l),w=P.guns[P.cur],sp=5.2*","const m=Math.min(1,l)*[1,.55,.25][P.stance||0],w=P.guns[P.cur],sp=5.2*")
rep("tap('.rl',()=>P.alive&&reload(P));","tap('.rl',()=>P.alive&&reload(P));tap('.jp',()=>jump());tap('.cr',()=>setStance(P.stance===1?0:1));tap('.pr',()=>setStance(P.stance===2?0:2));")
rep("e.target.closest('.menu,.pz,.rl,.sw,.zm,.au')","e.target.closest('.menu,.pz,.rl,.sw,.zm,.au,.jp,.cr,.pr')")
# bot
rep("if(e.pt<=0){e.pt=.7+Math.random()*.6;e.path=vis?[]:path(e,t)}","const gt=br&&d>75?wp(e):t;if(e.pt<=0){e.pt=.7+Math.random()*.6;e.path=vis?[]:path(e,gt)}")
rep("if(!e.path.length)e.path=path(e,t);","if(!e.path.length&&(e.pw=(e.pw||0)-dt)<=0){e.path=path(e,gt);e.pw=.5}")
# HUD
rep("key=[tm,sv?sv.w+'/'+left+'/'+P.d:0,s.score,","key=[tm,sv?sv.w+'/'+left+'/'+P.d:0,s.br?Math.ceil(s.br.t)+s.br.mode+s.br.ph+'/'+s.ents.filter(e=>e.alive&&!e.me).length+'/'+P.k:0,s.score,")
rep("if(sv){q('.tm').textContent='WAVE '+sv.w;","if(s.br){const b=s.br;q('.tm').textContent=b.mode==='shrink'?'収縮中':b.mode==='done'?'最終ゾーン':'収縮まで'+(Math.ceil(b.t)/60|0)+':'+String(Math.ceil(b.t)%60).padStart(2,'0');q('.sa').textContent='🔫'+P.k;q('.sb').textContent='生存'+(1+s.ents.filter(e=>e.alive&&!e.me).length)}else if(sv){q('.tm').textContent='WAVE '+sv.w;")
rep("s.mini=.1;const k=168/WX;","s.mini=.1;if(s.br){miniBR();return}const k=168/WX;")
rep(" function hud(dt){",r''' function miniBR(){const V=90,k=168/(V*2),ox=P.x-V,oz=P.z-V,b=s.br;mini.clearRect(0,0,168,168);mini.fillStyle='#070918b0';mini.fillRect(0,0,168,168);
  const c0=Math.max(0,Math.floor(ox/CS)),c1=Math.min(W-1,Math.ceil((P.x+V)/CS)),r0=Math.max(0,Math.floor(oz/CS)),r1=Math.min(H-1,Math.ceil((P.z+V)/CS));
  for(let r=r0;r<=r1;r++)for(let c=c0;c<=c1;c++){const h_=HGT[grid[r][c]];if(h_){mini.fillStyle=h_<2?'#a87c46':'#8d97c4';mini.fillRect((c*CS-ox)*k,(r*CS-oz)*k,CS*k+.5,CS*k+.5)}}
  mini.strokeStyle='#4fc8ff';mini.lineWidth=2;mini.beginPath();mini.arc((b.cx-ox)*k,(b.cz-oz)*k,b.r*k,0,7);mini.stroke();
  if(b.mode==='wait'&&b.ph<BRP.length){mini.strokeStyle='#ffffffaa';mini.lineWidth=1;mini.beginPath();mini.arc((b.cx-ox)*k,(b.cz-oz)*k,BRP[b.ph][2]*k,0,7);mini.stroke()}
  for(const e of s.ents){if(!e.alive||e.me||Math.abs(e.x-P.x)>V||Math.abs(e.z-P.z)>V)continue;if(!(e.cd>-.9||sees(P,e)))continue;mini.fillStyle='#ff5468';mini.beginPath();mini.arc((e.x-ox)*k,(e.z-oz)*k,4.5,0,7);mini.fill()}
  mini.save();mini.translate(84,84);mini.rotate(P.yaw);mini.fillStyle='#ffe27a';mini.beginPath();mini.moveTo(0,-8);mini.lineTo(6,6);mini.lineTo(0,3);mini.lineTo(-6,6);mini.fill();mini.restore()}
 function hud(dt){''')
# ゾーンの壁
rep("gl.depthMask(false);draw(M3.sh,T.shade);","gl.depthMask(false);draw(M3.sh,T.shade);if(s.br)zoneRing();")
rep(" function spr(t,c,w,h,tint,opt={}){",r''' function zoneRing(){const b=s.br,N=72,d=[];for(let i=0;i<N;i++){const a0=i/N*6.2832,a1=(i+1)/N*6.2832,x0=b.cx+Math.cos(a0)*b.r,z0=b.cz+Math.sin(a0)*b.r,x1=b.cx+Math.cos(a1)*b.r,z1=b.cz+Math.sin(a1)*b.r;for(const [x,y,z] of [[x0,0,z0],[x1,0,z1],[x1,40,z1],[x0,0,z0],[x1,40,z1],[x0,40,z0]])d.push(x,y,z,.5,.5,1)}
  gl.bindBuffer(gl.ARRAY_BUFFER,dyn);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(d),gl.STREAM_DRAW);draw({b:dyn,n:N*6},T.white,[.3,.7,1,.26],0)}
 function spr(t,c,w,h,tint,opt={}){''')
# ロビー
rep("[{n:'3対3'},{n:'🧟サバイバル'}],'mode')","[{n:'3対3'},{n:'🧟サバイバル'},{n:'🪂バトロワ'}],'mode')")
rep("g.mode===1?`🧟サバイバル：","g.mode===2?`🪂バトロワ：とても広いマップに敵CPU24人。やられたら終わりの1回勝負！時間とともに青いゾーンが縮み、外にいるとダメージ。最後の1人になれば優勝（+400pt）。順位とキル数でもptがもらえます。しゃがみ・伏せ・ジャンプで撃ち合いを有利に。<br>最高順位 第${g.brb||'-'}位・優勝 ${g.brw||0}回<br>`:g.mode===1?`🧟サバイバル：")
open(p,'w',encoding='utf-8').write(s)
c=open('/home/claude/tools/fps/fps_pre_world.css',encoding='utf-8').read()
if '#fps .jp' not in c:
    c+="\n#fps .jp,#fps .cr,#fps .pr{position:absolute;left:8px;width:50px;height:50px;border-radius:50%;border:2px solid #fff8;background:#0a0b1e88;color:#fff;font-weight:900;font-size:.5rem;padding:0;touch-action:none}\n#fps .jp{top:calc(env(safe-area-inset-top) + 250px)}#fps .cr{top:calc(env(safe-area-inset-top) + 308px)}#fps .pr{top:calc(env(safe-area-inset-top) + 366px)}#fps .cr.on,#fps .pr.on{background:#2c8f5acc}\n"
    open('/home/claude/tools/fps/fps_pre_world.css','w',encoding='utf-8').write(c)
print('ok')
