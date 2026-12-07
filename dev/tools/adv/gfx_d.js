// ── なめらかな人型：形を距離関数で作り、継ぎ目のない1枚の皮膚にして骨で曲げる ──
const HGEO=new Map();let HMAT=null;
function humanMat(){if(HMAT)return HMAT;HMAT=new T.MeshStandardMaterial({vertexColors:true,roughness:1,metalness:1});
 HMAT.onBeforeCompile=sh=>{sh.vertexShader='attribute vec2 mr;\nvarying vec2 vMR;\n'+sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvMR=mr;');
  sh.fragmentShader='varying vec2 vMR;\n'+sh.fragmentShader.replace('#include <roughnessmap_fragment>','float roughnessFactor=vMR.y;').replace('#include <metalnessmap_fragment>','float metalnessFactor=vMR.x;')};
 HMAT.customProgramCacheKey=()=>'hmr';return HMAT}
function primD(q,x,y,z){if(q.e){const px=(x-q.a[0])/q.r[0],py=(y-q.a[1])/q.r[1],pz=(z-q.a[2])/q.r[2],k0=Math.hypot(px,py,pz),k1=Math.hypot(px/q.r[0],py/q.r[1],pz/q.r[2]);return k1<1e-9?-Math.min(...q.r):k0*(k0-1)/k1}
 const ax=x-q.a[0],ay=y-q.a[1],az=z-q.a[2],t=cl((ax*q.bx+ay*q.by+az*q.bz)/q.bb,0,1);return Math.hypot(ax-q.bx*t,ay-q.by*t,az-q.bz*t)-(q.r1+(q.r2-q.r1)*t)}
function smin(a,b,k){if(k<=0)return Math.min(a,b);const h=Math.max(k-Math.abs(a-b),0)/k;return Math.min(a,b)-h*h*k*.25}
function surfNet(prims,h){const sol=prims.filter(q=>!q.paint);let x0=1e9,y0=1e9,z0=1e9,x1=-1e9,y1=-1e9,z1=-1e9;
 for(const q of prims){if(!q.e){q.bx=q.b[0]-q.a[0];q.by=q.b[1]-q.a[1];q.bz=q.b[2]-q.a[2];q.bb=q.bx*q.bx+q.by*q.by+q.bz*q.bz||1e-9}const m=q.e?Math.max(...q.r):Math.max(q.r1,q.r2),pa=q.a,pb=q.e?q.a:q.b,M=m+.06;
  q.lo=[Math.min(pa[0],pb[0])-M,Math.min(pa[1],pb[1])-M,Math.min(pa[2],pb[2])-M];q.hi=[Math.max(pa[0],pb[0])+M,Math.max(pa[1],pb[1])+M,Math.max(pa[2],pb[2])+M];
  if(!q.paint){x0=Math.min(x0,q.lo[0]);y0=Math.min(y0,q.lo[1]);z0=Math.min(z0,q.lo[2]);x1=Math.max(x1,q.hi[0]);y1=Math.max(y1,q.hi[1]);z1=Math.max(z1,q.hi[2])}}
 const f=(x,y,z)=>{let d=1e9;for(const q of sol){if(x<q.lo[0]||y<q.lo[1]||z<q.lo[2]||x>q.hi[0]||y>q.hi[1]||z>q.hi[2])continue;d=smin(d,primD(q,x,y,z),q.k)}return d};
 const nx=Math.ceil((x1-x0)/h),ny=Math.ceil((y1-y0)/h),nz=Math.ceil((z1-z0)/h),X=nx+1,Y=ny+1,F=new Float32Array(X*Y*(nz+1));
 for(let k=0;k<=nz;k++)for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++)F[i+X*(j+Y*k)]=f(x0+i*h,y0+j*h,z0+k*h);
 const CV=new Int32Array(nx*ny*nz).fill(-1),pos=[],E=[[0,1],[2,3],[4,5],[6,7],[0,2],[1,3],[4,6],[5,7],[0,4],[1,5],[2,6],[3,7]],cv=new Float32Array(8);
 for(let k=0;k<nz;k++)for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){let m=0;for(let c=0;c<8;c++){const v=F[(i+(c&1))+X*((j+(c>>1&1))+Y*(k+(c>>2&1)))];cv[c]=v;if(v<0)m|=1<<c}if(m===0||m===255)continue;
  let sx=0,sy=0,sz=0,n=0;for(const[a,b]of E){if((cv[a]<0)===(cv[b]<0))continue;const t=cv[a]/(cv[a]-cv[b]);sx+=(a&1)+((b&1)-(a&1))*t;sy+=(a>>1&1)+((b>>1&1)-(a>>1&1))*t;sz+=(a>>2&1)+((b>>2&1)-(a>>2&1))*t;n++}
  CV[i+nx*(j+ny*k)]=pos.length/3;pos.push(x0+(i+sx/n)*h,y0+(j+sy/n)*h,z0+(k+sz/n)*h)}
 const idx=[],C=(i,j,k)=>CV[i+nx*(j+ny*k)],quad=(a,b,c,d,flip)=>{if(a<0||b<0||c<0||d<0)return;flip?idx.push(a,c,b,a,d,c):idx.push(a,b,c,a,c,d)};
 for(let k=1;k<nz;k++)for(let j=1;j<ny;j++)for(let i=0;i<nx;i++){const a=F[i+X*(j+Y*k)]<0;if(a===(F[i+1+X*(j+Y*k)]<0))continue;quad(C(i,j-1,k-1),C(i,j,k-1),C(i,j,k),C(i,j-1,k),!a)}
 for(let k=1;k<nz;k++)for(let j=0;j<ny;j++)for(let i=1;i<nx;i++){const a=F[i+X*(j+Y*k)]<0;if(a===(F[i+X*(j+1+Y*k)]<0))continue;quad(C(i-1,j,k-1),C(i-1,j,k),C(i,j,k),C(i,j,k-1),!a)}
 for(let k=0;k<nz;k++)for(let j=1;j<ny;j++)for(let i=1;i<nx;i++){const a=F[i+X*(j+Y*k)]<0;if(a===(F[i+X*(j+Y*(k+1))]<0))continue;quad(C(i-1,j-1,k),C(i,j-1,k),C(i,j,k),C(i-1,j,k),!a)}
 // 面の上に寄せて、法線は距離関数の勾配から
 const nv=pos.length/3,nor=new Float32Array(nv*3),e=.004;for(let v=0;v<nv;v++){let x=pos[v*3],y=pos[v*3+1],z=pos[v*3+2],gx=0,gy=0,gz=0;
  for(let it=0;it<3;it++){const d=f(x,y,z);gx=f(x+e,y,z)-f(x-e,y,z);gy=f(x,y+e,z)-f(x,y-e,z);gz=f(x,y,z+e)-f(x,y,z-e);const L2=(gx*gx+gy*gy+gz*gz)/(4*e*e);if(L2<1e-6)break;const s=d/L2/(2*e);if(it<2){x-=gx*s;y-=gy*s;z-=gz*s}}
  const L=Math.hypot(gx,gy,gz)||1;pos[v*3]=x;pos[v*3+1]=y;pos[v*3+2]=z;nor[v*3]=gx/L;nor[v*3+1]=gy/L;nor[v*3+2]=gz/L}
 // 三角の向きをそろえる
 for(let t=0;t<idx.length;t+=3){const[a,b,c]=[idx[t],idx[t+1],idx[t+2]],ux=pos[b*3]-pos[a*3],uy=pos[b*3+1]-pos[a*3+1],uz=pos[b*3+2]-pos[a*3+2],wx=pos[c*3]-pos[a*3],wy=pos[c*3+1]-pos[a*3+1],wz=pos[c*3+2]-pos[a*3+2];
  const fx=uy*wz-uz*wy,fy=uz*wx-ux*wz,fz=ux*wy-uy*wx;if(fx*(nor[a*3]+nor[b*3]+nor[c*3])+fy*(nor[a*3+1]+nor[b*3+1]+nor[c*3+1])+fz*(nor[a*3+2]+nor[b*3+2]+nor[c*3+2])<0){idx[t+1]=c;idx[t+2]=b}}
 // 色・金属感・骨の重み
 const col=new Float32Array(nv*3),mr=new Float32Array(nv*2),si=new Uint16Array(nv*4),sw=new Float32Array(nv*4),cc=new T.Color(),ds=new Float32Array(prims.length);
 for(let v=0;v<nv;v++){const x=pos[v*3],y=pos[v*3+1],z=pos[v*3+2];let dm=1e9,ds0=1e9;for(let p=0;p<prims.length;p++){const d=primD(prims[p],x,y,z);ds[p]=d;if(d<dm)dm=d;if(!prims[p].paint&&d<ds0)ds0=d}
  let W=0,r=0,g=0,b=0,me=0,ro=0;const bw=new Map();for(let p=0;p<prims.length;p++){const q=prims[p],w=Math.exp(-(ds[p]-dm)/.006);if(w>.001){cc.setHex(q.c);r+=cc.r*w;g+=cc.g*w;b+=cc.b*w;me+=q.mt*w;ro+=q.rg*w;W+=w}
   if(!q.paint){const w2=Math.exp(-(ds[p]-ds0)/.014);if(w2>.002)bw.set(q.bone,(bw.get(q.bone)||0)+w2)}}
  col[v*3]=r/W;col[v*3+1]=g/W;col[v*3+2]=b/W;mr[v*2]=me/W;mr[v*2+1]=ro/W;const top=[...bw].sort((a,b)=>b[1]-a[1]).slice(0,4),S=top.reduce((s,a)=>s+a[1],0);top.forEach(([bn,w],n)=>{si[v*4+n]=bn;sw[v*4+n]=w/S})}
 const geo=new T.BufferGeometry();geo.setAttribute('position',new T.Float32BufferAttribute(pos,3));geo.setAttribute('normal',new T.BufferAttribute(nor,3));geo.setAttribute('color',new T.BufferAttribute(col,3));geo.setAttribute('mr',new T.BufferAttribute(mr,2));
 geo.setAttribute('skinIndex',new T.Uint16BufferAttribute(si,4));geo.setAttribute('skinWeight',new T.BufferAttribute(sw,4));geo.setIndex(idx);geo.computeBoundingSphere();return geo}
function humanPrims(o,J){const BI=['root','hip','chest','head','ual','fal','uar','far','thl','shl','thr','shr'],bi=b=>BI.indexOf(Object.keys(J).find(k=>J[k]===b)),W=(b,x=0,y=0,z=0)=>b.localToWorld(new T.Vector3(x,y,z)).toArray(),L=[];
 const M={skin:[0xd9a982,0,.55],cloth:[o.cloth??0x5a2030,0,.88],armor:[o.armor??0x9aa3ad,.92,.3],mail:[0x5c626a,.75,.5],leather:[0x3a281c,0,.7],trim:[o.trim??0xc9a24a,.95,.28],dark:[0x070707,.3,.6],plume:[o.plume??0xd03040,0,.8],hair:[o.hair??0x6a4a3a,0,.75],beard:[0xe8e8e8,0,.9]};
 const add=(q,m,bone,k,paint)=>{const mm=M[m];q.c=mm[0];q.mt=mm[1];q.rg=mm[2];q.bone=typeof bone==='number'?bone:bi(bone);q.k=k??.02;q.paint=!!paint;L.push(q)};
 const El=(a,r,m,bone,k,p)=>add({e:1,a,r},m,bone,k,p),Cp=(a,b,r1,r2,m,bone,k,p)=>add({a,b,r1,r2},m,bone,k,p);
 if(!o.robe){El([0,.98,0],[.2,.14,.15],'leather',1,0);Cp([0,1.02,0],[0,1.3,0],.17,.19,'mail',2,.05);El([0,1.43,.02],[.25,.26,.17],'armor',2,.05);El([0,1.45,.16],[.03,.19,.035],'armor',2,.03);
  El([0,1.02,0],[.212,.042,.162],'leather',1,.01);El([0,1.02,.16],[.045,.032,.02],'trim',1,.01);Cp([0,.99,0],[0,.8,0],.2,.25,'cloth',1,.03)}
 else{Cp([0,1.5,0],[0,1.0,0],.2,.24,'cloth',2,.05);Cp([0,1.0,0],[0,.04,0],.24,.42,'cloth',1,.06);El([0,1.0,0],[.25,.035,.2],'trim',1,.01)}
 Cp([0,1.6,0],[0,1.74,0],.075,.068,o.helm?'mail':'skin',2,.04);Cp([0,1.74,0],[0,1.86,0],.068,.06,o.helm?'mail':'skin',3,.03);
 if(o.helm){El([0,1.98,0],[.14,.165,.155],'armor',3,.03);El([0,1.97,.14],[.1,.014,.06],'dark',3,0,1);El([0,1.91,.14],[.06,.04,.05],'dark',3,0,1);El([0,2.1,-.01],[.022,.075,.16],'trim',3,.015);Cp([0,2.12,-.1],[0,1.98,-.34],.045,.02,'plume',3,.03)}
 else{El([0,1.97,.01],[.115,.14,.125],'skin',3,.03);El([0,1.95,.13],[.018,.03,.025],'skin',3,.015);for(const s of[-1,1])El([s*.045,1.99,.112],[.017,.013,.012],'dark',3,0,1);
  El([0,2.03,-.04],[.128,.125,.125],'hair',3,.01);if(o.long)Cp([0,2.0,-.06],[0,1.68,-.1],.12,.09,'hair',3,.03);if(o.beard)Cp([0,1.9,.09],[0,1.68,.07],.075,.02,'beard',3,.03)}
 for(const s of[-1,1]){const k=s<0?'r':'l',ua=J['ua'+k],fa=J['fa'+k],th=J['th'+k],sh=J['sh'+k];
  if(o.robe){El(W(ua,0,-.02),[.11,.09,.11],'cloth',ua,.05);Cp(W(ua,0,-.05),W(fa),.072,.072,'cloth',ua,.03);Cp(W(fa),W(fa,0,-.26),.072,.1,'cloth',fa,.02);El(W(fa,0,-.34),[.045,.065,.04],'skin',fa,.02)}
  else{El(W(ua,0,.02),[.15,.11,.15],'armor',ua,.015);El(W(ua,0,-.06),[.13,.07,.13],'armor',ua,.01);Cp(W(ua,0,-.05),W(fa),.072,.065,'mail',ua,.02);El(W(fa),[.075,.075,.075],'armor',fa,.01);
   Cp(W(fa,0,-.03),W(fa,0,-.27),.07,.058,'armor',fa,.015);El(W(fa,0,-.33),[.05,.075,.045],'leather',fa,.02);
   Cp(W(th),W(sh),.105,.085,'mail',th,.03);El(W(th,0,-.22,.035),[.1,.17,.08],'armor',th,.015);El(W(sh,0,0,.05),[.07,.07,.06],'armor',sh,.01);Cp(W(sh,0,-.04),W(sh,0,-.36),.085,.065,'armor',sh,.015);El(W(sh,0,-.42,.05),[.07,.055,.13],'leather',sh,.03)}}
 return L}
function mkHuman(o={}){const g=new T.Group(),J={},ar=SM(o.armor??0x9aa3ad,.3,.92),cl=SM(o.cloth??0x5a2030,.9,0,{side:T.DoubleSide}),lt=SM(0x3a281c,.7,0),tr=SM(o.trim??0xc9a24a,.28,.95),ad=(p,m,x,y,z)=>{m.position.set(x,y,z);m.castShadow=true;p.add(m);return m},B=()=>new T.Bone();
 J.root=B();J.hip=B();J.hip.position.y=1.0;J.root.add(J.hip);J.chest=B();J.chest.position.y=.1;J.hip.add(J.chest);J.head=B();J.head.position.y=.8;J.chest.add(J.head);
 for(const s of[-1,1]){const k=s<0?'r':'l',ua=B();ua.rotation.order='YXZ';ua.position.set(s*.33,.56,0);ua.rotation.z=s*.3;J.chest.add(ua);const fa=B();fa.position.y=-.36;ua.add(fa);const th=B();th.position.set(s*.13,-.1,0);J.hip.add(th);const sh=B();sh.position.y=-.46;th.add(sh);J['ua'+k]=ua;J['fa'+k]=fa;J['th'+k]=th;J['sh'+k]=sh}
 const bones=['root','hip','chest','head','ual','fal','uar','far','thl','shl','thr','shr'].map(k=>J[k]);J.root.updateMatrixWorld(true);
 const key=JSON.stringify([o.helm,o.robe,o.beard,o.long,o.cloth,o.armor,o.trim,o.plume,o.hair]);let geo=HGEO.get(key);if(!geo){geo=surfNet(humanPrims(o,J),.02);HGEO.set(key,geo)}
 const body=new T.SkinnedMesh(geo,humanMat());body.add(J.root);body.bind(new T.Skeleton(bones));body.castShadow=true;body.receiveShadow=true;body.frustumCulled=false;g.add(body);J.body=body;
 if(o.cape){const cp=new T.Group();cp.position.set(0,.6,-.19);J.chest.add(cp);const cg=new T.PlaneGeometry(.62,1.15,6,14).translate(0,-.57,0),cpp=cg.attributes.position;for(let k=0;k<cpp.count;k++){const x=cpp.getX(k),y=cpp.getY(k),t=-y/1.15;cpp.setX(k,x*(.72+t*.45));cpp.setZ(k,-Math.cos(x/.62*Math.PI)*.06-t*.04+Math.sin(x*14+t*6)*.015*t)}cg.computeVertexNormals();const cm=new T.Mesh(cg,SM(o.cape,.9,0,{side:T.DoubleSide}));cm.castShadow=true;cp.add(cm);J.cape=cp}
 if(o.sword){const s=new T.Group();s.position.y=-.33;J.far.add(s);const bl=SM(0xdfe6ee,.18,1,{emissive:new T.Color(o.glow||'#ffffff'),emissiveIntensity:.25});ad(s,new T.Mesh(new T.BoxGeometry(.065,.018,1.2),bl),0,0,.78);ad(s,new T.Mesh(new T.ConeGeometry(.033,.14,4).rotateX(Math.PI/2),bl),0,0,1.44);ad(s,new T.Mesh(new T.CapsuleGeometry(.025,.3,6,12).rotateZ(Math.PI/2),tr),0,0,.15);{const gp=ad(s,new T.Mesh(GEO.cyl,lt),0,0,0);gp.scale.set(.03,.22,.03);gp.rotation.x=Math.PI/2}ad(s,new T.Mesh(GEO.sph,tr),0,0,-.13).scale.setScalar(.045);J.sword=s}
 if(o.shield){const sh=new T.Group();sh.position.set(.09,-.2,.02);sh.rotation.y=Math.PI/2;J.fal.add(sh);const sg=new T.SphereGeometry(.42,40,20,0,Math.PI*2,0,.8).rotateX(Math.PI/2).translate(0,0,-.29);ad(sh,new T.Mesh(sg,ar),0,0,0);ad(sh,new T.Mesh(new T.TorusGeometry(.3,.022,10,48),tr),0,0,.012);
  const em=new T.Mesh(new T.CircleGeometry(.24,40),new T.MeshStandardMaterial({color:0xffffff,roughness:.5}));em.position.z=.03;sh.add(em);J.emblem=em}
 if(o.staff){const st=ad(J.far,new T.Mesh(GEO.cyl,lt),0,-.3,.1);st.scale.set(.03,1.9,.03);st.rotation.x=Math.PI/2*.15;ad(J.far,new T.Mesh(GEO.sph,MAT.glowC),0,.62,.24).scale.setScalar(.1)}
 g.scale.setScalar(o.s||1.15);g.userData={J,mats:[ar,cl]};return g}
