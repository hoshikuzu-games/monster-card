p='/home/claude/tools/fps/fps_pre_world.js';s=open(p,encoding='utf-8').read()
if 'MODEL_SRC' in s:
    print('already');raise SystemExit
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
A='/home/claude/tools/fps/arms/'
models=open(A+'models.js',encoding='utf-8').read();render=open(A+'render.js',encoding='utf-8').read()
rep("snipe:{n:'スナイパー',dmg:82,rps:.95,mag:4,rl:2.3,spr:.002,range:80,pel:1}};",
"""snipe:{n:'スナイパー',dmg:82,rps:.95,mag:4,rl:2.3,spr:.002,range:80,pel:1},
 revolver:{n:'リボルバー',dmg:46,rps:1.9,mag:6,rl:2.2,spr:.008,range:50,pel:1},
 lmg:{n:'ライトマシンガン',dmg:15,rps:8.4,mag:80,rl:3.6,spr:.034,range:52,pel:1},
 dmr:{n:'マークスマン',dmg:38,rps:2.8,mag:12,rl:2,spr:.006,range:70,pel:1},
 asg:{n:'フルオートショットガン',dmg:9,rps:4.2,mag:20,rl:2.8,spr:.09,range:17,pel:7}};""")
rep("snipe:['北極星スナイパー','彗星の長銃','アンドロメダ']};","snipe:['北極星スナイパー','彗星の長銃','アンドロメダ'],revolver:['ルナリボルバー'],lmg:['流星LMG'],dmr:['星見のDMR'],asg:['ビッグバンAS']};")
rep("const BASE={id:'base',t:'pistol',r:0,a:[],n:'訓練用ハンドガン'};",
"// ══ 実在風の銃カタログ(100種)と写実レンダラ ══\n"+models+"\n"+render+"""
const MODELS=MODEL_SRC;
const hashS=q=>{let h=0;for(const c of String(q))h=(h*31+c.charCodeAt(0))>>>0;return h};
function modelOf(g){if(g._m)return g._m;let m;if(typeof g.m==='number'&&MODELS[g.m])m=MODELS[g.m];else{if(g.id==='base')m=MODELS[1];else{let a=MODELS.filter(q=>q.t===g.t&&q.tier===g.r);if(!a.length)a=MODELS.filter(q=>q.t===g.t);if(!a.length)a=MODELS;m=a[hashS(g.id)%a.length]}}return g._m=m}
const BASE={id:'base',t:'pistol',r:0,a:[],n:'訓練用ハンドガン'};""")
rep("function newGun(t,r,name,drawn){const g=G();return{id:'g'+Date.now().toString(36)+(g.seq++),t,r,a:rollAb(r),n:name||pickA(NAMES[t]),...(drawn?{d:1}:{})}}",
"""function newGun(t,r,name,drawn){const g=G();let m=-1;if(!drawn){let a=MODELS.map((q,i)=>i).filter(i=>MODELS[i].tier===r&&(!t||MODELS[i].t===t));if(!a.length)a=MODELS.map((q,i)=>i).filter(i=>!t||MODELS[i].t===t);m=pickA(a);t=MODELS[m].t}
 return{id:'g'+Date.now().toString(36)+(g.seq++),t,r,a:rollAb(r),n:name||(m>=0?MODELS[m].n:pickA(NAMES[t])),...(m>=0?{m}:{}),...(drawn?{d:1}:{})}}""")
rep("return{...t,a,dmg:t.dmg*GMUL[g.r]*(1+p('power')),rps:t.rps*(1+p('rapid')),mag:Math.round(t.mag*(1+p('mag'))),rl:t.rl*(1-p('reload'))}}",
"const m=g.d?{d:1,r:1,m:1}:modelOf(g);return{...t,a,dmg:t.dmg*m.d*GMUL[g.r]*(1+p('power')),rps:t.rps*m.r*(1+p('rapid')),mag:Math.max(1,Math.round(t.mag*m.m*(1+p('mag')))),rl:t.rl*(1-p('reload'))}}")
rep(" const col=GCOL[g.r];x.lineJoin='round';x.lineCap='round';"," paintGun(c,modelOf(g),g.r,0,GCOL[g.r]);return gunCache[key]=c;\n const col=GCOL[g.r];x.lineJoin='round';x.lineCap='round';")
rep("const gunImg=g=>{const c=document.createElement('canvas');c.width=360;c.height=220;","const gunImg=(g,hands)=>{const c=document.createElement('canvas');c.width=360;c.height=220;if(hands&&!g.d){paintGun(c,modelOf(g),g.r,1,GCOL[g.r]);return c}")
rep("v.replaceChildren(gunImg(w.gun));","v.replaceChildren(gunImg(w.gun,1));")
rep("out.push(newGun(pickA(Object.keys(TYPE)),rollRar(min)))","out.push(newGun(null,rollRar(min)))")
rep("const t=pickA(['ar','ar','smg','pistol','shot','snipe']);return{id:'bot'+t+r,t,r,a:[],n:'支給品'}};","const t=pickA(['ar','ar','smg','pistol','shot','snipe','lmg','dmr','asg','revolver']),b={id:'bot'+t+r+rnd(40),t,r,a:[],n:'支給品'};b.n=modelOf(b).n;return b};")
rep("near=w.gun.t==='shot'?4:","near=w.gun.t==='shot'||w.gun.t==='asg'?4:")
rep("<small>5種類の銃に、ランダムで能力がつく</small>","<small>実在風の銃100種類以上・フルオートショットガンも！能力はランダム</small>")
# 描く側: 下絵(お手本)
rep("wrap=el('div','fpad','<span>◀ 銃口</span>');wrap.append(cv);",
"""wrap=el('div','fpad','<span>◀ 銃口</span>');wrap.append(cv);
 const gl=MODELS.filter(q=>q.t===d.t);if(d.gi==null)d.gi=-1;if(d.gi>=gl.length)d.gi=-1;
 if(d.gi>=0){const gc=document.createElement('canvas');gc.width=360;gc.height=220;paintGun(gc,gl[d.gi],1,0,'#4fc8ff');const g2=document.createElement('canvas');g2.width=360;g2.height=220;const q=g2.getContext('2d');q.globalAlpha=.5;q.drawImage(gc,0,0);wrap.style.backgroundImage=`url(${g2.toDataURL()})`;wrap.style.backgroundSize='100% 100%';wrap.style.backgroundRepeat='no-repeat'}""")
rep("tool('全部消す',","tool(d.gi>=0?'下絵:'+gl[d.gi].n:'下絵(お手本)',()=>{d.gi=d.gi+1>=gl.length?-1:d.gi+1;lobby()},d.gi>=0);tool('全部消す',")
rep("b.onclick=()=>{d.t=k;lobby()};types.append(b)","b.onclick=()=>{d.t=k;d.gi=-1;lobby()};types.append(b)")
open(p,'w',encoding='utf-8').write(s);print('ok')
