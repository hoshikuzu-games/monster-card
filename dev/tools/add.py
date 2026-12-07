import base64,io,sys
from PIL import Image
p=sys.argv[1]+'/index.html'; s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
im=Image.open(sys.argv[2]).convert('RGB').crop((0,176,640,1136)).resize((480,720),Image.LANCZOS)
im.save('kudo.jpg',quality=86); b=base64.b64encode(open('kudo.jpg','rb').read()).decode()
assert '"83":' not in s and "'83'" not in s
rep("['ゆーでぃ','82','SECRET',110],","['ゆーでぃ','82','SECRET',110],\n['くどしん（擬人）','83','UR',99],")
rep("const FRIEND={","const FRIEND={'83':{followers:4470,x:'kudsin_1919'},")
rep('const IMG={','const IMG={"83": "data:image/jpeg;base64,'+b+'", ')
open(p,'w',encoding='utf-8').write(s)
h=sys.argv[1]+'/HANDOFF.md'; t=open(h,encoding='utf-8').read()
a='## 別チャットへの引き継ぎ'
t=t.replace(a,"- くどしん（擬人）追加: index82 img'83' UR 力99 followers4470 x:kudsin_1919。絵はユーザー提供(640x1136を上176px切って480x720)。妖怪ウォッチのジバニャンの擬人化イラストに見える→描いた人の許可と権利(レベルファイブ。二次創作ガイドラインは未確認)の確認を案内済み。C全体は83種(通常82＋シークレット1)\n\n"+a)
t=t.replace('カード81種＋シークレット1種、実績217個','カード82種＋シークレット1種')
open(h,'w',encoding='utf-8').write(t)
