const PORT={'よろず屋ミオ':1};
const MX={n:['5','19,0,16,18,1,3'],e:['5','19,0,16,18,1,3'],sad:['2','19,1,18'],half:['2','19,0,1'],smile:['5','0,16,3,19'],side:['2','19,1,0'],wink:['5','0,16,3'],wow:['1','3,17,18,0'],cry:[null,'19,1,18'],shy:[null,'19,1,0'],blink:['5','19,0']};
const NOBLINK={smile:1,wink:1,cry:1,shy:1,blink:1};
let mio=null;
function mioBuild(box){if(mio&&mio.box===box)return mio;box.style.aspectRatio=MIO.W+'/'+MIO.H;box.replaceChildren();
 const mk=(cls,src,p)=>{const i=document.createElement('img');i.className=cls;i.alt='';i.draggable=false;i.src=src;i.hidden=true;if(p){i.style.left=p.x+'%';i.style.top=p.y+'%';i.style.width=p.w+'%'}box.append(i);return i};
 mio={box,emo:'n',mo:null,bl:0,bt:2500,base:[mk('mb',MIO.b0),mk('mb',MIO.b1)],eyes:{},mouth:{}};
 for(const k in MIO.eyes)mio.eyes[k]=mk('me',MIO.eyes[k].s,MIO.eyes[k]);
 for(const k in MIO.mouth)mio.mouth[k]=mk('mm',MIO.mouth[k].s,MIO.mouth[k]);
 setInterval(mioTick,120);return mio}
function mioDraw(){const m=mio;if(!m)return;const e=m.bl&&!NOBLINK[m.emo]?'blink':m.emo,cm=MX[m.emo][0],mo=m.mo!=null?m.mo:cm;
 m.base[0].hidden=m.emo==='shy';m.base[1].hidden=m.emo!=='shy';
 for(const k in m.eyes)m.eyes[k].hidden=k!==e;
 for(const k in m.mouth)m.mouth[k].hidden=k!==mo}
function mioSet(emo,mo){if(!mio)return;mio.emo=MX[emo]?emo:'n';mio.mo=mo==null?null:mo;mio.bl=0;mio.bt=1800+Math.random()*2200;mioDraw()}
function mioTalk(on){if(!mio)return;if(on){mio.tk=0}else{mio.tk=-1;mio.mo=null;mioDraw()}}
function mioMouth(){if(!mio||mio.tk<0)return;const o=MX[mio.emo][1].split(',');let k;do{k=o[Math.random()*o.length|0]}while(k===mio.mo&&o.length>1);mio.mo=k;mioDraw()}
function mioTick(){const m=mio;if(!m||m.box.hidden||!m.box.offsetParent)return;m.bt-=120;if(m.bt>0)return;if(m.bl){m.bl=0;m.bt=2200+Math.random()*3000}else{m.bl=1;m.bt=140}mioDraw()}
