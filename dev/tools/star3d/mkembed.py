import json
d='/home/user/monster-card/dev/tools/'
s=open(d+'star3d/src.html',encoding='utf-8').read()
F=json.load(open(d+'hate/frames.json'));F={k:F[k] for k in ['n','smile','wow']}
three=open(d+'adv/three.min.js',encoding='utf-8').read()
emb=s.replace('/*THREE*/',three.replace('</script>','<\\/script>')).replace('/*FRAMES*/{}',json.dumps(F))
js=open(d+'star3d/embed_tpl.js',encoding='utf-8').read().replace('__H__',json.dumps(emb))
open(d+'star3d/embed.js','w',encoding='utf-8').write(js.replace('</','<\\/'))
