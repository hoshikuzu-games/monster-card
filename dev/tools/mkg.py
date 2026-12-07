import sys
from PIL import Image
f=sys.argv[2:];g=Image.new('RGB',(385*4-10,730*((len(f)+3)//4)-10),(255,0,0))
for i,n in enumerate(f):
    try:g.paste(Image.open(n+'.png').convert('RGB'),((i%4)*385,(i//4)*730))
    except Exception as e:print(e)
g.save(sys.argv[1])
