p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep("const FRIEND_HARD=5,rateOf=i=>RATE[lv[i]||0]/(FRIEND[C[i][1]]?FRIEND_HARD:1);",
    "// キラ・キラキラを持っているカードは合成が難しい（持っている中で一番上の段階の倍率。★はカードごとに共通なので、どのページから合成しても同じ）\nconst FRIEND_HARD=5,KIRA_HARD=[1,.7,.5],kiraTier=i=>stats.kira2?.[i]?2:stats.kira?.[i]?1:0,rateOf=i=>+(RATE[lv[i]||0]/(FRIEND[C[i][1]]?FRIEND_HARD:1)*KIRA_HARD[kiraTier(i)]).toFixed(1);")
rep("${FRIEND[C[i][1]]?'（友達カードは低め）':''}（失敗すると","${FRIEND[C[i][1]]?'（友達カードは低め）':''}${kiraTier(i)?`（${kiraTier(i)===2?'キラキラ':'キラ'}持ちは×${KIRA_HARD[kiraTier(i)]}）`:''}（失敗すると")
rep("（友達カードは通常の1/${FRIEND_HARD}）","（友達カードは通常の1/${FRIEND_HARD}、キラ持ちは×${KIRA_HARD[1]}、キラキラ持ちは×${KIRA_HARD[2]}）")
rep(" $('table').innerHTML='<small><b>パックの種類と天井</b></small>'+table(",
""" const p4=x=>+x.toFixed(4)+'%',kiraTable=(title,rs,[a,b])=>`<small><b>${title}</b></small>`+table(['レア度','ふつう','✨キラ','🌈キラキラ'],[['全体の割合',p4((1-a-b)*100),p4(a*100),p4(b*100)],...keys.map(r=>[tag(r),p4(rs(r)*(1-a-b)),p4(rs(r)*a),p4(rs(r)*b)])]);
 $('table').innerHTML=kiraTable('✨キラ・🌈キラキラの確率（カード1枚ごと・ほしくず他）',r=>R[r][1],KIRA.n)+kiraTable('✨キラ・🌈キラキラの確率（プレミアムパック）',r=>packRates('premium').find(a=>a[0]===r)[1],KIRA.p)
  +table(['合成の成功率（持っているキラの段階）','倍率'],[['ふつうだけ','そのまま'],['✨キラを持っている','×'+KIRA_HARD[1]],['🌈キラキラを持っている','×'+KIRA_HARD[2]]])
  +'<small><b>パックの種類と天井</b></small>'+table(""")
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- ユーザー指定: 提供割合にキラ/キラキラの確率表。キラ・キラキラの合成成功率は下げる(KIRA_HARD=[1,.7,.5]は仮の値。持っている最高段階で適用)\n\n## 別チャットへの引き継ぎ",1)
open(h,'w',encoding='utf-8').write(t)
h='/home/claude/hoshi/README.md';t=open(h,encoding='utf-8').read().rstrip('\n')+"\nキラ持ちのカードは合成成功率が0.7倍、キラキラ持ちは0.5倍です。確率は提供割合に載っています。\n";open(h,'w',encoding='utf-8').write(t)
