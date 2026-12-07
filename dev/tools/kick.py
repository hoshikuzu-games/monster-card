import sys
p=sys.argv[1]+'/index.html'; s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep("const disguise=r=>r==='XR'||r==='SECRET'?'N':r;","const disguise=r=>r==='XR'?'N':r==='SECRET'?'R':r;")
rep("if(r==='XR'||r==='SECRET')return xrEntrance(d);","if(r==='XR')return xrEntrance(d);")
# 開封中はRのふり
rep("const i=got[at++],d=card(i),r=C[i][2],","const k0=at++,i=C[got[k0]][2]==='SECRET'?secretFake():got[k0],d=card(i),r=C[i][2],")
rep("if(at>=got.length){state='done';guardNew();","if(at>=got.length&&!stats.skip&&got.includes(SECRET))return secretResult();\n if(at>=got.length){state='done';guardNew();")
rep("function next(){clearUr();","""// ── シークレット: Rのふり → 結果画面で後ろから飛んできてRを蹴り飛ばし、その場に鎮座する ──
let fakeR=null;
function secretFake(){if(fakeR!=null&&!got.includes(fakeR))return fakeR;const q=C.map((c,i)=>i).filter(i=>C[i][2]==='R'&&!FRIEND[C[i][1]]&&!got.includes(i));return fakeR=q[rnd(q.length)]}
async function secretResult(){state='done';unlockView();scrollTo(0,0);
 const block=el('div','kickblock');document.documentElement.append(block);// 演出中は他を押せない
 const list=$('new'),fi=secretFake(),rank=i=>DESC.indexOf(disguise(C[i][2])),shown=got.slice().sort((a,b)=>rank(a)-rank(b)||(a===SECRET?-1:b===SECRET?1:cpow(b)-cpow(a)));
 try{$('show').hidden=true;$('result').hidden=$('again').hidden=false;list.replaceChildren(...shown.map(i=>card(i===SECRET?fi:i)));list.classList.toggle('single',got.length===1);
  // 蹴るまではptもRの分で表示する
  $('msg').textContent='開封完了！ +'+(lastGain-got.filter(i=>i===SECRET).length*(PT.SECRET-PT.R))+'pt'+openNote;dealResults();resultMarks();
  await wait(1700);
  const fake=list.children[shown.indexOf(SECRET)],real=card(SECRET);
  fake.scrollIntoView({block:'center'});await wait(150);
  const box={l:fake.offsetLeft,t:fake.offsetTop,w:fake.offsetWidth,h:fake.offsetHeight};
  list.style.position='relative';fake.getAnimations().forEach(a=>a.cancel());fake.replaceWith(real);list.append(fake);
  const b0=real.offsetLeft,b1=real.offsetTop;box.l=b0;box.t=b1;
  Object.assign(fake.style,{position:'absolute',left:box.l+'px',top:box.t+'px',width:box.w+'px',height:box.h+'px',margin:'0',zIndex:5,boxSizing:'border-box'});
  Object.assign(real.style,{position:'relative',zIndex:1,opacity:0});
  // 後ろの奥から現れて、上へ回り込み、飛び蹴り
  se('swish',2);real.style.opacity=1;
  await real.animate([{transform:'perspective(700px) translate3d(0,10px,-1500px) rotate(0deg)',opacity:0,zIndex:1},
   {transform:'perspective(700px) translate3d(30px,-40px,-600px) rotate(15deg)',opacity:1,zIndex:1,offset:.3},
   {transform:'perspective(700px) translate3d(120px,-190px,0) rotate(35deg)',zIndex:8,offset:.68},
   {transform:'perspective(700px) translate3d(135px,-205px,60px) rotate(45deg)',zIndex:8,offset:.8},
   {transform:'perspective(700px) translate3d(24px,-26px,90px) rotate(-38deg)',zIndex:8}],{duration:1050,easing:'ease-in',fill:'forwards'}).finished;
  const q=list.getBoundingClientRect(),x=q.left+box.l+box.w/2,y=q.top+box.t+box.h/2;
  se('shatter',1.5);flash('#fff',.85,320);shake(34);ring(x,y,'#fff');bits(x,y,150,620);try{navigator.vibrate?.([90,40,150])}catch{}
  const word=el('div','kickword','ドカッ！！');word.style.top=Math.max(90,y-box.h*.55)+'px';block.append(word);
  fake.animate([{transform:'none',opacity:1},{transform:'perspective(700px) translate3d(-46px,-30px,60px) rotate(-60deg)',opacity:1,offset:.12},{transform:'perspective(700px) translate3d(-125vw,-62vh,260px) rotate(-980deg)',opacity:1}],{duration:850,easing:'cubic-bezier(.25,.6,.6,1)',fill:'forwards'}).onfinish=()=>fake.remove();
  await wait(260);
  // 跳ね上がって、どっしり着地
  const land=real.animate([{transform:'perspective(700px) translate3d(24px,-26px,90px) rotate(-38deg)'},{transform:'perspective(700px) translate3d(0,-150px,120px) rotate(360deg) scale(1.08)',offset:.55},{transform:'perspective(700px) translate3d(0,-165px,130px) rotate(360deg) scale(1.1)',offset:.68},{transform:'perspective(700px) translate3d(0,8px,0) rotate(360deg) scale(1.14,.86)',offset:.86},{transform:'perspective(700px) translate3d(0,-6px,0) rotate(360deg) scale(.97,1.04)',offset:.93},{transform:'perspective(700px) rotate(360deg)'}],{duration:1150,easing:'ease-in-out'});
  real.getAnimations().forEach(a=>{if(a!==land)a.cancel()});
  await wait(960);
  boom();reveal('UR');shake(26);flash(R.SECRET[0],.5,600);const z=real.getBoundingClientRect(),cx=z.left+z.width/2;
  ring(cx,z.bottom-12,R.SECRET[0]);setTimeout(()=>ring(cx,z.top+z.height/2,'#fff'),170);bits(cx,z.bottom-20,200,560);
  real.classList.add('enthroned');await wait(1200);
 }finally{
  if(list.isConnected){list.querySelectorAll('.c[style*="absolute"]').forEach(e=>e.remove());
   if(!list.querySelector('.c[data-i="'+SECRET+'"]'))list.replaceChildren(...sortedGot().map(card));
   $('msg').textContent='開封完了！ +'+lastGain+'pt'+openNote;const m=list.querySelector('.c[data-i="'+SECRET+'"]');if(m&&newIds.has(SECRET)&&!m.querySelector('.rnew'))m.insertAdjacentHTML('beforeend','<em class="rnew">NEW</em>')}
  block.remove();guardNew();book();showBest();giftFlush()}}
function next(){clearUr();""")
x=".c[data-r=SECRET],.d3[data-r=SECRET]{"
rep(x,""".kickblock{position:fixed;inset:0;z-index:100000;pointer-events:auto}
.kickword{position:absolute;left:0;right:0;text-align:center;font-size:2.8rem;font-weight:900;color:#fff;text-shadow:0 0 10px #3dffd0,3px 3px 0 #04483c;pointer-events:none;animation:kickword .8s ease-out forwards}
@keyframes kickword{0%{transform:scale(2.4) rotate(-14deg);opacity:0}18%{transform:scale(1) rotate(-8deg);opacity:1}75%{opacity:1}100%{transform:scale(1.1) rotate(-8deg);opacity:0}}
#new .c.enthroned{overflow:visible}
#new .c.enthroned::before{content:"👑";position:absolute;left:50%;top:-30px;translate:-50% 0;font-size:2rem;z-index:3;animation:throne 1.8s ease-in-out infinite;pointer-events:none}
#new .c.enthroned{filter:drop-shadow(0 0 14px #3dffd0)}
@keyframes throne{50%{translate:-50% -6px}}
"""+x)
open(p,'w',encoding='utf-8').write(s)
