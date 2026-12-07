from PIL import Image
import os
ns=[f'a{n}' for n in range(11)]
c=Image.new('RGB',(6*303,2*580),(255,0,0))
for k,n in enumerate(ns):
    if os.path.exists(n+'.png'):
        im=Image.open(n+'.png').convert('RGB'); im.thumbnail((300,576)); c.paste(im,(k%6*303,k//6*580))
c.save('sheet.png')
