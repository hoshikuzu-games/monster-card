p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
# CSS: 古いキラ表現を差し替える
a=s.index('.kfx{position:absolute;inset:0;z-index:3;');z=s.index('.tkira.kk{background:',a)
star="url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Cpath fill='%23fff' d='M10 0C11 7 13 9 20 10C13 11 11 13 10 20C9 13 7 11 0 10C7 9 9 7 10 0Z'/%3E%3C/svg%3E\")"
css=""".c:has(>.kfx){position:relative}.kfx{position:absolute;inset:0;z-index:3;pointer-events:none;border-radius:inherit;overflow:hidden;font-style:normal}
.c.kt1,.kt1{background:radial-gradient(circle at 50% 34%,#fffbe0 0,#ffd95a 24%,transparent 52%),linear-gradient(150deg,#ffe98a,#c98d12 38%,#6e4304 68%,#d9a32a)!important;border:4px solid #ffd23d!important;box-shadow:0 0 0 2.5px #fff8d0,0 0 14px 3px #ffc61a!important}
.c.kt2,.kt2{background:repeating-conic-gradient(from 0deg at 50% 36%,#ffffffa6 0 7deg,transparent 7deg 20deg) padding-box,linear-gradient(160deg,#ff5fa2,#ffb13b 22%,#ffee55 38%,#4ee89a 55%,#3cc4ff 72%,#8f6bff 88%,#ff5fd2) padding-box,conic-gradient(#ff2d55,#ff9f0a,#ffe600,#30e070,#20c8ff,#6a5cff,#ff3bd0,#ff2d55) border-box!important;border:6px solid transparent!important;box-shadow:0 0 0 2.5px #fff,0 0 12px 4px #ff6ad5,0 0 24px 7px #4ad8ff!important}
:is(.kt1,.kt2) .nm,:is(.kt1,.kt2) .pw{background:#120a24d9;border-radius:6px;margin:2px 2px 0;position:relative;z-index:4;color:#fff}:is(.kt1,.kt2) .pw{color:#ffe9a0}
.c:is(.kt1,.kt2)>b{display:inline-block;position:relative;z-index:4;padding:0 7px;border-radius:99px;background:#120a24d9}
.kfx.k1{background:linear-gradient(115deg,transparent 32%,#fff3 42%,#fffd 48%,#fff3 54%,transparent 64%);background-size:260% 260%;animation:kshine 2.2s linear infinite}
.kfx.k2{box-shadow:inset 0 0 0 2px #fff}.kfx.k2::after{content:'';position:absolute;inset:0;background:repeating-linear-gradient(115deg,transparent 0 10%,#fff8 13%,transparent 16% 28%);background-size:240% 240%;mix-blend-mode:overlay;animation:kshine 1.7s linear infinite}
.kfx u{position:absolute;z-index:1;width:15px;height:15px;margin:-7.5px;background:STAR center/contain no-repeat;filter:drop-shadow(0 0 3px #ffd23d);animation:kktw 1.6s ease-in-out infinite;scale:var(--z)}.kfx.k2 u{width:20px;height:20px;margin:-10px;filter:drop-shadow(0 0 3px #ff4fd0) drop-shadow(0 0 5px #35d6ff)}
.kfx em{position:absolute;z-index:2;top:9px;right:-27px;width:92px;transform:rotate(38deg);padding:1px 0;text-align:center;font-style:normal;font-weight:900;font-size:.55rem;line-height:1.5;box-shadow:0 2px 5px #0009;border-block:1.5px solid #fff}
.kfx.k1 em{background:linear-gradient(90deg,#b97b00,#ffe25a,#b97b00);color:#3a1d00}.kfx.k2 em{background:linear-gradient(90deg,#ff2d7a,#ff9f0a,#18b866,#168cff,#8a3cff);color:#fff;text-shadow:0 1px 2px #000}
:is(#big,.d3front) .kfx em{top:24px;right:-48px;width:175px;font-size:1rem}:is(#big,.d3front) .kfx u{width:28px;height:28px;margin:-14px}
@keyframes kktw{0%,100%{opacity:.15;transform:scale(.4) rotate(0)}50%{opacity:1;transform:scale(1.1) rotate(25deg)}}
"""
s=s[:a]+css.replace('STAR',star)+s[z:]
rep("html.lite .kfx,html.lite .kfx::before,html.lite .kfx::after,html.lite .kfx u{animation:none}","") if "html.lite .kfx,html.lite .kfx::before,html.lite .kfx::after,html.lite .kfx u{animation:none}" in s else None
a=s.index('.c.kshine{position:relative}');z=s.index('@keyframes kshine',a);z2=s.index('\n',z)
s=s[:a]+"@keyframes kshine{from{background-position:120% 0}to{background-position:-120% 0}}html.lite .kfx,html.lite .kfx::after,html.lite .kfx u{animation:none}html.lite .kfx u:nth-of-type(2n){display:none}"+s[z2:]
# 付け方
a=s.index('function kiraSkin(d,t){');z=s.index('function gachaOpen(){')
s=s[:a]+"""function kiraSkin(d,t){const face=d.querySelector('.d3front')||d;face.classList.toggle('kt1',t===1);face.classList.toggle('kt2',t===2);d.querySelectorAll('.kfx').forEach(e=>e.remove());if(!t)return;
 const v=document.createElement('var');v.className='kfx k'+t;v.innerHTML=Array.from({length:t===2?13:5},(_,n)=>`<u style="left:${(n*61.8+7)%88+6}%;top:${(n*37.3+18)%70+8}%;animation-delay:${-(n*.31)%1.6}s;--z:${.55+(n%4)*.22}"></u>`).join('')+`<em>${t===2?'キラキラ':'キラ'}</em>`;face.append(v)}
"""+s[z:]
rep("d.className='c'+(stats.kira?.[i]?' kshine':'');","d.className='c';")
rep("if(stats.kira2?.[i])kiraSkin(d,2);return d}","const kt=kiraTier(i);if(kt)kiraSkin(d,kt);return d}")
rep(";const t=left[i]?.shift()||0;kiraSkin(d,t);if(t)d.insertAdjacentHTML('beforeend',`<em class=\"rkira\">${t===2?'🌈':'✨'}</em>`)})}",";kiraSkin(d,left[i]?.shift()||0)})}")
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- キラ/キラキラの見た目を刷新(kiraSkin: .kt1=金の地と枠, .kt2=虹の放射の地と虹枠, 斜め帯の札, 曲線の4点星)。.kshine/.rkira は廃止\n\n## 別チャットへの引き継ぎ",1);open(h,'w',encoding='utf-8').write(t)
