p='/home/claude/hoshi/index.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep("async function adopt(j,kind,label){const same=j.localId===net.me.uid;if(!same){for(const k of PROF)if(k!=='icon')delete net.me[k]}\n","async function adopt(j,kind,label){\n")
rep("async function logout(force){netLeave();if(!force&&!cloud.hold&&!(await cloudSync({force:true})))throw new Error('unsaved');forget()}",
    "async function logout(force){netLeave();if(!force&&!cloud.hold){while(cloud.busy)await new Promise(r=>setTimeout(r,200));if(!(await cloudSync({force:true})))throw new Error('unsaved');if(cloud.hold)return}forget()}")
open(p,'w',encoding='utf-8').write(s)
