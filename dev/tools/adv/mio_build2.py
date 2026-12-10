# ミオ立ち絵 v2: ユーザー提供の透過済み「表情つき全身PNG」(1455x2048)を表情ごとの1枚絵にする。
# 口パク用に、口パーツ(白背景JPG)の白を透過化したものを上に重ねる(通常ブレンド)。
import io,json,base64,numpy as np
from PIL import Image
U='/root/.claude/uploads/c0f70f64-d66e-54a2-b369-acbe50e96ec2/'
FR={'n':'d0310b3b','half':'46441e1d','wink':'78ed8224','angry':'1f17902b','wow':'cee3508f','sad':'688f84ba','smile':'84932644','shy':'b80fdfcf','cry':'385ca8e1','e':'48e7164e','side':'e6096676'}
S=.4;CX0,CX1,CY0,CY1=90,1270,0,2048
sc=lambda v:round(v*S);W,H=sc(CX1-CX0),sc(CY1-CY0)
def b64(im,q):
    b=io.BytesIO();im.save(b,'WEBP',quality=q,method=6);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
M={'W':W,'H':H,'frames':{}}
for k,i in FR.items():
    im=Image.open(U+i+'-image.png').convert('RGBA');assert im.size==(1455,2048),(k,im.size)
    M['frames'][k]=b64(im.crop((CX0,CY0,CX1,CY1)).resize((W,H),Image.LANCZOS),82)
ORD='85c50680 35bc0d0c 89f56a95 ee73078f 23d3dc6d 289e892b 4dccfb89 01b50795 670fed5b e522cfbd bebaac07 b575fc33 a2868b37 93715dc0 157baf6a fca15fd1 71d8ad72 c4114e3c cda49db6 89c957d8 8f9d9d78 ab501fc0'.split()
mb={0:(640,832,730,914),1:(655,846,725,916),2:(640,850,712,913),3:(618,830,748,930),5:(642,875,725,910),16:(622,838,744,896),17:(620,814,740,958),18:(634,830,728,957),19:(636,861,723,905)}
def mouth(i,box):
    x0,y0,x1,y1=box
    if i==2:
        a=Image.open(U+'3af7af1b-image.png').convert('RGBA').crop((0,0,1455,2048)).crop(box)
    else:
        rgb=np.array(Image.open(U+ORD[i]+'-image.jpg').convert('RGB').crop(box)).astype(float)
        al=np.clip((255-rgb.min(axis=2)-12)/70,0,1)   # 白→透明、灰の輪郭・橙の塗り→不透明
        a=Image.fromarray(np.dstack([rgb,al*255]).astype(np.uint8),'RGBA')
    a=a.resize((sc(x1-x0),sc(y1-y0)),Image.LANCZOS)
    return {'s':b64(a,88),'x':round((x0-CX0)/(CX1-CX0)*100,3),'y':round((y0-CY0)/(CY1-CY0)*100,3),'w':round((x1-x0)/(CX1-CX0)*100,3)}
M['mouth']={str(i):mouth(i,b) for i,b in mb.items()}
js='const MIO='+json.dumps(M,separators=(',',':'),ensure_ascii=False)+';'
open('/home/user/monster-card/dev/tools/adv/mio/mio2.js','w').write(js);print(W,H,len(js)//1024,'KB')
