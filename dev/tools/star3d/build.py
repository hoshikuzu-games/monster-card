import json,os
s=open('/home/user/monster-card/dev/tools/star3d/src.html',encoding='utf-8').read()
F=json.load(open('/home/user/monster-card/dev/tools/hate/frames.json'))
F={k:F[k] for k in ['n','smile','wow']}
three=open('/home/user/monster-card/dev/tools/adv/three.min.js',encoding='utf-8').read()
assert s.count('/*THREE*/')==1 and s.count('/*FRAMES*/{}')==1
os.makedirs('/home/user/monster-card/star3d',exist_ok=True)
open('/home/user/monster-card/star3d/index.html','w',encoding='utf-8').write(s.replace('/*THREE*/',three.replace('</script>','<\\/script>')).replace('/*FRAMES*/{}',json.dumps(F)))
print('ok')
