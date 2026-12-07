p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# 確率: 1/3でキラ、1/7でキラキラ（プレミアムは少し高め）
rep("CEIL_A=80,CEIL_B=300,KIRA=48,KIRA_P=24,","CEIL_A=80,CEIL_B=300,KIRA={n:[1/3,1/7],p:[1/2,1/5]},/* [キラ, キラキラ] */")
rep(" let bonus=0;kiraAt=got.map(i=>{if(Math.random()*(prem?KIRA_P:KIRA)>=1)return false;const k={...stats.kira};if(!k[i])bonus+=100;k[i]=(k[i]||0)+1;stats.kira=k;count('kira');return true});",
""" let bonus=0;kiraAt=got.map(i=>{const t=kiraRoll(prem);if(!t)return 0;const k={...stats.kira};if(!k[i])bonus+=100;k[i]=(k[i]||0)+1;stats.kira=k;if(t===2)stats.kira2={...stats.kira2,[i]:(stats.kira2?.[i]||0)+1};count('kira');return t});""")
rep("let kiraAt=[],newIds=new Set,openNote='';","""let kiraAt=[],newIds=new Set,openNote='';
// 0=ふつう 1=キラ 2=キラキラ
function kiraRoll(prem){const [a,b]=KIRA[prem?'p':'n'],x=Math.random();return x<b?2:x<a+b?1:0}
// そのカードの見た目をキラの段階に合わせる（立体カードは表の面に重ねる）
function kiraSkin(d,t){const face=d.querySelector('.d3front')||d;if(d.classList.contains('c'))d.classList.toggle('kshine',t>0);d.querySelectorAll('.kfx').forEach(e=>e.remove());if(!t||(t===1&&face===d))return;
 const v=document.createElement('var');v.className='kfx k'+t;if(t===2)v.innerHTML=Array.from({length:16},(_,n)=>`<u style="left:${(n*61.8+7)%94+3}%;top:${(n*37.3+11)%94+3}%;animation-delay:${-(n*.23)%1.6}s;--z:${.6+(n%4)*.28}"></u>`).join('');face.append(v)}""")
# 図鑑などは持っている中で一番いい段階で表示
rep("""<span class="nm">${n}</span><span class="pw">力${cpow(i)}　×${own[i]||1}</span>`;return d}""","""<span class="nm">${n}</span><span class="pw">力${cpow(i)}　×${own[i]||1}</span>`;if(stats.kira2?.[i])kiraSkin(d,2);return d}""")
# 引いた時の札
rep("if(kiraAt[k])tags.push('<b class=\"tkira\">✨キラ！</b>');if(!tags.length)return;",
    "if(kiraAt[k])tags.push(kiraAt[k]===2?'<b class=\"tkira kk\">🌈キラキラ！！</b>':'<b class=\"tkira\">✨キラ！</b>');if(!tags.length)return;")
rep("const t=el('div','rtags',tags.join(''));$('show').append(t);if(kiraAt[k]){se('kira',1.1);const q=t.getBoundingClientRect();bits(q.left+q.width/2,q.top,70,420)}};",
    "const t=el('div','rtags',tags.join(''));$('show').append(t);const c=$('show').querySelector('#big,.lrhold');if(c)kiraSkin(c,kiraAt[k]||0);if(kiraAt[k]){const two=kiraAt[k]===2;se('kira',1.1);if(two){setTimeout(()=>se('kira',1.3),260);flash('#ffffff',.3,420)}const q=t.getBoundingClientRect();bits(q.left+q.width/2,q.top,two?150:70,two?600:420)}};")
# 結果一覧は、引いた1枚ごとの段階
rep("if(got.some((j,k)=>j===i&&kiraAt[k]))d.insertAdjacentHTML('beforeend','<em class=\"rkira\">✨</em>')})}",
    "const t=left[i]?.shift()||0;kiraSkin(d,t);if(t)d.insertAdjacentHTML('beforeend',`<em class=\"rkira\">${t===2?'🌈':'✨'}</em>`)})}")
rep("function resultMarks(){","function resultMarks(){const left={};got.forEach((i,k)=>(left[i]||=[]).push(kiraAt[k]||0));for(const a of Object.values(left))a.sort((x,y)=>y-x);")
# 説明
rep("キラは1枚ごとに${KIRA}分の1（プレミアムは${KIRA_P}分の1）。","どのカードも、引いたうち3分の1がキラ、7分の1がキラキラ（プレミアムは2分の1と5分の1）。レア度の確率は変わりません。")
rep("引いたカードは${KIRA}分の1（プレミアムは${KIRA_P}分の1）でキラに。図鑑で光ります。初めてのキラは100pt。","引いたカードは3分の1でキラ、7分の1でキラキラに（プレミアムは2分の1と5分の1）。図鑑で光ります。カードごとの初めてのキラ・キラキラで100pt。")
rep(".c.kshine{position:relative}",""".kfx{position:absolute;inset:0;z-index:3;pointer-events:none;border-radius:inherit;overflow:hidden;font-style:normal}.kfx.k1{background:linear-gradient(115deg,transparent 25%,#ff8ad866 38%,#fff9 44%,#8affef66 52%,transparent 65%);background-size:260% 260%;mix-blend-mode:screen;animation:kshine 2.4s linear infinite}
.kfx.k2{box-shadow:inset 0 0 0 3px #fff9,inset 0 0 22px 6px #ffb8f088}.kfx.k2::before{content:'';position:absolute;inset:-40%;background:conic-gradient(from 0deg,#ff2d7a,#ffb02e,#fff35a,#3dff9a,#2ed2ff,#8a5cff,#ff2d7a);mix-blend-mode:screen;opacity:.2;animation:kkspin 5s linear infinite}
.kfx.k2::after{content:'';position:absolute;inset:0;background:repeating-linear-gradient(115deg,transparent 0 9%,#ff8ad855 12%,#fffa 14%,#8affef55 16%,transparent 20% 27%);background-size:240% 240%;mix-blend-mode:screen;animation:kshine 1.7s linear infinite}
.kfx u{position:absolute;z-index:1;width:5px;height:5px;margin:-2.5px;border-radius:50%;background:#fff;box-shadow:0 0 7px 3px #fff9,0 0 16px 6px #ff9ae866;animation:kktw 1.6s ease-in-out infinite;scale:var(--z)}
@keyframes kkspin{to{rotate:360deg}}@keyframes kktw{0%,100%{opacity:0;transform:scale(.3)}50%{opacity:1;transform:scale(1)}}
.tkira.kk{background:linear-gradient(90deg,#ff5a8a,#ffd23a,#6affb0,#5ac8ff,#c88aff);color:#fff;text-shadow:0 1px 3px #000a}
html.lite .kfx,html.lite .kfx::before,html.lite .kfx::after,html.lite .kfx u{animation:none}html.lite .kfx u:nth-child(2n){display:none}
.c.kshine{position:relative}""")
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- ユーザー指定: キラ=元の確率の1/3、キラキラ=元の確率の1/7(条件付き確率と解釈。KIRA={n:[1/3,1/7],p:[1/2,1/5]}、プレミアム値は仮)。stats.kira(キラ以上)/stats.kira2(キラキラ)、kiraAt=0/1/2、kiraSkin()。初回ボーナス100ptはそのまま(確率が上がりptが増える点はユーザーに確認中)\n\n## 別チャットへの引き継ぎ",1)
open(h,'w',encoding='utf-8').write(t)
h='/home/claude/hoshi/README.md';t=open(h,encoding='utf-8').read().rstrip('\n')+"\nカードは引くたびに3分の1でキラ、7分の1でキラキラになります。\n";open(h,'w',encoding='utf-8').write(t)
