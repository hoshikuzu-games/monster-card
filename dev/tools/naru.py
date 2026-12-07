import base64,io,re,sys
from PIL import Image
root=sys.argv[1]; p=root+'/index.html'; s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
def b64(im,n):
    im.save(n,quality=86); return base64.b64encode(open(n,'rb').read()).decode()
k=Image.open(sys.argv[2]).convert('RGB'); assert k.size==(640,1136)
kb=b64(k.crop((0,176,640,1136)).resize((480,720),Image.LANCZOS),'kudo2.jpg')
s,n=re.subn(r'("83": "data:image/jpeg;base64,)[^"]+',lambda m:m[1]+kb,s); assert n==1
im=Image.open(sys.argv[3]).convert('RGB'); print(im.size)
w=int(max(im.width*1.08,im.height*1.08*2/3)); h=int(w*1.5)
c=Image.new('RGB',(w,h),im.getpixel((3,3))); c.paste(im,((w-im.width)//2,(h-im.height)//2))
nb=b64(c.resize((480,720),Image.LANCZOS),'naruto.jpg')
assert '"85":' not in s and "'85'" not in s
rep("['びくり','84','R',78],","['びくり','84','R',78],\n['なるとダンス','85','LR',102],")
rep("const FRIEND={","const FRIEND={'85':{rank:'LR',followers:7060},")
rep('const IMG={','const IMG={"85": "data:image/jpeg;base64,'+nb+'", ')
rep("const SQUARE=['","const SQUARE=['85','")
open(p,'w',encoding='utf-8').write(s)
h=root+'/HANDOFF.md'; t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- くどしん（擬人）の絵(IMG83)をユーザー提供のアップの絵に差し替え\n- 友達追加: なるとダンス index84 img'85' LR(FRIEND.rank) 力102(友達の通常式。擬人の120を超えない) followers7060 リンクなし。絵はユーザー提供(いらすとや風の人物＋なるとの合成、SQUARE)。C全体は85種(通常84＋シークレット1)\n- ゆーでぃの絵として性的な描写のあるイラストが送られたが不採用(人影のまま)\n\n## 別チャットへの引き継ぎ").replace('カード83種＋シークレット1種','カード84種＋シークレット1種')
open(h,'w',encoding='utf-8').write(t)
r=root+'/README.md'; t=open(r,encoding='utf-8').read().replace('全84種（シークレット1種を含む）','全85種（シークレット1種を含む）'); open(r,'w',encoding='utf-8').write(t)
