p='/home/claude/tools/fps/fps_pre_world.js';s=open(p,encoding='utf-8').read()
if 'function chestLoot(' in s:
    print('already');raise SystemExit
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
# ───────── 1. 新しいマップ(広い・ランドマーク)
i=s.index("function brMap(){");j=s.index("g:g.map(r=>r.join(''))}}",i)+len("g:g.map(r=>r.join(''))}}")
BRMAP=r"""function brMap(){const N=300,g=Array.from({length:N},()=>Array(N).fill('.')),occ=Array.from({length:N},()=>Array(N).fill(0));
 const put=(c,r,k)=>{if(r>0&&c>0&&r<N-1&&c<N-1&&g[r][c]==='.')g[r][c]=k},set=(c,r,k)=>{if(r>0&&c>0&&r<N-1&&c<N-1)g[r][c]=k};
 for(let i=0;i<N;i++){g[0][i]=g[N-1][i]=g[i][0]=g[i][N-1]='#'}
 const lm=[];
 const ring=(c0,r0,w,h,gate)=>{for(let r=r0;r<r0+h;r++)for(let c=c0;c<c0+w;c++)if(r===r0||r===r0+h-1||c===c0||c===c0+w-1)set(c,r,'#');
  for(let k=0;k<4;k++){const mc=c0+(w>>1),mr=r0+(h>>1);for(let o=-gate;o<=gate;o++){if(k===0)set(mc+o,r0,'.');else if(k===1)set(mc+o,r0+h-1,'.');else if(k===2)set(c0,mr+o,'.');else set(c0+w-1,mr+o,'.')}}};
 const house=(c0,r0,w,h)=>{for(let r=r0;r<r0+h;r++)for(let c=c0;c<c0+w;c++)if(r===r0||r===r0+h-1||c===c0||c===c0+w-1)set(c,r,'#');const side=rnd(4),t=side<2?c0+2+rnd(Math.max(1,w-5)):r0+2+rnd(Math.max(1,h-5));for(let o=0;o<2;o++){if(side===0)set(t+o,r0,'.');else if(side===1)set(t+o,r0+h-1,'.');else if(side===2)set(c0,t+o,'.');else set(c0+w-1,t+o,'.')}for(let k=0;k<(w*h>>5);k++){const c=c0+2+rnd(Math.max(1,w-4)),r=r0+2+rnd(Math.max(1,h-4));if(g[r][c]==='.')set(c,r,Math.random()<.2?'P':'B')}};
 const castle=(c0,r0,w,h)=>{ring(c0,r0,w,h,2);for(const [a,b] of [[c0,r0],[c0+w-6,r0],[c0,r0+h-6],[c0+w-6,r0+h-6]])for(let r=b;r<b+6;r++)for(let c=a;c<a+6;c++)set(c,r,'#');house(c0+(w>>1)-8,r0+(h>>1)-8,16,16);for(let k=0;k<30;k++)put(c0+8+rnd(w-16),r0+8+rnd(h-16),Math.random()<.4?'P':'B')};
 const city=(c0,r0,w,h)=>{for(let r=r0;r+11<=r0+h;r+=14)for(let c=c0;c+10<=c0+w;c+=13)house(c+rnd(2),r+rnd(2),9+rnd(3),8+rnd(3))};
 const arena=(c0,r0,w,h)=>{const cx=c0+w/2,cz=r0+h/2,R=w/2;for(let a=0;a<720;a++){const t=a/720*6.2832,gap=Math.abs(Math.sin(t*2))<.1;if(!gap)for(const rr of [R,R-1])set(Math.round(cx+Math.cos(t)*rr),Math.round(cz+Math.sin(t)*rr),'#');if(a%30===0)for(const rr of [R*.62])set(Math.round(cx+Math.cos(t)*rr),Math.round(cz+Math.sin(t)*rr),'P')}for(let k=0;k<22;k++)put(Math.round(cx-8+rnd(16)),Math.round(cz-8+rnd(16)),'B')};
 const fort=(c0,r0,w,h)=>{ring(c0,r0,w,h,1);for(let r=r0+5;r<r0+h-5;r+=6)for(let c=c0+5;c<c0+w-5;c++)if(((c-c0)%11)>1)set(c,r,'B');for(let k=0;k<18;k++)put(c0+3+rnd(w-6),r0+3+rnd(h-6),'P')};
 const ruins=(c0,r0,w,h)=>{for(let k=0;k<26;k++)house(c0+rnd(w-12),r0+rnd(h-10),6+rnd(6),6+rnd(5));for(let k=0;k<(w*h>>4);k++)put(c0+rnd(w),r0+rnd(h),Math.random()<.5?'B':'P')};
 const tower=(c0,r0,w,h)=>{ring(c0,r0,w,h,2);for(let r=r0+(h>>1)-3;r<r0+(h>>1)+3;r++)for(let c=c0+(w>>1)-3;c<c0+(w>>1)+3;c++)set(c,r,'#');for(let k=0;k<14;k++)put(c0+3+rnd(w-6),r0+3+rnd(h-6),'P')};
 const LMS=[['ほしくず城',castle,56,56],['ネオンシティ',city,72,60],['スターアリーナ',arena,52,52],['ひみつ基地',fort,46,46],['廃墟のまち',ruins,64,52],['月見の塔',tower,34,34],['ミラージュ市場',city,60,48],['鉄の要塞',fort,50,44]];
 const secs=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++)secs.push([a,b]);for(let k=secs.length-1;k>0;k--){const j=rnd(k+1);[secs[k],secs[j]]=[secs[j],secs[k]]}
 LMS.forEach(([n,fn,w,h],k)=>{const [a,b]=secs[k],sw=(N-20)/3,c0=Math.floor(10+a*sw+rnd(Math.max(1,Math.floor(sw-w-4)))+2),r0=Math.floor(10+b*sw+rnd(Math.max(1,Math.floor(sw-h-4)))+2);
  for(let r=r0-3;r<r0+h+3;r++)for(let c=c0-3;c<c0+w+3;c++)occ[r][c]=1;fn(c0,r0,w,h);lm.push({n,x:(c0+w/2)*CS,z:(r0+h/2)*CS,r:Math.max(w,h)*CS/2})});
 let tries=0,made=0;while(made<260&&tries++<3200){const w=rnd(11)+8,h=rnd(9)+8,c0=rnd(N-w-8)+4,r0=rnd(N-h-8)+4;let ok=true;for(let r=r0-3;r<r0+h+3&&ok;r++)for(let c=c0-3;c<c0+w+3;c++)if(occ[r][c]){ok=false;break}if(!ok)continue;
  for(let r=r0-3;r<r0+h+3;r++)for(let c=c0-3;c<c0+w+3;c++)occ[r][c]=1;made++;house(c0,r0,w,h)}
 for(let k=0;k<2300;k++){const c=rnd(N-8)+4,r=rnd(N-8)+4;if(occ[r][c])continue;const n=1+rnd(3),v=Math.random()<.5;for(let i=0;i<n;i++)put(v?c+i:c,v?r:r+i,'B')}
 for(let k=0;k<650;k++){const c=rnd(N-8)+4,r=rnd(N-8)+4;if(!occ[r][c])put(c,r,'P')}
 for(let k=0;k<170;k++){const c=rnd(N-30)+4,r=rnd(N-30)+4,len=5+rnd(9),v=Math.random()<.5;if(occ[r][c])continue;for(let i=0;i<len;i++){if(i===len>>1)continue;if(!occ[v?r:r+i][v?c+i:c])put(v?c+i:c,v?r:r+i,'#')}}
 const clear=(c,r)=>{for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)if(g[r+a][c+b]!=='.')return false;return true};
 const sp=(ch,n)=>{let m=0,t=0;while(m<n&&t++<4000){const c=rnd(N-8)+4,r=rnd(N-8)+4;if(clear(c,r)){g[r][c]=ch;m++}}};
 sp('a',6);sp('b',6);
 return{n:'バトルロイヤル島',sky:['#0b1c44','#4a8cc8','#f6c8a0'],floor:'#4d5e48',wall:'#9aa0ae',glow:'#ffd23d',lm,g:g.map(r=>r.join(''))}}"""
s=s[:i]+BRMAP+s[j:]
# ───────── 2. 宝箱・インベントリ・全体マップ(ルートのブロックを差し替え)
i=s.index(" // ══ バトロワ大型アプデ: ルート");j=s.index(" function brStep(dt){")
LOOT=r""" // ══ バトロワ大型アプデ2: 宝箱・5スロット・ポーション/シールド・全体マップ ══
 function lrar(){const LRC=[40,30,17,9,4];let x=Math.random()*100;for(let k=0;k<5;k++){if(x<LRC[k])return k;x-=LRC[k]}return 0}
 function lcol(l){return l.k==='hp'?[.35,1,.5]:l.k==='sp'?[.4,.7,1]:l.k==='gn'?[1,.6,.3]:hex(GCOL[l.g.r])}
 function lopen(x,z){return x>3&&z>3&&x<WX-3&&z<WZ-3&&!hAt(x,z)&&!hAt(x+.8,z)&&!hAt(x-.8,z)&&!hAt(x,z+.8)&&!hAt(x,z-.8)}
 function lootAdd(x,z,k,g){const l={x,z,k,g,taken:false,t0:Math.random()*6};(s.loot||(s.loot=[])).push(l);return l}
 function slotsUsed(){return P.guns.length+(P.po>0?1:0)+(P.sp>0?1:0)+(P.gn>0?1:0)}
 function chestLoot(x,z,air){const items=[['gun',newGun(null,air?(Math.random()<.5?4:3):lrar())]];const n=air?4:3;for(let k=1;k<n;k++){const r=Math.random();items.push(r<.22&&!air?['gun',newGun(null,lrar())]:r<.55?['hp']:r<.85?['sp']:['gn'])}
  items.forEach((it,k)=>{const a=k/items.length*6.283+Math.random()*.6;const px=x+Math.cos(a)*1.4,pz=z+Math.sin(a)*1.4;lootAdd(lopen(px,pz)?px:x,lopen(px,pz)?pz:z,it[0],it[1])})}
 function lootInit(){s.loot=[];s.chests=[];const mkc=(x,z)=>s.chests.push({x,z,t0:Math.random()*6});
  for(const L of map.lm||[]){let c=0,t=0;while(c<10&&t++<500){const a=Math.random()*6.283,r=Math.sqrt(Math.random())*L.r*.85,x=L.x+Math.cos(a)*r,z=L.z+Math.sin(a)*r;if(lopen(x,z)){mkc(x,z);c++}}}
  let n=0,t=0;while(n<240&&t++<9000){const x=3+Math.random()*(WX-6),z=3+Math.random()*(WZ-6);if(lopen(x,z)){mkc(x,z);n++}}}
 function airDrop(){const b=s.br;if(!b)return;for(let k=0;k<30;k++){const a=Math.random()*6.283,r=Math.random()*b.r*.6,x=clamp(b.cx+Math.cos(a)*r,6,WX-6),z=clamp(b.cz+Math.sin(a)*r,6,WZ-6);if(lopen(x,z)){s.air={x,z,t:9,h:60};center('<small>📦 エアドロップ投下！<br>地図の金マーカーへ</small>',2200);se('x_swoosh2',.7);fx.flash('#ffd23d',160,.2);return}}}
 function airLand(){const a=s.air;if(!a)return;s.air=null;part(a.x,1,a.z,[1,.85,.3],40,5,.3,1.2);s.chests.push({x:a.x,z:a.z,t0:0,air:true});if(Math.hypot(a.x-P.x,a.z-P.z)<45)center('<small>📦 エアドロップ着地！</small>',1200)}
 function lootStep(dt){if(s.air){s.air.t-=dt;s.air.h=Math.max(0,s.air.t/9*60);if(s.air.t<=0)airLand()}
  if(!s.loot||!P.alive)return;P.arm=P.arm||0;
  for(const c of s.chests){if(Math.hypot(c.x-P.x,c.z-P.z)<2.3){c.open=true;se('capopen',.9);part(c.x,.8,c.z,[1,.85,.35],28,4,.25,.9);fx.flash('#ffd23d',90,.16);chestLoot(c.x,c.z,c.air)}}
  if(s.chests.some(c=>c.open))s.chests=s.chests.filter(c=>!c.open);
  for(const l of s.loot){if(l.taken||Math.hypot(l.x-P.x,l.z-P.z)>1.6)continue;let ok=false,msg='';const used=slotsUsed();
   if(l.k==='hp'){if(P.po>0?P.po<5:used<5){P.po++;ok=true;msg='🧪 ポーション'}}
   else if(l.k==='sp'){if(P.sp>0?P.sp<5:used<5){P.sp++;ok=true;msg='🛡 シールドポーション'}}
   else if(l.k==='gn'){if(P.gn>0?P.gn<5:used<5){P.gn++;ok=true;msg='💣 グレネード'}}
   else{const w={gun:l.g,s:gunStat(l.g),ammo:gunStat(l.g).mag};if(used<5){P.guns.push(w);ok=true;msg=`🔫 ${l.g.n} をゲット`}else{let wi=0;for(let k=1;k<P.guns.length;k++)if(P.guns[k].gun.r<P.guns[wi].gun.r)wi=k;if(l.g.r>P.guns[wi].gun.r){P.guns[wi]=w;if(wi===P.cur){P.reload=0;showGun()}ok=true;msg=`🔫 ${l.g.n} に入れ替え`}}}
   if(ok){l.taken=true;se('pa',1.1);center(`<small>${msg}</small>`,900);if(l.k==='gun'&&l.g.r>=3)fx.flash(GCOL[l.g.r],120,.25)}}
  s.loot=s.loot.filter(l=>!l.taken);
  const b=s.br;if(b&&map.lm){const L=map.lm.find(L=>Math.hypot(L.x-P.x,L.z-P.z)<L.r);const nm=L?L.n:'';if(nm!==s.lmIn){s.lmIn=nm;if(nm)center(`<small>📍 ${nm}</small>`,1500)}}
  slotsHud()}
 function drinkSp(){if(!P.alive||s.over||s.count>0||s.paused||P.sp<=0||(P.arm||0)>=100)return;P.sp--;P.arm=Math.min(100,(P.arm||0)+50);se('lvup',.9);try{flash('#4da8ff',.25,420)}catch{}part(P.x,.6,P.z,[.4,.7,1],24,2.5,.2,.9);q('.vm').animate([{translate:'0 0'},{translate:'0 120px',offset:.25},{translate:'0 120px',offset:.7},{translate:'0 0'}],{duration:800,easing:'ease-in-out'})}
 let slotKey='';
 function slotsHud(){const el_=q('.slots');if(!el_)return;const it=[];P.guns.forEach((w,i)=>it.push({t:'gun',i,w}));if(P.po>0)it.push({t:'po',n:P.po});if(P.sp>0)it.push({t:'sp',n:P.sp});if(P.gn>0)it.push({t:'gn',n:P.gn});
  const key=it.map(o=>o.t+(o.i??'')+(o.n??'')+(o.w?o.w.gun.id:'')).join('|')+P.cur;if(key===slotKey)return;slotKey=key;
  let h='';for(let k=0;k<5;k++){const o=it[k];if(!o){h+='<button type="button" class="slot e" disabled></button>';continue}
   if(o.t==='gun')h+=`<button type="button" class="slot${o.i===P.cur?' on':''}" data-a="g${o.i}" style="--c:${GCOL[o.w.gun.r]}"><small>${o.w.gun.n.slice(0,6)}</small></button>`;
   else h+=`<button type="button" class="slot" data-a="${o.t}" style="--c:${o.t==='po'?'#37e07a':o.t==='sp'?'#58a8ff':'#ff9a4a'}"><span>${o.t==='po'?'🧪':o.t==='sp'?'🛡':'💣'}</span><b>${o.n}</b></button>`}
  el_.innerHTML=h}
 function slotsInit(){const el_=document.createElement('div');el_.className='slots';ui.append(el_);ui.classList.add('brm');
  el_.addEventListener('pointerdown',e=>{e.stopPropagation();e.preventDefault();const b=e.target.closest('.slot');if(!b||!b.dataset.a||!P.alive)return;const a=b.dataset.a;
   if(a[0]==='g'){const i=+a.slice(1);if(i!==P.cur&&P.guns[i]){P.cur=i;P.reload=0;P.cd=.3;showGun();slotKey=''}}else if(a==='po')drink();else if(a==='sp')drinkSp();else if(a==='gn')myThrow();slotsHud()},sig)}
 let mapOn=null;
 function mapToggle(){if(mapOn){clearInterval(mapOn.iv);mapOn.el.remove();mapOn=null;return}
  const o=document.createElement('div');o.className='mapov';o.innerHTML='<canvas></canvas><div class="mz"><button type="button" data-z="1">＋</button><button type="button" data-z="-1">－</button><button type="button" data-z="x">✕</button></div>';ui.append(o);
  const cvm=o.querySelector('canvas'),cx=cvm.getContext('2d'),st={z:1,cx:P.x,cz:P.z,el:o,iv:0};mapOn=st;
  if(!s.mapImg){const im=document.createElement('canvas');im.width=W;im.height=H;const ix=im.getContext('2d'),d=ix.createImageData(W,H);for(let r=0;r<H;r++)for(let c=0;c<W;c++){const k=grid[r][c],h=HGT[k]||0,o4=(r*W+c)*4,col=!h?[58,76,56]:k==='#'?[150,156,174]:k==='P'?[128,138,170]:[168,124,70];d.data[o4]=col[0];d.data[o4+1]=col[1];d.data[o4+2]=col[2];d.data[o4+3]=255}ix.putImageData(d,0,0);s.mapImg=im}
  const draw=()=>{if(s.dead||!mapOn||mapOn!==st)return;const dpr=Math.min(devicePixelRatio||1,2),w=Math.round(cvm.clientWidth*dpr),h=Math.round(cvm.clientHeight*dpr);if(cvm.width!==w||cvm.height!==h){cvm.width=w;cvm.height=h}
   const base=Math.min(w,h)/WX*.98,k=base*st.z,ox=w/2-st.cx*k,oz=h/2-st.cz*k,X=x=>ox+x*k,Z=z=>oz+z*k;cx.fillStyle='#070918';cx.fillRect(0,0,w,h);cx.imageSmoothingEnabled=false;cx.drawImage(s.mapImg,X(0),Z(0),WX*k,WZ*k);
   const b=s.br;cx.lineWidth=3*dpr;cx.strokeStyle='#4fc8ff';cx.beginPath();cx.arc(X(b.cx),Z(b.cz),b.r*k,0,7);cx.stroke();if(b.ph<BRP.length&&b.tcx!=null){cx.strokeStyle='#fff';cx.setLineDash([8*dpr,6*dpr]);cx.lineWidth=2*dpr;cx.beginPath();cx.arc(X(b.tcx),Z(b.tcz),BRP[b.ph][2]*k,0,7);cx.stroke();cx.setLineDash([])}
   for(const c of s.chests||[]){cx.fillStyle=c.air?'#ffd23d':'#ffb62e';const r=(c.air?5:2.2)*dpr*Math.min(2,.6+st.z*.3);cx.fillRect(X(c.x)-r,Z(c.z)-r,r*2,r*2)}
   cx.font=`bold ${13*dpr}px sans-serif`;cx.textAlign='center';for(const L of map.lm||[]){cx.fillStyle='#000a';cx.fillText('📍'+L.n,X(L.x)+1,Z(L.z)+1);cx.fillStyle='#fff';cx.fillText('📍'+L.n,X(L.x),Z(L.z))}
   if(s.air){cx.fillStyle='#ffd23d';cx.fillRect(X(s.air.x)-8*dpr,Z(s.air.z)-8*dpr,16*dpr,16*dpr);cx.fillStyle='#000';cx.fillText('📦',X(s.air.x),Z(s.air.z)+5*dpr)}
   cx.save();cx.translate(X(P.x),Z(P.z));cx.rotate(P.yaw);cx.fillStyle='#ffe27a';cx.strokeStyle='#000';cx.lineWidth=1.5*dpr;cx.beginPath();cx.moveTo(0,-11*dpr);cx.lineTo(8*dpr,8*dpr);cx.lineTo(0,4*dpr);cx.lineTo(-8*dpr,8*dpr);cx.closePath();cx.fill();cx.stroke();cx.restore()};
  st.iv=setInterval(draw,100);draw();
  let drag=null;cvm.addEventListener('pointerdown',e=>{e.stopPropagation();drag=[e.clientX,e.clientY];cvm.setPointerCapture?.(e.pointerId)});cvm.addEventListener('pointermove',e=>{if(!drag)return;const k=Math.min(cvm.clientWidth,cvm.clientHeight)/WX*.98*st.z;st.cx-=(e.clientX-drag[0])/k;st.cz-=(e.clientY-drag[1])/k;drag=[e.clientX,e.clientY];draw()});cvm.addEventListener('pointerup',()=>drag=null);
  o.addEventListener('pointerdown',e=>{e.stopPropagation();const b=e.target.closest('button');if(!b)return;e.preventDefault();const z=b.dataset.z;if(z==='x')return mapToggle();st.z=clamp(st.z*(z==='1'?1.6:1/1.6),1,10);draw()});}
 function brFoes(e){const out=[];for(const o of s.ents)if(o!==e&&o.alive&&Math.abs(o.x-e.x)<62&&Math.abs(o.z-e.z)<62)out.push(o);return out}
 function brRoam(e,dt){const b=s.br;e.react=0;e.pt-=dt;let gt=wp(e);
  if(!e.hunt||e.hunt.t<=0||(e.hunt.o&&!e.hunt.o.alive)){if(Math.random()<.75){let best=null,bd=1e9;for(let k=0;k<10;k++){const o=s.ents[Math.floor(Math.random()*s.ents.length)];if(o===e||!o.alive)continue;const d=Math.hypot(o.x-e.x,o.z-e.z);if(d<bd){bd=d;best=o}}e.hunt={o:best,t:14}}else e.hunt={o:null,t:5}}
  e.hunt.t-=dt;if(e.hunt.o&&e.hunt.o.alive&&Math.hypot(e.x-b.cx,e.z-b.cz)<b.r-6)gt={x:e.hunt.o.x,z:e.hunt.o.z};
  if(e.pt<=0){e.pt=.9+Math.random()*.8;e.path=path(e,gt)}
  let mz=0,mx=0;const n=e.path[0];if(n){const ux=n[0]-e.x,uz=n[1]-e.z,l=Math.hypot(ux,uz);if(l<.35)e.path.shift();else{mx=ux/l;mz=uz/l;const want=Math.atan2(ux,-uz);e.yaw+=clamp(Math.atan2(Math.sin(want-e.yaw),Math.cos(want-e.yaw)),-7*dt,7*dt)}}
  const l2=Math.hypot(mx,mz);if(l2>.05){const sp=(e.slow>0?1.1:4.6)*dt;move(e,mx/l2*sp,mz/l2*sp);e.walk+=dt*9}}
 function brPlan(){const b=s.br;if(b.ph>=BRP.length)return;const to=BRP[b.ph][2],md=Math.max(0,b.r-to)*.85,a=Math.random()*6.283,d=Math.sqrt(Math.random())*md;b.tcx=clamp(b.cx+Math.cos(a)*d,to+4,WX-to-4);b.tcz=clamp(b.cz+Math.sin(a)*d,to+4,WZ-to-4)}
 function brSpawn(){const pts=[];for(const e of s.ents){let best=null;for(let k=0;k<90;k++){const x=6+Math.random()*(WX-12),z=6+Math.random()*(WZ-12);if(!lopen(x,z))continue;let md=1e9;for(const p of pts)md=Math.min(md,Math.hypot(p[0]-x,p[1]-z));best=[x,z];if(md>(e.me?50:18))break}
   if(!best)best=[WX/2,WZ/2];pts.push(best);Object.assign(e,{x:best[0],z:best[1],hp:e.max,alive:true,fall:0,inv:1.6,slow:0,reload:0,path:[],yaw:Math.random()*6.283});e.guns.forEach(w=>w.ammo=w.s.mag);if(e.me){e.pitch=0;s.zoom=false}}}
"""
LI,LJ=i,j
# ───────── 3. 描画(宝箱)
DRAW=r""" function lootDraw(){if(!s.loot&&!s.air)return;const t=realNow()/1000;gl.depthMask(false);
  for(const c of s.chests||[]){const d=Math.hypot(c.x-P.x,c.z-P.z);if(d>85)continue;const sc=c.air?1.7:1;spr(T.white,[c.x,.3*sc,c.z],1.05*sc,.62*sc,[.5,.3,.12,1],{fk:0});spr(T.white,[c.x,.66*sc,c.z],1.1*sc,.2*sc,[1,.8,.28,1],{fk:0});spr(T.white,[c.x,.34*sc,c.z],.22*sc,.26*sc,[1,.9,.4,1],{fk:0})}
  for(const l of s.loot||[]){const d=Math.hypot(l.x-P.x,l.z-P.z);if(d>70)continue;const c=lcol(l),bob=Math.sin(t*2+l.t0)*.08;
   if(l.k==='gun'){if(!l.tx){const gc=gunCanvas(l.g,'side');l.tx=tex(gc);gc.addEventListener('art',()=>l.tx.up())}spr(l.tx,[l.x,.62+bob,l.z],.95,.58,[1,1,1,1],{fk:0})}else spr(T.dot,[l.x,.5+bob,l.z],.55,.55,[...c,1],{fk:0});
   spr(T.dot,[l.x,.12,l.z],1.1,1.1,[...c,.55],{fk:0})}
  gl.blendFunc(gl.SRC_ALPHA,gl.ONE);
  for(const c of s.chests||[]){const d=Math.hypot(c.x-P.x,c.z-P.z);if(d>85)continue;const h=c.air?60:3.4;spr(T.white,[c.x,h/2,c.z],c.air?.5:.16,h,[1,.82,.3,.34+.08*Math.sin(t*3+c.t0)],{fk:0});spr(T.dot,[c.x,.5,c.z],c.air?3.6:1.9,c.air?3.6:1.9,[1,.8,.3,.5],{fk:0})}
  for(const l of s.loot||[]){const d=Math.hypot(l.x-P.x,l.z-P.z);if(d>70)continue;const c=lcol(l),h=l.k==='gun'?2+(l.g.r)*.9:1.7;spr(T.white,[l.x,h/2,l.z],.1+(l.k==='gun'?l.g.r*.02:0),h,[...c,.28],{fk:0})}
  if(s.air){const a=s.air,c=[1,.85,.3];spr(T.white,[a.x,40,a.z],.35,80,[...c,.3],{fk:0});spr(T.white,[a.x,a.h+1.1,a.z],1.8,1.5,[.75,.5,.2,1],{fk:0});spr(T.dot,[a.x,a.h+2.8,a.z],3.4,2.2,[...c,.7],{fk:0})}
  gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);gl.depthMask(true)}
"""
s=s[:LI]+LOOT+DRAW+s[LJ:]
# ───────── 4. ボット・ゾーン・初期化
rep("function bot(e,dt){const foes=s.ents.filter(o=>o.team!==e.team&&o.alive);if(!foes.length)return;","function bot(e,dt){const foes=br?brFoes(e):s.ents.filter(o=>o.team!==e.team&&o.alive);if(!foes.length){if(br)brRoam(e,dt);return}")
i=s.index(" function path(a,b){");j=s.index("return out}",i)+len("return out}") if False else s.index("return out}",i)+len("return out}")
PATH=r""" const PV=new Int32Array(W*H).fill(-1);
 function path(a,b){const sc=a.x/CS|0,sr=a.z/CS|0,gc=b.x/CS|0,gr=b.z/CS|0,st=sr*W+sc,go=gr*W+gc;if(st<0||go<0||st>=W*H||go>=W*H||sc<0||gc<0||sc>=W||gc>=W)return[];const qu=[st];PV[st]=st;let best=st,bd=Math.abs(sc-gc)+Math.abs(sr-gr);const cap=br?2400:1e9;
  for(let h=0;h<qu.length&&h<cap;h++){const v=qu[h];if(v===go){best=go;break}const c=v%W,r=v/W|0,dd=Math.abs(c-gc)+Math.abs(r-gr);if(dd<bd){bd=dd;best=v}for(const [dc,dr] of [[1,0],[-1,0],[0,1],[0,-1]]){const n=(r+dr)*W+c+dc;if(walk(c+dc,r+dr)&&PV[n]<0){PV[n]=v;qu.push(n)}}}
  const out=[];if(br||PV[go]>=0)for(let v=best;v!==st&&PV[v]>=0;v=PV[v])out.unshift([(v%W)*CS+1,(v/W|0)*CS+1]);for(const v of qu)PV[v]=-1;return out}"""
s=s[:i]+PATH+s[j:]
rep("BRP=[[45,30,150,2],[35,25,90,4],[30,22,52,7],[25,20,26,11],[20,20,6,16]];","BRP=[[60,45,200,2],[45,35,120,4],[40,30,70,7],[30,25,35,11],[25,20,8,16]];")
rep("const R0=Math.hypot(WX,WZ)*.62;","const R0=Math.hypot(WX,WZ)*.68;")
rep("cx:WX*(.32+Math.random()*.36),cz:WZ*(.32+Math.random()*.36),","cx:WX*(.36+Math.random()*.28),cz:WZ*(.36+Math.random()*.28),")
rep("lootInit();setTimeout(","lootInit();brPlan();slotsInit();P.guns.length=1;P.cur=0;P.po=0;P.gn=0;P.sp=0;P.arm=0;q('.mini').style.pointerEvents='auto';q('.mini').addEventListener('pointerdown',e=>{e.stopPropagation();e.preventDefault();mapToggle()},sig);setTimeout(")
rep("<small>生き残れ！ 敵24人<br>武器・回復・アーマーを拾え</small>","<small>生き残れ！ 敵90人<br>宝箱を開けて武器を集めろ</small>")
rep("'25人中 第'","'91人中 第'")
rep("b.mode='shrink';airDrop();b.from=b.r;","b.mode='shrink';airDrop();b.fcx=b.cx;b.fcz=b.cz;b.from=b.r;")
rep("b.r=b.from+(b.to-b.from)*k;if(b.t<=0){b.r=b.to;b.ph++;if(b.ph<BRP.length){b.mode='wait';b.t=BRP[b.ph][0]}else b.mode='done'}","b.r=b.from+(b.to-b.from)*k;b.cx=b.fcx+(b.tcx-b.fcx)*k;b.cz=b.fcz+(b.tcz-b.fcz)*k;if(b.t<=0){b.r=b.to;b.cx=b.tcx;b.cz=b.tcz;b.ph++;if(b.ph<BRP.length){b.mode='wait';b.t=BRP[b.ph][0];brPlan()}else b.mode='done'}")
rep("mini.arc((b.cx-ox)*k,(b.cz-oz)*k,BRP[b.ph][2]*k,0,7)","mini.arc(((b.tcx??b.cx)-ox)*k,((b.tcz??b.cz)-oz)*k,BRP[b.ph][2]*k,0,7)")
rep("if(br)for(let k=0;k<24;k++)mk(take(pool),1,[botGun(k%6===0?1:0)]);\n  s.ents.forEach(spawn);","if(br)for(let k=0;k<90;k++)mk(pickA(pool),3+k,[botGun(k%6===0?1:0)]);\n  if(br)brSpawn();else s.ents.forEach(spawn);")
rep(" const mk=(card,team,gun,isMe)=>{"," const C_TX={},mk=(card,team,gun,isMe)=>{")
rep("if(!isMe){const c=charTex(card,team,()=>e.tx.up());e.tx=tex(c);const gc=gunCanvas(gun[0],'side'),gt=tex(gc);e.gtx=gt;gc.addEventListener('art',()=>gt.up())}","if(!isMe){if(br){const ck=C_TX[card]||(C_TX[card]=tex(charTex(card,team,()=>C_TX[card]&&C_TX[card].up())));e.tx=ck;const gc=gunCanvas(gun[0],'side');if(!gc.__gt){gc.__gt=tex(gc);gc.addEventListener('art',()=>gc.__gt.up())}e.gtx=gc.__gt}else{const c=charTex(card,team,()=>e.tx.up());e.tx=tex(c);const gc=gunCanvas(gun[0],'side'),gt=tex(gc);e.gtx=gt;gc.addEventListener('art',()=>gt.up())}}")
# 描画の間引き
rep("const others=s.ents.filter(e=>!e.me&&(e.alive||e.fall<.7))","const others=s.ents.filter(e=>!e.me&&(e.alive||e.fall<.7)&&(!s.br||Math.abs(e.x-P.x)<110&&Math.abs(e.z-P.z)<110))")
rep("for(const e of s.ents)if(!e.me&&e.alive)flat(T.dot,e.x,.02,e.z,.75,[0,0,0,.6]);","for(const e of s.ents)if(!e.me&&e.alive&&(!s.br||Math.abs(e.x-P.x)<110&&Math.abs(e.z-P.z)<110))flat(T.dot,e.x,.02,e.z,.75,[0,0,0,.6]);")
rep("function zoneRing(){const b=s.br,N=72,","function zoneRing(){const b=s.br,N=150,")
# minimap: chests
rep("  for(const l of s.loot||[]){if(Math.abs(l.x-P.x)>V||Math.abs(l.z-P.z)>V)continue;","  for(const c of s.chests||[]){if(Math.abs(c.x-P.x)>V||Math.abs(c.z-P.z)>V)continue;mini.fillStyle='#ffb62e';mini.fillRect((c.x-ox)*k-2,(c.z-oz)*k-2,4,4)}\n  for(const l of s.loot||[]){if(Math.abs(l.x-P.x)>V||Math.abs(l.z-P.z)>V)continue;")
open(p,'w',encoding='utf-8').write(s)
css=open('/home/claude/tools/fps/fps_pre_world.css',encoding='utf-8').read()
css+="""
/* バトロワ大型アプデ2 */
#fps .mini{pointer-events:auto}
#fps .fgame.brm .sw,#fps .fgame.brm .po,#fps .fgame.brm .gn{display:none}
#fps .slots{position:absolute;left:50%;transform:translateX(-50%);bottom:calc(env(safe-area-inset-bottom) + 72px);display:flex;gap:6px;z-index:5}
#fps .slot{position:relative;width:52px;height:52px;border-radius:10px;border:2px solid var(--c,#fff6);background:#0a0b1ecc;color:#fff;padding:0;display:flex;align-items:center;justify-content:center;touch-action:none;font-weight:900}
#fps .slot.e{border-color:#fff2;background:#0a0b1e66}
#fps .slot.on{background:#27305acc;box-shadow:0 0 12px var(--c,#fff)}
#fps .slot small{font-size:.55rem;line-height:1.1;word-break:break-all;padding:2px}
#fps .slot span{font-size:1.4rem}#fps .slot b{position:absolute;right:-4px;top:-5px;min-width:19px;height:19px;border-radius:99px;background:var(--c);color:#000;font-size:.65rem;line-height:19px}
#fps .mapov{position:absolute;inset:0;z-index:30;background:#070918f2;touch-action:none}
#fps .mapov canvas{width:100%;height:100%;display:block}
#fps .mapov .mz{position:absolute;right:10px;top:calc(env(safe-area-inset-top) + 10px);display:flex;flex-direction:column;gap:8px}
#fps .mapov .mz button{width:46px;height:46px;border-radius:12px;border:2px solid #fff8;background:#1b2250;color:#fff;font-size:1.3rem;font-weight:900}
"""
open('/home/claude/tools/fps/fps_pre_world.css','w',encoding='utf-8').write(css)
print('ok')
