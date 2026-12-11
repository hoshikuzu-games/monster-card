import json
s=open('/home/user/monster-card/dev/tools/hate/src.html',encoding='utf-8').read()
F=open('/home/user/monster-card/dev/tools/hate/frames.json').read()
assert s.count('/*FRAMES*/{}')==1
import os
os.makedirs('/home/user/monster-card/hate',exist_ok=True)
open('/home/user/monster-card/hate/index.html','w',encoding='utf-8').write(s.replace('/*FRAMES*/{}',F))
print('ok')
