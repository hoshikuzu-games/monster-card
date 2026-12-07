// ══ なめらかキャラ共通：距離関数の形 → 継ぎ目なしの皮膚 → 骨で曲げる ＋ 表面の細かい質感（シェーダ）══
const HGEO=new Map();
const SKIN_GLSL=`varying vec4 vMR;varying vec4 vDT;varying vec3 vOP;
float h3(vec3 p){p=fract(p*0.3183099+.1);p*=17.0;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float vn3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float detH(vec3 p,vec4 w){float fw=length(fwidth(p));float fm=1.-smoothstep(.003,.012,fw),fc=1.-smoothstep(.0015,.006,fw),fo=1.-smoothstep(.001,.005,fw),fr=1.-smoothstep(.003,.015,fw);
 float m=vn3(p*vec3(380.,30.,380.))*.5*fm+vn3(p*22.)*.8;
 float c=(sin(p.x*520.)*sin(p.y*520.)+sin(p.z*520.)*sin(p.y*520.+1.))*.5*fc+vn3(p*90.)*.4;
 float o=vn3(p*300.)*.6*fo+vn3(p*45.)*.5;
 float r=vn3(p*vec3(300.,300.,40.))*.5*fr+vn3(p*14.)*.9+vn3(p*40.)*.4;
 return dot(w,vec4(m*.0012,c*.0009,o*.0007,r*.006));}
vec3 bumpN(vec3 N,float H,float fd){vec3 dpx=dFdx(-vViewPosition),dpy=dFdy(-vViewPosition);float dhx=dFdx(H),dhy=dFdy(H);vec3 r1=cross(dpy,N),r2=cross(N,dpx);float det=dot(dpx,r1)*fd;vec3 g=sign(det)*(dhx*r1+dhy*r2);return normalize(abs(det)*N-g);}
`;
function skinMat(tint=0xffffff,o={}){const m=new T.MeshStandardMaterial({vertexColors:true,roughness:1,metalness:1,color:tint,...o});
 m.onBeforeCompile=sh=>{sh.vertexShader='attribute vec4 mr;attribute vec4 dt;varying vec4 vMR;varying vec4 vDT;varying vec3 vOP;\n'+sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvMR=mr;vDT=dt;vOP=position;');
  sh.fragmentShader=SKIN_GLSL+sh.fragmentShader.replace('#include <color_fragment>','diffuseColor.rgb=vColor*mix(vec3(1.0),diffuse,vMR.w);')
   .replace('#include <roughnessmap_fragment>','float roughnessFactor=clamp(vMR.y*(0.8+0.4*vn3(vOP*70.0)),0.04,1.0);').replace('#include <metalnessmap_fragment>','float metalnessFactor=vMR.x;')
   .replace('#include <normal_fragment_maps>','#include <normal_fragment_maps>\nnormal=bumpN(normal,detH(vOP,vDT),faceDirection);').replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\ntotalEmissiveRadiance+=vColor*vMR.z*2.5;')};
 m.customProgramCacheKey=()=>'skin2';return m}
function hash3(i,j,k){return hash(i*7919+k*104729,j*31+k)}
function vn3(x,y,z){const i=Math.floor(x),j=Math.floor(y),k=Math.floor(z),fx=x-i,fy=y-j,fz=z-k,u=fx*fx*(3-2*fx),v=fy*fy*(3-2*fy),w=fz*fz*(3-2*fz),L=(a,b,t)=>a+(b-a)*t;
 return L(L(L(hash3(i,j,k),hash3(i+1,j,k),u),L(hash3(i,j+1,k),hash3(i+1,j+1,k),u),v),L(L(hash3(i,j,k+1),hash3(i+1,j,k+1),u),L(hash3(i,j+1,k+1),hash3(i+1,j+1,k+1),u),v),w)}
const fbm3=(x,y,z)=>vn3(x,y,z)*.55+vn3(x*2.1,y*2.1,z*2.1)*.3+vn3(x*4.3,y*4.3,z*4.3)*.15;
function primD(q,x,y,z){let d;if(q.e){const px=(x-q.a[0])/q.r[0],py=(y-q.a[1])/q.r[1],pz=(z-q.a[2])/q.r[2],k0=Math.hypot(px,py,pz),k1=Math.hypot(px/q.r[0],py/q.r[1],pz/q.r[2]);d=k1<1e-9?-Math.min(...q.r):k0*(k0-1)/k1}
 else{const ax=x-q.a[0],ay=y-q.a[1],az=z-q.a[2],t=cl((ax*q.bx+ay*q.by+az*q.bz)/q.bb,0,1);d=Math.hypot(ax-q.bx*t,ay-q.by*t,az-q.bz*t)-(q.r1+(q.r2-q.r1)*t)}
 if(q.n)d+=(fbm3(x*q.nf+q.ns,y*q.nf,z*q.nf)-.5)*q.n;return d}
function smin(a,b,k){if(k<=0)return Math.min(a,b);const h=Math.max(k-Math.abs(a-b),0)/k;return Math.min(a,b)-h*h*k*.25}
// 部品の登録（M: 材質表 {c色,m金属,r粗さ,e発光,t色づけ,d質感[金属,布,有機,毛岩]}）
function PB(bones,M){const L=[],bi=b=>typeof b==='number'?b:bones.indexOf(b);
 const add=(q,m,bone,k,paint)=>{const mm=M[m];q.c=mm.c;q.mt=mm.m||0;q.rg=mm.r??.8;q.em=mm.e||0;q.ti=mm.t||0;q.dt=mm.d||[0,0,0,0];q.bone=bi(bone);q.k=k??.02;q.paint=!!paint;L.push(q);return q};
 return{L,El:(a,r,m,b,k,p)=>add({e:1,a,r},m,b,k,p),Cp:(a,b2,r1,r2,m,b,k,p)=>add({a,b:b2,r1,r2},m,b,k,p),Sub:(a,r,m,b,k)=>add({e:1,a,r,sub:1},m,b,k),N:(q,n,nf=8)=>{q.n=n;q.nf=nf;q.ns=L.length*3.7;return q}}}
function surfNet(prims,h,wd=.014){const sol=prims.filter(q=>!q.paint&&!q.sub),subs=prims.filter(q=>q.sub);let x0=1e9,y0=1e9,z0=1e9,x1=-1e9,y1=-1e9,z1=-1e9;
 for(const q of prims){if(!q.e){q.bx=q.b[0]-q.a[0];q.by=q.b[1]-q.a[1];q.bz=q.b[2]-q.a[2];q.bb=q.bx*q.bx+q.by*q.by+q.bz*q.bz||1e-9}const m=q.e?Math.max(...q.r):Math.max(q.r1,q.r2),pa=q.a,pb=q.e?q.a:q.b,M=m+.06+(q.n||0)+q.k;
  q.lo=[Math.min(pa[0],pb[0])-M,Math.min(pa[1],pb[1])-M,Math.min(pa[2],pb[2])-M];q.hi=[Math.max(pa[0],pb[0])+M,Math.max(pa[1],pb[1])+M,Math.max(pa[2],pb[2])+M];
  if(!q.paint&&!q.sub){x0=Math.min(x0,q.lo[0]);y0=Math.min(y0,q.lo[1]);z0=Math.min(z0,q.lo[2]);x1=Math.max(x1,q.hi[0]);y1=Math.max(y1,q.hi[1]);z1=Math.max(z1,q.hi[2])}}
 const inb=(q,x,y,z)=>!(x<q.lo[0]||y<q.lo[1]||z<q.lo[2]||x>q.hi[0]||y>q.hi[1]||z>q.hi[2]);
 const f=(x,y,z)=>{let d=1e9;for(const q of sol){if(inb(q,x,y,z))d=smin(d,primD(q,x,y,z),q.k)}for(const q of subs){if(inb(q,x,y,z))d=-smin(-d,primD(q,x,y,z),q.k)}return d};
 const nx=Math.ceil((x1-x0)/h),ny=Math.ceil((y1-y0)/h),nz=Math.ceil((z1-z0)/h),X=nx+1,Y=ny+1,F=new Float32Array(X*Y*(nz+1)),B=4,far=B*h*1.2+.02;
 for(let bk=0;bk<=nz;bk+=B)for(let bj=0;bj<=ny;bj+=B)for(let bb=0;bb<=nx;bb+=B){const dc=f(x0+(bb+B/2)*h,y0+(bj+B/2)*h,z0+(bk+B/2)*h),skip=Math.abs(dc)>far;
  for(let k=bk;k<=Math.min(nz,bk+B);k++)for(let j=bj;j<=Math.min(ny,bj+B);j++)for(let i=bb;i<=Math.min(nx,bb+B);i++)F[i+X*(j+Y*k)]=skip?dc:f(x0+i*h,y0+j*h,z0+k*h)}
 const CV=new Int32Array(nx*ny*nz).fill(-1),pos=[],E=[[0,1],[2,3],[4,5],[6,7],[0,2],[1,3],[4,6],[5,7],[0,4],[1,5],[2,6],[3,7]],cv=new Float32Array(8);
 for(let k=0;k<nz;k++)for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){let m=0;for(let c=0;c<8;c++){const v=F[(i+(c&1))+X*((j+(c>>1&1))+Y*(k+(c>>2&1)))];cv[c]=v;if(v<0)m|=1<<c}if(m===0||m===255)continue;
  let sx=0,sy=0,sz=0,n=0;for(const[a,b]of E){if((cv[a]<0)===(cv[b]<0))continue;const t=cv[a]/(cv[a]-cv[b]);sx+=(a&1)+((b&1)-(a&1))*t;sy+=(a>>1&1)+((b>>1&1)-(a>>1&1))*t;sz+=(a>>2&1)+((b>>2&1)-(a>>2&1))*t;n++}
  CV[i+nx*(j+ny*k)]=pos.length/3;pos.push(x0+(i+sx/n)*h,y0+(j+sy/n)*h,z0+(k+sz/n)*h)}
 const idx=[],C=(i,j,k)=>CV[i+nx*(j+ny*k)],quad=(a,b,c,d)=>{if(a<0||b<0||c<0||d<0)return;idx.push(a,b,c,a,c,d)};
 for(let k=1;k<nz;k++)for(let j=1;j<ny;j++)for(let i=0;i<nx;i++){if((F[i+X*(j+Y*k)]<0)===(F[i+1+X*(j+Y*k)]<0))continue;quad(C(i,j-1,k-1),C(i,j,k-1),C(i,j,k),C(i,j-1,k))}
 for(let k=1;k<nz;k++)for(let j=0;j<ny;j++)for(let i=1;i<nx;i++){if((F[i+X*(j+Y*k)]<0)===(F[i+X*(j+1+Y*k)]<0))continue;quad(C(i-1,j,k-1),C(i-1,j,k),C(i,j,k),C(i,j,k-1))}
 for(let k=0;k<nz;k++)for(let j=1;j<ny;j++)for(let i=1;i<nx;i++){if((F[i+X*(j+Y*k)]<0)===(F[i+X*(j+Y*(k+1))]<0))continue;quad(C(i-1,j-1,k),C(i,j-1,k),C(i,j,k),C(i-1,j,k))}
 const nv=pos.length/3,nor=new Float32Array(nv*3),e=h*.25;for(let v=0;v<nv;v++){let x=pos[v*3],y=pos[v*3+1],z=pos[v*3+2],gx=0,gy=0,gz=0;
  for(let it=0;it<3;it++){const d=f(x,y,z);gx=f(x+e,y,z)-f(x-e,y,z);gy=f(x,y+e,z)-f(x,y-e,z);gz=f(x,y,z+e)-f(x,y,z-e);const L2=(gx*gx+gy*gy+gz*gz)/(4*e*e);if(L2<1e-6)break;if(it<2){const s=d/L2/(2*e);x-=cl(gx*s,-h,h);y-=cl(gy*s,-h,h);z-=cl(gz*s,-h,h)}}
  const L=Math.hypot(gx,gy,gz)||1;pos[v*3]=x;pos[v*3+1]=y;pos[v*3+2]=z;nor[v*3]=gx/L;nor[v*3+1]=gy/L;nor[v*3+2]=gz/L}
 for(let t=0;t<idx.length;t+=3){const a=idx[t],b=idx[t+1],c=idx[t+2],ux=pos[b*3]-pos[a*3],uy=pos[b*3+1]-pos[a*3+1],uz=pos[b*3+2]-pos[a*3+2],wx=pos[c*3]-pos[a*3],wy=pos[c*3+1]-pos[a*3+1],wz=pos[c*3+2]-pos[a*3+2];
  const fx=uy*wz-uz*wy,fy=uz*wx-ux*wz,fz=ux*wy-uy*wx;if(fx*(nor[a*3]+nor[b*3]+nor[c*3])+fy*(nor[a*3+1]+nor[b*3+1]+nor[c*3+1])+fz*(nor[a*3+2]+nor[b*3+2]+nor[c*3+2])<0){idx[t+1]=c;idx[t+2]=b}}
 const col=new Float32Array(nv*3),mr=new Float32Array(nv*4),dtA=new Float32Array(nv*4),si=new Uint16Array(nv*4),sw=new Float32Array(nv*4),cc=new T.Color(),ds=new Float32Array(prims.length),vis=prims.filter(q=>!q.sub);
 for(let v=0;v<nv;v++){const x=pos[v*3],y=pos[v*3+1],z=pos[v*3+2];let dm=1e9,ds0=1e9;for(let p=0;p<vis.length;p++){const q=vis[p],d=inb(q,x,y,z)?primD(q,x,y,z):1e3;ds[p]=d;if(d<dm)dm=d;if(!q.paint&&d<ds0)ds0=d}
  let W=0,r=0,g=0,b=0,me=0,ro=0,em=0,ti=0,d0=0,d1=0,d2=0,d3=0;const bw=new Map();for(let p=0;p<vis.length;p++){const q=vis[p];if(ds[p]>.5)continue;const w=Math.exp(-(ds[p]-dm)/.005);if(w>.001){cc.setHex(q.c);r+=cc.r*w;g+=cc.g*w;b+=cc.b*w;me+=q.mt*w;ro+=q.rg*w;em+=q.em*w;ti+=q.ti*w;d0+=q.dt[0]*w;d1+=q.dt[1]*w;d2+=q.dt[2]*w;d3+=q.dt[3]*w;W+=w}
   if(!q.paint){const w2=Math.exp(-(ds[p]-ds0)/wd);if(w2>.002)bw.set(q.bone,(bw.get(q.bone)||0)+w2)}}
  const wn=.88+.2*fbm3(x*9,y*9,z*9);col[v*3]=r/W*wn;col[v*3+1]=g/W*wn;col[v*3+2]=b/W*wn;mr.set([me/W,ro/W,em/W,ti/W],v*4);dtA.set([d0/W,d1/W,d2/W,d3/W],v*4);
  const top=[...bw].sort((a,b)=>b[1]-a[1]).slice(0,4),S=top.reduce((s,a)=>s+a[1],0)||1;top.forEach(([bn,w],n)=>{si[v*4+n]=bn;sw[v*4+n]=w/S});if(!top.length)sw[v*4]=1}
 const geo=new T.BufferGeometry();geo.setAttribute('position',new T.Float32BufferAttribute(pos,3));geo.setAttribute('normal',new T.BufferAttribute(nor,3));geo.setAttribute('color',new T.BufferAttribute(col,3));geo.setAttribute('mr',new T.BufferAttribute(mr,4));geo.setAttribute('dt',new T.BufferAttribute(dtA,4));
 geo.setAttribute('skinIndex',new T.Uint16BufferAttribute(si,4));geo.setAttribute('skinWeight',new T.BufferAttribute(sw,4));geo.setIndex(idx);geo.computeBoundingSphere();return geo}
// 骨を作って、形（キャッシュ）を皮膚として貼る
function rigMesh(key,bones,primsFn,h,mat,wd){bones[0].updateMatrixWorld(true);let geo=HGEO.get(key);if(!geo){geo=surfNet(primsFn(),h,wd);HGEO.set(key,geo)}
 const m=new T.SkinnedMesh(geo,mat);m.add(bones[0]);m.bind(new T.Skeleton(bones));m.castShadow=true;m.receiveShadow=true;m.frustumCulled=false;return m}
const BN=(p,x=0,y=0,z=0)=>{const b=new T.Bone();b.position.set(x,y,z);if(p)p.add(b);return b},WP=(b,x=0,y=0,z=0)=>b.localToWorld(new T.Vector3(x,y,z)).toArray();
// 材質の質感プリセット
const DM=[1,0,0,0],DF=[0,1,0,0],DO=[0,0,1,0],DR=[0,0,0,1];
// ── 人型 ──
function humanPrims(o,J,bones){const M={skin:{c:0xd2a07c,r:.5,d:[0,0,.7,0]},lip:{c:0xb0605a,r:.4,d:[0,0,.5,0]},eyew:{c:0xf2f0ea,r:.12},iris:{c:o.eye??0x4a6a8a,r:.1},pupil:{c:0x050505,r:.1},
  cloth:{c:o.cloth??0x5a2030,r:.88,d:DF},cloth2:{c:o.cloth2??0xe8e0d0,r:.85,d:DF},armor:{c:o.armor??0x868d96,m:.88,r:.38,d:DM},mail:{c:0x5c626a,m:.75,r:.5,d:[0,1.6,0,0]},leather:{c:0x3a281c,r:.65,d:DO},trim:{c:o.trim??0xc9a24a,m:.95,r:.28,d:[.4,0,0,0]},
  dark:{c:0x070707,r:.6},plume:{c:o.plume??0xd03040,r:.8,d:[0,0,0,.25]},hair:{c:o.hair??0x6a4a3a,r:.55,d:[0,0,0,.2]},beard:{c:o.beardc??0xe8e8e8,r:.8,d:[0,0,0,.35]},rope:{c:0xb09060,r:.9,d:DF}};
 const{L,El,Cp,Sub}=PB(bones,M);const W=WP;
 if(!o.robe){El([0,.98,0],[.2,.14,.15],'leather',1,0);Cp([0,1.02,0],[0,1.3,0],.17,.19,'mail',2,.05);El([0,1.43,.02],[.25,.26,.17],'armor',2,.05);El([0,1.45,.16],[.03,.19,.035],'armor',2,.03);El([0,1.2,.02],[.215,.035,.165],'mail',2,0,1);El([0,1.13,.02],[.205,.03,.16],'mail',2,0,1);El([0,1.71,0],[.15,.08,.13],'armor',2,.04);El([0,1.62,.12],[.2,.012,.08],'trim',2,0,1);
  for(const s of[-1,1])for(let q=0;q<3;q++)El([s*.17,1.5-q*.09,.13],[.012,.012,.012],'trim',2,0,1);
  El([0,1.02,0],[.212,.042,.162],'leather',1,.01);El([0,1.02,.16],[.045,.032,.02],'trim',1,.01);El([.17,.97,.09],[.06,.07,.04],'leather',1,.02);Cp([0,.99,0],[0,.84,0],.2,.225,'cloth',1,.03);El([0,.86,.0],[.226,.012,.23],'trim',1,0,1)}
 else{Cp([0,1.5,0],[0,1.0,0],.2,.24,'cloth',2,.05);Cp([0,1.0,0],[0,.04,0],.24,.42,'cloth',1,.06);El([0,1.0,0],[.25,.03,.2],'rope',1,.01);El([.12,.96,.17],[.02,.06,.02],'rope',1,.01);
  if(o.apron){El([0,.6,.2],[.2,.42,.07],'cloth2',1,0,1);El([0,1.3,.17],[.13,.15,.06],'cloth2',2,0,1)}else El([0,.8,.25],[.05,.8,.06],'trim',1,0,1);
  El([0,1.62,.03],[.17,.05,.15],'cloth',2,.04)}
 Cp([0,1.6,0],[0,1.74,0],.07,.062,o.helm?'mail':'skin',2,.04);Cp([0,1.74,0],[0,1.86,0],.062,.056,o.helm?'mail':'skin',3,.03);
 if(o.helm){El([0,1.95,0],[.145,.17,.16],'armor',3,.03);El([0,1.79,0],[.12,.05,.12],'armor',3,.03);El([0,1.96,.15],[.11,.014,.06],'dark',3,0,1);for(let q=0;q<3;q++)El([0,1.88-q*.025,.15],[.05,.006,.04],'dark',3,0,1);El([0,2.08,-.01],[.024,.08,.165],'trim',3,.015);
  for(const s of[-1,1])El([s*.14,1.95,.02],[.012,.012,.012],'trim',3,0,1);Cp([0,2.12,-.06],[0,2.06,-.24],.05,.035,'plume',3,.04);Cp([0,2.06,-.24],[0,1.9,-.33],.035,.015,'plume',3,.03)}
 else{El([0,1.97,.0],[.103,.128,.112],'skin',3,.03);El([0,1.9,.035],[.08,.06,.078],'skin',3,.04);for(const s of[-1,1])El([s*.052,1.945,.075],[.03,.022,.03],'skin',3,.03);El([0,2.0,.085],[.072,.016,.03],'skin',3,.03);
  Cp([0,1.99,.104],[0,1.948,.128],.011,.019,'skin',3,.012);El([0,1.942,.117],[.022,.012,.014],'skin',3,.01);for(const s of[-1,1]){Sub([s*.04,1.975,.1],[.024,.016,.02],'skin',3,.012);El([s*.04,1.975,.088],[.016,.016,.016],'eyew',3,0);El([s*.04,1.975,.103],[.0085,.0085,.006],'iris',3,0,1);El([s*.04,1.975,.105],[.004,.004,.004],'pupil',3,0,1);El([s*.042,1.997,.1],[.024,.005,.014],o.beard?'beard':'hair',3,0,1);El([s*.103,1.965,-.005],[.014,.032,.024],'skin',3,.012)}
  El([0,1.912,.104],[.027,.007,.012],'lip',3,.008);El([0,1.903,.1],[.024,.007,.012],'lip',3,.008);
  if(o.beard){El([0,2.03,-.035],[.112,.1,.11],'beard',3,.01);Cp([0,1.9,.085],[0,1.66,.07],.07,.02,'beard',3,.03);for(const s of[-1,1])Cp([s*.03,1.925,.115],[s*.07,1.905,.1],.012,.006,'beard',3,.01)}
  else{El([0,2.035,-.025],[.118,.112,.12],'hair',3,.01);El([0,2.04,.06],[.1,.04,.06],'hair',3,.02);if(o.long){Cp([0,1.98,-.06],[0,1.55,-.08],.11,.075,'hair',3,.03);for(const s of[-1,1])Cp([s*.095,1.99,.02],[s*.1,1.78,.04],.032,.022,'hair',3,.02)}}}
 for(const s of[-1,1]){const k=s<0?'r':'l',ua=J['ua'+k],fa=J['fa'+k],th=J['th'+k],sh=J['sh'+k];
  if(o.robe){El(W(ua,0,-.02),[.11,.09,.11],'cloth',ua,.05);Cp(W(ua,0,-.05),W(fa),.07,.07,'cloth',ua,.03);Cp(W(fa),W(fa,0,-.24),.07,.1,'cloth',fa,.02);El(W(fa,0,-.24),[.1,.015,.1],'trim',fa,0,1);Cp(W(fa,0,-.24),W(fa,0,-.29),.035,.032,'skin',fa,.02);El(W(fa,0,-.34),[.035,.055,.03],'skin',fa,.02);Cp(W(fa,s*.02,-.31,.02),W(fa,s*.035,-.35,.045),.012,.01,'skin',fa,.008)}
  else{El(W(ua,0,.03),[.15,.085,.15],'armor',ua,.015);El(W(ua,0,-.05),[.135,.055,.135],'armor',ua,.01);El(W(ua,0,-.015),[.145,.008,.145],'dark',ua,0,1);for(let q=0;q<3;q++)El(W(ua,s*(q-1)*.07,.1,.08),[.01,.01,.01],'trim',ua,0,1);Cp(W(ua,0,-.05),W(fa),.072,.065,'mail',ua,.02);El(W(fa),[.075,.075,.075],'armor',fa,.01);
   Cp(W(fa,0,-.03),W(fa,0,-.27),.07,.058,'armor',fa,.015);El(W(fa,0,-.25),[.075,.012,.075],'trim',fa,0,1);El(W(fa,0,-.33),[.048,.07,.042],'leather',fa,.02);Cp(W(fa,s*.03,-.3,.025),W(fa,s*.045,-.35,.05),.016,.013,'leather',fa,.01);
   Cp(W(th),W(sh),.118,.095,'mail',th,.03);El(W(th,0,-.22,.035),[.11,.18,.09],'armor',th,.015);El(W(sh,0,0,.05),[.07,.07,.06],'armor',sh,.01);Cp(W(sh,0,-.04),W(sh,0,-.36),.092,.07,'armor',sh,.015);El(W(sh,0,-.33),[.078,.012,.078],'trim',sh,0,1);El(W(sh,0,-.42,.05),[.07,.055,.13],'leather',sh,.03)}}
 return L}
function mkHuman(o={}){const g=new T.Group(),J={},ar=SM(o.armor??0x868d96,.32,.9),lt=SM(0x3a281c,.7,0),tr=SM(o.trim??0xc9a24a,.28,.95),ad=(p,m,x,y,z)=>{m.position.set(x,y,z);m.castShadow=true;p.add(m);return m};
 J.root=BN();J.hip=BN(J.root,0,1.0,0);J.chest=BN(J.hip,0,.1,0);J.head=BN(J.chest,0,.8,0);
 for(const s of[-1,1]){const k=s<0?'r':'l',ua=BN(J.chest,s*.33,.56,0);ua.rotation.order='YXZ';ua.rotation.z=s*.3;J['ua'+k]=ua;J['fa'+k]=BN(ua,0,-.36,0);J['th'+k]=BN(J.hip,s*.13,-.1,0);J['sh'+k]=BN(J['th'+k],0,-.46,0)}
 const bones=['root','hip','chest','head','ual','fal','uar','far','thl','shl','thr','shr'].map(k=>J[k]);
 const body=rigMesh('h'+JSON.stringify(o,['helm','robe','beard','long','apron','cloth','cloth2','armor','trim','plume','hair','eye']),bones,()=>humanPrims(o,J,bones),.016,skinMat());g.add(body);J.body=body;
 if(o.cape){const cp=new T.Group();cp.position.set(0,.6,-.19);J.chest.add(cp);const cg=new T.PlaneGeometry(.62,1.15,40,16).translate(0,-.57,0),cpp=cg.attributes.position;for(let k=0;k<cpp.count;k++){const x=cpp.getX(k),y=cpp.getY(k),t=-y/1.15;cpp.setX(k,x*(.72+t*.45));cpp.setZ(k,-Math.cos(x/.62*Math.PI)*.07-t*.05+Math.sin(x*34)*(.012+.03*t))}cg.computeVertexNormals();
  const cm=new T.Mesh(cg,new T.MeshPhysicalMaterial({color:o.cape,roughness:.85,sheen:1,sheenRoughness:.6,sheenColor:new T.Color(o.cape).lerp(new T.Color(0xffffff),.3),side:T.DoubleSide}));cm.castShadow=true;cp.add(cm);J.cape=cp}
 if(o.sword){const s=new T.Group();s.position.y=-.33;J.far.add(s);const bl=SM(0xdfe6ee,.16,1,{emissive:new T.Color(o.glow||'#ffffff'),emissiveIntensity:.25});
  const bg=new T.CylinderGeometry(.5,.5,1.2,4,1).rotateX(Math.PI/2).rotateZ(Math.PI/4).scale(.065*1.41,.018*1.41,1);ad(s,new T.Mesh(bg,bl),0,0,.78);ad(s,new T.Mesh(new T.ConeGeometry(.046,.14,4).rotateX(Math.PI/2).rotateZ(Math.PI/4).scale(1,.28,1),bl),0,0,1.45);ad(s,new T.Mesh(new T.BoxGeometry(.012,.02,1.0),SM(0xa0a8b0,.3,1)),0,0,.72);
  ad(s,new T.Mesh(new T.CapsuleGeometry(.025,.3,6,12).rotateZ(Math.PI/2),tr),0,0,.15);{const gp=ad(s,new T.Mesh(new T.CylinderGeometry(.032,.03,.22,16),SM(0x2a1a10,.8,0)),0,0,0);gp.rotation.x=Math.PI/2}ad(s,new T.Mesh(GEO.sph,tr),0,0,-.13).scale.setScalar(.045);J.sword=s}
 if(o.shield){const sh=new T.Group();sh.position.set(.09,-.2,.02);sh.rotation.y=Math.PI/2;J.fal.add(sh);const sg=new T.SphereGeometry(1,48,8,0,Math.PI*2,0,.3).rotateX(Math.PI/2).translate(0,0,-.955);ad(sh,new T.Mesh(sg,ar),0,0,0);ad(sh,new T.Mesh(new T.TorusGeometry(.3,.022,10,48),tr),0,0,.012);
  for(let q=0;q<8;q++){const a=q/8*Math.PI*2;ad(sh,new T.Mesh(GEO.sph,tr),Math.cos(a)*.27,Math.sin(a)*.27,.03).scale.setScalar(.014)}
  const em=new T.Mesh(new T.CircleGeometry(.22,40),new T.MeshStandardMaterial({color:0xffffff,roughness:.5}));em.position.z=.05;sh.add(em);J.emblem=em}
 if(o.staff){const st=ad(J.far,new T.Mesh(new T.CylinderGeometry(.022,.03,1.9,10),SM(0x4a3020,.85,0)),0,-.3,.1);st.rotation.x=Math.PI/2*.15;ad(J.far,new T.Mesh(GEO.sph,MAT.glowC),0,.62,.24).scale.setScalar(.08)}
 g.scale.setScalar(o.s||1.15);g.userData={J,mats:[]};return g}
// ── オオカミ ──
function mkWolf(col){const g=new T.Group(),J={};J.root=BN();J.body=BN(J.root,0,1.0,0);J.chest=BN(J.body,0,0,.35);J.head=BN(J.chest,0,.2,.4);J.tail=BN(J.body,0,.1,-.6);
 const lt=[[.15,.95,.45],[-.15,.95,.45],[-.15,.95,-.5],[.15,.95,-.5]],legs=lt.map(p=>BN(J.root,...p)),bones=[J.root,J.body,J.chest,J.head,J.tail,...legs];
 const mat=skinMat(col),M={fur:{c:0xd8d8d8,r:.9,t:1,d:[0,0,0,1]},belly:{c:0xffffff,r:.9,t:.45,d:[0,0,0,.8]},saddle:{c:0x6a6a6a,r:.9,t:1,d:[0,0,0,1]},nose:{c:0x101010,r:.25,d:DO},eye:{c:0xffb030,r:.08,e:.25},pupil:{c:0x050505,r:.1},mouth:{c:0x1a0a0a,r:.6},claw:{c:0x2a2520,r:.4}};
 const body=rigMesh('wolf',bones,()=>{const{L,El,Cp,N}=PB(bones,M);
  El([0,1.03,.3],[.23,.3,.42],'fur',J.chest,.08);El([0,1.0,-.2],[.18,.21,.38],'fur',J.body,.1);El([0,1.0,-.45],[.19,.23,.22],'fur',J.body,.08);El([0,.82,.15],[.15,.1,.4],'belly',J.chest,0,1);El([0,1.25,-.05],[.13,.1,.55],'saddle',J.body,0,1);
  Cp([0,1.08,.5],[0,1.2,.68],.19,.15,'fur',J.chest,.06);El([0,1.1,.62],[.17,.2,.12],'belly',J.chest,0,1);Cp([0,1.2,.68],[0,1.3,.82],.15,.12,'fur',J.head,.05);El([0,1.32,.88],[.14,.13,.16],'fur',J.head,.04);
  Cp([0,1.28,.96],[0,1.22,1.18],.08,.045,'fur',J.head,.04);El([0,1.18,1.06],[.065,.04,.1],'fur',J.head,.03);El([0,1.245,1.21],[.035,.03,.03],'nose',J.head,.01);El([0,1.185,1.12],[.07,.007,.09],'mouth',J.head,0,1);
  for(const s of[-1,1]){Cp([s*.075,1.42,.84],[s*.1,1.6,.8],.05,.012,'fur',J.head,.02);El([s*.07,1.36,1.0],[.02,.016,.018],'eye',J.head,0);El([s*.072,1.36,1.016],[.006,.012,.004],'pupil',J.head,0,1)}
  legs.forEach((lb,i)=>{const p=lt[i],x=p[0],z=p[2],fr=z>0;if(fr){El([x*.85,1.0,z-.03],[.1,.19,.15],'fur',lb,.06);Cp([x,.95,z],[x,.55,z+.03],.085,.06,'fur',lb,.04);Cp([x,.55,z+.03],[x,.1,z-.01],.05,.04,'fur',lb,.03);El([x,.05,z+.05],[.055,.045,.08],'fur',lb,.02);El([x,.04,z+.12],[.04,.015,.015],'claw',lb,0,1)}
   else{El([x*.9,.95,z],[.1,.21,.17],'fur',lb,.07);Cp([x,.85,z-.02],[x,.45,z-.14],.08,.055,'fur',lb,.04);Cp([x,.45,z-.14],[x,.1,z-.04],.045,.038,'fur',lb,.03);El([x,.05,z],[.055,.045,.08],'fur',lb,.02);El([x,.04,z+.07],[.04,.015,.015],'claw',lb,0,1)}});
  N(Cp([0,1.1,-.62],[0,.88,-1.0],.075,.08,'fur',J.tail,.04),.03,10);El([0,.82,-1.08],[.08,.09,.16],'saddle',J.tail,.03);return L},.02,mat,.03);
 g.add(body);g.userData={legs,tail:J.tail,head:J.head,mats:[mat],h:1.8};return g}
// ── カニ ──
function mkCrab(col){const g=new T.Group(),J={};J.root=BN();J.body=BN(J.root,0,.8,0);const claws=[-1,1].map(s=>BN(J.root,s*.8,.85,.55)),legs=[];
 for(let k=0;k<6;k++){const s=k%2?1:-1;legs.push(BN(J.root,s*.8,.75,-.45+(k>>1)*.4))}const bones=[J.root,J.body,...claws,...legs];
 const mat=skinMat(col),M={shell:{c:0xffffff,r:.32,t:1,d:[0,0,1.2,0]},shell2:{c:0x9a9a9a,r:.35,t:1,d:[0,0,1.2,0]},under:{c:0xf0e0c8,r:.6,t:.25,d:DO},eye:{c:0x050505,r:.05},stalk:{c:0xd0c0a0,r:.5,t:.5,d:DO},tip:{c:0x2a1a14,r:.3,d:DO}};
 const body=rigMesh('crab',bones,()=>{const{L,El,Cp,N}=PB(bones,M);
  N(El([0,.8,0],[.95,.36,.75],'shell',J.body,.05),.04,6);El([0,.95,-.05],[.8,.2,.6],'shell',J.body,.08);El([0,1.08,0],[.55,.08,.45],'shell2',J.body,0,1);for(const s of[-1,1])for(let q=0;q<4;q++)El([s*(.35+q*.12),.86,.62-q*.15],[.05,.05,.05],'shell2',J.body,.02);
  El([0,.58,0],[.85,.12,.65],'under',J.body,.06);for(let q=0;q<5;q++)El([0,.74,.74-q*.02],[.4-q*.05,.012,.02],'shell2',J.body,0,1);
  for(const s of[-1,1]){Cp([s*.22,.98,.55],[s*.26,1.32,.6],.03,.025,'stalk',J.body,.02);El([s*.26,1.36,.6],[.055,.055,.055],'eye',J.body,.01)}
  claws.forEach((cb,i)=>{const s=i?1:-1;Cp([s*.7,.8,.42],[s*.9,.84,.65],.12,.1,'shell',cb,.04);Cp([s*.9,.84,.65],[s*.98,.86,.88],.1,.12,'shell',cb,.03);N(El([s*1.0,.88,1.12],[.22,.16,.3],'shell',cb,.05),.02,8);Cp([s*1.05,.92,1.3],[s*1.0,.9,1.55],.08,.025,'shell',cb,.02);Cp([s*.9,.85,1.3],[s*.94,.82,1.5],.06,.02,'shell',cb,.02);El([s*1.0,.9,1.55],[.03,.03,.04],'tip',cb,0,1);El([s*.94,.82,1.5],[.03,.03,.04],'tip',cb,0,1)});
  legs.forEach((lb,k)=>{const s=k%2?1:-1,z=-.45+(k>>1)*.4;Cp([s*.75,.75,z],[s*1.25,.92,z+.02],.07,.055,'shell',lb,.04);Cp([s*1.25,.92,z+.02],[s*1.45,.05,z+.05],.05,.018,'shell',lb,.02);El([s*1.25,.92,z+.02],[.06,.06,.06],'shell2',lb,.02);El([s*1.44,.08,z+.05],[.025,.03,.025],'tip',lb,0,1)});return L},.022,mat,.03);
 g.add(body);g.userData={legs,claws,mats:[mat],h:1.6};return g}
// ── ゴーレム ──
function mkGolem(col){const g=new T.Group(),J={};J.root=BN();J.hip=BN(J.root,0,1.1,0);J.chest=BN(J.hip,0,.9,0);J.head=BN(J.chest,0,1.0,.05);const arms=[-1,1].map(s=>BN(J.chest,s*1.0,.45,0)),legs=[-1,1].map(s=>BN(J.root,s*.42,1.1,0)),bones=[J.root,J.hip,J.chest,J.head,...arms,...legs];
 const mat=skinMat(col),M={rock:{c:0xd8d8d8,r:.95,t:1,d:[0,0,0,1.4]},rock2:{c:0xa8b4c0,r:.9,t:.6,d:[0,0,0,1.4]},moss:{c:0x5a7a3a,r:1,t:.2,d:[0,0,0,1.2]},glow:{c:0x8ff0ff,r:.2,e:1.4},crys:{c:0x9ff4ff,r:.05,m:.1,e:.9,d:[.3,0,0,0]}};
 const body=rigMesh('golem',bones,()=>{const{L,El,Cp,N}=PB(bones,M);
  N(El([0,2.0,0],[.95,.85,.7],'rock',J.chest,.12),.16,3);N(El([0,2.35,.25],[.7,.4,.45],'rock',J.chest,.1),.12,4);N(El([0,1.35,0],[.6,.4,.5],'rock2',J.hip,.12),.12,4);El([0,2.6,-.1],[.6,.35,.6],'moss',J.chest,0,1);
  for(let q=0;q<5;q++)El([(q-2)*.18,1.9+Math.sin(q*2)*.2,.66],[.02,.22,.03],'glow',J.chest,0,1);
  N(El([0,3.05,.05],[.45,.4,.42],'rock2',J.head,.08),.08,6);El([0,3.2,.05],[.35,.15,.3],'moss',J.head,0,1);for(const s of[-1,1])El([s*.15,3.08,.42],[.075,.035,.04],'glow',J.head,.0);
  for(let k=0;k<5;k++){const x=(k-2)*.3,y=2.5+(k%2)*.25;Cp([x,y-.2,-.45],[x*1.2,y+.35,-.85],.12,.02,'crys',J.chest,0)}
  arms.forEach((ab,i)=>{const s=i?1:-1;N(El([s*1.0,2.5,0],[.42,.36,.42],'rock',ab,.1),.1,5);N(Cp([s*1.05,2.25,0],[s*1.1,1.45,.05],.3,.34,'rock2',ab,.1),.1,5);El([s*1.08,1.9,.2],[.04,.3,.04],'glow',ab,0,1);N(El([s*1.12,1.05,.08],[.44,.42,.44],'rock',ab,.08),.12,5)});
  legs.forEach((lb,i)=>{const s=i?1:-1;N(Cp([s*.42,1.15,0],[s*.46,.3,0],.34,.38,'rock2',lb,.1),.1,5);N(El([s*.46,.17,.1],[.4,.2,.5],'rock',lb,.06),.08,5)});return L},.035,mat,.06);
 g.add(body);g.userData={legs,arms,mats:[mat],h:3.5};return g}
