import re
c=open('core.js',encoding='utf-8').read()
def R(a,b,n=1):
    global c
    assert c.count(a)==n,(a[:60],c.count(a));c=c.replace(a,b)
# --- state
R("disc:[],q:{n:0,p:0}};","disc:[],q:{n:0,p:0},sk:[],nv:0,rg:[0,0,0,0,0,0,0],lk:0,nm:''};")
# --- skills defs + helpers replacing lines 20-23
i=c.index("const gb=()=>");j=c.index("// ───── three ─────")
helpers=r'''
// ───── スキルツリー ─────
const BR=[['c','収集','#ffd23d'],['e','経済','#7dff9a'],['x','探索','#7fe8ff'],['a','自動','#d79aff']];
const SKD=[
['c1','c','集め上手','全道具の収量 +10%',1,[]],['c2','c','目ざとい','射程 +15%',1,['c1']],['c3','c','広角レンズ','吸引の角度が広がる',2,['c2']],['c4','c','連鎖収集','収量 +15%',2,['c3']],['c5','c','共鳴','収量 +20%',3,['c4']],['c6','c','星喰い','必要な星の数 -30%（集めやすい）',3,['c5']],['c7','c','星々のちから','収量 ×1.5',5,['c6']],
['e1','e','値切り上手','買取価格 +10%',1,[]],['e2','e','貨物の達人','貨物室 +50%',1,['e1']],['e3','e','ショップ割引','ショップ価格 -5%',2,['e2']],['e4','e','納品ドローン','貨物が満タン近くなると自動で納品',2,['e3']],['e5','e','取引の天才','買取価格 +25%',3,['e4']],['e6','e','ショップ割引II','ショップ価格 -10%',3,['e5']],['e7','e','星間商人','クレジット獲得 ×1.4',5,['e6']],
['x1','x','ブースター','移動速度 +20%',1,[]],['x2','x','星図','天体の発見範囲 +60%',1,['x1']],['x3','x','ホットゾーン拡大','ホットゾーンの範囲が広がる',2,['x2']],['x4','x','超新星レーダー','超新星が出る間隔 -35%',2,['x2']],['x5','x','彗星ハンター','彗星の判定が広がり、報酬 +50%',2,['x4']],['x6','x','ホットゾーン強化','ホットゾーン ×2 → ×3',3,['x3']],['x7','x','ワープエンジン','移動速度 +40%',3,['x6']],['x8','x','探検家の勘','天体発見ボーナス +5% → +8%',3,['x7']],
['a1','a','おるすばん強化','おるすばん効率 50% → 75%',1,[]],['a2','a','ドローン調整','自動回収 +15%',2,['a1']],['a3','a','ドローン拡張','自動回収機の上限 +5',2,['a2']],['a4','a','夜間シフト','おるすばん上限 12時間 → 24時間',2,['a3']],['a5','a','自動化の極み','自動回収 +30%',3,['a4']],['a6','a','ドローン増産','自動回収機の上限 +5',3,['a5']],['a7','a','ミオの号令','全収量 +30%・自動回収 +30%',6,['a6']]];
const SKM=Object.fromEntries(SKD.map(s=>[s[0],s]));
const sk=id=>S.sk.includes(id);
const spEarned=()=>(S.stars>=10?Math.floor(Math.log10(S.stars)):0)+Math.floor(S.q.n/3)+S.disc.length+Math.min(S.nv,10);
const spSpent=()=>S.sk.reduce((a,id)=>a+(SKM[id]?SKM[id][4]:0),0);
const spLeft=()=>spEarned()-spSpent();
const ym=()=>(sk('c1')?1.1:1)*(sk('c4')?1.15:1)*(sk('c5')?1.2:1)*(sk('c7')?1.5:1)*(sk('a7')?1.3:1);
const cm=()=>(sk('e3')?.95:1)*(sk('e6')?.9:1);
const aum=()=>(1+(sk('a2')?.15:0)+(sk('a5')?.3:0)+(sk('a7')?.3:0));
const aucap=()=>AUCAP+(sk('a3')?5:0)+(sk('a6')?5:0);
let TM=1;
const gb=()=>1+(sk('x8')?.08:.05)*S.disc.length,mult=k=>Math.pow(PW_M,S.lv[k]),rate=k=>B[k]*mult(k)*gb()*ym()*TM,price=()=>Math.pow(PR_M,S.pr)*(sk('e1')?1.1:1)*(sk('e5')?1.25:1)*(sk('e7')?1.4:1);
const autoRate=()=>{let r=0;for(let k=1;k<7;k++)r+=S.au[k]*B[k]*AU_R*mult(k)*gb()*aum()*(sk('c1')?1.1:1)*(sk('c4')?1.15:1)*(sk('c5')?1.2:1)*(sk('c7')?1.5:1)*TM;return r};
const bagCap=()=>Math.max(40,rate(S.sel)/TM*(25+12*S.bg))*(sk('e2')?1.5:1);
const maxSpd=()=>(14+10*S.sp)*(1+(sk('x1')?.2:0)+(sk('x7')?.4:0));
const tsx=k=>{const t=TS[k];return{r:t.r*(1+(sk('c2')?.15:0)+.1*S.rg[k]),c:t.c<-1?t.c:Math.max(.2,t.c-(sk('c3')?.06:0)-.01*S.rg[k]),n:Math.max(1,t.n*(sk('c6')?.7:1))}};
'''
c=c[:i]+helpers+c[j:]
R("const k=S.sel,ts=TS[k];let inCone","const k=S.sel,ts=tsx(k);let inCone")
# bagcap uses rate/TM; fine. autos cap
# --- shop rewrite
i=c.index("function shop(){");j=c.index("function dock()")
newshop=r'''let ptab=0,stab=0;
function shop(){const el=$('shl');$('shtabs').innerHTML=['ショップ','スキル'+(spLeft()>0?' ●':''),'マルチ'].map((t,i)=>`<button type="button" class="${ptab===i?'on':''}" data-p="${i}">${t}</button>`).join('');
 [...$('shtabs').children].forEach(b=>b.onclick=()=>{ptab=+b.dataset.p;shop()});
 if(ptab===0)return rShop(el);if(ptab===1)return rSkill(el);return rMp(el)}
function rShop(el){const L=[],add=(t,d,c,fn,dis,tab)=>L.push({t,d,c:c*cm(),fn,dis,tab});
 if(S.own<7)add('道具: '+TN[S.own],TD[S.own]+(S.own>1?'（操作が変わります）':''),TOOLC[S.own],()=>{S.own++;S.sel=S.own-1;chime();radio(TL[S.own-1]);msg(TN[S.sel]+' を手に入れた')},0,0);
 for(let k=1;k<S.own;k++){add(`${TN[k]} 強化 Lv${S.lv[k]}/${LVC}`,`集める量 ×${PW_M}（現在 毎秒 ${fmtJ(rate(k))}）`,PWB[k]*Math.pow(PW_G,S.lv[k]),()=>S.lv[k]++,S.lv[k]>=LVC,0);
  add(`${TN[k]} 射程拡張 Lv${S.rg[k]}/6`,'射程と吸引の広さ +10%',PWB[k]*2.5*Math.pow(2.1,S.rg[k]),()=>S.rg[k]++,S.rg[k]>=6,0);
  add(`自動回収機: ${TN[k]} ×${S.au[k]}/${aucap()}`,`手を離しても毎秒 ${fmtJ(B[k]*AU_R*mult(k)*gb()*aum()*ym())} 個ずつ集める`,AUC[k+1]*Math.pow(AU_G,S.au[k]),()=>S.au[k]++,S.au[k]>=aucap(),1)}
 if(S.own<2)L.push({t:'（道具を買うと、強化や自動回収機が並びます）',d:'',c:0,dis:1,tab:1});
 add(`買取価格 Lv${S.pr}/${PRCAP}`,`星1つの値段 ×${PR_M}（いま ${price().toFixed(2)}）`,PRC0*Math.pow(PR_G,S.pr),()=>S.pr++,S.pr>=PRCAP,2);
 add(`貨物室 Lv${S.bg}/10`,'ためておける量が増える',200*F[2]*Math.pow(2.2,S.bg),()=>S.bg++,S.bg>=10,2);
 add(`推進器 Lv${S.sp}/8`,'飛ぶのが速くなる',400*Math.pow(3,S.sp),()=>S.sp++,S.sp>=8,2);
 add(`幸運 Lv${S.lk}/6`,'超新星・彗星の報酬 +25%／Lv',600*F[2]*Math.pow(3,S.lk),()=>S.lk++,S.lk>=6,2);
 el.innerHTML='<div class="tb">'+['道具・強化','自動回収','その他'].map((t,i)=>`<button type="button" class="${stab===i?'on':''}" data-s="${i}">${t}</button>`).join('')+'</div>';
 [...el.querySelectorAll('.tb button')].forEach(b=>b.onclick=()=>{stab=+b.dataset.s;shop()});
 $('shcr').textContent='クレジット '+fmtJ(S.cr);
 L.filter(i=>i.tab===stab).forEach(i=>{const d=document.createElement('div');d.className='it';d.innerHTML=`<span>${i.t}<small>${i.d}</small></span>`;const b=document.createElement('button');b.type='button';if(i.c||!i.dis){b.textContent=i.dis?'MAX':fmtJ(i.c);b.disabled=i.dis||S.cr<i.c;b.onclick=()=>{if(S.cr<i.c)return;S.cr-=i.c;i.fn();tone(880,.15,.1,'triangle');save();shop();top()};d.append(b)}el.append(d)})}
function rSkill(el){const left=spLeft();$('shcr').innerHTML=`スキルポイント <b style="font-size:1.1rem">${left}</b>　<small>（獲得${spEarned()}：星の桁・任務3回ごと・天体発見・超新星）</small>`;el.innerHTML='';
 BR.forEach(([b,nm,col])=>{const h=document.createElement('div');h.style.cssText=`margin:12px 0 2px;font-weight:900;color:${col};font-size:.85rem`;h.textContent='◆ '+nm+'ツリー';el.append(h);
  const dep=id=>SKM[id][5].length?1+dep(SKM[id][5][0]):0;
  SKD.filter(s=>s[1]===b).forEach(s=>{const own=sk(s[0]),ok=s[5].every(sk),d=document.createElement('div');d.className='it';d.style.cssText=`margin-left:${dep(s[0])*14}px;border-color:${own?col:'#ffffff22'};opacity:${own||ok?1:.45};${own?'background:'+col+'22':''}`;
   d.innerHTML=`<span>${dep(s[0])?'└ ':''}${s[2]}<small>${s[3]}${!ok?'　要:'+s[5].map(r=>SKM[r][2]).join('・'):''}</small></span>`;const bt=document.createElement('button');bt.type='button';bt.style.minWidth='78px';bt.textContent=own?'習得':'SP '+s[4];bt.disabled=own||!ok||left<s[4];bt.onclick=()=>{S.sk.push(s[0]);chime([660,880,1175]);msg('「'+s[2]+'」を習得');save();shop();top()};d.append(bt);el.append(d)})})}
'''
c=c[:i]+newshop+c[j:]
R("$('shopb').onclick=()=>{au();dock();shop();$('shop').classList.add('on')};","$('shopb').onclick=()=>{au();dock();ptab=0;shop();$('shop').classList.add('on')};$('skb').onclick=()=>{au();ptab=1;shop();$('shop').classList.add('on')};$('mpb').onclick=()=>{au();ptab=2;shop();$('shop').classList.add('on')};")
# --- events tweaks
R("if(!got&&d<48){","if(!got&&d<48*(sk('x2')?1.6:1)){")
R("if(got&&d<180)hotMul=2}","if(got&&d<(sk('x3')?300:180))hotMul=sk('x6')?3:2}")
R("hotMul=1;\n","hotMul=1;\n")
R("bonus(nova.p.x,nova.p.y,nova.p.z,0,30);qev('nova');","bonus(nova.p.x,nova.p.y,nova.p.z,0,30*(1+.25*S.lk));S.nv++;qev('nova');")
R("v3.dot(v4)/d>.985&&d<170){bonus(com.p.x,com.p.y,com.p.z,0,12);","v3.dot(v4)/d>(sk('x5')?.97:.985)&&d<170){bonus(com.p.x,com.p.y,com.p.z,0,12*(1+.25*S.lk)*(sk('x5')?1.5:1));")
R("novaT=50+rnd()*50}","novaT=(50+rnd()*50)*(sk('x4')?.65:1)}")
R("const s=Math.min(12*3600,(Date.now()-S.off)/1000)*.5;","const s=Math.min((sk('a4')?24:12)*3600,(Date.now()-S.off)/1000)*(sk('a1')?.75:.5);")
R("if(S.bag>0&&mom.position.distanceTo(cam.position)<60){dock()}","if(S.bag>0&&(mom.position.distanceTo(cam.position)<60||(sk('e4')&&S.bag>=bagCap()*.9))){dock()}")
R("S.disc.length>=12","S.disc.length>=12")
open('core.js','w',encoding='utf-8').write(c)
