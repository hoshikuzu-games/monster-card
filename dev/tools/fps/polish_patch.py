p='/home/claude/tools/fps/fps_pre_world.js';s=open(p,encoding='utf-8').read()
A='/home/claude/tools/fps/arms/'
i=s.index("// ══ 実在風の銃カタログ");j=s.index("const MODELS=MODEL_SRC;")
s=s[:i]+"// ══ 実在風の銃カタログ(100種)と写実レンダラ ══\n"+open(A+'models.js',encoding='utf-8').read()+"\n"+open(A+'render.js',encoding='utf-8').read()+"\n"+open(A+'g3.js',encoding='utf-8').read()+"\n"+s[j:]
open(p,'w',encoding='utf-8').write(s);print('ok')
