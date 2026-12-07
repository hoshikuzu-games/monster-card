 // ── アイテム（グレネード・ウルト・ポーション）──
 const flashSafe=(c,a,t)=>{try{flash(c,a,t)}catch{}};
 function throwG(e,v){if(e.gn<=0||e.gcd>0||!e.alive)return false;e.gn--;e.gcd=e.me?.8:3.5;s.gr.push({x:e.x,y:e.me?1.45:1.35,z:e.z,vx:v[0],vy:v[1],vz:v[2],t:2.2,team:e.team,own:e,bn:0});
  if(e.me){se('swish',.9);q('.vm').animate([{translate:'0 0'},{translate:'0 80px',rotate:'-12deg',offset:.3},{translate:'0 0'}],{duration:380,easing:'ease-out'})}else{const d=Math.hypot(e.x-P.x,e.z-P.z);if(d<22)sfx('swish',.5*(1-d/26),300)}return true}
 function myThrow(){if(!P.alive||s.over||s.count>0||s.paused)return;const f=fwd(P);throwG(P,[f[0]*12,f[1]*12+3.5,f[2]*12])}
 function stepG(g,dt){g.t-=dt;g.vy-=14*dt;let nx=g.x+g.vx*dt,ny=g.y+g.vy*dt,nz=g.z+g.vz*dt;const gy=hAt(nx,nz);
  if(gy>0&&ny<gy&&g.y<gy-.05){const hx=hAt(nx,g.z)>g.y,hz=hAt(g.x,nz)>g.y;if(hx||!hz){g.vx*=-.4;nx=g.x}if(hz||!hx){g.vz*=-.4;nz=g.z}ny=g.y;g.bn++;if(g.bn<4)sfx('guard',.2,120)}
  else if(ny<Math.max(.12,gy)){ny=Math.max(.12,gy);if(Math.abs(g.vy)>2.5){g.vy=-g.vy*.42;sfx('guard',.15,120)}else g.vy=0;g.vx*=.74;g.vz*=.74}
  g.x=nx;g.y=ny;g.z=nz;if(Math.random()<dt*22)s.fx.push({k:'dot',x:g.x,y:g.y+.1,z:g.z,vx:rand(-.3,.3),vy:rand(0,.5),vz:rand(-.3,.3),size:.09,col:g.t<.7?[1,.3,.2]:[1,.85,.5],life:.3,max:.3,grav:0})}
 function explode(g){const R=5.4,y=Math.max(.3,g.y);
  part(g.x,y,g.z,[1,.75,.3],44,9,.55,.65);part(g.x,y,g.z,[1,.4,.15],28,6,.8,.9);part(g.x,y+.2,g.z,[1,.95,.75],1,0,6,.24);part(g.x,y,g.z,[1,.55,.2],1,0,3.4,.4);
  sfx('blast',.95,40);const dP=Math.hypot(g.x-P.x,g.z-P.z);if(dP<14)s.shake=Math.max(s.shake,.55*(1-dP/14)+.12);if(dP<4.5)flashSafe('#ffffff',.55,450);
  for(const o of s.ents){if(!o.alive||o.team===g.team)continue;const dx=o.x-g.x,dz=o.z-g.z,d=Math.hypot(dx,dz);if(d>R)continue;const vx=dx,vy=1-(y+.25),vz=dz,l=Math.hypot(vx,vy,vz)||1,vis=l<.5||cast(g.x,y+.25,g.z,vx/l,vy/l,vz/l,l)>=l-.45;if(!vis)continue;
   const base=135*Math.pow(1-d/R,1.15)+12,mul=g.own.me?(s.ult>0?1.5:1):(g.own.team?s.diff.dmg+.15:.7);hurt(o,g.own,base*mul,false,false,null)}}
 function ultimate(){if(!P.alive||s.over||s.count>0||s.paused||s.ult>0||s.ul<100)return;s.ul=0;s.ult=8;P.hp=Math.min(P.max,P.hp+P.max*.3);se('super',1.2);flashSafe('#ffcf40',.5,500);s.shake=.4;center('<b>ULTIMATE!</b><small>オーバードライブ 8秒</small>',1300);part(P.x,1,P.z,[1,.8,.3],40,6,.35,.9)}
 function drink(){if(!P.alive||s.over||s.count>0||s.paused||P.po<=0||P.heal>0||P.hp>=P.max-1)return;P.po--;P.heal=60;se('lvup',.9);flashSafe('#4dffa0',.25,420);part(P.x,.6,P.z,[.4,1,.6],24,2.5,.2,.9);q('.vm').animate([{translate:'0 0'},{translate:'0 120px',offset:.25},{translate:'0 120px',offset:.7},{translate:'0 0'}],{duration:900,easing:'ease-in-out'})}
 function botItems(e,t,d,vis,dt){if(e.gn>0&&e.gcd<=0&&vis&&d>8&&d<19&&Math.random()<dt*.3){const T=d/13,vy=(.4-1.35+7*T*T)/T,m=1.4,dx=t.x-e.x+rand(-m,m),dz=t.z-e.z+rand(-m,m),dd=Math.hypot(dx,dz)||1;throwG(e,[dx/dd*d/T,vy,dz/dd*d/T])}
  if(e.po>0&&e.heal<=0&&e.hp<e.max*.38&&Math.random()<dt*1.5){e.po--;e.heal=45;part(e.x,1,e.z,[.4,1,.6],8,2,.16,.6)}}
 function itemsUpdate(dt){for(let i=s.gr.length-1;i>=0;i--){const g=s.gr[i];stepG(g,dt);if(g.t<=0){explode(g);s.gr.splice(i,1)}}
  if(s.count<=0&&!s.over&&P.alive)s.ul=Math.min(100,s.ul+.8*dt);if(s.ult>0){s.ult-=dt;if(s.ult<=0){s.ult=0;center('<b>OVERDRIVE END</b>',700)}}
  // 天気
  const wc=WXC[STY[map.st||'city'].wx];if(wc){const n=isLite()?Math.ceil(wc.n*.4):wc.n;while(s.wx.length<n)s.wx.push({x:P.x+rand(-14,14),y:rand(0,8),z:P.z+rand(-14,14),r:Math.random()});if(s.wx.length>n)s.wx.length=n;
   for(const w of s.wx){w.x+=wc.v[0]*dt+Math.sin(w.r*40+performance.now()/900)*.25*dt;w.y+=wc.v[1]*dt;w.z+=wc.v[2]*dt;if(w.y<0)w.y+=8;if(w.y>8)w.y-=8;while(w.x<P.x-14)w.x+=28;while(w.x>P.x+14)w.x-=28;while(w.z<P.z-14)w.z+=28;while(w.z>P.z+14)w.z-=28}}}
 let itKey='';
 function itemHud(){const k=[P.gn,P.po,Math.floor(s.ul),s.ult>0].join();if(k===itKey)return;itKey=k;q('.gn b').textContent=P.gn;q('.po b').textContent=P.po;q('.gn').classList.toggle('dis',P.gn<=0);q('.po').classList.toggle('dis',P.po<=0);const u=q('.ul');u.style.setProperty('--u',Math.floor(s.ul));u.classList.toggle('ready',s.ul>=100&&!(s.ult>0));u.classList.toggle('run',s.ult>0);u.firstChild.textContent=s.ult>0?'発動中':s.ul>=100?'ULT':Math.floor(s.ul)+'%';ui.classList.toggle('ult',s.ult>0)}
 // 描画：グレネードと天気
 function itemsDraw(){for(const g of s.gr){flat(T.dot,g.x,.03,g.z,.3,[0,0,0,.5]);const blink=g.t<.8&&Math.floor(g.t*14)%2;spr(T.dot,[g.x,g.y,g.z],.3,.3,blink?[1,.25,.2,1]:[.2,.28,.16,1],{fk:1});spr(T.dot,[g.x,g.y+.03,g.z],.12,.12,[.7,.75,.6,1],{fk:1})}
  const wc=WXC[STY[map.st||'city'].wx];if(!wc||!s.wx.length)return;const d=[],rx=Math.cos(P.yaw),rz=Math.sin(P.yaw),sz=wc.sz;
  for(const w of s.wx){const cx=w.x,cy=w.y,cz=w.z,h=wc.line?wc.line:sz,wd=sz,p=[[-wd,0],[wd,0],[wd,h],[-wd,h]],uv=[[0,1],[1,1],[1,0],[0,0]];for(const i of [0,1,2,0,2,3])d.push(cx+rx*p[i][0],cy+p[i][1]-(wc.line?0:h/2),cz+rz*p[i][0],uv[i][0],uv[i][1],1)}
  gl.bindBuffer(gl.ARRAY_BUFFER,dyn);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(d),gl.STREAM_DRAW);draw({b:dyn,n:d.length/6},wc.line?T.white:T.dot,wc.col,0)}
