const GEO={},MAT={},TEX={},RC=new T.Raycaster();
const SM=(c,r=.8,m=0,o={})=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:m,...o});
function mat(c,o={}){return SM(c,.85,0,o)}
// ── 手続き生成テクスチャ ──
function hashP(i,j,P){return hash(((i%P)+P)%P,((j%P)+P)%P)}
function vnP(x,y,P){const i=Math.floor(x),j=Math.floor(y),fx=x-i,fy=y-j,u=fx*fx*(3-2*fx),v=fy*fy*(3-2*fy),a=hashP(i,j,P),b=hashP(i+1,j,P),c=hashP(i,j+1,P),d=hashP(i+1,j+1,P);return a+(b-a)*u+(c-a)*v+(a-b-c+d)*u*v}
function fbmP(x,y,P,o=5){let s=0,a=.5,f=1;for(let k=0;k<o;k++){s+=a*vnP(x*f,y*f,P*f);f*=2;a*=.5}return s}
function canv(S,fn){const c=document.createElement('canvas');c.width=c.height=S;const g=c.getContext('2d');fn(g,S);return c}
function tex(c,rep=1,srgb=true){const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rep,rep);if(srgb)t.encoding=T.sRGBEncoding;t.anisotropy=8;return t}
function hmap(S,P,fn){const h=new Float32Array(S*S);for(let j=0;j<S;j++)for(let i=0;i<S;i++)h[j*S+i]=fn(i/S*P,j/S*P,P,i,j);return h}
function normTex(h,S,k,rep){return tex(canv(S,(g)=>{const im=g.createImageData(S,S);for(let j=0;j<S;j++)for(let i=0;i<S;i++){const l=h[j*S+(i+S-1)%S],r=h[j*S+(i+1)%S],u=h[((j+S-1)%S)*S+i],d=h[((j+1)%S)*S+i];let nx=(l-r)*k,ny=(u-d)*k,nz=1;const L=Math.hypot(nx,ny,nz),q=(j*S+i)*4;im.data[q]=(nx/L*.5+.5)*255;im.data[q+1]=(ny/L*.5+.5)*255;im.data[q+2]=(nz/L*.5+.5)*255;im.data[q+3]=255}g.putImageData(im,0,0)}),rep,false)}
function grayTex(h,S,lo,hi,rep){return tex(canv(S,(g)=>{const im=g.createImageData(S,S);for(let k=0;k<S*S;k++){const v=(lo+(hi-lo)*h[k])*255;im.data[k*4]=im.data[k*4+1]=im.data[k*4+2]=v;im.data[k*4+3]=255}g.putImageData(im,0,0)}),rep)}
function initTex(){const S=256;
 const gh_=hmap(S,8,(x,y,P)=>fbmP(x,y,P,5)*.7+vnP(x*6,y*6,P*6)*.3);TEX.ground=grayTex(gh_,S,.72,1,110);TEX.groundN=normTex(gh_,S,6,110);
 const wh=hmap(S,6,(x,y,P)=>fbmP(x,y,P,4));TEX.waterN=normTex(wh,S,3,30);
 const rh=hmap(S,4,(x,y,P)=>Math.abs(fbmP(x,y,P,5)-.5)*2);TEX.rock=grayTex(rh,S,.6,1,2);TEX.rockN=normTex(rh,S,9,2);
 TEX.plaster=tex(canv(256,(g,S)=>{g.fillStyle='#e9dfc9';g.fillRect(0,0,S,S);for(let k=0;k<2500;k++){g.fillStyle=`rgba(${Math.random()<.5?'120,100,70':'255,255,255'},${Math.random()*.08})`;g.fillRect(Math.random()*S,Math.random()*S,3+Math.random()*8,2+Math.random()*6)}
  g.fillStyle='#4a3424';for(const x of[0,124,248])g.fillRect(x-4,0,10,S);g.fillRect(0,0,S,10);g.fillRect(0,S-12,S,12);g.fillRect(0,S*.45,S,8);g.save();g.lineWidth=8;g.strokeStyle='#4a3424';g.beginPath();g.moveTo(8,S*.45);g.lineTo(122,10);g.moveTo(132,10);g.lineTo(244,S*.45);g.stroke();g.restore();
  g.fillStyle='#2b1c12';g.fillRect(40,S*.55,44,60);g.fillRect(168,S*.55,44,60);g.fillStyle='#ffcf7a';g.fillRect(44,S*.55+4,16,24);g.fillRect(64,S*.55+4,16,24);g.fillRect(172,S*.55+4,16,24);g.fillRect(192,S*.55+4,16,24)}),1);
 TEX.roof=tex(canv(256,(g,S)=>{g.fillStyle='#fff';g.fillRect(0,0,S,S);for(let y=0;y<S;y+=21)for(let x=-(y/21%2)*16;x<S;x+=32){const gr=g.createLinearGradient(0,y,0,y+21);gr.addColorStop(0,'#fff');gr.addColorStop(1,'#8a8a8a');g.fillStyle=gr;g.beginPath();g.roundRect?g.roundRect(x+1,y,30,22,[0,0,10,10]):g.rect(x+1,y,30,22);g.fill()}
  for(let k=0;k<1500;k++){g.fillStyle=`rgba(0,0,0,${Math.random()*.08})`;g.fillRect(Math.random()*S,Math.random()*S,3,3)}}),1);TEX.roof.repeat.set(3,2);
 TEX.stone=tex(canv(256,(g,S)=>{g.fillStyle='#8f8a80';g.fillRect(0,0,S,S);for(let y=0;y<S;y+=32)for(let x=-(y/32%2)*32;x<S;x+=64){const v=110+Math.random()*50|0;g.fillStyle=`rgb(${v},${v-4},${v-10})`;g.fillRect(x+2,y+2,60,28)}
  for(let k=0;k<4000;k++){g.fillStyle=`rgba(${Math.random()<.5?0:255},${Math.random()<.5?0:255},0,${Math.random()*.05})`;g.fillRect(Math.random()*S,Math.random()*S,2,2)}}),1);
 TEX.wood=tex(canv(256,(g,S)=>{for(let x=0;x<S;x+=32){const v=90+Math.random()*40|0;g.fillStyle=`rgb(${v+40},${v},${v-40})`;g.fillRect(x,0,32,S);g.fillStyle='#0004';g.fillRect(x,0,2,S);for(let k=0;k<30;k++){g.fillStyle=`rgba(40,20,0,${Math.random()*.25})`;g.fillRect(x+Math.random()*32,0,1,S)}}}),1);
 TEX.bark=tex(canv(128,(g,S)=>{g.fillStyle='#5a4030';g.fillRect(0,0,S,S);for(let k=0;k<300;k++){g.fillStyle=`rgba(${Math.random()<.5?20:120},${Math.random()<.5?12:90},0,${Math.random()*.3})`;g.fillRect(Math.random()*S,Math.random()*S,2+Math.random()*3,10+Math.random()*30)}}),1)}
function initGeo(){initTex();GEO.eye=new T.SphereGeometry(.09,10,8);GEO.box=new T.BoxGeometry(1,1,1);GEO.cone4=new T.ConeGeometry(1,1,4);GEO.cone=new T.ConeGeometry(1,1,12);GEO.cyl=new T.CylinderGeometry(1,1,1,14);GEO.oct=new T.OctahedronGeometry(1,0);GEO.ico=new T.IcosahedronGeometry(1,1);GEO.sph=new T.SphereGeometry(1,20,14);
 GEO.rock=rockGeo(1,11);GEO.rock2=rockGeo(1,29);
 MAT.eye=SM(0x111111,.15,0);MAT.glowY=new T.MeshBasicMaterial({color:0xffe46b});MAT.glowC=new T.MeshBasicMaterial({color:0x8ff0ff});
 const c=canv(64,(g)=>{const gr=g.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(0,0,0,.5)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(0,0,64,64)});
 MAT.shadow=new T.MeshBasicMaterial({map:new T.CanvasTexture(c),transparent:true,depthWrite:false});GEO.shadow=new T.PlaneGeometry(1,1).rotateX(-Math.PI/2);
 MAT.dotTex=new T.CanvasTexture(canv(64,(g)=>{const gr=g.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(.3,'rgba(255,255,255,.5)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,64,64)}))}
function rockGeo(r,seed){const g=new T.IcosahedronGeometry(r,2),p=g.attributes.position,v=new T.Vector3();for(let k=0;k<p.count;k++){v.fromBufferAttribute(p,k);const n=fbm(v.x*1.3+seed,v.y*1.3+v.z*1.1-seed);v.multiplyScalar(.75+n*.5);p.setXYZ(k,v.x,v.y*.8,v.z)}g.computeVertexNormals();return mergeV(g)}
// 頂点を共有させて滑らかな法線にする
function mergeV(g){const p=g.attributes.position,map=new Map(),idx=[],pos=[],uv=[],u=g.attributes.uv;for(let k=0;k<p.count;k++){const key=`${p.getX(k).toFixed(3)},${p.getY(k).toFixed(3)},${p.getZ(k).toFixed(3)}`;let i=map.get(key);if(i===undefined){i=pos.length/3;map.set(key,i);pos.push(p.getX(k),p.getY(k),p.getZ(k));if(u)uv.push(u.getX(k),u.getY(k))}idx.push(i)}
 const o=new T.BufferGeometry();o.setAttribute('position',new T.Float32BufferAttribute(pos,3));if(u)o.setAttribute('uv',new T.Float32BufferAttribute(uv,2));o.setIndex(idx);o.computeVertexNormals();return o}
function blobGeo(r,seed,detail=2){const g=mergeV(new T.IcosahedronGeometry(r,detail)),p=g.attributes.position,v=new T.Vector3();for(let k=0;k<p.count;k++){v.fromBufferAttribute(p,k);const n=fbm(v.x*.9+seed,v.z*.9+v.y*.7+seed*.3);v.multiplyScalar(.82+n*.36);p.setXYZ(k,v.x,v.y,v.z)}g.computeVertexNormals();return g}
// 複数の形を1つにまとめる（色つき）
function mergeG(list){const parts=list.map(([g,col,m])=>{g=g.index?g.toNonIndexed():g.clone();if(m)g.applyMatrix4(m);return[g,new T.Color(col)]});let n=0;for(const[g]of parts)n+=g.attributes.position.count;
 const pos=new Float32Array(n*3),nor=new Float32Array(n*3),col=new Float32Array(n*3),uv=new Float32Array(n*2);let o=0;for(const[g,c]of parts){const k=g.attributes.position.count;pos.set(g.attributes.position.array,o*3);nor.set(g.attributes.normal.array,o*3);if(g.attributes.uv)uv.set(g.attributes.uv.array,o*2);for(let i=0;i<k;i++){col[(o+i)*3]=c.r;col[(o+i)*3+1]=c.g;col[(o+i)*3+2]=c.b}o+=k}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(pos,3));g.setAttribute('normal',new T.BufferAttribute(nor,3));g.setAttribute('color',new T.BufferAttribute(col,3));g.setAttribute('uv',new T.BufferAttribute(uv,2));return g}
const M4=(x,y,z,sx=1,sy=sx,sz=sx,rx=0,ry=0,rz=0)=>new T.Matrix4().compose(new T.Vector3(x,y,z),new T.Quaternion().setFromEuler(new T.Euler(rx,ry,rz)),new T.Vector3(sx,sy,sz));
const part=(geo,m,sx,sy,sz,x,y,z)=>{const o=new T.Mesh(geo,m);o.scale.set(sx,sy,sz);o.position.set(x,y,z);o.castShadow=true;return o};
function blob(s){const m=new T.Mesh(GEO.shadow,MAT.shadow);m.scale.setScalar(s);m.renderOrder=1;m.visible=!QUAL().sh;scene.add(m);return m}
const QUAL=()=>({1:{sh:0,grass:0},1.5:{sh:1024,grass:9000},2:{sh:2048,grass:16000}})[A?.qual]||{sh:1024,grass:9000};
const cast=g=>{g.traverse(o=>{if(o.isMesh&&!o.material?.blending)o.castShadow=true});return g};
// ── 敵の形 ──
const cap=(r,l,m)=>{const o=new T.Mesh(new T.CapsuleGeometry(r,l,6,14),m);o.castShadow=true;return o};
function mkSlime(col){const g=new T.Group(),m=SM(col,.12,0,{transparent:true,opacity:.82}),b=part(GEO.sph,m,.8,.6,.8,0,.6,0),core=part(GEO.sph,SM(0xffffff,.3,0,{emissive:col,emissiveIntensity:.6}),.25,.25,.25,0,.55,0);
 g.add(b,core,part(GEO.eye,MAT.eye,1,1.4,1,-.25,.72,.66),part(GEO.eye,MAT.eye,1,1.4,1,.25,.72,.66));g.userData={body:b,mats:[m],h:1.3};return g}
function mkWolf(col){const g=new T.Group(),m=SM(col,1,0),m2=SM(0x1c1a1e,.9,0),legs=[];
 const body=cap(.36,.9,m);body.rotation.x=Math.PI/2;body.position.set(0,1.0,0);const chest=part(GEO.sph,m,.44,.46,.5,0,1.08,.45),head=new T.Group();head.position.set(0,1.32,.95);
 head.add(part(GEO.sph,m,.3,.27,.33,0,0,0),part(new T.CylinderGeometry(.09,.17,.42,12).rotateX(Math.PI/2),m,1,1,1,0,-.06,.33),part(GEO.sph,m2,.06,.05,.06,0,-.02,.55),part(GEO.cone,m,.09,.24,.09,-.15,.26,-.04),part(GEO.cone,m,.09,.24,.09,.15,.26,-.04),part(GEO.eye,MAT.glowY,.8,.6,.6,-.12,.06,.26),part(GEO.eye,MAT.glowY,.8,.6,.6,.12,.06,.26));
 const tail=cap(.08,.55,m);tail.rotation.x=-.9;tail.position.set(0,1.15,-.95);g.add(body,chest,head,tail);
 for(const[x,z]of[[-.22,.5],[.22,.5],[-.22,-.45],[.22,-.45]]){const l=new T.Group();l.position.set(x,.88,z);const c=cap(.075,.62,m);c.position.y=-.42;l.add(c,part(GEO.sph,m2,.09,.06,.12,0,-.84,.04));legs.push(l);g.add(l)}g.userData={legs,mats:[m,m2],h:1.8};return g}
function mkCrab(col){const g=new T.Group(),m=SM(col,.35,.1),m2=SM(0x5a2e16,.6,0),legs=[];const shell=part(GEO.sph,m,1,.45,.8,0,.78,0);g.add(shell,part(GEO.sph,m,.85,.25,.65,0,.98,-.05));
 for(const s of[-1,1]){const st=part(new T.CylinderGeometry(.04,.05,.4,8),m2,1,1,1,s*.28,1.2,.5);g.add(st,part(GEO.eye,MAT.eye,1.4,1.4,1.4,s*.28,1.42,.5))}
 const claws=[];for(const s of[-1,1]){const c=new T.Group();c.position.set(s*.95,.85,.7);const arm=cap(.11,.45,m);arm.rotation.x=Math.PI/2;arm.position.z=.2;c.add(arm,part(GEO.sph,m,.32,.24,.42,0,0,.62),part(GEO.sph,m,.14,.1,.32,s*-.12,.08,.85));claws.push(c);g.add(c)}
 for(let k=0;k<6;k++){const l=new T.Group(),s=k%2?1:-1;l.position.set(s*.85,.7,-.45+(k>>1)*.4);const c=cap(.05,.6,m2);c.rotation.z=s*-1.1;c.position.set(s*.28,-.18,0);l.add(c);legs.push(l);g.add(l)}g.userData={legs,claws,mats:[m,m2],h:1.6};return g}
function mkGolem(col){const g=new T.Group(),m=SM(col,.9,0,{map:TEX.rock,normalMap:TEX.rockN}),m2=SM(0x9fb3c8,.85,0,{map:TEX.rock,normalMap:TEX.rockN}),gl=SM(0x8ff0ff,.2,0,{emissive:0x5fd8ff,emissiveIntensity:1.6});
 const rk=(s1,s2,s3,x,y,z,mm=m,geo=GEO.rock)=>{const o=new T.Mesh(geo,mm);o.scale.set(s1,s2,s3);o.position.set(x,y,z);o.castShadow=true;return o};
 g.add(rk(.95,.9,.7,0,2.0,0),rk(.48,.42,.45,0,3.05,.05,m2,GEO.rock2),part(GEO.box,gl,.13,.06,.05,-.15,3.08,.43),part(GEO.box,gl,.13,.06,.05,.15,3.08,.43));
 for(let k=0;k<4;k++){const c=part(GEO.oct,gl,.18,.45,.18,(k-1.5)*.35,2.6+(k%2)*.2,-.55);c.rotation.x=-.5;g.add(c)}
 const arms=[];for(const s of[-1,1]){const a=new T.Group();a.position.set(s*1.0,2.45,0);a.add(rk(.36,.75,.36,0,-.7,0,m2,GEO.rock2),rk(.42,.38,.42,0,-1.45,.05));arms.push(a);g.add(a)}
 const legs=[];for(const s of[-1,1]){const l=new T.Group();l.position.set(s*.42,1.1,0);l.add(rk(.38,.6,.38,0,-.6,0,m2,GEO.rock2));legs.push(l);g.add(l)}g.userData={legs,arms,mats:[m,m2],h:3.5};return g}
function mkWisp(col){const g=new T.Group(),m=new T.MeshBasicMaterial({color:col}),core=part(GEO.sph,m,.45,.45,.45,0,1.7,0),halo=new T.Sprite(new T.SpriteMaterial({map:MAT.dotTex,color:col,transparent:true,blending:T.AdditiveBlending,depthWrite:false}));halo.scale.setScalar(2.4);halo.position.y=1.7;core.castShadow=false;g.add(core,halo,part(GEO.eye,MAT.eye,1,1,1,-.15,1.78,.4),part(GEO.eye,MAT.eye,1,1,1,.15,1.78,.4));g.userData={body:core,mats:[m],h:2.3,basic:1};return g}
function mkFinal(){const g=new T.Group(),m=SM(0x241040,.25,.6,{emissive:0x5a2aa0,emissiveIntensity:1}),core=new T.Mesh(blobGeo(3,4,3),m),rings=[],shards=[];core.position.y=7;core.castShadow=true;g.add(core);
 for(let k=0;k<2;k++){const r=new T.Mesh(new T.TorusGeometry(5+k*1.4,.16,10,80),SM(k?0xffd23d:0xc59bff,.25,.9,{emissive:k?0x6a4a00:0x3a1a6a}));r.position.y=7;rings.push(r);g.add(r)}
 const sm=SM(0xfff0a0,.2,.3,{emissive:0xffd23d,emissiveIntensity:1});for(let k=0;k<6;k++){const s=part(GEO.oct,sm,.6,1,.6,0,7,0);shards.push(s);g.add(s)}
 const eye=part(GEO.sph,new T.MeshBasicMaterial({color:0xffe46b}),.7,.7,.4,0,7,2.8);g.add(eye);const halo=new T.Sprite(new T.SpriteMaterial({map:MAT.dotTex,color:0x9a5cff,transparent:true,blending:T.AdditiveBlending,depthWrite:false,opacity:.6}));halo.scale.setScalar(16);halo.position.y=7;g.add(halo);
 g.userData={body:core,rings,shards,mats:[m],h:10};return g}
// ── 人型（騎士・村人）──
function mkHuman(o={}){const g=new T.Group(),J={},ar=SM(o.armor??0x8d96a0,.32,.9),cl=SM(o.cloth??0x5a2030,.9,0,{side:T.DoubleSide}),sk=SM(0xe9c2a0,.65,0),lt=SM(0x3b2a1e,.75,0),tr=SM(o.trim??0xc9a24a,.3,.95),mail=o.robe?cl:ar,ad=(p,m,x,y,z)=>{m.position.set(x,y,z);m.castShadow=true;p.add(m);return m};
 J.root=new T.Group();g.add(J.root);J.hip=new T.Group();J.hip.position.y=1.0;J.root.add(J.hip);
 ad(J.hip,new T.Mesh(new T.CylinderGeometry(.24,.26,.2,18),lt),0,0,0);ad(J.hip,new T.Mesh(new T.CylinderGeometry(.26,o.robe?.5:.36,o.robe?.95:.42,18,1,true),cl),0,o.robe?-.42:-.22,0);
 J.chest=new T.Group();J.chest.position.y=.1;J.hip.add(J.chest);ad(J.chest,cap(.23,.3,mail),0,.33,0);if(!o.robe){ad(J.chest,new T.Mesh(GEO.sph,ar),0,.42,.05).scale.set(.27,.24,.21);ad(J.chest,new T.Mesh(GEO.sph,tr),0,.22,.12).scale.set(.12,.06,.06)}
 for(const s of[-1,1])ad(J.chest,new T.Mesh(GEO.sph,o.robe?cl:ar),s*.32,.6,0).scale.set(.17,.12,.17);
 J.head=new T.Group();J.head.position.y=.8;J.chest.add(J.head);ad(J.head,cap(.07,.06,sk),0,-.08,0);
 if(o.helm){ad(J.head,new T.Mesh(GEO.sph,ar),0,.1,0).scale.set(.17,.2,.19);ad(J.head,new T.Mesh(GEO.box,SM(0x050505,.5,0)),0,.1,.17).scale.set(.2,.025,.04);ad(J.head,new T.Mesh(GEO.box,tr),0,.24,0).scale.set(.03,.1,.32);const pl=ad(J.head,new T.Mesh(new T.ConeGeometry(.06,.5,10),SM(o.plume??0xd03040,.9,0)),0,.36,-.12);pl.rotation.x=-1.0}
 else{ad(J.head,new T.Mesh(GEO.sph,sk),0,.1,.02).scale.set(.13,.15,.13);ad(J.head,new T.Mesh(GEO.sph,o.hair?SM(o.hair,.8,0):cl),0,.14,-.03).scale.set(.17,.18,.17);if(o.beard)ad(J.head,new T.Mesh(GEO.cone,SM(0xeeeeee,.9,0)),0,-.05,.1).scale.set(.1,.25,.07)}
 for(const s of[-1,1]){const k=s<0?'r':'l',ua=new T.Group();ua.rotation.order='YXZ';ua.position.set(s*.33,.56,0);J.chest.add(ua);ad(ua,cap(.075,.24,o.robe?cl:ar),0,-.17,0);const fa=new T.Group();fa.position.y=-.36;ua.add(fa);ad(fa,cap(.068,.2,o.robe?cl:ar),0,-.14,0);ad(fa,new T.Mesh(GEO.sph,o.robe?sk:lt),0,-.32,0).scale.setScalar(.075);J['ua'+k]=ua;J['fa'+k]=fa;
  const th=new T.Group();th.position.set(s*.13,-.1,0);J.hip.add(th);ad(th,cap(.095,.3,o.robe?cl:mail),0,-.22,0);const sh=new T.Group();sh.position.y=-.46;th.add(sh);ad(sh,cap(.08,.28,o.robe?lt:ar),0,-.2,0);ad(sh,new T.Mesh(GEO.box,lt),0,-.42,.05).scale.set(.13,.1,.26);J['th'+k]=th;J['sh'+k]=sh}
 if(o.cape){const cp=new T.Group();cp.position.set(0,.66,-.2);J.chest.add(cp);const cm=new T.Mesh(new T.PlaneGeometry(.66,1.15,2,8).translate(0,-.57,0),SM(o.cape,.9,0,{side:T.DoubleSide}));cm.castShadow=true;cp.add(cm);J.cape=cp}
 if(o.sword){const s=new T.Group();s.position.y=-.33;J.far.add(s);const bl=SM(0xdfe6ee,.18,1,{emissive:new T.Color(o.glow||'#ffffff'),emissiveIntensity:.25});ad(s,new T.Mesh(new T.BoxGeometry(.065,.018,1.2),bl),0,0,.78);ad(s,new T.Mesh(new T.ConeGeometry(.033,.14,4).rotateX(Math.PI/2),bl),0,0,1.44);ad(s,new T.Mesh(GEO.box,tr),0,0,.15).scale.set(.34,.05,.06);{const gp=ad(s,new T.Mesh(GEO.cyl,lt),0,0,0);gp.scale.set(.03,.22,.03);gp.rotation.x=Math.PI/2}ad(s,new T.Mesh(GEO.sph,tr),0,0,-.13).scale.setScalar(.045);J.sword=s}
 if(o.shield){const sh=new T.Group();sh.position.set(.08,-.2,.02);sh.rotation.y=Math.PI/2;J.fal.add(sh);ad(sh,new T.Mesh(new T.CylinderGeometry(.3,.3,.05,28).rotateX(Math.PI/2),ar),0,0,0);ad(sh,new T.Mesh(new T.TorusGeometry(.3,.025,8,32),tr),0,0,.02);
  const em=new T.Mesh(new T.CircleGeometry(.24,32),new T.MeshStandardMaterial({color:0xffffff,roughness:.5}));em.position.z=.031;sh.add(em);J.emblem=em}
 if(o.staff){const st=ad(J.far,new T.Mesh(GEO.cyl,lt),0,-.3,.1);st.scale.set(.03,1.9,.03);st.rotation.x=Math.PI/2*.15;ad(J.far,new T.Mesh(GEO.sph,MAT.glowC),0,.62,.24).scale.setScalar(.1)}
 g.scale.setScalar(o.s||1.15);g.userData={J,mats:[ar,cl]};return g}
function emblem(H,ci){const e=C[ci]?.[1];if(!H.userData.J.emblem||!e||!IMG[e])return;const im=new Image();im.onload=()=>{const c=canv(256,(g,S)=>{g.beginPath();g.arc(S/2,S/2,S/2,0,7);g.clip();const r=Math.max(S/im.width,S/im.height);g.drawImage(im,(S-im.width*r)/2,(S-im.height*r)*.25,im.width*r,im.height*r)}),t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;const m=H.userData.J.emblem.material;m.map=t;m.needsUpdate=true};im.src=IMG[e]}
const ease=u=>u<.5?2*u*u:1-(-2*u+2)**2/2;
function animHuman(H,s){const J=H.userData.J,mv=s.mv||0,ph=s.ph||0,t=s.t||0,sw=Math.sin(ph);
 J.root.rotation.set(0,0,0);J.root.position.set(0,0,0);J.hip.rotation.set(0,0,0);J.hip.position.y=1.0+Math.abs(Math.cos(ph))*.07*mv-.03*mv;J.chest.rotation.set(.1*mv+Math.sin(t*2)*.015,0,0);J.head.rotation.set(-.05*mv,0,0);
 J.thl.rotation.x=-sw*.85*mv;J.thr.rotation.x=sw*.85*mv;J.shl.rotation.x=Math.max(0,Math.sin(ph-1.2))*1.2*mv+.05;J.shr.rotation.x=Math.max(0,-Math.sin(ph-1.2))*1.2*mv+.05;
 J.ual.rotation.set(sw*.6*mv,0,.12);J.uar.rotation.set(-sw*.4*mv-.15,0,-.12);J.fal.rotation.set(-.5-.3*mv,0,0);J.far.rotation.set(-.35-.3*mv,0,0);if(J.cape)J.cape.rotation.x=.12+mv*.55+Math.sin(t*3.1)*.06*(1+mv);
 if(s.air){J.thl.rotation.x=-.9;J.thr.rotation.x=-.3;J.shl.rotation.x=1.3;J.shr.rotation.x=.6}
 if(s.atk){const a=s.atk,u=ease(Math.min(1,a.u/.75));J.chest.rotation.x=.18;J.thl.rotation.x=-.5;J.shl.rotation.x=.4;J.thr.rotation.x=.4;J.far.rotation.x=1.35;
  if(a.i===0){J.uar.rotation.set(-1.45,lerp(-1.3,1.1,u),0);J.chest.rotation.y=lerp(-.6,.7,u)}else if(a.i===1){J.uar.rotation.set(-1.35,lerp(1.1,-1.3,u),0);J.chest.rotation.y=lerp(.7,-.6,u)}else{J.root.rotation.y=-u*Math.PI*2;J.uar.rotation.set(-1.45,-1.35,0);J.ual.rotation.set(-1,0,.6)}}
 if(s.roll>0){const u=1-s.roll;J.hip.position.y=1.0-.5*Math.sin(u*Math.PI);J.hip.rotation.x=u*Math.PI*2;J.thl.rotation.x=J.thr.rotation.x=-1.6;J.shl.rotation.x=J.shr.rotation.x=2.1;J.ual.rotation.x=J.uar.rotation.x=-1.2}
 if(s.hurt>0){J.chest.rotation.x=-.35;J.head.rotation.x=-.3}}
