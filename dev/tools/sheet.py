from PIL import Image,ImageDraw
import os
ns=[f'g{n}' for n in range(9)]
c=Image.new('RGB',(5*303,2*580),(255,0,0))
for k,n in enumerate(ns):
    if not os.path.exists(n+'.png'):continue
    im=Image.open(n+'.png').convert('RGB'); im.thumbnail((300,576)); c.paste(im,(k%5*303,k//5*580))
c.save('sheet.png')
