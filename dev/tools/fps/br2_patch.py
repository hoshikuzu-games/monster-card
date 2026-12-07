p='/home/claude/tools/fps/fps_pre_world.js';s=open(p,encoding='utf-8').read()
if 'function lootInit(' in s:
    print('already');raise SystemExit
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
LOOT=r""" // ══ バトロワ大型アプデ: ルート(武器・回復・アーマー)・倒した敵のドロップ・エアドロップ ══
 function lrar(){const LRC=[40,30,17,9,4];let x=Math.random()*100;for(let k=0;k<5;k++){if(x<LRC[k])return k;x-=LRC[k]}return 0}
 function lcol(l){return l.k==='hp'?[.35,1,.5]:l.k==='ar'?[.4,.7,1]:hex(GCOL[l.g.r])}
 function lopen(x,z){return x>3&&z>3&&x<WX-3&&z<WZ-3&&!hAt(x,z)&&!hAt(x+.8,z)&&!hAt(x-.8,z)&&!hAt(x,z+.8)&&!hAt(x,z-.8)}
 function lootAdd(x,z,k,g){const l={x,z,k,g,taken:false,t0:Math.random()*6};(s.loot||(s.loot=[])).push(l);return l}
 function lootInit(){s.loot=[];let n=0,tries=0;while(n<170&&tries++<4000){const x=3+Math.random()*(WX-6),z=3+Math.random()*(WZ-6);if(!lopen(x,z))continue;const r=Math.random();if(r<.27)lootAdd(x,z,'hp');else if(r<.5)lootAdd(x,z,'ar');else lootAdd(x,z,'gun',newGun(null,lrar()));n++}}
 function airDrop(){const b=s.br;if(!b)return;for(let k=0;k<30;k++){const a=Math.random()*6.283,r=Math.random()*b.r*.6,x=clamp(b.cx+Math.cos(a)*r,6,WX-6),z=clamp(b.cz+Math.sin(a)*r,6,WZ-6);if(lopen(x,z)){s.air={x,z,t:7,h:60};center('<small>📦 エアドロップ投下！<br>ミニマップの金マーカーへ</small>',2200);se('x_swoosh2',.7);fx.flash('#ffd23d',160,.2);return}}}
 function airLand(){const a=s.air;if(!a)return;s.air=null;part(a.x,1,a.z,[1,.85,.3],40,5,.3,1.2);const u=Math.random()<.5?4:3;lootAdd(a.x+1,a.z,'gun',newGun(null,u));lootAdd(a.x-1,a.z+.6,'gun',newGun(null,Math.random()<.5?3:2));lootAdd(a.x,a.z-1,'ar');lootAdd(a.x+.4,a.z+1.2,'hp');if(Math.hypot(a.x-P.x,a.z-P.z)<40)center('<small>📦 エアドロップ着地！</small>',1200)}
 function lootStep(dt){if(s.air){s.air.t-=dt;s.air.h=Math.max(0,s.air.t/7*60);if(s.air.t<=0)airLand()}
  if(!s.loot||!P.alive)return;P.arm=P.arm||0;
  for(const l of s.loot){if(l.taken||Math.hypot(l.x-P.x,l.z-P.z)>1.5)continue;let ok=false,msg='';
   if(l.k==='hp'){if(P.hp<P.max){P.hp=Math.min(P.max,P.hp+45);ok=true;msg='🧪 回復 +45'}}
   else if(l.k==='ar'){if(P.arm<100){P.arm=Math.min(100,P.arm+50);ok=true;msg='🛡 アーマー +50'}}
   else{const w={gun:l.g,s:gunStat(l.g),ammo:gunStat(l.g).mag};if(P.guns.length<2){P.guns.push(w);ok=true;msg=`🔫 ${l.g.n} をゲット`}else if(l.g.r>P.guns[P.cur].gun.r){P.guns[P.cur]=w;P.reload=0;showGun();ok=true;msg=`🔫 ${l.g.n} に持ち替え`}}
   if(ok){l.taken=true;se('pa',1.1);center(`<small>${msg}</small>`,900);if(l.k==='gun'&&l.g.r>=3)fx.flash(GCOL[l.g.r],120,.25)}}
  s.loot=s.loot.filter(l=>!l.taken)}
 function lootDraw(){if(!s.loot&&!s.air)return;const t=realNow()/1000;gl.depthMask(false);
  for(const l of s.loot||[]){const d=Math.hypot(l.x-P.x,l.z-P.z);if(d>70)continue;const c=lcol(l),bob=Math.sin(t*2+l.t0)*.08;
   if(l.k==='gun'){if(!l.tx){const gc=gunCanvas(l.g,'side');l.tx=tex(gc);gc.addEventListener('art',()=>l.tx.up())}spr(l.tx,[l.x,.62+bob,l.z],.95,.58,[1,1,1,1],{fk:0})}else spr(T.dot,[l.x,.5+bob,l.z],.55,.55,[...c,1],{fk:0});
   spr(T.dot,[l.x,.12,l.z],1.1,1.1,[...c,.55],{fk:0})}
  gl.blendFunc(gl.SRC_ALPHA,gl.ONE);
  for(const l of s.loot||[]){const d=Math.hypot(l.x-P.x,l.z-P.z);if(d>70)continue;const c=lcol(l),h=l.k==='gun'?2+(l.g.r)*.9:1.7;spr(T.white,[l.x,h/2,l.z],.1+(l.k==='gun'?l.g.r*.02:0),h,[...c,.28],{fk:0})}
  if(s.air){const a=s.air,c=[1,.85,.3];spr(T.white,[a.x,40,a.z],.35,80,[...c,.3],{fk:0});spr(T.white,[a.x,a.h+1.1,a.z],1.3,1.1,[.75,.5,.2,1],{fk:0});spr(T.dot,[a.x,a.h+2.5,a.z],2.6,1.6,[...c,.7],{fk:0})}
  gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);gl.depthMask(true)}
"""
rep(" function brStep(dt){const b=s.br;if(!b||s.over||s.count>0)return;b.t-=dt;b.zt-=dt;",LOOT+" function brStep(dt){const b=s.br;if(!b||s.over||s.count>0)return;b.t-=dt;b.zt-=dt;lootStep(dt);")
rep("b.mode='shrink';b.from=b.r;","b.mode='shrink';airDrop();b.from=b.r;")
rep("<small>生き残れ！ 敵24人</small>","<small>生き残れ！ 敵24人<br>武器・回復・アーマーを拾え</small>")
rep("s.endNow=()=>endBR(false);","s.endNow=()=>endBR(false);lootInit();setTimeout(()=>{if(!s.dead&&s.br)airDrop()},25000);")
# armor
rep("else netHit(v,dmg,gs);v.flash=.12;","else netHit(v,dmg,gs);if(v.arm>0&&!v.remote){const ab=Math.min(v.arm,Math.round(dmg*.7));v.arm-=ab;v.hp+=ab}v.flash=.12;")
rep("`HP ${Math.ceil(P.hp)} / ${P.max}`","`HP ${Math.ceil(P.hp)} / ${P.max}${P.arm>0?'　🛡'+Math.ceil(P.arm):''}`")
rep("Math.ceil(P.hp),w.ammo,","Math.ceil(P.hp),Math.ceil(P.arm||0),w.ammo,")
# render
rep("  gl.depthMask(false);\n  for(const e of others)if(e.alive&&(!e.team||e.hurt<4))","  lootDraw();gl.depthMask(false);\n  for(const e of others)if(e.alive&&(!e.team||e.hurt<4))")
# minimap
rep("  mini.save();mini.translate(84,84);","  for(const l of s.loot||[]){if(Math.abs(l.x-P.x)>V||Math.abs(l.z-P.z)>V)continue;const c=lcol(l);mini.fillStyle=`rgb(${c.map(v=>v*255|0)})`;mini.fillRect((l.x-ox)*k-1.5,(l.z-oz)*k-1.5,3,3)}\n  if(s.air){const a=s.air,x=clamp((a.x-ox)*k,6,162),y=clamp((a.z-oz)*k,6,162);mini.fillStyle='#ffd23d';mini.fillRect(x-5,y-5,10,10);mini.strokeStyle='#fff';mini.lineWidth=1.5;mini.strokeRect(x-5,y-5,10,10)}\n  mini.save();mini.translate(84,84);")
# bot drops
rep("{v.hp=0;v.alive=false;","{v.hp=0;v.alive=false;if(s.br&&!v.me&&v.guns?.[0]){lootAdd(v.x,v.z,'gun',v.guns[0].gun);if(Math.random()<.5)lootAdd(v.x+.8,v.z+.4,Math.random()<.5?'hp':'ar')}")
open(p,'w',encoding='utf-8').write(s);print('ok')
