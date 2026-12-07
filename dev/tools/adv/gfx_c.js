const SKY={day:[0x2f6fc8,0xb8d2e8],dusk:[0x30387a,0xff9a5e],night:[0x02040c,0x0a1028]};
const _sd=new T.Vector3(),_md=new T.Vector3(),_c1=new T.Color(),_c2=new T.Color();
function dayNight(){const L=daylight(),dusk=Math.max(0,1-Math.abs(tod-.76)/.07,1-Math.abs(tod-.24)/.07),top=_c1.setHex(SKY.night[0]).lerp(new T.Color(SKY.day[0]),L),bot=_c2.setHex(SKY.night[1]).lerp(new T.Color(SKY.day[1]),L);
 if(dusk>0){top.lerp(new T.Color(SKY.dusk[0]),dusk*.6);bot.lerp(new T.Color(SKY.dusk[1]),dusk*.8)}const u=world.skyU;u.top.value.copy(top);u.bot.value.copy(bot);scene.fog.color.copy(bot);scene.fog.density=.0042+(1-L)*.003;
 const a=tod*Math.PI*2-Math.PI/2,up=Math.sin(a),sd=_sd.set(Math.cos(a)*.85,up,.45).normalize(),md=_md.set(-sd.x,Math.max(.35,-sd.y),sd.z).normalize(),day=up>0.02,dir=day?sd:md;
 u.sunDir.value.copy(dir);u.night.value=1-L;u.sunCol.value.setHex(dusk>.2?0xffa060:day?0xfff2d8:0x8fa0d0);
 const sun=world.sun;sun.position.set(P.x+dir.x*90,P.y+dir.y*90,P.z+dir.z*90);sun.target.position.set(P.x,P.y,P.z);sun.target.updateMatrixWorld();
 sun.intensity=day?.25+2.6*ss(.02,.25,up):.32;sun.color.setHex(day?(dusk>.2?0xffb070:0xfff0dc):0x9fb4ff);
 world.hemi.intensity=.18+L*.5;world.hemi.color.setHex(L>.5?0xcfe3ff:0x6a7ab0);R.toneMappingExposure=.75+L*.35;
 world.stars.material.opacity=(1-L);world.moon.material.opacity=day?0:(1-L)*.95;world.moon.position.set(cam.position.x+md.x*300,cam.position.y+md.y*300,cam.position.z+md.z*300);world.sky.position.copy(cam.position);world.stars.position.copy(cam.position);
 const nt=1-L,fl=Math.sin(performance.now()*.013)*.15+Math.sin(performance.now()*.031)*.1;for(const l of world.lamps){l.s.material.opacity=.15+nt*.85;l.box.material.emissiveIntensity=.3+nt*2}if(world.fireL)world.fireL.intensity=(1.2+nt*2.2)*(1+fl);
 world.water.material.color.setHex(L>.5?0x1d4a63:0x0c1a33);updEnv()}
function applyQual(){if(!R)return;const q=QUAL();R.setPixelRatio(Math.min(devicePixelRatio||1,A.qual));R.shadowMap.enabled=!!q.sh;const s=world.sun;s.castShadow=!!q.sh;if(q.sh&&s.shadow.mapSize.x!==q.sh){s.shadow.mapSize.set(q.sh,q.sh);s.shadow.map?.dispose();s.shadow.map=null}
 scene.traverse(o=>{if(o.material){for(const m of[].concat(o.material))m.needsUpdate=true}});if(P?.sh)P.sh.visible=!q.sh;for(const e of ens)if(e.sh)e.sh.visible=!q.sh;
 if(grass){scene.remove(grass.im);grass.im.geometry.dispose();grass=null}initGrass();resize()}
