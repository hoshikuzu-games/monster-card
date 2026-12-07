import sys
from PIL import Image
n=['gacha','battle','book','ach','rates','look','set','deck','detail']
ims=[Image.open(sys.argv[1]+k+'.png').convert('RGB').resize((250,480)) for k in n]
g=Image.new('RGB',(1270,970),(255,0,0))
for i,im in enumerate(ims): g.paste(im,((i%5)*255,(i//5)*490))
g.save(sys.argv[1]+'grid.png')
