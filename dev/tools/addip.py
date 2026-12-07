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
a=Image.open(U+'a9fa9700-image.jpg').convert('RGB')
w,h=a.size;side=min(w,h);x0=max(0,min(w-side,int(w*.5-side/2+w*.0)));a=a.crop((x0,0,x0+side,side))
p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(x,y):
    global s
    assert s.count(x)==1,(x,s.count(x)); s=s.replace(x,y)
rep("['ミーアキャット','96','N',94],\n];","['ミーアキャット','96','N',94],\n['いっぴの','97','SSR',89],\n['たろーくん','98','R',63],\n];")
rep("const FRIEND={","const FRIEND={'97':{followers:1200},'98':{followers:262,x:'kpxjr6enva36058'},")
rep("const SQUARE=[","const SQUARE=['97',")
im=pad(a);im.save('art97.png');o=io.BytesIO();im.save(o,'JPEG',quality=85,optimize=True,progressive=True)
i=s.index("\nIMG['62']=");s=s[:i]+"\nIMG['97']='data:image/jpeg;base64,"+base64.b64encode(o.getvalue()).decode()+"';"+s[i:]
open(p,'w',encoding='utf-8').write(s)
h='/home/claude/hoshi/HANDOFF.md';t=open(h,encoding='utf-8').read()
t=t.replace('## 別チャットへの引き継ぎ',"- 友達カード追加: いっぴの(index97, SSR89, 1200, リンクなし, 送られた写真)、たろーくん(index98, R63, 262, x=kpxjr6enva36058, 画像なし=人影。送られた画像が市販ゲームの公式絵の合成のため)\n\n## 別チャットへの引き継ぎ",1);open(h,'w',encoding='utf-8').write(t)
