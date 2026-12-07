p='/home/claude/tools/fps/fps_pre_world.js';s=open(p,encoding='utf-8').read()
if 'function g3paint(' in s:
    print('already');raise SystemExit
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
rep("const gunCache={};\nfunction gunCanvas(g){const key=g.id+g.t+g.r;","""const gunCache={};
const rimOf=r=>{const h=GCOL[r]||'#fff',n=parseInt(h.slice(1),16);return[(n>>16&255)/255*.8,(n>>8&255)/255*.8,(n&255)/255*.8]};
function g3paint(c,g,view){const m=modelOf(g);if(view==='side')return g3draw(c,m,{az:0,el:3,fit:.74});return g3draw(c,m,{az:30,el:16,rim:g.r>=1?rimOf(g.r):[.1,.1,.12]})}
function gunCanvas(g,view){const key=g.id+g.t+g.r+(view||'');""")
rep(" paintGun(c,modelOf(g),g.r,0,GCOL[g.r]);return gunCache[key]=c;"," if(g3paint(c,g,view)||paintGun(c,modelOf(g),g.r,0,GCOL[g.r]))return gunCache[key]=c;")
rep("if(hands&&!g.d){paintGun(c,modelOf(g),g.r,1,GCOL[g.r]);return c}","if(hands&&!g.d){c.height=300;c.style.rotate='0deg';const r=g3draw(c,modelOf(g),{w:360,h:300,hands:true,fp:FPCAM});if(r)c.__muz=r.muz;else{c.height=220;c.style.rotate='';paintGun(c,modelOf(g),g.r,1,GCOL[g.r])}return c}")
rep("function showGun(){const w=P.guns[P.cur],v=q('.vm');v.replaceChildren(gunImg(w.gun,1));","function showGun(){const w=P.guns[P.cur],v=q('.vm'),gi=gunImg(w.gun,1);v.replaceChildren(gi);requestAnimationFrame(()=>{const m=q('.muz');if(!m||!gi.__muz||!gi.isConnected)return;const a=gi.getBoundingClientRect(),u=ui.getBoundingClientRect();m.style.right='auto';m.style.bottom='auto';m.style.left=(a.left-u.left+gi.__muz[0]*a.width)+'px';m.style.top=(a.top-u.top+gi.__muz[1]*a.height)+'px'});")
rep("const gc=gunCanvas(gun[0]),gt=tex(gc);","const gc=gunCanvas(gun[0],'side'),gt=tex(gc);")
# 回転する3D
rep("function gun3d(g){const w=el('div','g3d'),","function gun3d(g){if(!g.d&&g3init()){const w=el('div','g3d g3real'),c=document.createElement('canvas');c.width=360;c.height=220;c.style.cssText='width:100%;display:block';w.append(c);w.__g=g;g3draw(c,modelOf(g),{az:30,el:14,rim:rimOf(g.r)});return w}const w=el('div','g3d'),")
rep("function spinGun(w){const b=w.firstChild;","""function spinGun(w){if(w.__g){const g=w.__g,c=w.firstChild,m=modelOf(g);let az=30,el=14,x0=null,y0=0,seen=0,tick=0,last=performance.now();
  w.onpointerdown=e=>{x0=e.clientX;y0=e.clientY;w.setPointerCapture?.(e.pointerId)};w.onpointermove=e=>{if(x0===null)return;az+=(e.clientX-x0)*.6;el=clamp(el-(e.clientY-y0)*.4,-20,60);x0=e.clientX;y0=e.clientY};w.onpointerup=w.onpointercancel=()=>x0=null;
  const f=t=>{if(w.isConnected)seen=1;else if(seen||++tick>90)return;if(w.isConnected){if(x0===null)az+=(t-last)*.022;g3draw(c,m,{az,el,rim:rimOf(g.r)})}last=t;requestAnimationFrame(f)};requestAnimationFrame(f);return}
 const b=w.firstChild;""")
rep("const BASE={id:'base',","const FPCAM=[-34,46,38,0,-14,-24,.95];\nconst BASE={id:'base',")
open(p,'w',encoding='utf-8').write(s);print('ok')
