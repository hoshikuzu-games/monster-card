import base64,io
from PIL import Image,ImageFilter,ImageOps
U='/mnt/user-data/uploads/'
def pad(im,fill=None,W=480,H=720):
    sq=im.resize((W,W),Image.LANCZOS)
    if fill is None:
        bg=im.resize((H,H),Image.LANCZOS).crop(((H-W)//2,0,(H-W)//2+W,H)).filter(ImageFilter.GaussianBlur(22)).point(lambda v:int(v*.8))
        m=Image.new('L',(W,W),255)
        for y in range(24):
            for x in range(W): m.putpixel((x,y),int(255*y/24)); m.putpixel((x,W-1-y),int(255*y/24))
    else: bg=Image.new('RGB',(W,H),fill);m=None
    bg.paste(sq,(0,(H-W)//2),m);return bg
a=Image.open(U+'a695117b-image.jpg').convert('RGB');b=Image.open(U+'4136d627-image.jpg').convert('RGB')
x0,y0,x1,y1=ImageOps.invert(b.convert('L')).point(lambda v:255 if v>20 else 0).getbbox();side=int((x1-x0)*1.08);cx,cy=(x0+x1)//2,(y0+y1)//2
c=Image.new('RGB',(side,side),(255,255,255));c.paste(b.crop((x0,y0,x1,y1)),(side//2-(cx-x0),side//2-(cy-y0)))
art={'94':pad(a),'95':pad(c,(255,255,255))}
p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(x,y):
    global s
    assert s.count(x)==1,(x,s.count(x)); s=s.replace(x,y)
rep("['ゆっすぃ','93','SR',87],\n];","['ゆっすぃ','93','SR',87],\n['はげちゃびん','94','XR',103],\n['ぷくぷく','95','R',55],\n];")
rep("const FRIEND={","const FRIEND={'94':{followers:7558,x:'ha9___tt0'},'95':{followers:167,x:'pukupukutakox'},")
rep("const SQUARE=[","const SQUARE=['95','94',")
js=''
for k,im in art.items():
    im.save(f'art{k}.png');o=io.BytesIO();im.save(o,'JPEG',quality=85,optimize=True,progressive=True);js+=f"\nIMG['{k}']='data:image/jpeg;base64,"+base64.b64encode(o.getvalue()).decode()+"';"
i=s.index("\nIMG['62']=");s=s[:i]+js+s[i:]
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- 友達カード追加: はげちゃびん(index94, XR103, 7558, x=ha9___tt0。画像が公式キャラ絵でないかはユーザー確認待ち)、ぷくぷく(index95, R55, 167, x=pukupukutakox)\n\n## 別チャットへの引き継ぎ",1);open(h,'w',encoding='utf-8').write(t)
