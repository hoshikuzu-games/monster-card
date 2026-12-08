# ミオ立ち絵素材(1455x2048のJPG群)→軽量WebP+レイヤー定義(mio.json)。darken合成前提
import glob,os,io,json,base64
import numpy as np
from PIL import Image
from scipy import ndimage
U='/root/.claude/uploads/c0f70f64-d66e-54a2-b369-acbe50e96ec2/'
fs=[f for f in sorted(glob.glob(U+'*.jpg'),key=os.path.getmtime) if Image.open(f).size==(1455,2048)]
ORD='85c50680 35bc0d0c 89f56a95 ee73078f 23d3dc6d 289e892b 4dccfb89 01b50795 670fed5b e522cfbd bebaac07 b575fc33 a2868b37 93715dc0 157baf6a fca15fd1 71d8ad72 c4114e3c cda49db6 89c957d8 8f9d9d78 ab501fc0'.split()
fs=[U+o+'-image.jpg' for o in ORD]
S=.4
CX0,CX1,CY0,CY1=90,1270,0,2048           # 全身クロップ
def sc(v):return round(v*S)
W,H=sc(CX1-CX0),sc(CY1-CY0)
def b64(im,q=80):
    b=io.BytesIO();im.save(b,'WEBP',quality=q,method=6);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
OV={2:U+'3af7af1b-image.png'}  # 怒り口: ユーザー提供の透過PNG(1456x2048, 原寸座標)
def load(i):
    if i in OV:
        a=Image.open(OV[i]).convert('RGBA');n=Image.new('RGB',(1455,2048),'white');n.paste(a.crop((0,0,1455,2048)),(0,0),a.crop((0,0,1455,2048)));return n
    return Image.open(fs[i]).convert('RGB')
# 本体: 背景(白)を端からの塗りつぶしで透過
def body(i):
    im=load(i).crop((CX0,CY0,CX1,CY1));a=np.array(im).astype(int)
    white=(a.min(axis=2)>=244)
    lab,n=ndimage.label(white)
    edge=set(lab[0,:])|set(lab[-1,:])|set(lab[:,0])|set(lab[:,-1]);edge.discard(0)
    bg=np.isin(lab,list(edge))
    # 縁を少し丸める(白フチ対策)
    bg=ndimage.binary_dilation(bg,iterations=1)&white
    alpha=np.where(bg,0,255).astype(np.uint8)
    alpha=ndimage.gaussian_filter(alpha.astype(float),.8).astype(np.uint8)
    out=np.dstack([a.astype(np.uint8),alpha])
    return Image.fromarray(out,'RGBA').resize((W,H),Image.LANCZOS),alpha
B0,al=body(20);B1,_=body(21)
M={'W':W,'H':H,'b0':b64(B0,82),'b1':b64(B1,82)}
def part(i,box,q=80):
    x0,y0,x1,y1=box;im=load(i).crop(box).resize((sc(x1-x0),sc(y1-y0)),Image.LANCZOS)
    if box==FB:  # 本体の透明部分には重ねない(白が出ないよう、体のアルファでマスク)
        m=Image.fromarray(al[y0-CY0:y1-CY0,x0-CX0:x1-CX0]).resize(im.size,Image.LANCZOS);im=im.convert('RGBA');im.putalpha(m)
    return {'s':b64(im,q),'x':round((x0-CX0)/(CX1-CX0)*100,3),'y':round((y0-CY0)/(CY1-CY0)*100,3),'w':round((x1-x0)/(CX1-CX0)*100,3)}
FB=(380,480,1060,985)
names={4:'n',6:'e',7:'sad',8:'half',9:'smile',10:'side',11:'wink',12:'wow',13:'cry',14:'blink',15:'shy'}
M['eyes']={k:part(i,FB,78) for i,k in names.items()}
mb={0:(640,832,730,914),1:(655,846,725,916),2:(640,850,712,913),3:(618,830,748,930),5:(642,875,725,910),16:(622,838,744,896),17:(620,814,740,958),18:(634,830,728,957),19:(636,861,723,905)}
M['mouth']={str(i):part(i,b,85) for i,b in mb.items()}
# 検証: 目/口の矩形が本体の不透明域に収まっているか
def inside(box):
    x0,y0,x1,y1=[int(v*S)-int(0) for v in box];x0-=sc(CX0);x1-=sc(CX0);y0-=sc(CY0);y1-=sc(CY0)
    return (al[int((box[1]-CY0)):int(box[3]-CY0),int(box[0]-CX0):int(box[2]-CX0)]>250).mean()
print('eye box opaque',inside(FB));[print('mouth',i,inside(b)) for i,b in mb.items()]
js='const MIO='+json.dumps(M,separators=(',',':'),ensure_ascii=False)+';'
open('/home/user/monster-card/dev/tools/adv/mio/mio.js','w').write(js)
print(W,H,len(js)//1024,'KB')
