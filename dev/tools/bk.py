import sys
p=sys.argv[1]+'/index.html'; s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
assert "'84'" not in s and '"84":' not in s
rep("['くどしん（擬人）','83','LR',120],","['くどしん（擬人）','83','LR',120],\n['びくり','84','R',78],")
rep("const FRIEND={","const FRIEND={'84':{followers:448,x:'gontu_no'},")
open(p,'w',encoding='utf-8').write(s)
h=sys.argv[1]+'/HANDOFF.md'; t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- 友達追加: びくり index83 img'84'(未設定=人影、画像が来たら追加しSQUAREも確認) R 力78 followers448 x:gontu_no。C全体は84種(通常83＋シークレット1)\n\n## 別チャットへの引き継ぎ").replace('カード82種＋シークレット1種','カード83種＋シークレット1種')
open(h,'w',encoding='utf-8').write(t)
r=sys.argv[1]+'/README.md'; t=open(r,encoding='utf-8').read().replace('全83種（シークレット1種を含む）','全84種（シークレット1種を含む）'); open(r,'w',encoding='utf-8').write(t)
