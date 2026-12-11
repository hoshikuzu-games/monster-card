import base64,io
from PIL import Image,ImageFilter
U='/root/.claude/uploads/c0f70f64-d66e-54a2-b369-acbe50e96ec2/'
def pad(im,W=480,H=720):
    sq=im.resize((W,W),Image.LANCZOS)
    bg=im.resize((H,H),Image.LANCZOS).crop(((H-W)//2,0,(H-W)//2+W,H)).filter(ImageFilter.GaussianBlur(22)).point(lambda v:int(v*.8))
    m=Image.new('L',(W,W),255)
    for y in range(24):
        a=int(255*y/24)
        for x in range(W): m.putpixel((x,y),a); m.putpixel((x,W-1-y),a)
    bg.paste(sq,(0,(H-W)//2),m);return bg
op=lambda f:Image.open(U+f).convert('RGB')
rows=[('十字架_mania','119','UR',99,3980,'granny_gn','8801f801-image.jpg'),('エイージャ','120','SSR',90,1484,'eiija64825','9bef2f62-image.png'),('らい。','121','UR',98,3659,'lai_p01','be577549-image.jpg')]
p='/home/user/monster-card/dev/tools/pre_fps.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
rep("['いがったね','118','R',57],\n];","['いがったね','118','R',57],\n"+''.join(f"['{n}','{k}','{r}',{pw}],\n" for n,k,r,pw,f,x,fn in rows)+"];")
rep("const FRIEND={'118':","const FRIEND={"+''.join(f"'{k}':{{followers:{f},x:'{x}'}}," for n,k,r,pw,f,x,fn in rows)+"'118':")
rep("const SQUARE=['118',","const SQUARE=['121','120','119','118',")
def uri(im):
    b=io.BytesIO();im.save(b,'JPEG',quality=74,optimize=True,progressive=True);return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
i=s.index("\nIMG['62']=");s=s[:i]+''.join(f"\nIMG['{k}']='{uri(pad(op(fn)))}';" for n,k,r,pw,f,x,fn in rows)+s[i:]
open(p,'w',encoding='utf-8').write(s);print('ok')
