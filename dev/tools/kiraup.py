p='/home/claude/tools/pre_fps.html';s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a))
    s=s.replace(a,b)
rep(" fire:{n:'炎アップパック',"," kiraup:{n:'キラアップパック',i:'✨',cost:30,d:'キラが出やすい（✨キラ60%・🌈キラキラ15%）。レア度の確率はほしくずパックと同じ'},\n kkiraup:{n:'キラキラアップパック',i:'🌈',cost:60,d:'キラキラが出やすい（✨キラ30%・🌈キラキラ45%）。レア度の確率はほしくずパックと同じ'},\n fire:{n:'炎アップパック',")
rep("KIRA={n:[1/3,1/7],p:[1/2,1/5]},","KIRA={n:[1/3,1/7],p:[1/2,1/5],kiraup:[.6,.15],kkiraup:[.3,.45]},")
rep("function kiraRoll(prem,up){const [a,b]=KIRA[prem?'p':'n'].map(v=>up?v*1.4:v),x=Math.random();return x<b?2:x<a+b?1:0}",
    "function kiraRoll(key,up){const [a,b]=KIRA[key==='premium'?'p':KIRA[key]?key:'n'].map(v=>up?v*1.4:v),x=Math.random();return x<b?2:x<a+b?1:0}")
rep("const t=kiraRoll(prem,kup);","const t=kiraRoll(key,kup);")
rep("packRates('premium').find(a=>a[0]===r)[1],KIRA.p)",
    "packRates('premium').find(a=>a[0]===r)[1],KIRA.p)\n  +['kiraup','kkiraup'].map(k=>kiraTable('✨キラ・🌈キラキラの確率（'+PACKS[k].n+'）',r=>R[r][1],KIRA[k])).join('')")
rep(".pchip.premium{",".pchip.kiraup{background:linear-gradient(150deg,#6a5200,#2a1c4a)}.pchip.kkiraup{background:linear-gradient(150deg,#7a2a5a,#5a5a1a 35%,#1a6a5a 65%,#2a3a8a)}.pchip.premium{")
open(p,'w').write(s)
