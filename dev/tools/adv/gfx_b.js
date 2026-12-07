// 木などを 120m 四方の区画ごとに分けて、見えない区画は描かない
function instChunks(geo,m,list,colFn,sh=true){const by=new Map();for(const p of list){const k=Math.floor((p.x+HALF)/120)*10+Math.floor((p.z+HALF)/120);let l=by.get(k);if(!l)by.set(k,l=[]);l.push(p)}
 const o=new T.Object3D(),c=new T.Color(),out=[];for(const[k,l]of by){const g=geo.clone(),cx=-HALF+(Math.floor(k/10)+.5)*120,cz=-HALF+(k%10+.5)*120;g.boundingSphere=new T.Sphere(new T.Vector3(cx,20,cz),100);
  const im=new T.InstancedMesh(g,m,l.length);l.forEach((p,i)=>{o.position.set(p.x,p.y,p.z);o.rotation.set(p.rx||0,p.ry||0,0);o.scale.set(p.sx??p.s,p.sy??p.s,p.sz??p.s);o.updateMatrix();im.setMatrixAt(i,o.matrix);if(colFn){colFn(p,c);im.setColorAt(i,c)}});
  im.instanceMatrix.needsUpdate=true;if(im.instanceColor)im.instanceColor.needsUpdate=true;im.castShadow=sh;im.receiveShadow=true;scene.add(im);out.push(im)}return out}
function treeGeos(){const bark=0x5a4232,R=rng(3);
 const broad=[];for(let v=0;v<3;v++){const parts=[[new T.CylinderGeometry(.16,.3,3.4,8).translate(0,1.7,0),bark],[new T.CylinderGeometry(.06,.1,1.4,6).translate(0,.7,0),bark,M4(.2,2.4,0,1,1,1,0,0,-.8)]];
  const n=4+v;for(let k=0;k<n;k++){const a=k/n*6.28+R(),r=k?0.9+R()*.4:0,y=k?3.2+R()*1.0:4.1;parts.push([blobGeo(k?1.05+R()*.4:1.55,v*10+k,1),[0x4f7a2e,0x5d8a34,0x45702a][k%3],M4(Math.cos(a)*r,y,Math.sin(a)*r,1,.85,1)])}broad.push(mergeG(parts))}
 const pine=mergeG([[new T.CylinderGeometry(.14,.26,2.4,8).translate(0,1.2,0),bark],[new T.ConeGeometry(1.7,2.6,11).translate(0,2.5,0),0x2f5a35],[new T.ConeGeometry(1.35,2.3,11).translate(0,3.8,0),0x35633b],[new T.ConeGeometry(.95,2,11).translate(0,5.0,0),0x3a6b40]]);
 const snowPine=mergeG([[new T.CylinderGeometry(.14,.26,2.4,8).translate(0,1.2,0),bark],[new T.ConeGeometry(1.7,2.6,11).translate(0,2.5,0),0x3d5f48],[new T.ConeGeometry(1.36,.5,11).translate(0,3.6,0),0xf2f6fa],[new T.ConeGeometry(1.35,2.3,11).translate(0,3.8,0),0x44694f],[new T.ConeGeometry(.97,1.1,11).translate(0,5.4,0),0xf2f6fa],[new T.ConeGeometry(.95,2,11).translate(0,5.0,0),0x4a7055]]);
 const cact=mergeG([[new T.CapsuleGeometry(.34,2.2,4,10).translate(0,1.4,0),0x4f8a3e],[new T.CapsuleGeometry(.2,.7,4,8),0x4f8a3e,M4(.55,1.6,0,1,1,1,0,0,-.4)],[new T.CapsuleGeometry(.18,.5,4,8),0x4f8a3e,M4(-.5,1.2,0,1,1,1,0,0,.5)],[new T.SphereGeometry(.18,8,6).translate(0,2.75,0),0xff7aa8]]);
 return{broad,pine,snowPine,cact}}
function buildWorld(){world={chests:[],npcs:[],acts:[],beams:[],lamps:[],occ:[],humans:[]};colGrid=new Map();
 // 地面（なめらか・テクスチャつき）
 const pos=new Float32Array(N*N*3),colr=new Float32Array(N*N*3),uv=new Float32Array(N*N*2),c=new T.Color(),idx=[];
 for(let j=0;j<N;j++)for(let i=0;i<N;i++){const k=j*N+i,x=-HALF+i*CELL,z=-HALF+j*CELL,h=HG[k],sl=Math.max(Math.abs((HG[j*N+Math.min(N-1,i+1)]-HG[j*N+Math.max(0,i-1)])/(2*CELL)),Math.abs((HG[Math.min(N-1,j+1)*N+i]-HG[Math.max(0,j-1)*N+i])/(2*CELL)));
  pos[k*3]=x;pos[k*3+1]=h;pos[k*3+2]=z;uv[k*2]=i/SEG;uv[k*2+1]=j/SEG;tcol(x,z,h,sl,c);colr[k*3]=c.r;colr[k*3+1]=c.g;colr[k*3+2]=c.b}
 for(let j=0;j<SEG;j++)for(let i=0;i<SEG;i++){const a=j*N+i,b=a+1,d=a+N,e=d+1;idx.push(a,d,b,b,d,e)}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(pos,3));g.setAttribute('color',new T.BufferAttribute(colr,3));g.setAttribute('uv',new T.BufferAttribute(uv,2));g.setIndex(idx);g.computeVertexNormals();
 const ground=new T.Mesh(g,SM(0xffffff,.96,0,{vertexColors:true,map:TEX.ground,normalMap:TEX.groundN,normalScale:new T.Vector2(.9,.9)}));ground.receiveShadow=true;scene.add(ground);world.ground=ground;
 const water=new T.Mesh(new T.PlaneGeometry(SZ+400,SZ+400).rotateX(-Math.PI/2),SM(0x1d4a63,.06,.1,{transparent:true,opacity:.86,normalMap:TEX.waterN,normalScale:new T.Vector2(.35,.35)}));water.position.y=-.05;water.receiveShadow=true;scene.add(water);world.water=water;
 // 木・岩・花
 const R=rng(20261207),broad=[],pine=[],spine=[],cact=[],rocks=[],flowers=[];
 for(let n=0;n<24000;n++){const x=(R()-.5)*(SZ-30),z=(R()-.5)*(SZ-30),b=bio(x,z),h=gh(x,z);if(h<.7||nearPad(x,z,6))continue;
  const sl=Math.abs(gh(x+1,z)-gh(x-1,z))+Math.abs(gh(x,z+1)-gh(x,z-1));const dens=[.045,.26,.018,.11,.02][b],rr=R();
  if(rr<dens&&sl<2.2){const s=.85+R()*.55,p={x,y:h-.15,z,s,ry:R()*6,t:R(),v:R()*3|0};if(b===2)cact.push(p);else if(b===3||h>24)spine.push(p);else if(b===4||(b===1&&R()<.3))pine.push(p);else broad.push(p);addCol({x,z,r:.5*s})}
  else if(rr<dens+.012+(b>=3?.02:0)){const s=.5+R()*1.5;rocks.push({x,y:h-.25*s,z,s,sx:s*(1+R()*.6),sy:s*(.6+R()*.5),sz:s*(1+R()*.4),ry:R()*6,t:R(),v:R()<.5});addCol({x,z,r:.9*s})}
  else if(b===0&&rr<dens+.05)flowers.push({x,y:h,z,s:.22+R()*.18,t:R()})}
 const TG=treeGeos(),tm=SM(0xffffff,.88,0,{vertexColors:true}),bright=(p,c)=>c.setScalar(.8+p.t*.35);
 for(let v=0;v<3;v++)instChunks(TG.broad[v],tm,broad.filter(p=>p.v===v),bright);instChunks(TG.pine,tm,pine,bright);instChunks(TG.snowPine,tm,spine,bright);instChunks(TG.cact,tm,cact,bright);
 const rm=SM(0xffffff,.92,0,{map:TEX.rock,normalMap:TEX.rockN});for(const v of[0,1])instChunks(v?GEO.rock2:GEO.rock,rm,rocks.filter(p=>+p.v===v),(p,c)=>{const b=bio(p.x,p.z);c.setHex(b===2?0xc2a37a:b===3?0xc3cbd2:0x8f8a82).multiplyScalar(.8+p.t*.3)});
 instChunks(new T.ConeGeometry(.5,1,6).translate(0,.5,0),SM(0xffffff,.7,0),flowers,(p,c)=>c.setHex([0xff8fb1,0xffe066,0xffffff,0xb48cff][p.t*4|0]),false);
 initGrass();buildVillage();buildShrines();buildSummit();buildChests();buildSky()}
// ── 草（風でゆれる）──
let grass=null;const grassU={value:0};
function initGrass(){const n=QUAL().grass;if(!n){grass=null;return}const bg=new T.BufferGeometry(),w=.07,h=.75;
 bg.setAttribute('position',new T.Float32BufferAttribute([-w,0,0,w,0,0,-w*.7,h*.5,0,w*.7,h*.5,0,0,h,0],3));bg.setAttribute('normal',new T.Float32BufferAttribute([0,1,.3,0,1,.3,0,1,.3,0,1,.3,0,1,.3],3));
 bg.setAttribute('color',new T.Float32BufferAttribute([.35,.45,.25,.35,.45,.25,.7,.8,.5,.7,.8,.5,1,1,.75],3));bg.setIndex([0,1,2,1,3,2,2,3,4]);
 const m=new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide});m.onBeforeCompile=sh=>{sh.uniforms.uTime=grassU;sh.vertexShader='uniform float uTime;\n'+sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvec4 gp=instanceMatrix*vec4(0.,0.,0.,1.);float gw=sin(uTime*1.6+gp.x*.31+gp.z*.23)*.55+sin(uTime*3.3+gp.x*1.1+gp.z*.7)*.18;transformed.x+=gw*position.y*.45;transformed.z+=gw*position.y*.25;')};
 const im=new T.InstancedMesh(bg,m,n);im.count=0;im.frustumCulled=false;im.receiveShadow=true;im.instanceColor=new T.InstancedBufferAttribute(new Float32Array(n*3),3);scene.add(im);grass={im,n,cx:1e9,cz:1e9}}
function grassUpd(){if(!grass)return;const cx=Math.round(P.x/6)*6,cz=Math.round(P.z/6)*6;if(cx===grass.cx&&cz===grass.cz)return;grass.cx=cx;grass.cz=cz;
 const Rr=26,s=Math.sqrt(Math.PI*Rr*Rr/grass.n)*1.05,o=new T.Object3D(),c=new T.Color(),im=grass.im;let k=0;const i0=Math.floor((cx-Rr)/s),i1=Math.ceil((cx+Rr)/s),j0=Math.floor((cz-Rr)/s),j1=Math.ceil((cz+Rr)/s);
 for(let j=j0;j<=j1&&k<grass.n;j++)for(let i=i0;i<=i1&&k<grass.n;i++){const x=(i+hash(i,j*7+1))*s,z=(j+hash(i*3+5,j))*s;if((x-cx)**2+(z-cz)**2>Rr*Rr)continue;const b=bio(x,z);if(b===2||b===3)continue;const h=gh(x,z);if(h<.35||(b===4&&h>18))continue;
  if(Math.hypot(x-VIL.x,z-VIL.z)<VIL.r-3&&(Math.abs(x-VIL.x)<2.4||Math.abs(z-VIL.z)<2.4))continue;const r=hash(i*13,j*17);o.position.set(x,h-.02,z);o.rotation.set(0,r*6.28,0);const sc=.7+r*.7;o.scale.set(1,sc*(b===1?1.2:1),1);o.updateMatrix();im.setMatrixAt(k,o.matrix);
  c.setHex(b===1?0x4a7a2e:b===4?0x7a8a5a:0x6a9a3a).multiplyScalar(.75+hash(i+9,j+3)*.4);im.setColorAt(k,c);k++}
 im.count=k;im.instanceMatrix.needsUpdate=true;im.instanceColor.needsUpdate=true}
// ── 村 ──
function house(x,z,ry,rc){const y=gh(x,z),g=new T.Group(),wm=SM(0xffffff,.92,0,{map:TEX.plaster}),rm=SM(rc,.75,0,{map:TEX.roof});
 const wall=new T.Mesh(GEO.box,wm);wall.scale.set(5,3.4,5);wall.position.y=1.5;const base=new T.Mesh(GEO.box,SM(0xffffff,.95,0,{map:TEX.stone}));base.scale.set(5.3,.6,5.3);base.position.y=.1;
 const roof=new T.Mesh(new T.ConeGeometry(4.4,2.8,4,1),rm);roof.rotation.y=Math.PI/4;roof.position.y=4.6;const door=new T.Mesh(GEO.box,SM(0xffffff,.8,0,{map:TEX.wood}));door.scale.set(1.2,2.1,.2);door.position.set(0,1.05,2.55);
 const chim=new T.Mesh(GEO.box,SM(0xffffff,.9,0,{map:TEX.stone}));chim.scale.set(.6,1.8,.6);chim.position.set(1.3,5.2,-1);g.add(wall,base,roof,door,chim);cast(g);g.traverse(o=>{if(o.isMesh)o.receiveShadow=true});g.position.set(x,y,z);g.rotation.y=ry;scene.add(g);world.occ.push(g);addColR({x,z,hx:2.8,hz:2.8})}
function lamp(x,z){const y=gh(x,z),pm=SM(0x2a2a2e,.5,.8);const post=part(GEO.cyl,pm,.07,2.6,.07,x,y+1.3,z);const box=part(GEO.box,SM(0xffe0a0,.4,0,{emissive:0xffb050,emissiveIntensity:1}),.28,.34,.28,x,y+2.7,z);const cap_=part(GEO.cone4,pm,.26,.2,.26,x,y+2.97,z);cap_.rotation.y=Math.PI/4;scene.add(post,box,cap_);
 const s=new T.Sprite(new T.SpriteMaterial({map:MAT.dotTex,color:0xffc070,transparent:true,blending:T.AdditiveBlending,depthWrite:false}));s.position.set(x,y+2.7,z);s.scale.setScalar(2);scene.add(s);world.lamps.push({s,box});addCol({x,z,r:.25})}
function npcHuman(o,x,z,face){const H=mkHuman(o);H.position.set(x,gh(x,z),z);H.rotation.y=face;scene.add(H);world.humans.push(H);return H}
function buildVillage(){const cx=VIL.x,cz=VIL.z;
 [[-12,-12,0,0x9a3a2c],[12,-12,0,0x3a5a8a],[-12,12,Math.PI,0x4a6a3a],[12,12,Math.PI,0x7a3a6a],[-16,0,Math.PI/2,0x8a5a2a],[16,0,-Math.PI/2,0x6a3a2a]].forEach(h=>house(cx+h[0],cz+h[1],h[2],h[3]));
 for(const[a,b]of[[-5,-5],[5,-5],[-5,5],[5,5],[-20,-8],[20,8],[0,-21],[0,21]])lamp(cx+a,cz+b);
 const y=gh(cx,cz);for(let k=0;k<8;k++){const a=k/8*6.28;scene.add(part(GEO.rock,SM(0x777068,.9,0),.32,.22,.32,cx+Math.cos(a)*.9,y+.1,cz+Math.sin(a)*.9))}for(let k=0;k<5;k++){const s=part(GEO.cyl,SM(0x4a3222,.9,0),.09,1.3,.09,cx,y+.35,cz);s.rotation.set(1.1,k*1.25,0);scene.add(s)}
 const fire=new T.Sprite(new T.SpriteMaterial({map:MAT.dotTex,color:0xff8a2d,transparent:true,blending:T.AdditiveBlending,depthWrite:false}));fire.position.set(cx,y+1,cz);fire.scale.setScalar(2.4);scene.add(fire);world.fire=fire;
 const fl=new T.PointLight(0xff9a40,1.6,22,1.6);fl.position.set(cx,y+1.6,cz);scene.add(fl);world.fireL=fl;addCol({x:cx,z:cz,r:.9});
 world.acts.push({x:cx,z:cz,r:3.2,label:'休む',fn:rest});
 const bx=cx+7,bz=cz+3,by=gh(bx,bz),wd=SM(0xffffff,.85,0,{map:TEX.wood});scene.add(part(GEO.box,wd,.15,1.8,.15,bx-.9,by+.9,bz),part(GEO.box,wd,.15,1.8,.15,bx+.9,by+.9,bz),part(GEO.box,wd,2.2,1.2,.12,bx,by+1.6,bz),part(GEO.box,SM(0xf3e8cc,.9,0),.5,.6,.02,bx-.5,by+1.6,bz+.07),part(GEO.box,SM(0xf3e8cc,.9,0),.5,.5,.02,bx+.4,by+1.65,bz+.07));addColR({x:bx,z:bz,hx:1.1,hz:.3});
 world.acts.push({x:bx,z:bz,r:2.6,label:'依頼を見る',fn:board,name:'討伐依頼の掲示板'});
 const ex=cx-6,ez=cz+4;npcHuman({robe:1,cloth:0x4a3a7a,beard:1,staff:1,s:1.1},ex,ez,Math.PI*.8);addCol({x:ex,z:ez,r:.7});
 world.npcs.push({x:ex,z:ez,y:gh(ex,ez)+2.6,name:'長老ポラリス'});world.acts.push({x:ex,z:ez,r:3,label:'話す',fn:talkElder,name:'長老ポラリス'});
 const mx=cx+5,mz=cz-6,my=gh(mx,mz);scene.add(part(GEO.box,SM(0xffffff,.85,0,{map:TEX.wood}),3,1,1.2,mx,my+.5,mz-.8),part(GEO.box,SM(0xd86a8a,.9,0,{side:T.DoubleSide}),3.4,.1,1.8,mx,my+2.7,mz-.8),part(GEO.cyl,SM(0x4a3222,.8,0),.06,2.7,.06,mx-1.6,my+1.35,mz+.05),part(GEO.cyl,SM(0x4a3222,.8,0),.06,2.7,.06,mx+1.6,my+1.35,mz+.05));
 for(let k=0;k<4;k++)scene.add(part(GEO.sph,SM([0xd84a3a,0x5ad86a,0xffd23d,0x8a5ad8][k],.35,0),.14,.17,.14,mx-1+k*.65,my+1.15,mz-.6));addColR({x:mx,z:mz-.8,hx:1.6,hz:.7});
 npcHuman({cloth:0xd86a8a,hair:0x6a3a2a,robe:1,s:1.0},mx,mz-1.9,0);world.npcs.push({x:mx,z:mz-1.9,y:my+2.5,name:'よろず屋ミオ'});world.acts.push({x:mx,z:mz+.6,r:3,label:'話す',fn:talkShop,name:'よろず屋ミオ'})}
function crystal(col,x,y,z){const m=SM(col,.1,.2,{emissive:col,emissiveIntensity:1.3,transparent:true,opacity:.92}),c=part(GEO.oct,m,.8,1.4,.8,x,y,z);scene.add(c);const s=new T.Sprite(new T.SpriteMaterial({map:MAT.dotTex,color:col,transparent:true,blending:T.AdditiveBlending,depthWrite:false}));s.position.set(x,y,z);s.scale.setScalar(5);scene.add(s);return[c,s]}
function beam(col,x,y,z){const b=new T.Mesh(new T.CylinderGeometry(.9,.9,160,10,1,true),new T.MeshBasicMaterial({color:col,transparent:true,opacity:.22,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide,fog:false}));b.position.set(x,y+80,z);scene.add(b);return b}
function buildShrines(){const st=SM(0xffffff,.9,0,{map:TEX.stone});SHR.forEach((s,i)=>{const y=gh(s.x,s.z);for(let k=0;k<8;k++){const a=k/8*Math.PI*2,px=s.x+Math.cos(a)*9,pz=s.z+Math.sin(a)*9,h=k%3===1?2.6:5.2;const pm=part(GEO.box,st,1.1,h,1.1,px,gh(px,pz)+h/2-.3,pz);pm.receiveShadow=true;scene.add(pm);world.occ.push(pm);if(h>3){const tp=part(GEO.box,st,1.4,.35,1.4,px,gh(px,pz)+h-.15,pz);scene.add(tp)}addCol({x:px,z:pz,r:.8})}
 const alt=part(GEO.cyl,st,2.2,.6,2.2,s.x,y+.3,s.z);alt.receiveShadow=true;scene.add(alt);const[c,sp]=crystal(s.col,s.x,y+2.4,s.z);s.cr=c;s.sp=sp;s.beam=beam(s.col,s.x,y,s.z);s.y=y;addCol({x:s.x,z:s.z,r:2.1})})}
function buildSummit(){const y=gh(0,0);SUM.y=y;const b=new T.Mesh(new T.CylinderGeometry(17,17,30,48,1,true),new T.MeshBasicMaterial({color:0xc59bff,transparent:true,opacity:.16,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide}));b.position.set(0,y+13,0);scene.add(b);world.barrier=b;
 const st=SM(0xffffff,.9,0,{map:TEX.stone,color:0x9a94b0});for(let k=0;k<4;k++){const a=k/4*Math.PI*2+.4,px=Math.cos(a)*11,pz=Math.sin(a)*11,py=gh(px,pz);scene.add(part(GEO.box,st,1.4,3.5,1.4,px,py+1.6,pz));const[c,s]=crystal(SHR[k].col,px,py+4.4,pz);c.scale.multiplyScalar(.6);s.scale.setScalar(3);world['g'+k]=[c,s];addCol({x:px,z:pz,r:1})}
 world.sumBeam=beam(0xffd23d,0,y,0)}
function buildChests(){const R=rng(777);let n=0;const wd=SM(0xffffff,.8,0,{map:TEX.wood}),gd=SM(0xd8a83a,.3,.95);for(let t=0;t<3000&&n<30;t++){const x=(R()-.5)*(SZ-60),z=(R()-.5)*(SZ-60),h=gh(x,z);if(h<.8||nearPad(x,z,4))continue;if(world.chests.some(c=>Math.hypot(c.x-x,c.z-z)<38))continue;
  const g=new T.Group(),base=part(GEO.box,wd,1.2,.7,.8,0,.35,0),lid=new T.Group();lid.add(part(new T.CylinderGeometry(.42,.42,1.2,14,1,false,0,Math.PI).rotateZ(Math.PI/2),wd,1,1,1,0,0,.42),part(GEO.box,gd,.22,.22,.1,0,-.02,.86));lid.position.set(0,.7,-.42);
  g.add(base,lid,part(GEO.box,gd,1.24,.08,.84,0,.62,0),part(GEO.box,gd,.08,.72,.84,-.45,.35,0),part(GEO.box,gd,.08,.72,.84,.45,.35,0));g.position.set(x,h,z);g.rotation.y=R()*6;scene.add(g);
  const id=n++,c={id,x,z,g,lid,b:bio(x,z)};world.chests.push(c);addCol({x,z,r:.7});if(A.ch.includes(id))lid.rotation.x=-1.9;world.acts.push({x,z,r:2.4,label:'開ける',fn:()=>openChest(c),hide:()=>A.ch.includes(id),name:'宝箱'})}}
// ── 空（太陽つき）と環境光 ──
function buildSky(){const u={top:{value:new T.Color(0x3f7fd0)},bot:{value:new T.Color(0xbcd6ea)},sunDir:{value:new T.Vector3(0,1,0)},sunCol:{value:new T.Color(0xfff0d0)},night:{value:0}};
 const mkSky=()=>new T.Mesh(new T.SphereGeometry(450,32,16),new T.ShaderMaterial({uniforms:u,side:T.BackSide,depthWrite:false,fog:false,vertexShader:'varying vec3 vP;void main(){vP=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}',
  fragmentShader:'uniform vec3 top;uniform vec3 bot;uniform vec3 sunDir;uniform vec3 sunCol;uniform float night;varying vec3 vP;void main(){vec3 d=normalize(vP);float h=d.y;float t=clamp(h*1.5+.05,0.,1.);vec3 col=mix(bot,top,pow(t,.6));float s=max(dot(d,sunDir),0.);col+=sunCol*(pow(s,900.)*30.*(1.-night)+pow(s,12.)*.35+pow(s,3.)*.12*(1.-night));col=mix(col,bot*.7,clamp(-h*5.,0.,1.));gl_FragColor=vec4(col,1.);\n#include <tonemapping_fragment>\n#include <encodings_fragment>\n}'}));
 world.sky=mkSky();world.skyU=u;scene.add(world.sky);world.envScene=new T.Scene();world.envScene.add(mkSky());
 const R=rng(5),p=new Float32Array(1500*3);for(let k=0;k<1500;k++){const a=R()*Math.PI*2,b=R()*.48*Math.PI+.05;p[k*3]=Math.cos(a)*Math.cos(b)*420;p[k*3+1]=Math.sin(b)*420;p[k*3+2]=Math.sin(a)*Math.cos(b)*420}
 const sg=new T.BufferGeometry();sg.setAttribute('position',new T.BufferAttribute(p,3));world.stars=new T.Points(sg,new T.PointsMaterial({color:0xffffff,size:1.6,sizeAttenuation:false,transparent:true,opacity:0,fog:false,depthWrite:false}));scene.add(world.stars);
 const moon=new T.Sprite(new T.SpriteMaterial({map:MAT.dotTex,color:0xfff6d8,transparent:true,fog:false,depthWrite:false}));moon.scale.setScalar(36);scene.add(moon);world.moon=moon}
let pmrem=null,envRT=null,envTod=-1;
function updEnv(force){if(!pmrem)return;if(!force&&Math.abs(tod-envTod)<.012)return;envTod=tod;const rt=pmrem.fromScene(world.envScene,0,.1,1000);if(envRT)envRT.dispose();envRT=rt;scene.environment=rt.texture}
// ── プレイヤー ──
function mkPlayer(){const ci=card(),el=elOf(ci),col=EL?.[el]?.c||'#ffffff',H=mkHuman({helm:1,sword:1,shield:1,cape:new T.Color(col).multiplyScalar(.55).getHex(),plume:new T.Color(col).getHex(),cloth:0x2a2a36,glow:col});emblem(H,ci);scene.add(H);
 const sh=blob(1.4);P={g:H,sh,ci,el,col,x:0,y:0,z:0,vy:0,face:0,hp:pHp(),mp:100,st:100,inv:0,roll:0,rdx:0,rdz:0,atk:null,ground:true,bob:0,ph:0,mvS:0,spawn:[VIL.x+2,VIL.z+6],lastHurt:0};
 const p=A.pos&&Math.abs(A.pos[0])<HALF?A.pos:P.spawn;P.x=p[0];P.z=p[1];P.y=gh(P.x,P.z);P.face=Math.PI}
