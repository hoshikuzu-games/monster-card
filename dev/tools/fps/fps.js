// ══ スターシューター(FPS)。CPU対戦のみ。銃は stats.guns、お絵描きの絵はこの端末の hoshi_gunart に保存 ══
(()=>{
if(!CanvasRenderingContext2D.prototype.roundRect)CanvasRenderingContext2D.prototype.roundRect=function(x,y,w,h){this.rect(x,y,w,h)};
const ART_KEY='hoshi_gunart',INV=60,DRAWMAX=12,PULL=150,PULL10=1350,DRAWCOST=200,REROLL=120;
const GR=['N','R','SR','SSR','UR'],GCOL=['#b9c2d0','#4fc8ff','#c27bff','#ffd23d','#ff5f7e'],GRATE=[45,32,16,5.5,1.5],GMUL=[1,1.08,1.18,1.3,1.46],GSELL=[20,40,100,300,1000],GAB=[1,1,2,3,3];
const TYPE={pistol:{n:'ハンドガン',dmg:24,rps:3.6,mag:12,rl:1.1,spr:.012,range:44,pel:1},
 smg:{n:'サブマシンガン',dmg:11,rps:10,mag:32,rl:1.5,spr:.038,range:34,pel:1},
 ar:{n:'アサルトライフル',dmg:17,rps:6.4,mag:26,rl:1.8,spr:.022,range:60,pel:1},
 shot:{n:'ショットガン',dmg:12,rps:1.25,mag:6,rl:2,spr:.085,range:18,pel:7},
 snipe:{n:'スナイパー',dmg:82,rps:.95,mag:4,rl:2.3,spr:.002,range:80,pel:1},
 revolver:{n:'リボルバー',dmg:46,rps:1.9,mag:6,rl:2.2,spr:.008,range:50,pel:1},
 lmg:{n:'ライトマシンガン',dmg:15,rps:8.4,mag:80,rl:3.6,spr:.034,range:52,pel:1},
 dmr:{n:'マークスマン',dmg:38,rps:2.8,mag:12,rl:2,spr:.006,range:70,pel:1},
 asg:{n:'フルオートショットガン',dmg:9,rps:4.2,mag:20,rl:2.8,spr:.09,range:17,pel:7}};
const NAMES={pistol:['ミルキーポップ','コメットピストル','ルナリボルバー'],smg:['流星マシンガン','スターダストSMG','ネオンスプレー'],ar:['ギャラクシーAR','オリオンライフル','ノヴァブラスター'],shot:['ビッグバン散弾銃','クレーターショット','星屑ショットガン'],snipe:['北極星スナイパー','彗星の長銃','アンドロメダ'],revolver:['ルナリボルバー'],lmg:['流星LMG'],dmr:['星見のDMR'],asg:['ビッグバンAS']};
const AB={power:['威力アップ',8,30,v=>`威力+${v}%`],rapid:['速射',8,30,v=>`連射+${v}%`],mag:['大容量',20,80,v=>`装弾数+${v}%`],reload:['早業',15,45,v=>`リロード-${v}%`],
 vamp:['吸収',5,16,v=>`与ダメージの${v}%回復`],boom:['爆発弾',10,28,v=>`${v}%で着弾が爆発`],pierce:['貫通',1,1,()=>'敵をつらぬく'],speed:['俊足',6,18,v=>`移動速度+${v}%`],
 crit:['会心',8,28,v=>`${v}%でダメージ2倍`],freeze:['氷結',15,40,v=>`${v}%で敵の足を止める`],aim:['吸い付き照準',25,60,v=>`照準補正+${v}%`],twin:['二連',8,25,v=>`${v}%でもう1発`]};
const MAPS=[{n:'星の市街地',st:'city',sky:['#070a24','#2b1b5e','#a0508f'],floor:'#2a2f45',wall:'#4a5580',glow:'#62e8ff',g:[
'######################','#a...#.......#......b#','#a.a.#..BB...#..B.b.b#','#....B.......B.......#','##.###...##.....###.##','#.......P##P.........#','#..BB....##....BB....#','#......B.........#...#','#.#........BB....#...#','#.#...P..........P...#','#.###....B..B....###.#','#...P..........P...#.#','#...#....BB........#.#','#...#.........B......#','#....BB....##....BB..#','#.........P##P.......#','##.###.....##...###.##','#.......B.......B....#','#a.a.B..#...BB..#.b.b#','#a......#.......#...b#','######################']},
 {n:'月面クレーター基地',st:'moon',sky:['#020308','#0d1830','#27486a'],floor:'#6a6c78',wall:'#8d93a6',glow:'#ffd23d',g:[
'######################','#a.a......##.......bb#','#a....BB..##..BB....b#','#.....B........B.....#','#..P......BB......P..#','#.....##......##.....#','#.BB..#........#..BB.#','#.....#..P..P..#.....#','###.....B....B.....###','#.......B.BB.B.......#','#..BB.....BB.....BB..#','#.......B.BB.B.......#','###.....B....B.....###','#.....#..P..P..#.....#','#.BB..#........#..BB.#','#.....##......##.....#','#..P......BB......P..#','#.....B........B.....#','#a....BB..##..BB....b#','#aa.......##......b.b#','######################']},
 {"n":"砂塵の遺跡","st":"desert","g":["#######################","#a.a....S....S....a.a.#","#.a....R..P....R.....a#","#....S....SS...S..P...#","#..P...B.......B......#","#...R...##..##...R....#","#S.....#.......#....S.#","#....B....P..P....B...#","#..SS.....B..B.....SS.#","#P....R...S..S...R...P#","#...S..V........V..S..#","#P....R...S..S...R...P#","#..SS.....B..B.....SS.#","#....B....P..P....B...#","#S.....#.......#....S.#","#...R...##..##...R....#","#..P...B.......B......#","#....S....SS...S..P...#","#.b....R..P....R.....b#","#b.b....S....S....b.b.#","#######################"]},
 {"n":"港のコンテナヤード","st":"dock","g":["#######################","#a.a...CC....DD...a.a.#","#.a....CC....DD....a..#","#.........P..P........#","#EE..W......W.....CC..#","#EE..W..CC..W.....CC..#","#....W..CC..W.........#","#...DD........EE...B..#","#B..DD..P..P..EE...B..#","#....W.......W........#","#CC....B..W.W..B....DD#","#....W.......W........#","#B..DD..P..P..EE...B..#","#...DD........EE...B..#","#....W..CC..W.........#","#EE..W..CC..W.....CC..#","#EE..W......W.....CC..#","#.........P..P........#","#.b....CC....DD....b..#","#b.b...CC....DD...b.b.#","#######################"]},
 {"n":"雪原の山荘","st":"snow","g":["#######################","#a.a.....##....##.a.a.#","#.a..N...##....##..a..#","#......R........R.....#","#..B..##........##..B.#","#...N.#..S....S..#.N..#","#..R..#..........#..R.#","#...........BB........#","#.N...Y.....BB.....Y..#","#..S....##....##...S..#","#....R..N......N..R...#","#..S....##....##...S..#","#.N...Y.....BB.....Y..#","#...........BB........#","#..R..#..........#..R.#","#...N.#..S....S..#.N..#","#..B..##........##..B.#","#......R........R.....#","#.b..N...##....##..b..#","#b.b.....##....##.b.b.#","#######################"]},
 {"n":"廃工場","st":"factory","g":["#######################","#a.a......PP......a.a.#","#.a..##..........##.a.#","#....##...B..B...##...#","#.P......B....B......P#","#..W...##........##...#","#..W...##...BB...##.W.#","#B....P........P....B.#","#..CC..W......W..CC...#","#..CC.............CC..#","#..B.....P....P.....B.#","#..CC.............CC..#","#..CC..W......W..CC...#","#B....P........P....B.#","#..W...##...BB...##.W.#","#..W...##........##...#","#.P......B....B......P#","#....##...B..B...##...#","#.b..##..........##.b.#","#b.b......PP......b.b.#","#######################"]},
 {"n":"霧の森キャンプ","st":"forest","g":["#######################","#a.a..N....Y.....N.a.a#","#.a.....Y...N......a..#","#N...R.........R.....N#","#..Y.....B..B....Y....#","#....N......S.....N...#","#.R.....YY......RR....#","#...B....N..N....B....#","#N...S..........S...N.#","#...Y....R....R.Y.....#","#..N..B...Y..Y...B..N.#","#...Y....R....R.Y.....#","#N...S..........S...N.#","#...B....N..N....B....#","#.R.....YY......RR....#","#....N......S.....N...#","#..Y.....B..B....Y....#","#N...R.........R.....N#","#.b.....Y...N......b..#","#b.b..N....Y.....N.b.b#","#######################"]},
 {"n":"ネオン裏路地","st":"night","g":["#######################","#a.a....P....P....a.a.#","#.a..B..........B..a..#","#..##..V.....V...##...#","#..##..........#......#","#......W.B..B.W....##.#","#B..P.........P....##.#","#...W..##....##..W....#","#V.....##..B.##.....V.#","#..B..P...W..W..P..B..#","#....W..V......V..W...#","#..B..P...W..W..P..B..#","#V.....##..B.##.....V.#","#...W..##....##..W....#","#B..P.........P....##.#","#......W.B..B.W....##.#","#..##..........#......#","#..##..V.....V...##...#","#.b..B..........B..b..#","#b.b....P....P....b.b.#","#######################"]}];
// ══ リアル寄りのワールド（質感・空・天気）══ すべて端末内で作る絵。同じ絵は使い回す
const HGT={'#':3.2,P:5.2,B:1.15,C:2.6,D:2.6,E:2.6,W:1,S:1,R:1.5,Y:1.3,N:6,V:1.6},CS=2;
const HC={'#':'#8d97c4',P:'#b9bfd8',B:'#a87c46',C:'#b34a3a',D:'#3a6aa8',E:'#3f8a68',W:'#aeb2b8',S:'#b8a070',R:'#8a8a84',Y:'#4f8a48',N:'#4a7a3a',V:'#7a8a9a'};
const SZ=()=>isLite()?128:256,cl=v=>v<0?0:v>255?255:v,mx=(a,b,t)=>a+(b-a)*t;
function mulb(a){return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const NZ=(()=>{const r=mulb(7),n=64,g=new Float32Array(n*n);for(let i=0;i<g.length;i++)g[i]=r();return{g,n}})();
function vn(x,y,px,py){py=py||px;const xi=Math.floor(x),yi=Math.floor(y),fx=x-xi,fy=y-yi,sx=fx*fx*(3-2*fx),sy=fy*fy*(3-2*fy),x0=((xi%px)+px)%px,x1=(x0+1)%px,y0=((yi%py)+py)%py,y1=(y0+1)%py,g=NZ.g,a=g[y0*64+x0],b=g[y0*64+x1],c=g[y1*64+x0],d=g[y1*64+x1];return a+(b-a)*sx+(c-a)*sy+(a-b-c+d)*sx*sy}
function fbm(u,v,px,py,o){let s=0,a=.5,t=0;for(let k=0;k<o;k++){const X=px<<k,Y=py<<k;if(X>64||Y>64)break;s+=a*vn(u*X,v*Y,X,Y);t+=a;a*=.5}return s/t}
function pix(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d'),im=x.createImageData(w,h),d=im.data,o=[0,0,0];let k=0;for(let j=0;j<h;j++)for(let i=0;i<w;i++){f(i/w,j/h,i,j,o);d[k++]=cl(o[0]);d[k++]=cl(o[1]);d[k++]=cl(o[2]);d[k++]=255}x.putImageData(im,0,0);return c}
const put=(r,c,k,j=0)=>{r[0]=c[0]*k+j;r[1]=c[1]*k+j;r[2]=c[2]*k+j};
const lerpc=(a,b,t)=>[mx(a[0],b[0],t),mx(a[1],b[1],t),mx(a[2],b[2],t)];
const grime=(v,k)=>v>.8?k*(1-(v-.8)*1.5):k;
// コンクリート
function gConcrete(c,o={}){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{let k=.74+.42*fbm(u,v,4,4,4)+.12*(vn(u*64,v*64,64)-.5);const sk=vn(u*12,v*2,12,2);k*=1-(o.stain??.3)*Math.max(0,sk-.45)*1.7*(.4+v);k=grime(v,k);
 if(o.joint!==false){if(Math.abs(v-.5)<.006||u<.005||u>.995)k*=.5;else if(Math.abs(v-.512)<.004)k*=1.12}
 if(o.strip&&v>.22&&v<.27){r[0]=o.strip[0];r[1]=o.strip[1];r[2]=o.strip[2];return}put(r,c,k)})}
// レンガ
function gBrick(c,mo=[150,146,138]){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{const rows=16,row=Math.floor(v*rows),off=(row&1)?.5:0,cu=u*8+off,col=Math.floor(cu),fu=cu-col,fv=v*rows-row,seed=(((col%8)*7+row*13)%17)/17,n=fbm(u,v,8,8,3);
 if(fu<.07||fu>.96||fv<.14){put(r,mo,.78+.32*n)}else{put(r,c,grime(v,.7+.4*seed*.7+.45*n+.14*(vn(u*96,v*96,64)-.5)))}})}
// ブロック積み（石・砂岩）
function gBlock(c,o={}){const S=SZ(),rows=o.rows||6,cols=o.cols||3;return pix(S,S,(u,v,i,j,r)=>{const row=Math.floor(v*rows),off=(row&1)?.5:0,cu=u*cols+off,col=Math.floor(cu),fu=cu-col,fv=v*rows-row,seed=(((col%cols)*5+row*11)%13)/13,n=fbm(u,v,8,8,4);
 if(fu<.035||fv<.05)put(r,c,.42+.2*n);else{let k=.72+.5*n+.22*(seed-.5)+.14*(vn(u*80,v*80,64)-.5);if(fu<.07||fv<.1)k*=1.08;put(r,c,grime(v,k))}})}
// 波板・コンテナ
function gCorr(c,o={}){const S=SZ(),rust=o.rust??1;return pix(S,S,(u,v,i,j,r)=>{const rib=Math.cos(u*Math.PI*2*(o.ribs||14));let k=(.8+.17*rib)*(.8+.34*fbm(u,v,4,4,3));const rs=fbm(u,v,6,6,3),m=Math.max(0,Math.min(.85,(rs-.56)*3.2))*rust;
 let col=lerpc(c,[112,58,30],m);if(Math.min(v,1-v)<.04)k*=.6;if(o.door&&Math.abs(u-.5)<.006)k*=.5;k=grime(v,k);r[0]=col[0]*k;r[1]=col[1]*k;r[2]=col[2]*k})}
// 木箱
function gCrate(){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{const f=Math.max(Math.abs(u-.5),Math.abs(v-.5)),fr=f>.41,br=Math.abs(u-v)<.05||Math.abs(u+v-1)<.05;let k=.75+.45*vn(u*5,v*50,5,50)+.15*vn(u*30,v*30,30);const seam=(v*6)%1<.03;
 let c=fr||br?[132,92,52]:[176,134,82];if(seam&&!fr)k*=.55;if(fr&&f<.425)k*=.6;if((Math.abs(u-.07)<.02||Math.abs(u-.93)<.02)&&(Math.abs(v-.07)<.02||Math.abs(v-.93)<.02))c=[70,66,62];put(r,c,k)})}
// 丸太（山荘）
function gLog(c){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{const t=(v*8)%1,sh=.5+.62*Math.sin(t*Math.PI),k=sh*(.78+.34*vn(u*3,v*80,3,64))*(.86+.3*fbm(u,v,4,4,3));put(r,c,grime(v,k))})}
// 木の幹
function gBark(c){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{const g=vn(u*18,v*3,18,3),g2=vn(u*40,v*8,40,8);let k=.45+.9*g*.7+.3*g2;if(g<.32)k*=.55;put(r,c,k*(.85+.25*fbm(u,v,4,4,3)))})}
// 岩
function gRock(c,o={}){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{const n=fbm(u,v,4,4,4),rd=Math.abs(vn(u*6,v*6,6)-.5)*2;let k=.55+.7*n+.15*(vn(u*64,v*64,64)-.5);if(rd<.028)k*=.55;let col=c;if(o.moss){const m=fbm(u+.3,v,6,6,3);if(m>.5)col=lerpc(c,[70,100,50],Math.min(.8,(m-.5)*4))}put(r,col,k)})}
// 生け垣・茂み
function gHedge(c,o={}){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{const a=vn(u*48,v*48,48),b=fbm(u,v,8,8,3);let k=.35+.9*a*b+.3*b;put(r,c,k);if(o.snow&&v<.3){const sn=.9+.12*b;r[0]=232*sn;r[1]=238*sn;r[2]=248*sn}})}
// 土のう
function gSand(c){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{const rows=5,row=Math.floor(v*rows),off=(row&1)?.5:0,cu=u*4+off,fu=cu-Math.floor(cu),fv=v*rows-row,e=Math.pow(Math.abs(2*fu-1),2.5)+Math.pow(Math.abs(2*fv-1),2.5);let k=1-.55*Math.min(1,e)+.1*Math.sin(fu*Math.PI*2)*0;k*=.82+.3*vn(u*50,v*50,50)+.12*fbm(u,v,8,8,2);put(r,c,k)})}
// 道路バリア
function gBarrier(c){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{let k=.74+.4*fbm(u,v,4,4,4);if(v>.28&&v<.5){const s=(((u+v)*6)%1)<.5;if(s){r[0]=226;r[1]=186;r[2]=36;return}else{put(r,[28,28,30],1);return}}put(r,c,grime(v,k))})}
// クルマ
function gCar(c){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{let k=.82+.2*Math.cos(v*3)+.16*fbm(u,v,4,4,3);let col=c;
 if(v>.14&&v<.42&&u>.06&&u<.94&&!(Math.abs(u-.5)<.012)){const g=.3+.5*(1-v)+.2*fbm(u,v,8,4,2);r[0]=40*g+18;r[1]=56*g+26;r[2]=78*g+40;return}
 if(Math.abs(u-.5)<.006||Math.abs(u-.04)<.004||Math.abs(u-.96)<.004)k*=.5;
 const wd=Math.hypot((u-.2)*2.2,(v-.92)),wd2=Math.hypot((u-.8)*2.2,(v-.92));if(wd<.2||wd2<.2){r[0]=14;r[1]=14;r[2]=16;return}
 if(v>.9)k*=.55;put(r,col,k)})}
// 鉄骨・柱
function gSteel(c){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{let k=.8+.3*fbm(u,v,4,4,3)+.1*(vn(u*80,v*80,64)-.5);if(v>.82){const s=(((u*6+v*6))%1)<.5;if(s){r[0]=24;r[1]=24;r[2]=26;return}}if(Math.abs(u-.5)<.012)k*=.65;if((v*8)%1<.05&&v<.8)k*=.75;put(r,c,k)})}
// 金属パネル（月面基地）
function gPanel(c){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{const pu=(u*2)%1,pv=(v*2)%1;let k=.78+.28*fbm(u,v,4,4,3);if(pu<.02||pv<.02||pu>.985||pv>.985)k*=.5;else if(pu<.04||pv<.04)k*=1.15;
 for(const a of[.1,.9])for(const b of[.1,.9]){const bu=((u*2)%1),bv=((v*2)%1);if(Math.hypot(bu-a,bv-b)<.025)k*=1.35}
 if(v>.9){const s=(((u+v)*8)%1)<.5;if(s){r[0]=232;r[1]=186;r[2]=30;return}else{r[0]=26;r[1]=26;r[2]=28;return}}
 if(v>.3&&v<.34){r[0]=110;r[1]=220;r[2]=255;return}put(r,c,grime(v,k))})}
// ネオン街の壁
function gNeon(c){const S=SZ(),R=mulb(11),wins=[];for(let a=0;a<4;a++)for(let b=0;b<5;b++)wins.push(R()<.55?(R()<.5?[255,196,110]:[120,210,255]):null);const sign=[[255,60,150],[60,230,255],[255,200,60]][Math.floor(R()*3)];
 return pix(S,S,(u,v,i,j,r)=>{let k=.55+.4*fbm(u,v,4,4,3);let col=c;const gu=u*4,gv=v*5,iu=Math.floor(gu),iv=Math.floor(gv),fu=gu-iu,fv=gv-iv;
  if(fu>.2&&fu<.8&&fv>.25&&fv<.78&&iv>0){const w=wins[iv%5*4+iu%4];if(w){const g=.8+.3*vn(u*20,v*20,20);r[0]=w[0]*g;r[1]=w[1]*g;r[2]=w[2]*g;return}put(r,[22,26,38],1);return}
  if(Math.abs(v-.12)<.018){r[0]=sign[0];r[1]=sign[1];r[2]=sign[2];return}if(Math.abs(v-.12)<.05){put(r,sign,.35+.4*(1-Math.abs(v-.12)/.05));return}put(r,col,grime(v,k))})}
// ──── 地面 ────
function fAsphalt(wet){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{let k=.72+.4*fbm(u,v,4,4,4)+.15*(vn(u*80,v*80,64)-.5);const rd=Math.abs(vn(u*7,v*7,7)-.5)*2;if(rd<.011)k*=.55;let c=[62,62,68];
 if(wet){const p=fbm(u+.2,v+.4,3,3,3);if(p>.58){const t=Math.min(1,(p-.58)*5);c=lerpc(c,[96,92,150],t*.8);k=mx(k,1.1,t*.5)}}put(r,c,k)})}
function fSand(){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{const w=vn(u*4,v*4,4),rp=Math.sin((v*14+w*2.2)*Math.PI*2);let k=.9+.07*rp+.2*fbm(u,v,4,4,4)+.1*(vn(u*90,v*90,64)-.5);put(r,[214,184,132],k)})}
function fSnow(){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{let k=.84+.3*fbm(u,v,4,4,4);const sp=vn(u*100,v*100,64);if(sp>.93)k+=.14;const sh=fbm(u+.5,v,3,3,3);put(r,lerpc([226,234,247],[246,248,252],sh),k)})}
function fGrass(){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{const n=fbm(u,v,4,4,4),d=fbm(u+.4,v+.2,3,3,3);let c=lerpc([62,98,44],[104,124,60],n);c=lerpc(c,[102,82,54],Math.max(0,Math.min(.8,(d-.58)*4)));const bl=vn(u*100,v*100,64);put(r,c,.7+.55*bl+.2*n)})}
function fConcrete(){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{let k=.78+.36*fbm(u,v,4,4,4)+.1*(vn(u*80,v*80,64)-.5);const st=fbm(u+.2,v+.7,3,3,4);if(st>.6)k*=1-(st-.6)*1.6;if(u<.008||v<.008)k*=.5;else if(u<.016||v<.016)k*=1.1;if(v>.45&&v<.5&&(u<.5))return put(r,[220,180,30],.95);put(r,[116,114,110],k)})}
function fRegolith(){const S=SZ(),R=mulb(5),cr=[];for(let a=0;a<5;a++)cr.push([R(),R(),.07+R()*.1]);return pix(S,S,(u,v,i,j,r)=>{let k=.75+.35*fbm(u,v,4,4,4)+.2*(vn(u*90,v*90,64)-.5);for(const[a,b,rad]of cr){const d=Math.hypot(u-a,v-b)/rad;if(d<1)k*=.7+.3*d;else if(d<1.25)k*=1.18}put(r,[134,132,130],k)})}
function fDock(){const S=SZ();return pix(S,S,(u,v,i,j,r)=>{let k=.74+.38*fbm(u,v,4,4,4)+.1*(vn(u*80,v*80,64)-.5);let c=[112,114,118];const p=fbm(u+.1,v+.5,3,3,3);if(p>.56){const t=Math.min(1,(p-.56)*5);c=lerpc(c,[78,92,108],t);k*=1-t*.15}if(u<.01||v<.01)k*=.5;put(r,c,k)})}
// ──── 見た目の表（スタイル）────
const STY={
 city:{lt:[1.06,.96,.88,1],fog:'#b57d78',fg:[10,50],wx:'dust',sky:{g:['#262d5c','#5d4a8a','#d9805f','#f6b982'],sun:[.62,.62,'#ffd9a0',.9],star:0,cloud:[.5,[255,170,150],.55],sil:'city',gnd:'#3a3040'},
  t:{'#':()=>gBrick([132,64,48]),P:()=>gConcrete([150,148,142]),B:()=>gCrate(),W:()=>gBarrier([160,158,152]),V:()=>gCar([90,110,150]),f:()=>fAsphalt(0)}},
 night:{lt:[.66,.7,.95,1],fog:'#2a1a44',fg:[8,42],wx:'rain',sky:{g:['#04050e','#171236','#4a2468','#8a3d86'],sun:[.3,.35,'#cfe0ff',.5,1],star:1,cloud:[.3,[90,70,140],.35],sil:'neon',gnd:'#161024'},
  t:{'#':()=>gNeon([70,76,96]),P:()=>gConcrete([70,72,84],{strip:[255,70,160]}),B:()=>gCrate(),W:()=>gBarrier([110,110,118]),V:()=>gCar([40,48,70]),f:()=>fAsphalt(1)}},
 moon:{lt:[1.1,1.1,1.16,1],fog:'#1b2130',fg:[34,130],wx:'',sky:{g:['#000003','#02030a','#07080f','#14161c'],sun:[.74,.22,'#ffffff',.9,1],star:2,cloud:null,sil:'moon',gnd:'#23252b',earth:[.3,.26]},
  t:{'#':()=>gPanel([150,156,168]),P:()=>gConcrete([138,142,150],{strip:[110,220,255]}),B:()=>gCorr([96,108,86],{ribs:6,rust:0}),f:()=>fRegolith()}},
 desert:{lt:[1.12,1.03,.88,1],fog:'#e3cb9c',fg:[12,60],wx:'sand',sky:{g:['#3f7fc4','#78a8d6','#d9d2b8','#f0dfb2'],sun:[.7,.3,'#fff2cc',.9],star:0,cloud:[.35,[255,250,240],.5],sil:'dunes',gnd:'#d6b884'},
  t:{'#':()=>gBlock([200,162,110]),P:()=>gBlock([214,178,128],{rows:7,cols:2}),B:()=>gCrate(),S:()=>gSand([170,148,98]),R:()=>gRock([156,122,88]),V:()=>gCar([96,104,70]),f:()=>fSand()}},
 dock:{lt:[.96,1,1.06,1],fog:'#adb8c2',fg:[10,52],wx:'',sky:{g:['#5f7388','#8497aa','#b9c4cc','#d3d9dd'],sun:[.3,.4,'#f4f6f8',.5],star:0,cloud:[.7,[210,218,226],.8],sil:'dock',gnd:'#4d5a66'},
  t:{'#':()=>gCorr([120,128,136],{ribs:20,rust:.6}),P:()=>gSteel([214,170,40]),B:()=>gCrate(),C:()=>gCorr([168,52,40],{door:1}),D:()=>gCorr([38,86,150],{door:1}),E:()=>gCorr([62,122,98],{door:1}),W:()=>gBarrier([140,142,146]),f:()=>fDock()}},
 snow:{lt:[.95,1,1.08,1],fog:'#dde7f2',fg:[8,46],wx:'snow',sky:{g:['#6f9fd6','#a3c3e6','#d7e5f4','#eef3fa'],sun:[.28,.32,'#ffffff',.6],star:0,cloud:[.45,[255,255,255],.6],sil:'alps',gnd:'#e8eef6'},
  t:{'#':()=>gLog([118,80,50]),P:()=>gBlock([128,128,134],{rows:8,cols:2}),B:()=>gCrate(),N:()=>gBark([78,58,42]),R:()=>gRock([196,204,216]),Y:()=>gHedge([54,92,60],{snow:1}),S:()=>gSand([180,176,160]),f:()=>fSnow()}},
 factory:{lt:[.98,.98,.9,1],fog:'#b4b8aa',fg:[8,44],wx:'ash',sky:{g:['#7c8884','#a2aca6','#c4c8bb','#d2d4c6'],sun:[.5,.4,'#f0eedd',.4],star:0,cloud:[.75,[170,178,172],.85],sil:'factory',gnd:'#5a5e56'},
  t:{'#':()=>gCorr([112,108,100],{ribs:16,rust:1.3}),P:()=>gSteel([200,160,34]),B:()=>gCrate(),C:()=>gCorr([88,98,102],{rust:1}),W:()=>gBarrier([130,128,122]),f:()=>fConcrete()}},
 forest:{lt:[.98,1.05,.93,1],fog:'#c8d8c6',fg:[6,38],wx:'pollen',sky:{g:['#6fa39c','#a4c6bb','#d3e2d2','#e3ecde'],sun:[.66,.3,'#fffbe0',.6],star:0,cloud:[.4,[255,255,250],.5],sil:'trees',gnd:'#4c6a40'},
  t:{'#':()=>gRock([112,108,98],{moss:1}),N:()=>gBark([84,62,44]),Y:()=>gHedge([46,84,40]),R:()=>gRock([104,112,96],{moss:1}),B:()=>gCrate(),S:()=>gSand([148,136,100]),f:()=>fGrass()}}};
const WCACHE={};
function worldTex(m,k){const id=(m.st||'city')+k,s=STY[m.st||'city'];return WCACHE[id]||(WCACHE[id]=(s.t[k]||s.t['#'])())}
// ──── 空 ────
function skyTex2(m){const st=STY[m.st||'city'],o=st.sky,W=isLite()?1024:2048,H=W/4,hz=Math.round(H*.66),R=mulb(31+(m.st||'').length*7),c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d');
 const g=x.createLinearGradient(0,0,0,hz);o.g.forEach((col,i)=>g.addColorStop(i/(o.g.length-1),col));x.fillStyle=g;x.fillRect(0,0,W,hz+2);
 if(o.star){for(let i=0;i<(o.star===2?900:420);i++){x.fillStyle=`rgba(255,255,255,${.25+R()*.75})`;x.beginPath();x.arc(R()*W,R()*hz*.92,R()<.05?1.8*W/2048+.6:.5*W/2048+.3,0,7);x.fill()}}
 if(o.earth){const ex=o.earth[0]*W,ey=o.earth[1]*H,er=H*.14,e=x.createRadialGradient(ex-er*.3,ey-er*.3,er*.1,ex,ey,er);e.addColorStop(0,'#9fd0ff');e.addColorStop(.5,'#2b6cc4');e.addColorStop(1,'#0a1d46');x.fillStyle=e;x.beginPath();x.arc(ex,ey,er,0,7);x.fill();x.save();x.beginPath();x.arc(ex,ey,er,0,7);x.clip();x.fillStyle='#ffffffaa';for(let i=0;i<14;i++){x.beginPath();x.ellipse(ex+(R()-.5)*er*1.6,ey+(R()-.5)*er*1.6,er*(.15+R()*.3),er*(.03+R()*.06),R()*3,0,7);x.fill()}x.fillStyle='#4a8a3a99';x.beginPath();x.ellipse(ex-er*.2,ey+er*.1,er*.35,er*.22,.4,0,7);x.fill();x.restore();const sh=x.createRadialGradient(ex+er*.6,ey+er*.3,er*.2,ex,ey,er*1.02);sh.addColorStop(0,'#0000');sh.addColorStop(1,'#000a');x.fillStyle=sh;x.beginPath();x.arc(ex,ey,er,0,7);x.fill()}
 // 太陽・月
 const sx=o.sun[0]*W,sy=o.sun[1]*H,sr=H*(o.sun[4]?.05:.035);x.save();x.globalCompositeOperation='lighter';const gl_=x.createRadialGradient(sx,sy,0,sx,sy,H*.5*(o.sun[3]));gl_.addColorStop(0,o.sun[2]+'cc');gl_.addColorStop(.12,o.sun[2]+'55');gl_.addColorStop(1,'#0000');x.fillStyle=gl_;x.fillRect(sx-H,sy-H,H*2,H*2);x.restore();x.fillStyle=o.sun[2];x.beginPath();x.arc(sx,sy,sr,0,7);x.fill();
 // 雲（低解像度で計算して引き伸ばす）
 if(o.cloud){const cw=isLite()?256:512,ch=cw/8*2.2|0;
  const cv=document.createElement('canvas');cv.width=cw;cv.height=ch;const cx=cv.getContext('2d'),im=cx.createImageData(cw,ch);for(let j=0;j<ch;j++)for(let i=0;i<cw;i++){const n=fbm(i/cw,j/ch,4,2,4),t=Math.max(0,Math.min(1,(n-(1-o.cloud[0]*.7))*3.4))*(1-Math.pow(j/ch,1.6)*.7),p=(j*cw+i)*4;im.data[p]=o.cloud[1][0]*(.8+.2*(1-j/ch));im.data[p+1]=o.cloud[1][1]*(.8+.2*(1-j/ch));im.data[p+2]=o.cloud[1][2];im.data[p+3]=t*255*o.cloud[2]}cx.putImageData(im,0,0);x.imageSmoothingEnabled=true;x.drawImage(cv,0,H*.04,W,hz*.9)}
 // 地平線のシルエット
 const sil=(col,top,jag,step,fill)=>{x.fillStyle=col;x.beginPath();x.moveTo(0,hz+4);for(let i=0;i<=W;i+=step)x.lineTo(i,hz-top-jag(i/W*Math.PI*2,i));x.lineTo(W,hz+4);x.closePath();x.fill()};
 const hazeY=H*.06;
 if(o.sil==='city'||o.sil==='neon'){const night=o.sil==='neon';for(let L=0;L<2;L++){const far=L===0;let bx=0;while(bx<W){const bw=(far?30:44)*(W/2048)*(.6+R()),bh=(far?H*.05:H*.04)+R()*(far?H*.1:H*.12);x.fillStyle=far?(night?'#201438':'#8a5a70'):(night?'#0b0818':'#3a2a46');x.fillRect(bx,hz-bh,bw,bh+6);if(!far||night){for(let k=0;k<bh/(7*W/2048);k++)for(let q=0;q<bw/(8*W/2048);q++)if(R()<(night?.45:.25)){x.fillStyle=night?(R()<.5?'#ffd27a':R()<.5?'#6fe3ff':'#ff5fb0'):'#ffcf8a';x.fillRect(bx+4+q*8*W/2048,hz-bh+5+k*7*W/2048,3*W/2048,3*W/2048)}}bx+=bw+R()*8*W/2048}}}
 else if(o.sil==='dunes'){sil('#c9aa78',H*.03,(a,i)=>Math.sin(a*3+1)*H*.02+Math.sin(a*7)*H*.01,8);sil('#e0c28a',H*.01,(a,i)=>Math.sin(a*5+2)*H*.015+Math.sin(a*11)*H*.006,6);x.fillStyle='#b99a6a';x.beginPath();x.moveTo(W*.1,hz);x.lineTo(W*.13,hz-H*.09);x.lineTo(W*.22,hz-H*.09);x.lineTo(W*.25,hz);x.fill()}
 else if(o.sil==='alps'){sil('#9fb4cf',H*.08,(a,i)=>Math.abs(Math.sin(a*4+.5))*H*.12+Math.sin(a*13)*H*.015,4);x.fillStyle='#ffffffcc';for(let i=0;i<W;i+=4){const yy=hz-H*.08-Math.abs(Math.sin(i/W*Math.PI*2*4+.5))*H*.12-Math.sin(i/W*Math.PI*2*13)*H*.015;x.fillRect(i,yy,4,H*.025)}
  for(let L=0;L<2;L++){x.fillStyle=L?'#1f3a30':'#4a6a60';for(let i=0;i<W;i+=7*W/2048*(L?1.4:1)){const hh=H*(L?.07:.045)*(.6+R()*.7);x.beginPath();x.moveTo(i,hz+3);x.lineTo(i+6*W/2048,hz-hh);x.lineTo(i+12*W/2048,hz+3);x.fill()}}}
 else if(o.sil==='trees'){for(let L=0;L<3;L++){x.fillStyle=['#8fae92','#5a8466','#2f5a3e'][L];for(let i=-20;i<W+20;i+=(12-L*3)*W/2048){const hh=H*(.06+L*.025)*(.5+R()*.9),ww=(14+L*5)*W/2048;x.beginPath();x.ellipse(i,hz-hh*.55,ww,hh,0,0,7);x.fill()}}}
 else if(o.sil==='dock'){x.fillStyle='#6f8294';x.fillRect(0,hz-H*.012,W,H*.02);for(let k=0;k<5;k++){const cx0=R()*W,hh=H*(.16+R()*.08);x.strokeStyle='#4b5a68';x.lineWidth=3*W/2048;x.beginPath();x.moveTo(cx0,hz);x.lineTo(cx0,hz-hh);x.lineTo(cx0+hh*.9,hz-hh);x.moveTo(cx0+hh*.9,hz-hh);x.lineTo(cx0+hh*.9,hz-hh*.7);x.moveTo(cx0,hz-hh);x.lineTo(cx0-hh*.25,hz-hh*.9);x.stroke()}let bx=0;while(bx<W){const bw=(16+R()*30)*W/2048,bh=H*(.02+R()*.04);x.fillStyle=['#8a4a42','#486a8a','#5a8a72','#9a8a52'][Math.floor(R()*4)];x.fillRect(bx,hz-bh,bw,bh);bx+=bw+2}}
 else if(o.sil==='factory'){x.fillStyle='#6b706a';let bx=0;while(bx<W){const bw=(40+R()*70)*W/2048,bh=H*(.03+R()*.05);x.fillRect(bx,hz-bh,bw,bh);bx+=bw+4*W/2048}for(let k=0;k<7;k++){const cx0=R()*W,ch=H*(.14+R()*.1),cw=(8+R()*6)*W/2048;x.fillStyle='#585d58';x.fillRect(cx0,hz-ch,cw,ch);x.fillStyle='#9aa09a66';for(let q=0;q<5;q++){x.beginPath();x.ellipse(cx0+cw/2+q*4,hz-ch-q*H*.03,cw*(.9+q*.5),H*.025,0,0,7);x.fill()}}}
 else if(o.sil==='moon'){sil('#2c2f38',H*.05,(a,i)=>Math.abs(Math.sin(a*5+1))*H*.07+Math.abs(Math.sin(a*17))*H*.012,5);sil('#3a3e48',H*.02,(a,i)=>Math.abs(Math.sin(a*9))*H*.03,5)}
 // 地平線の霞と、その下の地面
 const hg=x.createLinearGradient(0,hz-hazeY*2,0,hz+2);hg.addColorStop(0,'#0000');hg.addColorStop(1,st.fog+'dd');x.fillStyle=hg;x.fillRect(0,hz-hazeY*2,W,hazeY*2+2);
 const gg=x.createLinearGradient(0,hz,0,H);gg.addColorStop(0,st.fog);gg.addColorStop(.25,o.gnd);gg.addColorStop(1,o.gnd);x.fillStyle=gg;x.fillRect(0,hz,W,H-hz);return c}
// ──── 天気 ────
const WXC={dust:{n:34,sz:.05,col:[1,.85,.7,.35],v:[.15,.05,.05]},rain:{n:130,sz:.012,col:[.75,.82,1,.4],v:[.1,-16,.1],line:.55},sand:{n:50,sz:.05,col:[.95,.85,.65,.45],v:[2.4,0,.6]},snow:{n:120,sz:.07,col:[1,1,1,.9],v:[.5,-1.7,.3]},ash:{n:40,sz:.05,col:[.8,.8,.75,.5],v:[.2,.35,.15]},pollen:{n:36,sz:.05,col:[1,1,.75,.55],v:[.15,.08,.1]}};

const DIFF=[{n:'かんたん',react:.75,acc:.3,dmg:.4,mul:1},{n:'ふつう',react:.5,acc:.45,dmg:.55,mul:1.3},{n:'つよい',react:.3,acc:.62,dmg:.75,mul:1.6}];
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const clamp=(v,a,b)=>v<a?a:v>b?b:v,rand=(a,b)=>a+Math.random()*(b-a),pickA=a=>a[rnd(a.length)];
// ── 保存 ──
function G(){const g=stats.guns||(stats.guns={});g.list||(g.list=[]);g.eq||(g.eq=['base','']);g.seq||(g.seq=1);g.map|=0;g.diff??=0;g.auto??=1;g.sens??=1;return g}
let art=null;const arts=()=>{if(!art)try{art=JSON.parse(localStorage.getItem(ART_KEY))||{}}catch{art={}}return art};
const saveArt=()=>{try{localStorage.setItem(ART_KEY,JSON.stringify(arts()));return true}catch{return false}};
// ══ 実在風の銃カタログ(100種)と写実レンダラ ══
// 100種の銃カタログ: 名前|ランク(0=N..4=UR)|タイプ|威力×|連射×|装弾×|見た目
// 見た目 col=色 L=長さ st=銃床 mg=弾倉 op=照準器 mz=銃口 hg=ハンドガード bp=ブルパップ fg=前部グリップ hv=重量級
const MODEL_SRC=`
M1911|0|pistol|1.25|.8|.6|col=sil,L=.95
G-17|0|pistol|1|1.1|1.3|col=blk
M9|0|pistol|1.05|1|1.1|col=blk,L=1.05
P-226|1|pistol|1.05|1|1.1|col=gry
CZ-75|1|pistol|1|1.05|1.2|col=blk,L=1.02
U-45|1|pistol|1.2|.9|.9|col=blk,L=1.05
マカロフ|0|pistol|.9|1|.7|col=blk,L=.85
トカレフTT|0|pistol|1.05|.95|.7|col=blk,L=.95
ファイブセブン|2|pistol|.95|1.15|1.7|col=blk,L=1.05
デザートホーク|2|pistol|1.95|.6|.55|col=gry,L=1.15,hv=1
ストライカーP|1|pistol|1.1|1|1|col=oli,L=1
93R|3|pistol|.8|1.9|1.3|col=blk,L=1.05,mz=comp
G18フルオート|3|pistol|.75|2|1.8|col=blk,L=1,mg=ext
ゴールデンM1911|4|pistol|1.5|1.05|.9|col=gld,L=.95
ピースメーカー|0|revolver|.9|.9|1|col=sil,L=1,wd=1
チーフスペシャル|0|revolver|.75|1.1|.8|col=gry,L=.7
M10リボルバー|1|revolver|.95|1|1|col=gry,L=.95
M29マグナム|2|revolver|1.4|.8|1|col=sil,L=1.25,hv=1
レイジングブル|3|revolver|1.55|.85|1|col=sil,L=1.3,hv=1,op=red
ハンターM500|3|revolver|1.9|.7|.9|col=gry,L=1.45,hv=1
MP-5|1|smg|1|1|1|col=blk,st=tele,mg=curved,hg=tube
MP5SD|2|smg|1|.95|1|col=blk,st=tele,mg=curved,hg=tube,mz=supp
UMP-45|1|smg|1.35|.8|.85|col=blk,st=tele,mg=std,hg=none,op=red
MP7|2|smg|.9|1.2|1|col=blk,st=tele,mg=short,hg=rail,op=red
P-90|3|smg|.95|1.25|1.6|col=gry,st=bp,mg=top,hg=none,op=red,bp=1
ベクター|3|smg|1|1.45|.9|col=tan,st=fold,mg=std,hg=none,op=red
MAC-10|0|smg|.95|1.2|.9|col=blk,st=wire,mg=std,hg=none,L=.7
ウージー|0|smg|1|.95|.9|col=blk,st=wire,mg=std,hg=none,L=.9
ミニウージー|0|smg|.9|1.15|.8|col=blk,st=wire,mg=std,hg=none,L=.75
スコーピオン|0|smg|.85|1.1|.75|col=blk,st=wire,mg=curved,hg=none,L=.75
PPSh-41|0|smg|.95|1.05|2.2|col=wood,st=wood,mg=drum,hg=tube
トンプソン|1|smg|1.3|.8|1.1|col=wood,st=wood,mg=drum,hg=wood,fg=1
MP9|1|smg|.85|1.3|.8|col=blk,st=fold,mg=std,hg=none,L=.8
ビゾン|1|smg|.9|1.05|1.8|col=blk,st=fold,mg=helix,hg=tube
PP-2000|2|smg|.95|1.1|.9|col=blk,st=fold,mg=std,hg=none,L=.85,op=red
ステンMk2|0|smg|.9|1|.9|col=gry,st=wire,mg=side,hg=tube,L=1.1
AK-47|1|ar|1.2|.85|1|col=wood,st=wood,mg=ak,hg=ak
AKM|1|ar|1.15|.9|1|col=wood,st=wood,mg=ak,hg=ak,mz=brake
AK-74|1|ar|1.05|1|1.1|col=wood,st=wood,mg=ak,hg=ak,mz=brake
AK-12|2|ar|1.1|1.05|1.1|col=blk,st=fold,mg=ak,hg=rail,mz=brake,op=red
AN-94|3|ar|1.1|1|1.1|col=blk,st=fix,mg=ak,hg=ak,mz=brake
M4A1|2|ar|1|1.1|1|col=blk,st=tele,mg=std,hg=rail,op=red
M16A4|1|ar|1.05|.95|1|col=blk,st=fix,mg=std,hg=vent,op=carry
HK416|3|ar|1.05|1.1|1|col=gry,st=tele,mg=std,hg=rail,op=acog,mz=flash
SCAR-H|3|ar|1.3|.9|.9|col=tan,st=tele,mg=std,hg=rail,op=acog,mz=brake
G36C|2|ar|.95|1.1|1.2|col=blk,st=fold,mg=clear,hg=ak,op=carry,L=.85
AUG-A1|3|ar|1|1.1|1.1|col=oli,st=bp,mg=clear,hg=none,op=acog,bp=1
FAMAS|2|ar|.9|1.5|1|col=oli,st=bp,mg=std,hg=none,op=carry,bp=1
TAR-21|3|ar|1|1.15|1|col=tan,st=bp,mg=std,hg=none,op=red,bp=1
ACR|3|ar|1.1|1.05|1|col=tan,st=tele,mg=std,hg=rail,op=acog,mz=brake
SG-553|2|ar|1|1.1|1|col=blk,st=fold,mg=std,hg=ak,op=red,L=.9
FAL|1|ar|1.35|.85|.9|col=blk,st=fix,mg=std,hg=vent,op=carry
G3A3|1|ar|1.35|.85|.9|col=gry,st=fix,mg=std,hg=vent,mz=flash
Type-95|2|ar|1|1.05|1.1|col=oli,st=bp,mg=std,hg=none,op=carry,bp=1
M249|2|lmg|1|1|.9|col=blk,st=fix,mg=box,hg=tube,op=carry,hv=1
PKM|2|lmg|1.2|.9|1.1|col=blk,st=fix,mg=box,hg=tube,hv=1
RPK|1|lmg|1.05|.9|.7|col=wood,st=wood,mg=drum,hg=ak,L=1.1
MG42|3|lmg|1.2|1.25|1.1|col=gry,st=wood,mg=belt,hg=vent,hv=1
M60|2|lmg|1.2|.85|1|col=blk,st=wood,mg=box,hg=tube,hv=1
ネゲヴ|3|lmg|1|1.1|1.2|col=oli,st=fix,mg=box,hg=tube,op=red,hv=1
Mk46|3|lmg|.95|1.2|1|col=blk,st=tele,mg=box,hg=rail,op=acog,hv=1
ブレン|1|lmg|1.1|.8|.5|col=oli,st=wood,mg=top,hg=tube,hv=1
SKS|0|dmr|1|1|.8|col=wood,st=wood,mg=fixed,hg=wood,op=iron
M1ガーランド|1|dmr|1.1|.9|.7|col=wood,st=wood,mg=none,hg=wood,op=iron
SVD|1|dmr|1.1|1|.9|col=wood,st=wood,mg=ak,hg=skel,op=scope
M14EBR|2|dmr|1.15|1|1|col=blk,st=tele,mg=std,hg=rail,op=scope
SR-25|3|dmr|1.1|1.1|1|col=blk,st=fix,mg=std,hg=rail,op=scope
Mk14|3|dmr|1.2|1.05|1|col=tan,st=tele,mg=std,hg=rail,op=scope,mz=brake
VSS|3|dmr|.95|1.15|1|col=blk,st=skel,mg=std,hg=none,op=scope,mz=supp,L=.9
G3SG/1|2|dmr|1.2|1|1|col=blk,st=fix,mg=std,hg=vent,op=scope
870ポンプ|0|shot|1|.9|.8|col=wood,st=wood,mg=tube,hg=pump
M-500|0|shot|.95|1|1|col=blk,st=fix,mg=tube,hg=pump
SPAS-12|2|shot|1.2|.95|.9|col=blk,st=fold,mg=tube,hg=pump
M4スーパー90|3|shot|1.1|1.5|1|col=blk,st=fix,mg=tube,hg=semi
水平二連|1|shot|1.25|.8|.35|col=wood,st=wood,mg=none,hg=break
ソードオフ|1|shot|1.2|1|.35|col=wood,st=none,mg=none,hg=break,L=.6
KSG|3|shot|1|.95|1.8|col=blk,st=fix,mg=tube,hg=pump,bp=1
ウィンチェスター1897|1|shot|1.15|.85|.85|col=wood,st=wood,mg=tube,hg=pump,L=1.1
AA-12|3|asg|1|1.2|1.3|col=blk,st=fix,mg=drum,hg=tube,fg=1
USAS-12|3|asg|1.05|1.05|1.4|col=blk,st=fix,mg=drum,hg=tube,op=carry
ストライカー12|2|asg|1.1|.85|.7|col=blk,st=wire,mg=cyl,hg=tube
ジャックハンマー|4|asg|1.2|1.2|1.6|col=gld,st=fix,mg=drum,hg=tube,op=red
サイガ12FA|2|asg|.95|1.1|1|col=blk,st=fold,mg=box,hg=ak
SPAS-15|3|asg|1.15|.95|1|col=blk,st=fold,mg=box,hg=pump
AA-12カスタム|4|asg|1.25|1.3|1.5|col=tan,st=fix,mg=drum,hg=tube,fg=1,op=acog,mz=brake
ドラムブレイカー|1|asg|.9|1|1.8|col=oli,st=fix,mg=drum,hg=tube
モシン・ナガン|0|snipe|1|.9|1.2|col=wood,st=wood,mg=fixed,hg=wood,op=iron
M70ハンター|0|snipe|.9|1|1|col=wood,st=wood,mg=none,hg=wood,op=scope
Kar98k|1|snipe|1.1|.95|1.2|col=wood,st=wood,mg=fixed,hg=wood,op=iron
SSG-08|1|snipe|.95|1.05|1|col=blk,st=fix,mg=none,hg=none,op=scope
M24|2|snipe|1.05|1|1|col=blk,st=fix,mg=none,hg=none,op=scope
M40A5|2|snipe|1.1|1|1|col=oli,st=fix,mg=none,hg=none,op=scope
L96|2|snipe|1.05|.95|1|col=oli,st=fix,mg=none,hg=none,op=scope
R93|2|snipe|1.15|1.1|1|col=blk,st=fix,mg=none,hg=none,op=scope
AWM|3|snipe|1.2|.9|1|col=oli,st=fix,mg=none,hg=none,op=scope,mz=brake,bp=0
PSG-1|3|snipe|.95|1.45|1.8|col=blk,st=fix,mg=std,hg=none,op=scope
M110|3|snipe|1|1.4|1.6|col=blk,st=tele,mg=std,hg=rail,op=scope,mz=supp
バレットM82|4|snipe|1.5|.9|2.5|col=tan,st=fix,mg=std,hg=none,op=scope,mz=brake,hv=1
対物ライフルAMR|4|snipe|1.65|.75|1.25|col=oli,st=fix,mg=std,hg=none,op=scope,mz=brake,hv=1
TAC-50|4|snipe|1.55|.8|1|col=tan,st=fix,mg=none,hg=none,op=scope,mz=brake,hv=1
`.trim().split('\n').map(l=>{const [n,t,c,d,r,m,sp]=l.split('|'),o={};sp.split(',').forEach(kv=>{const [k,v]=kv.split('=');o[k]=isNaN(+v)?v:+v});return{n,tier:+t,t:c,d:+d,r:+r,m:+m,sp:o}});

// ── 写実の銃レンダラ(銃口は左・銃身の中心線が y=0) ──
const PAL={blk:['#6b707a','#2d3037','#0d0f13'],gry:['#a9afba','#5f6571','#2a2e37'],sil:['#f6f8fb','#aeb4bf','#444a56'],tan:['#e8d8a6','#b59d64','#6a5731'],oli:['#93a070','#5a6443','#2b3320'],gld:['#fff6b8','#e6bc3e','#7b5a14'],wood:['#d29a64','#8e5833','#3d2213'],steel:['#929aa6','#4c525d','#1d2027'],glass:['#aef0ff','#3a7ea6','#0b2234']};
function realGun(x,m,col){
 const o=m.sp,t=m.t,body=PAL[o.col==='wood'?'blk':o.col||'blk'],wd=PAL.wood,fur=o.col==='wood'?wd:body,blk=PAL.blk,met=PAL.steel,L=o.L||1;
 const fl=(a,b,p)=>{const q=x.createLinearGradient(0,a,0,b);q.addColorStop(0,p[0]);q.addColorStop(.38,p[1]);q.addColorStop(1,p[2]);return q};
 const ln=(w='rgba(0,0,0,.62)',k=1.1)=>{x.lineWidth=k;x.strokeStyle=w;x.stroke()};
 const REC=x.__rec;
 const R=(a,b,w,h,p,r=2)=>{if(w<=0||h<=0)return;if(REC){REC.push({t:'R',a,b,w,h,p});return}x.beginPath();x.roundRect(a,b,w,h,r);x.fillStyle=fl(b,b+h,p);x.fill();ln();x.fillStyle='rgba(255,255,255,.22)';x.fillRect(a+1,b+.8,Math.max(0,w-2),1.2);if(p===wd){x.strokeStyle='rgba(60,25,8,.35)';x.lineWidth=.8;for(let k=1;k<4;k++){x.beginPath();x.moveTo(a+2,b+h*k/4);x.lineTo(a+w-2,b+h*k/4+(k%2?1.5:-1.5));x.stroke()}}};
 const P=(pts,p)=>{if(REC){REC.push({t:'P',pts,p});return}x.beginPath();pts.forEach(([a,b],i)=>i?x.lineTo(a,b):x.moveTo(a,b));x.closePath();const ys=pts.map(q=>q[1]);x.fillStyle=fl(Math.min(...ys),Math.max(...ys),p);x.fill();ln();if(p===wd){x.strokeStyle='rgba(60,25,8,.3)';x.lineWidth=.8;const y0=Math.min(...ys),y1=Math.max(...ys),x0=Math.min(...pts.map(q=>q[0])),x1=Math.max(...pts.map(q=>q[0]));for(let k=1;k<4;k++){x.beginPath();x.moveTo(x0+3,y0+(y1-y0)*k/4);x.lineTo(x1-3,y0+(y1-y0)*k/4+(k%2?2:-2));x.stroke()}}};
 const C=(cx,cy,r,p)=>{if(REC){REC.push({t:'C',cx,cy,r,p});return}x.beginPath();x.arc(cx,cy,r,0,7);x.fillStyle=fl(cy-r,cy+r,p);x.fill();ln()};
 const out={W:0,gx:0,gy:0,fx:0,fy:0,mz:0};
 const mzdev=(e,y=0)=>{const k=o.mz;if(k==='supp'){R(-46,y-7,48,14,blk,6);x.fillStyle='rgba(0,0,0,.35)';for(let i=0;i<5;i++)x.fillRect(-42+i*9,y-6,1.4,12);out.mz=46}else if(k==='brake'){R(-14,y-6,18,12,blk,2);x.fillStyle='#000a';for(let i=0;i<3;i++)x.fillRect(-11+i*5,y-6,2.2,12);out.mz=14}else if(k==='flash'){P([[-12,y-3],[2,y-5],[2,y+5],[-12,y+3]],blk);for(let i=0;i<3;i++){x.fillStyle='#000a';x.fillRect(-10+i*4,y-4,1.6,8)}out.mz=12}else if(k==='comp'){R(-10,y-6,12,12,blk,2);x.fillStyle='#000a';x.fillRect(-6,y-6,3,4);out.mz=10}};
 const optic=(ox,top)=>{const k=o.op;if(!k)return;const y=top;if(k==='iron'){R(ox+6,y-7,4,8,blk,1);R(ox+100,y-5,6,6,blk,1)}else if(k==='red'){R(ox,y-14,30,6,blk,2);R(ox+2,y-24,26,13,blk,3);x.fillStyle='rgba(120,220,255,.55)';x.fillRect(ox+22,y-22,5,10);C(ox+24.5,y-17,1.6,['#ff6a6a','#ff3030','#a00'])}else if(k==='acog'){R(ox-2,y-10,36,5,blk,1);R(ox,y-24,40,15,blk,5);C(ox+40,y-16,7.5,PAL.glass);C(ox+2,y-16,5.5,['#ccc','#667','#223']);x.fillStyle='#ffb347';x.fillRect(ox+14,y-27,6,3)}else if(k==='scope'){R(ox,y-10,14,6,blk,1);R(ox+46,y-10,14,6,blk,1);R(ox-8,y-24,86,15,blk,6);C(ox+78,y-16.5,9.5,PAL.glass);C(ox-8,y-16.5,7,['#bbb','#556','#112']);R(ox+30,y-30,12,7,blk,3)}else if(k==='carry'){P([[ox,y],[ox+6,y-17],[ox+40,y-17],[ox+46,y]],body);x.fillStyle='#0008';x.fillRect(ox+12,y-12,22,5)}};
 const stock=(ex,y0)=>{const k=o.st,h=26;if(k==='fix'||k==='wood'){P([[ex,y0-8],[ex+30,y0-10],[ex+112,y0-16],[ex+118,y0+30],[ex+30,y0+14],[ex,y0+8]],k==='wood'?wd:body);R(ex+112,y0-18,8,50,blk,2);out.W=ex+120}else if(k==='tele'){R(ex,y0-7,70,12,blk,3);P([[ex+66,y0-12],[ex+100,y0-15],[ex+102,y0+26],[ex+68,y0+18]],body);R(ex+100,y0-15,6,42,blk,2);out.W=ex+106}else if(k==='fold'){R(ex,y0-5,78,5,blk,1);R(ex+74,y0-10,7,40,blk,2);R(ex+4,y0+5,72,3,blk,1);out.W=ex+82}else if(k==='wire'){x.strokeStyle='#15171c';x.lineWidth=3;x.beginPath();x.moveTo(ex,y0-4);x.lineTo(ex+70,y0-4);x.lineTo(ex+78,y0+28);x.lineTo(ex+20,y0+10);x.stroke();R(ex+72,y0-6,7,36,blk,2);out.W=ex+80}else if(k==='skel'){P([[ex,y0-8],[ex+60,y0-12],[ex+100,y0-14],[ex+102,y0+28],[ex+80,y0+28],[ex+60,y0+8],[ex,y0+4]],body);x.fillStyle='#0b0d12';x.beginPath();x.ellipse(ex+52,y0+4,22,6,0,0,7);x.fill();out.W=ex+102}else out.W=ex};
 const mag=(mx,my,k,h=44)=>{if(k==='std'){P([[mx,my],[mx+20,my],[mx+25,my+h],[mx+5,my+h]],blk);R(mx+3,my+h-4,24,5,met,1)}else if(k==='short'){P([[mx,my],[mx+17,my],[mx+19,my+30],[mx+3,my+30]],blk)}else if(k==='curved'){P([[mx,my],[mx+19,my],[mx+19,my+22],[mx+8,my+h],[mx-6,my+h-2],[mx-2,my+22]],blk)}else if(k==='ak'){P([[mx+4,my],[mx+24,my],[mx+22,my+16],[mx+12,my+h+2],[mx-8,my+h+10],[mx-8,my+h-2],[mx-1,my+16]],blk);x.strokeStyle='#fff2';x.lineWidth=1;x.beginPath();x.moveTo(mx+6,my+4);x.lineTo(mx-4,my+h+4);x.stroke()}else if(k==='clear'){P([[mx,my],[mx+20,my],[mx+22,my+h-4],[mx+2,my+h-4]],['rgba(150,160,170,.75)','rgba(90,100,112,.8)','rgba(40,45,55,.9)']);x.fillStyle='#d8b34a';for(let i=0;i<4;i++)x.fillRect(mx+5,my+6+i*8,10,4)}else if(k==='drum'){C(mx+12,my+22,27,blk);C(mx+12,my+22,16,['#555a63','#2a2d33','#0d0f13']);x.fillStyle='#fff3';for(let i=0;i<10;i++){x.beginPath();x.arc(mx+12+Math.cos(i*.63)*21,my+22+Math.sin(i*.63)*21,1.6,0,7);x.fill()}}else if(k==='box'){R(mx-6,my,44,38,blk,4);x.fillStyle='#fff2';x.fillRect(mx,my+6,32,2);R(mx+4,my+34,34,7,met,2)}else if(k==='helix'){R(mx-60,my-8,86,14,blk,6);x.strokeStyle='#fff2';for(let i=0;i<9;i++){x.beginPath();x.moveTo(mx-54+i*9,my-7);x.lineTo(mx-48+i*9,my+5);x.stroke()}}else if(k==='top'){R(mx-4,my-34,26,13,blk,2)}else if(k==='side'){R(mx-30,my-20,34,8,blk,1)}else if(k==='belt'){R(mx-4,my,34,26,blk,3);x.strokeStyle='#d8b34a';x.lineWidth=3;x.beginPath();x.moveTo(mx+30,my+6);x.quadraticCurveTo(mx+50,my+40,mx+22,my+56);x.stroke()}else if(k==='cyl'){}};
 const grip=(gx,gy,len=40)=>{P([[gx,gy],[gx+22,gy],[gx+30,gy+len],[gx+12,gy+len+3],[gx-6,gy+len-2]],o.col==='wood'?wd:blk);x.strokeStyle='rgba(255,255,255,.16)';x.lineWidth=1;for(let i=1;i<5;i++){x.beginPath();x.moveTo(gx+1+i*.8,gy+i*7);x.lineTo(gx+22+i*1.7,gy+i*7);x.stroke()}out.gx=gx+14;out.gy=gy+16};
 if(t==='pistol'){const w=Math.round(124*L);mzdev();R(0,-13,w,19,body,3);x.fillStyle='#0007';for(let i=0;i<6;i++)x.fillRect(w-34+i*4.5,-11,1.6,15);R(4,6,w-10,10,body,2);R(w*.45,6,12,5,blk,1);P([[w-44,6],[w-12,6],[w-4,52],[w-34,54]],o.col==='gld'?body:blk);x.strokeStyle='rgba(255,255,255,.15)';for(let i=1;i<6;i++){x.beginPath();x.moveTo(w-42+i*1.6,6+i*8);x.lineTo(w-12+i*1.6,6+i*8);x.stroke()}x.strokeStyle='#111';x.lineWidth=2.5;x.beginPath();x.moveTo(w*.42,6);x.quadraticCurveTo(w*.42,26,w*.55,22);x.lineTo(w-46,16);x.stroke();R(w-10,-16,6,4,blk,1);R(4,-17,4,4,blk,1);if(o.op==='red')R(w*.45,-22,26,9,blk,2);if(o.mg==='ext')R(w-34,50,22,34,blk,2);out.W=w;out.gx=w-22;out.gy=24;out.fx=out.gx;out.fy=out.gy}
 else if(t==='revolver'){const bl=Math.round(70*L),cx=bl;mzdev();R(0,-7,bl,13,body,2);R(0,-12,5,5,blk,1);R(bl*.3,6,bl*.65,9,body,2);R(cx,-17,36,32,body,6);x.strokeStyle='rgba(0,0,0,.5)';for(let i=0;i<3;i++){x.beginPath();x.moveTo(cx+6+i*10,-15);x.lineTo(cx+6+i*10,13);x.stroke()}P([[cx+36,-17],[cx+66,-14],[cx+70,0],[cx+60,20],[cx+36,16]],body);P([[cx+60,-14],[cx+72,-22],[cx+76,-14]],blk);if(o.wd||o.col==='sil')P([[cx+46,6],[cx+78,2],[cx+90,56],[cx+60,62]],wd);else P([[cx+46,6],[cx+78,2],[cx+90,56],[cx+60,62]],blk);x.strokeStyle='#111';x.lineWidth=2.5;x.beginPath();x.moveTo(cx+36,12);x.quadraticCurveTo(cx+40,32,cx+52,28);x.stroke();if(o.op==='red')R(cx+4,-30,28,10,blk,2);out.W=cx+90;out.gx=cx+66;out.gy=26;out.fx=out.gx;out.fy=out.gy}
 else if(t==='shot'&&o.hg==='break'){const bl=Math.round(150*L);mzdev();R(0,-9,bl,8,met,2);R(0,0,bl,8,met,2);x.fillStyle='#0006';x.fillRect(4,-1,bl-8,1.5);R(bl*.4,8,bl*.33,13,o.col==='wood'?wd:blk,5);R(bl,-16,50,32,body,5);C(bl+2,6,4,met);R(bl+10,-22,8,8,blk,2);if(o.st==='none'){P([[bl+46,-8],[bl+66,-6],[bl+84,48],[bl+60,52]],wd);out.W=bl+84}else{stock(bl+46,0);P([[bl+44,-8],[bl+70,-12],[bl+110,-14],[bl+116,24],[bl+60,16]],wd)}x.strokeStyle='#111';x.lineWidth=2.5;x.beginPath();x.moveTo(bl+10,16);x.quadraticCurveTo(bl+14,34,bl+28,30);x.stroke();out.gx=bl+50;out.gy=14;out.fx=bl*.55;out.fy=14}
 else if(t==='shot'){const bl=Math.round(150*L),pump=o.hg==='pump';mzdev();R(0,-6,bl+10,12,met,2);R(0,-12,5,6,blk,1);if(o.mg==='tube')R(0,7,bl-6,10,blk,4);if(pump){R(bl*.34,6,bl*.3,17,o.col==='wood'?wd:body,3);x.strokeStyle='#0007';for(let i=0;i<7;i++){x.beginPath();x.moveTo(bl*.36+i*bl*.04,8);x.lineTo(bl*.36+i*bl*.04,21);x.stroke()}}else if(o.hg==='semi'){R(bl*.28,6,bl*.42,16,body,4)}R(bl,-14,70,30,body,4);x.fillStyle='#0008';x.fillRect(bl+10,-6,22,3);if(o.col==='wood'&&o.st==='wood')R(bl*.36,6,bl*.3,15,wd,3);grip(bl+56,10,38);stock(bl+70,0);if(o.bp){}optic(bl+10,-14);out.fx=bl*.5;out.fy=14}
 else if(t==='asg'||t==='lmg'||t==='ar'||t==='dmr'||t==='smg'||t==='snipe'||t==='shot'){
  const bp=!!o.bp,hv=!!o.hv;let hgl,rec,gb;
  if(t==='smg'){hgl=Math.round(70*L);rec=96}else if(t==='snipe'){hgl=Math.round((o.hg==='rail'?96:o.hg==='wood'?108:70)*L)+30;rec=70}else if(t==='lmg'){hgl=Math.round(112*L);rec=100}else if(t==='asg'){hgl=Math.round(84*L);rec=100}else{hgl=Math.round((t==='dmr'?112:98)*L);rec=96}
  if(bp){hgl=Math.round(20*L);rec=150}
  mzdev();const by=-3;R(0,by,hgl+8,6,met,2);
  if(!bp&&t!=='snipe'||t==='snipe'&&o.hg!=='none'){const h=o.hg,y0=-9,hh=t==='lmg'?20:15;if(h==='ak'){R(hgl*.3,y0-4,hgl*.66,6,met,2);R(hgl*.32,y0+2,hgl*.7,hh,wd,3);R(hgl*.2,y0-9,5,10,blk,1);R(10,y0-5,6,10,blk,1)}else if(h==='rail'||h==='vent'){R(hgl*.16,y0-1,hgl*.88,hh+3,body,3);x.fillStyle='#0008';for(let i=0;i<7;i++)x.fillRect(hgl*.22+i*(hgl*.1),y0+3,hgl*.05,hh-5);x.fillStyle='#fff3';for(let i=0;i<12;i++)x.fillRect(hgl*.16+i*(hgl*.07),y0-3,3,2);R(hgl*.04,y0-6,6,7,blk,1)}else if(h==='tube'||h==='vent'){R(hgl*.1,y0,hgl*.95,hh,body,6);x.fillStyle='#000a';for(let i=0;i<6;i++){x.beginPath();x.ellipse(hgl*.2+i*hgl*.13,y0+hh/2,3,4,0,0,7);x.fill()}if(t==='lmg')R(4,y0-8,6,10,blk,1)}else if(h==='wood'||h==='skel'){R(hgl*.28,y0+1,hgl*.78,hh-1,h==='wood'?wd:body,4)}else if(h==='pump'){R(hgl*.3,y0+4,hgl*.5,hh,body,3)}}
  const rx=hgl,rt=-17;if(bp){P([[rx,rt+3],[rx+rec*.62,rt-1],[rx+rec,rt+8],[rx+rec-4,rt+36],[rx,rt+30]],body);R(rx+rec*.2,rt+14,rec*.4,5,blk,2);R(rx+rec-6,rt+8,8,28,blk,3);}else{R(rx,rt,rec,22,body,3);R(rx+4,rt+20,rec-8,13,body,3);x.fillStyle='#000a';x.fillRect(rx+rec*.52,rt+7,18,3.5)}
  if(o.op!=='iron'||t!=='snipe')optic(rx+6,rt);else optic(rx,rt);
  if(o.op==='iron'&&t!=='snipe'){R(rx+6,rt-7,3,8,blk,1);R(6,rt+6,3,8,blk,1)}
  if(t==='snipe'){x.strokeStyle='#15171c';x.lineWidth=3.2;x.beginPath();x.moveTo(rx+rec*.55,rt+3);x.lineTo(rx+rec*.55+10,rt-9);x.stroke();C(rx+rec*.55+11,rt-10,3.5,met)}
  if(t==='asg'&&o.fg||t==='dmr'&&o.fg||o.fg){R(hgl*.55,10,10,22,blk,2)}
  if(t==='lmg'){x.strokeStyle='#222';x.lineWidth=2.5;x.beginPath();x.moveTo(hgl*.25,8);x.lineTo(hgl*.1,38);x.moveTo(hgl*.28,8);x.lineTo(hgl*.2,40);x.stroke()}
  const gx=bp?rx+34:rx+rec-26,mx=bp?rx+rec-48:rx+rec*.28;
  if(t==='snipe'&&(o.mg==='none'||o.mg==='fixed')){if(o.mg==='fixed')R(mx,rt+30,28,9,blk,2)}else mag(mx,rt+30,o.mg==='belt'?'belt':o.mg||'std',t==='lmg'?36:44);
  if(t!=='snipe'||o.st!=='fix')grip(gx,rt+30,42);else grip(gx,rt+30,40);
  const sx=bp?rx+rec:rx+rec;
  if(!bp){if(o.st==='tele'||o.st==='fold'||o.st==='skel'||o.st==='wire'||o.st==='fix'||o.st==='wood')stock(sx,rt+8);else out.W=sx+2}else{out.W=rx+rec+2}
  if(o.st==='wood'&&t==='snipe'){}
  out.fx=bp?rx-10:t==='lmg'?hgl*.45:hgl*.55;out.fy=bp?10:(o.mg==='drum'?4:12);if(bp)out.fx=rx-6;
  if(!out.gx)out.gx=gx+14,out.gy=rt+46;
  if(o.mg==='drum'||o.mg==='box'||o.mg==='cyl')out.fx=hgl*.62
 }
 return out}
const MCAP={pistol:2.1,revolver:1.9,smg:1.45,ar:1.2,lmg:1.1,dmr:1.15,shot:1.2,asg:1.15,snipe:1.1};
function paintGun(c,m,rar,hands,rc){const x=c.getContext('2d');x.clearRect(0,0,360,220);x.lineJoin='round';x.lineCap='round';
 const tmp=document.createElement('canvas');tmp.width=360;tmp.height=220;const tx0=tmp.getContext('2d');tx0.lineJoin='round';
 const o=realGun(tx0,m);const wid=o.W+o.mz+4,sc=Math.min(MCAP[m.t]||1.2,(hands?330:338)/wid);tx0.clearRect(0,0,360,220);
 const tx=(hands?20:12)+o.mz*sc,ty=m.t==='pistol'||m.t==='revolver'?78:(hands?88:96);
 tx0.save();tx0.translate(tx,ty);tx0.scale(sc,sc);const o2=realGun(tx0,m);tx0.restore();
 tx0.save();tx0.globalCompositeOperation='source-atop';const gg=tx0.createLinearGradient(0,ty-30*sc,0,ty+60*sc);gg.addColorStop(0,'rgba(255,255,255,.3)');gg.addColorStop(.35,'rgba(255,255,255,.05)');gg.addColorStop(.7,'rgba(0,0,0,0)');gg.addColorStop(1,'rgba(0,0,0,.4)');tx0.fillStyle=gg;tx0.fillRect(0,0,360,220);
 if(!window.__gn){const n=document.createElement('canvas');n.width=n.height=64;const q=n.getContext('2d'),d=q.createImageData(64,64);for(let i=0;i<d.data.length;i+=4){const v=Math.random()*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=9}q.putImageData(d,0,0);window.__gn=n}
 tx0.fillStyle=tx0.createPattern(window.__gn,'repeat');tx0.fillRect(0,0,360,220);
 tx0.lineWidth=.7;for(let i=0;i<22;i++){const sx=Math.random()*340+10,sy=Math.random()*120+40;tx0.strokeStyle=Math.random()<.5?'rgba(255,255,255,.16)':'rgba(0,0,0,.2)';tx0.beginPath();tx0.moveTo(sx,sy);tx0.lineTo(sx+Math.random()*16-4,sy+Math.random()*3);tx0.stroke()}
 tx0.restore();
 if(rar>=1){x.save();x.shadowColor=rc;x.shadowBlur=4+rar*3.5;x.drawImage(tmp,0,0);if(rar>=3){x.shadowBlur=16;x.drawImage(tmp,0,0)}x.restore()}
 x.drawImage(tmp,0,0);
 if(hands){const a={gx:o2.gx*sc+tx,gy:o2.gy*sc+ty,fx:o2.fx*sc+tx,fy:o2.fy*sc+ty};paintHands(x,a,m)}
 return a_(o2,sc,tx,ty)}
const a_=(o,sc,tx,ty)=>({gx:o.gx*sc+tx,gy:o.gy*sc+ty,fx:o.fx*sc+tx,fy:o.fy*sc+ty});
function paintHands(x,a,m){const sl=['#6c7656','#4a5238','#262b1c'],gl=['#4b4f57','#25282e','#0c0d10'],sk=['#e3b48f','#c28a63','#7c5238'];
 const g=(y0,y1,p)=>{const q=x.createLinearGradient(0,y0,0,y1);q.addColorStop(0,p[0]);q.addColorStop(.5,p[1]);q.addColorStop(1,p[2]);return q};
 const poly=(pts,p,y0,y1)=>{x.beginPath();pts.forEach(([u,v],i)=>i?x.lineTo(u,v):x.moveTo(u,v));x.closePath();x.fillStyle=g(y0,y1,p);x.fill();x.lineWidth=1.3;x.strokeStyle='rgba(0,0,0,.65)';x.stroke()};
 const rr=(u,v,w,h,p,r)=>{x.beginPath();x.roundRect(u,v,w,h,r);x.fillStyle=g(v,v+h,p);x.fill();x.lineWidth=1.3;x.strokeStyle='rgba(0,0,0,.7)';x.stroke()};
 const pist=m.t==='pistol'||m.t==='revolver';
 // 左腕(支え手)
 if(!pist){const fx=a.fx,fy=a.fy;poly([[fx-6,fy+16],[fx+34,fy+10],[fx+170,230],[fx+104,246]],sl,fy,240);x.strokeStyle='#0004';x.lineWidth=1.2;x.beginPath();x.moveTo(fx+40,fy+40);x.lineTo(fx+84,fy+130);x.stroke();
  rr(fx-24,fy-8,58,26,gl,9);for(let i=0;i<4;i++){rr(fx-22+i*13,fy-14,12,15,gl,5)}x.fillStyle='#fff2';x.fillRect(fx-20,fy-6,50,2);rr(fx+26,fy-2,14,18,gl,6)}
 // 右腕(グリップ手)
 const gx=a.gx,gy=a.gy;poly([[gx+4,gy+26],[gx+40,gy+20],[gx+150,236],[gx+78,252]],sl,gy,240);x.strokeStyle='#0004';x.lineWidth=1.2;x.beginPath();x.moveTo(gx+30,gy+50);x.lineTo(gx+70,gy+140);x.stroke();
 rr(gx-12,gy-8,38,42,gl,10);for(let i=0;i<4;i++)rr(gx-17,gy-4+i*9.5,16,9,gl,4);rr(gx+6,gy-18,24,13,gl,6);x.fillStyle='#fff2';x.fillRect(gx-8,gy-5,30,2);
 // 人差し指(引き金の外)
 rr(gx-34,gy-14,36,8,gl,4);
}

// ══ 3D銃: 2Dの部品記録を厚みのある立体にして、照明つきで描く ══
const G3={ok:null};
function g3init(){if(G3.ok!==null)return G3.ok;try{const c=document.createElement('canvas');c.width=720;c.height=440;const gl=c.getContext('webgl',{antialias:true,alpha:true,premultipliedAlpha:true,preserveDrawingBuffer:true});if(!gl)throw 0;
 const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw gl.getShaderInfoLog(o);return o},pr=gl.createProgram();
 gl.attachShader(pr,sh(gl.VERTEX_SHADER,'attribute vec3 p,n,c;attribute float m;uniform mat4 mvp;uniform float ol;varying vec3 vn,vc,vw;varying float vm,vo;void main(){vo=ol;vn=n;vc=c;vw=p;vm=m;gl_Position=mvp*vec4(p+n*ol,1.);if(ol>0.)gl_Position.z+=.012*gl_Position.w;}'));
 gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,'precision mediump float;varying vec3 vn,vc,vw;varying float vm,vo;uniform vec3 eye,rim,tint;uniform float ta;void main(){if(vo>0.){gl_FragColor=vec4(.05,.03,.1,1.);return;}vec3 N=normalize(vn),V=normalize(eye-vw),L1=normalize(vec3(-.45,.8,.55)),L2=normalize(vec3(.7,.25,-.5));vec3 a0=vc;float lu=dot(a0,vec3(.3,.59,.11));a0=mix(vec3(lu),a0,1.45);a0=a0*.85+.14;if(vm<.5||vm>4.5)a0=mix(a0,a0*tint*1.9,ta);float d1=dot(N,L1)*.5+.5;float band=smoothstep(.28,.5,d1)*.5+smoothstep(.55,.78,d1)*.5;float d2=max(dot(N,L2),0.);vec3 shade=mix(vec3(.30,.32,.55),vec3(1.,.97,.9),band);float shin=30.,ks=.5,me=0.;if(vm>.5&&vm<1.5){shin=70.;ks=.9;me=.55;}else if(vm>1.5&&vm<2.5){shin=14.;ks=.3;}else if(vm>2.5&&vm<3.5){shin=90.;ks=1.;me=.8;}else if(vm>3.5&&vm<4.5){shin=8.;ks=.1;}else if(vm>4.5){shin=60.;ks=.9;me=.6;}vec3 H=normalize(L1+V);float sp=smoothstep(.55,.62,pow(max(dot(N,H),0.),shin*.25))*ks*.55+pow(max(dot(N,H),0.),shin)*ks*.5;vec3 R=reflect(-V,N);float sky=smoothstep(-.3,.9,R.y);vec3 env=mix(vec3(.18,.2,.34),vec3(.85,.92,1.),sky);env+=vec3(1.,.97,.9)*pow(max(dot(R,normalize(vec3(-.5,.55,.65))),0.),9.)*1.3;env+=vec3(.6,.8,1.)*pow(max(dot(R,normalize(vec3(.8,.2,-.4))),0.),12.)*.8;float hy=clamp((vw.y+40.)/80.,0.,1.);float ao=(.7+.3*smoothstep(-.95,.3,N.y))*(.85+.15*hy);vec3 col=a0*shade*ao*(1.+d2*.25)+vec3(sp)+env*me*mix(a0,vec3(1.),.3)*ao*.55;float f=pow(1.-max(dot(N,V),0.),2.5);col+=rim*f*.9;col=mix(col,col*col*(3.-2.*col),.35);if(vm>2.5&&vm<3.5)col=mix(col,vec3(.5,.85,1.),.3);gl_FragColor=vec4(col,1.);}'));
 gl.linkProgram(pr);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))throw 0;gl.useProgram(pr);
 const A=['p','n','c','m'].map(n=>gl.getAttribLocation(pr,n));A.forEach(a=>gl.enableVertexAttribArray(a));
 G3.cv=c;G3.gl=gl;G3.A=A;G3.U={mvp:gl.getUniformLocation(pr,'mvp'),eye:gl.getUniformLocation(pr,'eye'),rim:gl.getUniformLocation(pr,'rim'),tint:gl.getUniformLocation(pr,'tint'),ol:gl.getUniformLocation(pr,'ol'),ta:gl.getUniformLocation(pr,'ta')};G3.buf=gl.createBuffer();G3.ok=true}catch(e){G3.ok=false;console.error("g3",e)}return G3.ok}
const hx=c=>{const m=/^#([0-9a-f]{6})/i.exec(c||'');if(!m)return[.3,.3,.33];const n=parseInt(m[1],16);return[(n>>16&255)/255,(n>>8&255)/255,(n&255)/255]};
class M3{constructor(){this.v=[];this.mn=[1e9,1e9,1e9];this.mx=[-1e9,-1e9,-1e9]}
 vtx(p,n,c,m){this.v.push(p[0],p[1],p[2],n[0],n[1],n[2],c[0],c[1],c[2],m);for(let i=0;i<3;i++){if(p[i]<this.mn[i])this.mn[i]=p[i];if(p[i]>this.mx[i])this.mx[i]=p[i]}}
 tri(a,b,c,col,m,n){if(!n){const u=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],w=[c[0]-a[0],c[1]-a[1],c[2]-a[2]];n=[u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]];const l=Math.hypot(...n)||1;n=[n[0]/l,n[1]/l,n[2]/l]}this.vtx(a,n,col,m);this.vtx(b,n,col,m);this.vtx(c,n,col,m)}
 quad(a,b,c,d,col,m){this.tri(a,b,c,col,m);this.tri(a,c,d,col,m)}
 box(x0,x1,y0,y1,z0,z1,col,m,rr){const w=x1-x0,h=y1-y0,d=z1-z0,r=Math.min(rr==null?Math.min(w,h,d)*.3:rr,Math.min(w,h,d)*.48);if(r<.25)return this.box0(x0,x1,y0,y1,z0,z1,col,m);
  const ln=(a,b)=>[a,a+r*.5,a+r,b-r,b-r*.5,b],X=ln(x0,x1),Y=ln(y0,y1),Z=ln(z0,z1),cl=(v,a,b)=>Math.max(a,Math.min(b,v));
  const pt=(x,y,z)=>{const cx=cl(x,x0+r,x1-r),cy=cl(y,y0+r,y1-r),cz=cl(z,z0+r,z1-r);let n=[x-cx,y-cy,z-cz];const l=Math.hypot(...n)||1;n=[n[0]/l,n[1]/l,n[2]/l];return[[cx+n[0]*r,cy+n[1]*r,cz+n[2]*r],n]};
  const face=(A,B,f,flip)=>{const g=[];for(let a=0;a<6;a++){g.push([]);for(let b=0;b<6;b++)g[a].push(pt(...f(A[a],B[b])))}
   for(let a=0;a<5;a++)for(let b=0;b<5;b++){const p=[g[a][b],g[a+1][b],g[a+1][b+1],g[a][b+1]];const o=flip?[0,2,1,0,3,2]:[0,1,2,0,2,3];for(const k of o)this.vtx(p[k][0],p[k][1],col,m)}};
  face(Y,Z,(a,b)=>[x1,a,b],0);face(Z,Y,(a,b)=>[x0,b,a],0);face(Z,X,(a,b)=>[b,y1,a],0);face(X,Z,(a,b)=>[a,y0,b],0);face(X,Y,(a,b)=>[a,b,z1],0);face(Y,X,(a,b)=>[b,a,z0],0)}
 box0(x0,x1,y0,y1,z0,z1,col,m){const P=(x,y,z)=>[x,y,z];const v=[P(x0,y0,z0),P(x1,y0,z0),P(x1,y1,z0),P(x0,y1,z0),P(x0,y0,z1),P(x1,y0,z1),P(x1,y1,z1),P(x0,y1,z1)];
  this.quad(v[4],v[5],v[6],v[7],col,m);this.quad(v[1],v[0],v[3],v[2],col,m);this.quad(v[0],v[4],v[7],v[3],col,m);this.quad(v[5],v[1],v[2],v[6],col,m);this.quad(v[3],v[7],v[6],v[2],col,m);this.quad(v[0],v[1],v[5],v[4],col,m)}
 cylX(x0,x1,cy,cz,r,col,m,seg=28){for(let i=0;i<seg;i++){const a0=i/seg*6.2832,a1=(i+1)/seg*6.2832,n0=[0,Math.cos(a0),Math.sin(a0)],n1=[0,Math.cos(a1),Math.sin(a1)],p=(x,n)=>[x,cy+n[1]*r,cz+n[2]*r];
   this.vtx(p(x0,n0),n0,col,m);this.vtx(p(x1,n0),n0,col,m);this.vtx(p(x1,n1),n1,col,m);this.vtx(p(x0,n0),n0,col,m);this.vtx(p(x1,n1),n1,col,m);this.vtx(p(x0,n1),n1,col,m);
   this.tri([x0,cy,cz],p(x0,n1),p(x0,n0),col,m,[-1,0,0]);this.tri([x1,cy,cz],p(x1,n0),p(x1,n1),col,m,[1,0,0])}}
 cylZ(cx,cy,r,z0,z1,col,m,seg=40){for(let i=0;i<seg;i++){const a0=i/seg*6.2832,a1=(i+1)/seg*6.2832,n0=[Math.cos(a0),Math.sin(a0),0],n1=[Math.cos(a1),Math.sin(a1),0],p=(z,n)=>[cx+n[0]*r,cy+n[1]*r,z];
   this.vtx(p(z0,n0),n0,col,m);this.vtx(p(z1,n0),n0,col,m);this.vtx(p(z1,n1),n1,col,m);this.vtx(p(z0,n0),n0,col,m);this.vtx(p(z1,n1),n1,col,m);this.vtx(p(z0,n1),n1,col,m);
   this.tri([cx,cy,z1],p(z1,n0),p(z1,n1),col,m,[0,0,1]);this.tri([cx,cy,z0],p(z0,n1),p(z0,n0),col,m,[0,0,-1])}}
 cylA(a,b,r,col,m,seg=20){const d=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],l=Math.hypot(...d)||1,w=[d[0]/l,d[1]/l,d[2]/l];let u=Math.abs(w[1])<.9?[0,1,0]:[1,0,0];let s=[w[1]*u[2]-w[2]*u[1],w[2]*u[0]-w[0]*u[2],w[0]*u[1]-w[1]*u[0]];const sl=Math.hypot(...s);s=[s[0]/sl,s[1]/sl,s[2]/sl];const t=[w[1]*s[2]-w[2]*s[1],w[2]*s[0]-w[0]*s[2],w[0]*s[1]-w[1]*s[0]];
  const ring=i=>{const an=i/seg*6.2832,n=[s[0]*Math.cos(an)+t[0]*Math.sin(an),s[1]*Math.cos(an)+t[1]*Math.sin(an),s[2]*Math.cos(an)+t[2]*Math.sin(an)];return n};
  for(let i=0;i<seg;i++){const n0=ring(i),n1=ring(i+1),P=(c,n)=>[c[0]+n[0]*r,c[1]+n[1]*r,c[2]+n[2]*r];this.vtx(P(a,n0),n0,col,m);this.vtx(P(b,n0),n0,col,m);this.vtx(P(b,n1),n1,col,m);this.vtx(P(a,n0),n0,col,m);this.vtx(P(b,n1),n1,col,m);this.vtx(P(a,n1),n1,col,m);
   this.tri(a,P(a,n1),P(a,n0),col,m,[-w[0],-w[1],-w[2]]);this.tri(b,P(b,n0),P(b,n1),col,m,w)}}
 prism(pts,z0,z1,col,m){const q=pts.map(([x,y])=>[x,-y]);let ar=0;for(let i=0;i<q.length;i++){const j=(i+1)%q.length;ar+=q[i][0]*q[j][1]-q[j][0]*q[i][1]}if(ar<0)q.reverse();const n=q.length;
  const xs=q.map(p=>p[0]),ys=q.map(p=>p[1]),bd=Math.min(Math.max(...xs)-Math.min(...xs),Math.max(...ys)-Math.min(...ys)),zc=(z0+z1)/2,hd=(z1-z0)/2,b=Math.min(2.4,hd*.5,bd*.22);
  const en=[];for(let i=0;i<n;i++){const A=q[i],B=q[(i+1)%n],dx=B[0]-A[0],dy=B[1]-A[1],l=Math.hypot(dx,dy)||1;en.push([dy/l,-dx/l])}
  const ins=[],vn=[],hard=[];for(let i=0;i<n;i++){const a=en[(i+n-1)%n],c=en[i],dt=a[0]*c[0]+a[1]*c[1];let mx=a[0]+c[0],my=a[1]+c[1];const ml=Math.hypot(mx,my)||1;const bis=[mx/ml,my/ml],k=Math.max(.5,(1+dt)/2);
   ins.push([q[i][0]-bis[0]*b/Math.sqrt(k),q[i][1]-bis[1]*b/Math.sqrt(k)]);vn.push(bis);hard.push(dt<.8)}
  const idx=q.map((_,i)=>i),tris=[];let guard=0;while(idx.length>3&&guard++<200){let cut=false;for(let k=0;k<idx.length;k++){const i0=idx[(k+idx.length-1)%idx.length],i1=idx[k],i2=idx[(k+1)%idx.length],A=q[i0],B=q[i1],C=q[i2];if((B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0])<=0)continue;let ok=true;for(const j of idx){if(j===i0||j===i1||j===i2)continue;const Pp=q[j],d1=(B[0]-A[0])*(Pp[1]-A[1])-(B[1]-A[1])*(Pp[0]-A[0]),d2=(C[0]-B[0])*(Pp[1]-B[1])-(C[1]-B[1])*(Pp[0]-B[0]),d3=(A[0]-C[0])*(Pp[1]-C[1])-(A[1]-C[1])*(Pp[0]-C[0]);if(d1>=0&&d2>=0&&d3>=0){ok=false;break}}if(ok){tris.push([i0,i1,i2]);idx.splice(k,1);cut=true;break}}if(!cut)break}if(idx.length===3)tris.push(idx.slice());
  const V=(p,z,nn)=>this.vtx([p[0],p[1],z],nn,col,m);
  for(const [i,j,k] of tris){for(const t of [i,j,k])V(ins[t],z1,[0,0,1]);for(const t of [i,k,j])V(ins[t],z0,[0,0,-1])}
  for(let i=0;i<n;i++){const j=(i+1)%n,e=en[i],ni=hard[i]?e:vn[i],nj=hard[j]?e:vn[j],A=q[i],B=q[j],zt=z1-b,zb=z0+b;
   const side=(pa,pb,za,zb2,na,nb)=>{V(pa,za,na);V(pb,za,nb);V(pb,zb2,nb);V(pa,za,na);V(pb,zb2,nb);V(pa,zb2,na)};
   side(A,B,zb,zt,[ni[0],ni[1],0],[nj[0],nj[1],0]);
   const bt=nn=>[nn[0]*.7,nn[1]*.7,.7],bb=nn=>[nn[0]*.7,nn[1]*.7,-.7];
   // 上の面取り: 外周(zt)→内側(z1)
   V(A,zt,bt(ni));V(B,zt,bt(nj));V(ins[j],z1,bt(nj));V(A,zt,bt(ni));V(ins[j],z1,bt(nj));V(ins[i],z1,bt(ni));
   V(B,zb,bb(nj));V(A,zb,bb(ni));V(ins[i],z0,bb(ni));V(B,zb,bb(nj));V(ins[i],z0,bb(ni));V(ins[j],z0,bb(nj))}}}
const g3mat=p=>p===PAL.wood?2:p===PAL.glass?3:(p===PAL.sil||p===PAL.gld||p===PAL.gry||p===PAL.steel)?1:p===PAL.blk?5:0;
const g3col=p=>{if(!p)return[.2,.2,.22];const a=hx(p[0]),b=hx(p[1]);return[b[0]*.8+a[0]*.2,b[1]*.8+a[1]*.2,b[2]*.8+a[2]*.2].map(v=>v*.82+.12)};
function g3build(m){const rec=[];let path=[],cp=[0,0];const x=new Proxy({__rec:rec,lineWidth:1,strokeStyle:'#000'},{get(t,k){if(k in t)return t[k];switch(k){case'createLinearGradient':return()=>({addColorStop(){}});case'beginPath':return()=>{path=[]};case'moveTo':return(a,b)=>{path.push([[a,b]]);cp=[a,b]};case'lineTo':return(a,b)=>{if(!path.length)path.push([cp]);path[path.length-1].push([a,b]);cp=[a,b]};case'quadraticCurveTo':return(a,b,c,d)=>{if(!path.length)path.push([cp]);const L=path[path.length-1],p0=cp;for(let i=1;i<=8;i++){const u=i/8;L.push([(1-u)*(1-u)*p0[0]+2*u*(1-u)*a+u*u*c,(1-u)*(1-u)*p0[1]+2*u*(1-u)*b+u*u*d])}cp=[c,d]};case'stroke':return()=>{if(t.lineWidth>=2&&/^#[0-9a-f]{3}$|^#[0-9a-f]{6}$/i.test(t.strokeStyle))for(const L of path)if(L.length>1)rec.push({t:'L',pts:L,w:t.lineWidth,c:t.strokeStyle})};default:return()=>{}}},set(t,k,v){t[k]=v;return true}});
 const o=realGun(x,m),M=new M3();
 for(const r of rec){const mt=g3mat(r.p),col=g3col(r.p);
  if(r.t==='R'){const{a,b,w,h}=r;if(r.p===PAL.glass)continue;if(h<=11&&w/h>=3.2||h<=19&&w/h>=9&&mt===1){M.cylX(a,a+w,-(b+h/2),0,h/2*1.02,col,mt==2?2:1)}else{const d=Math.max(3.5,Math.min(h*(w/h>4?.3:.45),w/h>4?8:12));M.box(a,a+w,-(b+h),-b,-d,d,col,mt)}}
  else if(r.t==='P'){const xs=r.pts.map(q=>q[0]),ys=r.pts.map(q=>q[1]),bw=Math.max(...xs)-Math.min(...xs),bh=Math.max(...ys)-Math.min(...ys),d=Math.max(5,Math.min(Math.min(bw,bh)*.34,13));M.prism(r.pts,-d,d,col,mt)}
  else if(r.t==='L'){let c=r.c;if(c.length===4)c='#'+c[1]+c[1]+c[2]+c[2]+c[3]+c[3];const cc=hx(c);for(let k=0;k+1<r.pts.length;k++){const a=r.pts[k],b=r.pts[k+1];M.cylA([a[0],-a[1],0],[b[0],-b[1],0],Math.max(1,r.w/2),cc,5,8)}}
  else if(r.t==='C'){if(r.p===PAL.glass||r.r<9)continue;M.cylZ(r.cx,-r.cy,r.r,-r.r*.42,r.r*.42,col,mt)}}
 return{M,o}}
function g3hands(M,o,m){const gl=[.17,.18,.2],sl=[.34,.38,.25],pist=m.t==='pistol'||m.t==='revolver',gx=o.gx,gy=-o.gy,fx=o.fx,fy=-o.fy;
 // 右手(グリップ)
 M.box(gx-13,gx+16,gy-24,gy+14,-8,8,gl,4);for(let i=0;i<4;i++)M.box(gx-19,gx-8,gy-22+i*9,gy-14+i*9,-9,10,gl,4);M.box(gx-4,gx+14,gy+8,gy+17,-10,-3,gl,4);M.box(gx-38,gx-8,gy+8,gy+15,2,8,gl,4);
 M.cylA([gx+6,gy-18,0],[gx+170,gy-96,6],11,sl,4);M.cylA([gx+6,gy-18,0],[gx+22,gy-26,1],12.5,gl,4);
 // 左手(支え)
 if(!pist){M.box(fx-24,fx+24,fy-22,fy-1,-9,9,gl,4);for(let i=0;i<4;i++)M.box(fx-22+i*11,fx-12+i*11,fy-4,fy+6,-11,11,gl,4);M.box(fx+22,fx+34,fy-14,fy-2,-9,-3,gl,4);M.cylA([fx+14,fy-22,-3],[fx+190,fy-110,-30],10.5,sl,4)}
 else{M.box(gx-18,gx+12,gy-36,gy-14,-14,-4,gl,4);M.cylA([gx,gy-30,-9],[gx+160,gy-110,-34],10,sl,4)}}
const g3m4={mul:(a,b)=>{const o=new Array(16).fill(0);for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let k=0;k<4;k++)o[j*4+i]+=a[k*4+i]*b[j*4+k];return o},
 persp:(f,as,n,fa)=>{const t=1/Math.tan(f/2);return[t/as,0,0,0,0,t,0,0,0,0,(fa+n)/(n-fa),-1,0,0,2*fa*n/(n-fa),0]},
 look:(e,c,u)=>{let z=[e[0]-c[0],e[1]-c[1],e[2]-c[2]];let l=Math.hypot(...z);z=z.map(v=>v/l);let x=[u[1]*z[2]-u[2]*z[1],u[2]*z[0]-u[0]*z[2],u[0]*z[1]-u[1]*z[0]];l=Math.hypot(...x);x=x.map(v=>v/l);const y=[z[1]*x[2]-z[2]*x[1],z[2]*x[0]-z[0]*x[2],z[0]*x[1]-z[1]*x[0]];return[x[0],y[0],z[0],0,x[1],y[1],z[1],0,x[2],y[2],z[2],0,-(x[0]*e[0]+x[1]*e[1]+x[2]*e[2]),-(y[0]*e[0]+y[1]*e[1]+y[2]*e[2]),-(z[0]*e[0]+z[1]*e[1]+z[2]*e[2]),1]}};
const g3cache=new Map();
// view: {az,el(度),w,h,hands,rim,fit}
function g3draw(c,m,v){if(!g3init())return null;const ck=m.n+(v.hands?'h':'');let b=g3cache.get(ck);if(!b){const{M,o}=g3build(m);if(v.hands)g3hands(M,o,m);b={M,o,buf:null};g3cache.set(ck,b);if(g3cache.size>60)g3cache.delete(g3cache.keys().next().value)}
 const {gl,cv}=G3,W=v.w||360,H=v.h||220,S=v.ss||2;cv.width=W*S;cv.height=H*S;gl.viewport(0,0,cv.width,cv.height);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.enable(gl.DEPTH_TEST);
 const M=b.M,cen=[(M.mn[0]+M.mx[0])/2,(M.mn[1]+M.mx[1])/2,(M.mn[2]+M.mx[2])/2],rad=Math.hypot(M.mx[0]-M.mn[0],M.mx[1]-M.mn[1],M.mx[2]-M.mn[2])/2,az=(v.az||0)*Math.PI/180,el=(v.el||0)*Math.PI/180,fov=.5,dist=rad/Math.sin(fov/2)*(v.fit||.62);
 const dir=[-Math.sin(az)*Math.cos(el),Math.sin(el),Math.cos(az)*Math.cos(el)];if(v.behind){dir[0]=Math.cos(el)*Math.cos(az);dir[1]=Math.sin(el);dir[2]=Math.cos(el)*Math.sin(az)}
 let fovv=fov;let eye0=null;if(v.fp){const X=M.mx[0];eye0=[X+v.fp[0],v.fp[1],v.fp[2]];v.tgt0=[X*v.fp[3],v.fp[4],v.fp[5]];fovv=v.fp[6]}
 const tgt=v.tgt0||(v.tgt?[cen[0]+v.tgt[0],cen[1]+v.tgt[1],cen[2]+v.tgt[2]]:cen),eye=eye0||[tgt[0]+dir[0]*dist,tgt[1]+dir[1]*dist,tgt[2]+dir[2]*dist];
 const mvp=g3m4.mul(g3m4.persp(fovv,W/H,v.fp?3:dist*.1,v.fp?900:dist*4),g3m4.look(eye,tgt,[0,1,0]));
 if(!b.buf){b.buf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b.buf);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(M.v),gl.STATIC_DRAW)}else gl.bindBuffer(gl.ARRAY_BUFFER,b.buf);
 const st=40;[[0,3],[1,3],[2,3],[3,1]].forEach(([i,n],k)=>{gl.vertexAttribPointer(G3.A[k],n,gl.FLOAT,false,st,[0,12,24,36][k])});
 gl.uniformMatrix4fv(G3.U.mvp,false,mvp);gl.uniform3fv(G3.U.eye,eye);const rm=v.rim||[0,0,0],hasR=rm[0]+rm[1]+rm[2]>.5,mxr=Math.max(rm[0],rm[1],rm[2],.01);gl.uniform3fv(G3.U.rim,hasR?rm:[.25,.28,.4]);gl.uniform3fv(G3.U.tint,hasR?[rm[0]/mxr,rm[1]/mxr,rm[2]/mxr]:[1,1,1]);gl.uniform1f(G3.U.ta,hasR?.42:0);
 gl.uniform1f(G3.U.ol,rad*(v.fp?.007:.011));gl.drawArrays(gl.TRIANGLES,0,M.v.length/10);gl.uniform1f(G3.U.ol,0);gl.drawArrays(gl.TRIANGLES,0,M.v.length/10);
 const x=c.getContext('2d');x.clearRect(0,0,c.width,c.height);x.imageSmoothingQuality='high';
 const pj0=(p)=>{const q=[p[0],p[1],p[2],1],r=[0,0,0,0];for(let i=0;i<4;i++)r[i]=mvp[i]*q[0]+mvp[4+i]*q[1]+mvp[8+i]*q[2]+mvp[12+i]*q[3];return[(r[0]/r[3]*.5+.5)*c.width,(.5-r[1]/r[3]*.5)*c.height]};
 if(!v.fp&&!v.noshadow){const a=pj0([M.mn[0],M.mn[1]-6,0]),b2=pj0([M.mx[0],M.mn[1]-6,0]),mid=[(a[0]+b2[0])/2,(a[1]+b2[1])/2+c.height*.05],rx=Math.max(20,Math.hypot(a[0]-b2[0],a[1]-b2[1])/2),ry=Math.max(5,rx*.11);x.save();x.translate(mid[0],mid[1]);x.scale(1,ry/rx);const gr=x.createRadialGradient(0,0,0,0,0,rx);gr.addColorStop(0,'rgba(0,0,0,.55)');gr.addColorStop(.6,'rgba(0,0,0,.25)');gr.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=gr;x.beginPath();x.arc(0,0,rx,0,6.2832);x.fill();x.restore()}
 x.drawImage(cv,0,0,c.width,c.height);
 // 銃口の画面上の位置(0〜1)
 const pj=(p)=>{const q=[p[0],p[1],p[2],1],r=[0,0,0,0];for(let i=0;i<4;i++)r[i]=mvp[i]*q[0]+mvp[4+i]*q[1]+mvp[8+i]*q[2]+mvp[12+i]*q[3];return[(r[0]/r[3]*.5+.5),(.5-r[1]/r[3]*.5)]};
 return{muz:pj([-(b.o.mz||0),0,0])}}

const MODELS=MODEL_SRC;
const hashS=q=>{let h=0;for(const c of String(q))h=(h*31+c.charCodeAt(0))>>>0;return h};
function modelOf(g){if(g._m)return g._m;let m;if(typeof g.m==='number'&&MODELS[g.m])m=MODELS[g.m];else{if(g.id==='base')m=MODELS[1];else{let a=MODELS.filter(q=>q.t===g.t&&q.tier===g.r);if(!a.length)a=MODELS.filter(q=>q.t===g.t);if(!a.length)a=MODELS;m=a[hashS(g.id)%a.length]}}return g._m=m}
const FPCAM=[130,50,90,.2,-6,0,.8];
const BASE={id:'base',t:'pistol',r:0,a:[],n:'訓練用ハンドガン'};
const gunById=id=>id==='base'?BASE:G().list.find(g=>g.id===id);
function rollRar(min=0){let x=Math.random()*100,r=0;for(let k=0;k<5;k++){if(x<GRATE[k]){r=k;break}x-=GRATE[k]}return Math.max(r,min)}
function rollAb(r){const keys=Object.keys(AB),out=[];while(out.length<GAB[r]){const k=pickA(keys);if(out.some(a=>a[0]===k))continue;const [,lo,hi]=AB[k];out.push([k,Math.round(lo+(hi-lo)*(r/4*.6+Math.random()*.4))])}return out}
function newGun(t,r,name,drawn){const g=G();let m=-1;if(!drawn){let a=MODELS.map((q,i)=>i).filter(i=>MODELS[i].tier===r&&(!t||MODELS[i].t===t));if(!a.length)a=MODELS.map((q,i)=>i).filter(i=>!t||MODELS[i].t===t);m=pickA(a);t=MODELS[m].t}
 return{id:'g'+Date.now().toString(36)+(g.seq++),t,r,a:rollAb(r),n:name||(m>=0?MODELS[m].n:pickA(NAMES[t])),...(m>=0?{m}:{}),...(drawn?{d:1}:{})}}
function gunStat(g){const t=TYPE[g.t],a=Object.fromEntries(g.a),p=k=>(a[k]||0)/100;
 const m=g.d?{d:1,r:1,m:1}:modelOf(g);return{...t,a,dmg:t.dmg*m.d*GMUL[g.r]*(1+p('power')),rps:t.rps*m.r*(1+p('rapid')),mag:Math.max(1,Math.round(t.mag*m.m*(1+p('mag')))),rl:t.rl*(1-p('reload'))}}
// ── 銃の絵(銃口は左) ──
const gunCache={};
const rimOf=r=>{const h=GCOL[r]||'#fff',n=parseInt(h.slice(1),16);return[(n>>16&255)/255*.8,(n>>8&255)/255*.8,(n&255)/255*.8]};
function g3paint(c,g,view){const m=modelOf(g);if(view==='side')return g3draw(c,m,{az:0,el:3,fit:.74});return g3draw(c,m,{az:30,el:16,rim:g.r>=1?rimOf(g.r):[.1,.1,.12]})}
function gunCanvas(g,view){const key=(g.d||g.m==null?g.id:'m'+g.m)+g.t+g.r+(view||'');if(gunCache[key])return gunCache[key];const c=document.createElement('canvas');c.width=360;c.height=220;const x=c.getContext('2d'),src=g.d&&arts()[g.id];
 if(src){const im=new Image();im.onload=()=>{x.save();x.shadowColor='#fff';x.shadowBlur=3;for(let k=0;k<5;k++)x.drawImage(im,0,0,360,220);x.shadowColor=GCOL[g.r];x.shadowBlur=18;x.drawImage(im,0,0,360,220);x.restore();gunCache[key].dispatchEvent(new Event('art'))};im.src=src;return gunCache[key]=c}
 if(g3paint(c,g,view)||paintGun(c,modelOf(g),g.r,0,GCOL[g.r]))return gunCache[key]=c;
 const col=GCOL[g.r];x.lineJoin='round';x.lineCap='round';
 const grad=(y0,y1,a,b,cc)=>{const q=x.createLinearGradient(0,y0,0,y1);q.addColorStop(0,a);q.addColorStop(.45,b);q.addColorStop(1,cc);return q};
 const part=(d,f,s='#0b0d18')=>{const p=new Path2D(d);x.fillStyle=f;x.fill(p);x.strokeStyle=s;x.lineWidth=4;x.stroke(p)};
 const body=grad(60,140,'#e9eefc','#7a84a6','#262b42'),dark=grad(60,200,'#656c88','#30354c','#151827'),acc=grad(60,140,'#fff',col,'#35204a');
 const grip=(gx,gy)=>part(`M${gx} ${gy}Q${gx+34} ${gy-4} ${gx+44} ${gy+6}L${gx+62} ${gy+74}Q${gx+48} ${gy+88} ${gx+24} ${gy+82}L${gx+4} ${gy+24}Z`,dark);
 if(g.t==='pistol'){grip(206,104);part('M92 72H262Q276 76 272 94L262 112H104L92 100Z',body);part('M104 82H244L238 94H110Z',acc);part('M180 112Q184 140 212 136',"rgba(0,0,0,0)");}
 else if(g.t==='smg'){grip(232,112);part('M150 112L184 112L170 184Q158 190 146 182Z',dark);part('M56 82H104V104H56Z',dark);part('M100 66H280Q300 70 298 90L290 116H112L100 104Z',body);part('M120 78H262L256 94H126Z',acc);part('M290 74L338 82L334 120L294 108Z',dark);part('M150 66L158 48H236L244 66',dark)}
 else if(g.t==='ar'){grip(224,112);part('M148 112H190Q192 150 170 188Q152 192 138 178Q154 150 148 112Z',dark);part('M10 84H92V96H10Z',dark);part('M78 74H170V112H86Z',body);part('M150 66H266Q286 70 282 92L274 116H150Z',body);part('M92 84H246L240 98H98Z',acc);part('M274 72L346 86Q354 104 342 136L300 128L276 112Z',dark);part('M158 66L168 44H236L250 66Z',dark)}
 else if(g.t==='shot'){grip(236,110);part('M16 70H210V88H16Z',body);part('M16 90H190V104H16Z',dark);part('M70 96H152Q160 112 148 120H76Q64 110 70 96Z',acc);part('M196 66H274Q292 72 288 96L276 116H196Z',body);part('M212 78H262L258 92H214Z',acc);part('M276 78L346 108Q352 128 336 148L270 112Z',grad(80,150,'#c98a55','#8a5230','#3f2214'))}
 else{grip(232,114);part('M4 90H168V100H4Z',dark);part('M4 82H34V108H4Z',dark);part('M150 76H268Q286 82 280 102L268 118H158Z',body);part('M168 86H254L248 100H172Z',acc);part('M270 82L348 90V132L318 136L296 112L272 114Z',dark);part('M146 46H252Q262 56 252 66H146Q136 56 146 46Z',body);part('M166 66V78M232 66V78',dark);x.fillStyle=col;x.beginPath();x.ellipse(145,56,5,9,0,0,7);x.fill()}
 x.fillStyle='#ffffffaa';x.fillRect(120,70,110,3);x.fillStyle=col;x.shadowColor=col;x.shadowBlur=14;for(let k=0;k<=g.r;k++){x.beginPath();x.arc(252-k*13,106,3.600,0,7);x.fill()}x.shadowBlur=0;return gunCache[key]=c}
const gunImg=(g,hands)=>{const c=document.createElement('canvas');c.width=360;c.height=220;if(hands&&!g.d){c.height=300;c.style.rotate='0deg';const r=g3draw(c,modelOf(g),{w:360,h:300,hands:true,fp:FPCAM});if(r)c.__muz=r.muz;else{c.height=220;c.style.rotate='';paintGun(c,modelOf(g),g.r,1,GCOL[g.r])}return c}const x=c.getContext('2d'),s=gunCanvas(g);x.drawImage(s,0,0);s.addEventListener('art',()=>{x.clearRect(0,0,360,220);x.drawImage(s,0,0)});return c};
const abHtml=g=>g.a.length?g.a.map(([k,v])=>`<i><b>${AB[k][0]}</b>${AB[k][3](v)}</i>`).join(''):'<i>能力なし</i>';
// ── カード ──
const owned=()=>C.map((c,i)=>i).filter(i=>own[i]).sort((a,b)=>cpow(b)-cpow(a));
const hpOf=i=>i===MIOC?Math.round(50+Math.max(0,cpow(i)-C[i][3])*.55):Math.round(110+(i===undefined?0:cpow(i)||10)*.55);
function myCard(){const l=owned(),g=G();return own[g.pick]?g.pick:l[0]}
const faceSrc=i=>IMG[C[i][1]];
const faceHtml=i=>faceSrc(i)?`<img src="${faceSrc(i)}" alt=""${posAttr(C[i][1])}>`:MOB;
const mobSrc=()=>'data:image/svg+xml,'+encodeURIComponent(MOB.includes('xmlns')?MOB:MOB.replace('<svg','<svg xmlns="http://www.w3.org/2000/svg"')).replace(/currentColor/g,'%23c9cfee');
// ════ 順位帯と反映 ════
const TIERS=[[0,'ブロンズ','#d08a55',0],[1100,'シルバー','#cfd8ea',200],[1200,'ゴールド','#ffd23d',400],[1350,'プラチナ','#6ff0e0',800],[1500,'ダイヤ','#7fb4ff',1500],[1700,'マスター','#ff6fd0',3000]];
const O=()=>{const g=G();return g.on||(g.on={rate:1000,win:0,lose:0,kill:0,got:0})};
const tierIdx=r=>TIERS.reduce((n,t,k)=>r>=t[0]?k:n,0),played=()=>{const o=stats.guns?.on;return !!o&&o.win+o.lose>0},myTier=()=>played()?tierIdx(O().rate):-1;
const tierTag=r=>{const t=TIERS[tierIdx(r)];return`<i class="ftier" style="--t:${t[2]}">${t[1]}</i>`};
function favCard(){let best=-1,n=0;for(const [i,k] of Object.entries(stats.guns?.ck||{}))if(k>n&&C[i]){n=k;best=+i}return best}
window.fpsDeco=(d,i)=>{const k=stats.guns?.ck?.[i]||0;if(!k)return;const fav=favCard()===i;if(!fav&&k<10)return;const t=TIERS[Math.max(0,myTier())],has=myTier()>=0;
 if(fav){d.classList.add('fpsfav');d.style.setProperty('--fps',has?t[2]:'#d8ff2e')}d.insertAdjacentHTML('beforeend',`<i class="fpsb">🔫${fav?'愛用'+(has?'・'+t[1]:''):''} ${k}K</i>`)};
window.fpsLine=()=>{if(Math.random()>.55)return'';const k=myTier(),f=favCard(),a=[];if(k>=0)a.push(`FPS、${TIERS[k][1]}ランクなんですね。かっこいいです！`);if(k>=4)a.push('お店でも噂ですよ、すごい撃ち手がいるって。');if(f>=0)a.push(`${C[f][0]}、すっかり相棒ですね。`);return a.length?a[rnd(a.length)]:''};
window.fpsDetail=i=>{const k=stats.guns?.ck?.[i]||0;if(!k)return'';const fav=favCard()===i,r=myTier(),t=TIERS[Math.max(0,r)],c=fav&&r>=0?t[2]:'#d8ff2e';return`<p class="fpsline" style="--fps:${c}"><span>🔫 FPS 通算 <b>${k}</b>キル</span>${fav?`<em>愛用カード${r>=0?'・'+t[1]:''}</em>`:''}</p>`};
function title(){const h=document.querySelector('h1');if(!h)return;let t=document.getElementById('fpstitle');const k=myTier();if(k<0){t?.remove();return}if(!t){t=el('div');t.id='fpstitle';h.after(t)}t.style.setProperty('--t',TIERS[k][2]);t.textContent=`🔫 FPS ${TIERS[k][1]}・${O().rate}`}
const rankEntry=()=>{const o=O(),f=favCard();return{name:net.me.name,rate:num(o.rate,0,99999,1000),win:num(o.win,0,999999,0),lose:num(o.lose,0,999999,0),kill:num(o.kill,0,999999,0),card:num(f>=0?f:myCard()??0,0,999,0),t:{'.sv':'timestamp'}}};
async function pushSurv(){if(!net.me.name||!G().sbest)return;await netToken();await netReq('PUT','fpsSurv/'+net.me.uid,{name:net.me.name,wave:num(G().sbest,0,9999),kill:num(G().sk,0,99999),card:num(myCard()??0,0,999),t:{'.sv':'timestamp'}})}
async function pushRank(){if(!net.me.name||!played())return;await netToken();await netReq('PUT','fpsRank/'+net.me.uid,rankEntry())}
let topCache=null;
async function fpsTop(){if(topCache&&Date.now()-topCache.at<30000)return topCache.list;const j=await netReq('GET','fpsRank',undefined,`&orderBy=${encodeURIComponent('"rate"')}&limitToLast=50`);
 const list=Object.entries(j||{}).map(([uid,v])=>({uid,name:cleanName(v?.name)||'？',rate:num(v?.rate,0,99999),win:num(v?.win,0,999999),lose:num(v?.lose,0,999999),kill:num(v?.kill,0,999999),card:num(v?.card,0,C.length-1)})).sort((a,b)=>b.rate-a.rate);topCache={at:Date.now(),list};return list}
// 今までのランキングの名前の横にも、FPSの順位帯を出す
window.fpsMark=async(box,top)=>{try{const m=new Map((await fpsTop()).map(v=>[v.uid,v.rate]));top.forEach((v,k)=>{const n=box.children[k]?.querySelector('.ri b');if(n&&m.has(v.uid))n.insertAdjacentHTML('beforeend',' '+tierTag(m.get(v.uid)))})}catch{}};
// 試合の結果を反映する（res: 1勝ち 0引き分け -1負け）
function applyOnline(res){const o=O(),before=o.rate;if(res>0){o.rate+=25;o.win++}else if(res<0){o.rate=Math.max(0,o.rate-15);o.lose++}else if(res===0)o.draw=(o.draw||0)+1;
 let bonus=0,up='';const k=tierIdx(o.rate);while(o.got<k){o.got++;bonus+=TIERS[o.got][3];up=TIERS[o.got][1]}stats.pt+=bonus;delete o.pend;return{diff:o.rate-before,bonus,up}}
function pageRank(m){const o=O();m.append(el('div','fme',played()?`${tierTag(o.rate)}<b>${o.rate}</b><small>オンライン ${o.win}勝${o.lose}敗・${o.kill}キル</small>`:'<small>オンライン対戦をすると順位がつきます</small>'));
 const k=myTier();m.append(el('div','ftiers',TIERS.map((t,i)=>`<span style="--t:${t[2]}"${i===k?' class="on"':''}><b>${t[1]}</b>${t[0]||'〜'}${t[3]?`<small>昇格 +${t[3]}pt</small>`:''}</span>`).join('')));
 const f=favCard();if(f>=0)m.append(el('p','fnote',`愛用カード：<b>${esc(C[f][0])}</b>（通算${G().ck[f]}キル）。図鑑のカードに順位の枠が付きます。`));
 const list=el('div','frank','<p class="fnote">読み込み中…</p>');m.append(list);
 (async()=>{try{await netToken();await pushRank();topCache=null;const top=await fpsTop();if(!list.isConnected)return;list.replaceChildren(...(top.length?top.map((v,i)=>el('div','frow'+(v.uid===net.me.uid?' mine':''),`<b class="no">${i+1}</b><span class="fth" style="--c:${R[C[v.card][2]][0]}">${faceHtml(v.card)}</span><span class="fri"><b>${esc(v.name)} ${tierTag(v.rate)}</b><small>${v.win}勝${v.lose}敗・${v.kill}キル</small></span><em>${v.rate}</em>`)):[el('p','fnote','まだ誰もいません。オンライン対戦で一番乗り！')]))}catch(e){if(list.isConnected)list.innerHTML=`<p class="fnote">${netError(e)}</p>`}})()
 const sl=el('div','frank','<p class="fnote">読み込み中…</p>');m.append(el('h3','','🧟 サバイバル 最高WAVE'),sl);
 (async()=>{try{await netToken();await pushSurv().catch(()=>{});const j=await netReq('GET','fpsSurv',undefined,`&orderBy=${encodeURIComponent('"wave"')}&limitToLast=30`);if(!sl.isConnected)return;
  const top=Object.entries(j||{}).map(([uid,v])=>({uid,name:cleanName(v?.name)||'？',wave:num(v?.wave,0,9999),kill:num(v?.kill,0,99999),card:num(v?.card,0,C.length-1)})).sort((a,b)=>b.wave-a.wave||b.kill-a.kill);
  sl.replaceChildren(...(top.length?top.map((v,i)=>el('div','frow'+(v.uid===net.me.uid?' mine':''),`<b class="no">${i+1}</b><span class="fth" style="--c:${R[C[v.card][2]][0]}">${faceHtml(v.card)}</span><span class="fri"><b>${esc(v.name)}</b><small>${v.kill}キル</small></span><em>WAVE ${v.wave}</em>`)):[el('p','fnote','まだ記録がありません。サバイバルで一番乗り！')]))}catch(e){if(sl.isConnected)sl.innerHTML=`<p class="fnote">${netError(e)}</p>`}})()}
// ════ オンライン対戦（1対1） fpsRooms / fpsQueue ════
const FPSV='fps3-'+C.length,WINK=5;
let N=null;// 部屋・マッチングの状態
function netStop(drop=true){const n=N;if(!n)return;N=null;n.dead=true;n.stop?.();clearInterval(n.tick);clearInterval(n.beat);clearTimeout(n.join);
 if(n.queued&&drop)netReq('DELETE','fpsQueue/'+net.me.uid).catch(()=>{});
 if(n.code&&!n.started&&drop)netReq(n.role==='h'?'DELETE':'PUT',n.role==='h'?'fpsRooms/'+n.code:`fpsRooms/${n.code}/quit/g`,n.role==='h'?undefined:true).catch(()=>{})}
addEventListener('pagehide',()=>{if(!net.tok)return;const u=p=>`${FB.db}/${p}.json?auth=${net.tok}`;if(N?.queued)fetch(u('fpsQueue/'+net.me.uid),{method:'DELETE',keepalive:true}).catch(()=>{});if(N?.code)fetch(u(`fpsRooms/${N.code}/quit/${N.role}`),{method:'PUT',body:'true',keepalive:true}).catch(()=>{})});
function myData(){const me=myCard(),g=G();let guns=g.eq.map(gunById).filter(Boolean);if(!guns.length)guns=[BASE];return{uid:net.me.uid,name:net.me.name,rate:num(O().rate,0,99999,1000),card:me,pw:num(cpow(me),0,99999,0),guns:guns.map(x=>({t:x.t,r:x.r,a:x.a}))}}
function readFoe(d){const card=num(d?.card,0,C.length-1,0),pw=num(d?.pw,0,C[card][3]+LVMAX*LVUP+AWMAX+GODMAX*GODUP+20000,0);
 const guns=Object.values(d?.guns||{}).slice(0,2).map((x,k)=>{const t=TYPE[x?.t]?x.t:'pistol',r=num(x?.r,0,4,0),seen=new Set,a=Object.values(x?.a||{}).slice(0,GAB[r]).filter(q=>AB[q?.[0]]&&!seen.has(q[0])&&seen.add(q[0])).map(q=>[q[0],num(q[1],AB[q[0]][1],AB[q[0]][2])]);return{id:'foe'+t+r+k,t,r,a,n:'相手の銃'}});
 return{card,pw,guns:guns.length?guns:[BASE],name:cleanName(d?.name)||'？',rate:num(d?.rate,0,99999,1000),hp:card===MIOC?Math.round(50+Math.max(0,pw-C[card][3])*.55):Math.round(110+(pw||10)*.55)}}
function waitBox(html){const m=root.querySelector('main');if(!m)return;m.innerHTML=`<div class="fwait"><div class="fspin"></div>${html}</div>`;const b=el('button','fgo','やめる');b.type='button';b.onclick=()=>{netStop();lobby()};m.append(b)}
async function makeRoom(){let code,old;for(let k=0;k<5;k++){code=String(100000+rnd(900000));old=await netReq('GET',`fpsRooms/${code}/created`);if(!old||Date.now()-old>3700000)break;code=null}if(!code)throw new Error('room');
 await netReq('PUT','fpsRooms/'+code,{v:FPSV,created:{'.sv':'timestamp'},map:G().map,host:myData()});return code}
function watchRoom(n){n.stop?.();n.stop=netWatch('fpsRooms/'+n.code,d=>{if(N!==n||n.started||!d?.host||!d.guest)return;n.started=true;clearTimeout(n.join);n.stop();let foe;try{foe=readFoe(n.role==='h'?d.guest:d.host)}catch{netStop();return lobby('相手のデータが読めませんでした')}
 const code=n.code,role=n.role;N=null;startGame({code,role,foe,map:num(d.map,0,MAPS.length-1,0)})})}
const fail=(n,e)=>{if(N!==n)return;netStop();lobby(netError(e))};
async function hostRoom(){netStop();const n=N={role:'h'};waitBox('<p>部屋を作っています…</p>');
 try{await netToken();const code=await makeRoom();if(N!==n)return netReq('DELETE','fpsRooms/'+code).catch(()=>{});n.code=code;waitBox(`<p>この合言葉を友達に伝えてください</p><b class="fcode">${code}</b><p>友達が入ると始まります</p>`);watchRoom(n)}catch(e){fail(n,e)}}
async function joinRoom(code){netStop();const n=N={role:'g'};waitBox('<p>部屋を探しています…</p>');
 try{await netToken();const d=await netReq('GET','fpsRooms/'+code);if(N!==n)return;const no=t=>{netStop();lobby(t)};if(!d?.host)return no('その合言葉の部屋はありません');if(d.guest||d.quit)return no('その部屋はもう使われています');if(d.v!==FPSV)return no('ゲームの版が違います。2人ともページを開き直してください');if(d.host.uid===net.me.uid)return no('自分の部屋には入れません');
  await netReq('PUT',`fpsRooms/${code}/guest`,myData());if(N!==n)return;n.code=code;waitBox('<p>対戦を準備しています…</p>');watchRoom(n)}catch(e){fail(n,e)}}
// ランダム: 列に並び、uidが大きい側が小さい側の match に部屋番号を書く（カードバトルと同じ方式）
async function randomMatch(){netStop();const n=N={queued:true,until:Date.now()+120000,skip:new Set,q:null,offset:0,busy:false};waitBox('<p>相手を探しています…</p><p>2分たっても見つからなければ終了します</p>');
 const put=()=>netReq('PUT','fpsQueue/'+net.me.uid,{name:net.me.name,rate:num(O().rate,0,99999,1000),t:{'.sv':'timestamp'}});
 const enter=(code,role,other)=>{n.stop?.();clearInterval(n.tick);clearInterval(n.beat);n.queued=false;netReq('DELETE','fpsQueue/'+net.me.uid).catch(()=>{});n.code=code;n.role=role;waitBox('<p>相手が見つかりました！</p>');n.join=setTimeout(()=>{if(N===n&&!n.started){netStop();randomMatch()}},15000);watchRoom(n)};
 async function step(){if(N!==n||n.busy||!n.q||document.hidden)return;if(Date.now()>n.until){netStop();return lobby('相手が見つかりませんでした。時間をおくか、合言葉で友達と対戦してね')}
  const uid=net.me.uid,mine=n.q[uid];if(!mine||typeof mine.t!=='number')return;if(mine.t!==n.lastT){n.lastT=mine.t;n.offset=mine.t-Date.now()}
  if(mine.match){const by=String(mine.match.by),code=String(mine.match.code||'');n.busy=true;if(by===uid){await netReq('DELETE',`fpsQueue/${uid}/match`).catch(()=>{});n.busy=false;return}
   try{if(!/^\d{6}$/.test(code))throw 0;const d=await netReq('GET','fpsRooms/'+code);if(N!==n)return;if(!d?.host||d.host.uid!==by||d.guest||d.quit||d.v!==FPSV)throw 0;await netReq('PUT',`fpsRooms/${code}/guest`,myData());if(N!==n)return;enter(code,'g',by)}catch{n.skip.add(by);await put().catch(()=>{});n.busy=false}return}
  const now=Date.now()+n.offset,list=[];for(const [k,v] of Object.entries(n.q)){if(k===uid||!v)continue;const age=now-(+v.t||0);if(age>75000){netReq('DELETE','fpsQueue/'+k).catch(()=>{});continue}if(age<55000&&!v.match&&k<uid&&!n.skip.has(k))list.push([k,v])}
  if(!list.length)return;const r=O().rate;list.sort((a,b)=>Math.abs((+a[1].rate||0)-r)-Math.abs((+b[1].rate||0)-r));const target=list[0][0];n.busy=true;let code=null;
  try{await netReq('PUT',`fpsQueue/${uid}/match`,{by:uid});code=await makeRoom();if(N!==n)throw 0;await netReq('PUT',`fpsQueue/${target}/match`,{by:uid,code});if(N!==n)throw 0;enter(code,'h',target)}
  catch(e){if(code)netReq('DELETE','fpsRooms/'+code).catch(()=>{});if(N===n){await netReq('DELETE',`fpsQueue/${uid}/match`).catch(()=>{});setTimeout(()=>n.busy=false,400+rnd(500))}}}
 try{await netToken();if(N!==n)return;await put();if(N!==n)return;n.stop=netWatch('fpsQueue',d=>{n.q=d||{};step()});n.tick=setInterval(step,1000);n.beat=setInterval(()=>{if(!document.hidden&&!n.busy)put().catch(()=>{})},20000)}catch(e){fail(n,e)}}
function pageNet(m){const o=O(),ready=!!net.me.name&&myCard()!==undefined;
 m.append(el('div','fbanner',`<b>オンライン 1対1</b><small>先に${WINK}回倒した方の勝ち（3分）</small><div>${played()?tierTag(o.rate):''} レート <em>${o.rate}</em></div>`));
 const nf=nameForm(()=>lobby());m.append(nf);
 const btn=(t,cls,fn)=>{const b=el('button','fgo '+cls,t);b.type='button';b.disabled=!ready;b.onclick=()=>{se('bsel',1.4);fn()};m.append(b);return b};
 btn('🎲 ランダム対戦<small>待っている人と自動でマッチング</small>','',randomMatch);btn(`部屋を作る<small>合言葉を友達に伝える・マップは「出撃」で選んだ${MAPS[G().map].n}</small>`,'gold',hostRoom);
 const j=el('div','fjoin');const code=el('input','fname');code.inputMode='numeric';code.maxLength=6;code.placeholder='6桁の合言葉';const go=el('button','','入る');go.type='button';go.disabled=!ready;go.onclick=()=>{const v=code.value.replace(/[０-９]/g,c=>String.fromCharCode(c.charCodeAt(0)-65248)).replace(/\D/g,'');if(v.length!==6)return lobby('6桁の数字を入れてください');joinRoom(v)};j.append(code,go);m.append(j);
 const me=myCard();m.append(el('p','fnote',`${ready?'':'ニックネームの登録とカードが必要です。<br>'}出撃キャラ：${me===undefined?'なし':esc(C[me][0])}（「出撃」で変更）。装備中の銃を使います。描いた絵は相手には見えません。<br>勝ち +25、負け -15、勝つと80pt。途中で抜けると負けです。`))}
// ════ ロビー ════
let root=null,page='go';
function open(p){close();if(O().pend){applyOnline(-1);saveStats();setTimeout(()=>lobby('前のオンライン対戦は途中で終わったため、負けになりました'),50)}vpLock(true);root=el('div');root.id='fps';document.body.append(root);document.documentElement.classList.add('fpson');page=p||'go';lobby()}
function vpLock(on){try{const m=document.querySelector('meta[name=viewport]');if(!m)return;if(on){if(m.dataset.o===undefined)m.dataset.o=m.content;m.content='width=device-width,initial-scale=1,minimum-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'}else if(m.dataset.o!==undefined){m.content=m.dataset.o;delete m.dataset.o}}catch{}}
function close(){vpLock(false);netStop();stopGame();title();root?.remove();root=null;document.documentElement.classList.remove('fpson')}
function lobby(note=''){const y=root.scrollTop;root.className='lobby';const g=G();
 root.innerHTML=`<header><button type="button" class="fx">✕ とじる</button><h2>STAR SHOOTER</h2><span class="fpt">${stats.pt}pt</span></header>
 <nav>${[['go','出撃'],['net','対戦'],['rank','順位'],['gacha','銃ガチャ'],['draw','お絵描き'],['arm','武器庫']].map(([k,n])=>`<button type="button" data-p="${k}"${k===page?' class="on"':''}>${n}</button>`).join('')}</nav>${note?`<p class="fnote">${note}</p>`:''}<main></main>`;
 root.querySelector('.fx').onclick=()=>{se('bsel',1.4);close()};
 root.querySelectorAll('nav button').forEach(b=>b.onclick=()=>{netStop();page=b.dataset.p;lobby();root.scrollTop=0});
 const m=root.querySelector('main');({go:pGo,net:pageNet,rank:pageRank,gacha:pGacha,draw:pDraw,arm:pArm})[page](m,g);root.scrollTop=y}
function slotCard(id,label,k){const g=gunById(id),b=el('button','fslot');b.type='button';if(g){b.style.setProperty('--c',GCOL[g.r]);b.append(el('small','',label),gunImg(g),el('b','',`<em>${GR[g.r]}</em>${esc(g.n)}`))}else b.append(el('small','',label),el('b','','なし（武器庫で装備）'));b.onclick=()=>{se('pa',1.1);page='arm';lobby();root.scrollTop=0};return b}
function pGo(m,g){g.mode=g.mode||0;const list=owned(),me=myCard();
 if(me===undefined){m.append(el('p','fnote','カードがまだありません。先にカードガチャで1枚手に入れよう！'));return}
 const hero=el('div','fhero',`<div class="fcard" style="--c:${R[C[me][2]][0]}">${faceHtml(me)}</div><div><small>出撃キャラ</small><b>${esc(C[me][0])}</b><span>【${C[me][2]}】力${cpow(me)}</span><span>HP <em>${hpOf(me)}</em></span></div>`);
 const pk=el('div','fpick');list.slice(0,60).forEach(i=>{const b=el('button',i===me?'on':'',faceHtml(i)+`<small>${hpOf(i)}</small>`);b.type='button';b.title=C[i][0];b.style.setProperty('--c',R[C[i][2]][0]);if(!faceSrc(i))b.style.background=R[C[i][2]][0];b.onclick=()=>{se('pa',1.1);const x=pk.scrollLeft;g.pick=i;saveStats();lobby();const n=root.querySelector('.fpick');if(n)n.scrollLeft=x};pk.append(b)});
 const slots=el('div','fslots');slots.append(slotCard(g.eq[0],'メイン武器',0),slotCard(g.eq[1],'サブ武器',1));
 const seg=(title,arr,key)=>{const d=el('div','fseg',`<small>${title}</small>`);arr.forEach((a,k)=>{const b=el('button',g[key]===k?'on':'',a.n);b.type='button';b.onclick=()=>{se('pa',1.1);g[key]=k;saveStats();lobby()};d.append(b)});return d};
 const go=el('button','fgo','出撃する');go.type='button';go.onclick=()=>{se('vs',1.2);startGame()};
 m.append(hero,pk,slots,seg('マップ',MAPS,'map'),seg('モード',[{n:'3対3'},{n:'🧟サバイバル'},{n:'🪂バトロワ'}],'mode'),seg('つよさ',DIFF,'diff'),go,el('p','fnote',g.mode===2?`🪂バトロワ：とても広いマップに敵CPU24人。やられたら終わりの1回勝負！時間とともに青いゾーンが縮み、外にいるとダメージ。最後の1人になれば優勝（+400pt）。順位とキル数でもptがもらえます。しゃがみ・伏せ・ジャンプで撃ち合いを有利に。<br>最高順位 第${g.brb||'-'}位・優勝 ${g.brw||0}回<br>`:g.mode===1?`🧟サバイバル：味方2人と組んで、次々に来る敵のウェーブを倒し続けよう！WAVEが進むほど敵が増えて強くなり、5の倍数のWAVEはボス登場。あなたが3回やられたら終了。ウェーブを倒すたびにHPが30%回復、グレネードとポーションも補充。<br>報酬はクリアしたWAVEの数とキル数で決まります。自己ベスト WAVE ${g.sbest||0}（${g.sk||0}キル）<br>`:`3対3のチーム戦・先に12回倒すか3分で決着（相手はCPU）。<br>💣グレネード2個・🧪ポーション2個（HP回復）・倒すほどウルトがたまり、満タンで8秒パワーアップ！（試合中に復活すると補充）<br>勝利 +${Math.round(80*DIFF[g.diff].mul)}pt、倒した数でも加算。<br>戦績 ${g.w||0}勝 ${g.l||0}敗・通算${g.k||0}キル`))}
// ── 銃ガチャの演出: 補給ケースが落ちる → 色が上がる → フタが開く → 立体の銃が回りながら出る ──
const lite=()=>document.documentElement.classList.contains('lite');
// 同じ絵を何枚も重ねて厚みを出す
function gun3d(g){if(!g.d&&g3init()){const w=el('div','g3d g3real'),c=document.createElement('canvas');c.width=360;c.height=220;c.style.cssText='width:100%;display:block';w.append(c);w.__g=g;g3draw(c,modelOf(g),{az:30,el:14,rim:rimOf(g.r)});return w}const w=el('div','g3d'),b=el('div','g3b'),n=lite()?5:11;for(let k=0;k<n;k++){const c=gunImg(g);c.style.transform=`translateZ(${(k-(n-1)/2)*(lite()?3:1.5)}px)`;c.className=k===0||k===n-1?'face':'side';b.append(c)}w.append(b);return w}
// 指で回せるようにする
function spinGun(w){if(w.__g){const g=w.__g,c=w.firstChild,m=modelOf(g);let az=30,el=14,x0=null,y0=0,seen=0,tick=0,last=performance.now();
  w.onpointerdown=e=>{x0=e.clientX;y0=e.clientY;w.setPointerCapture?.(e.pointerId)};w.onpointermove=e=>{if(x0===null)return;az+=(e.clientX-x0)*.6;el=clamp(el-(e.clientY-y0)*.4,-20,60);x0=e.clientX;y0=e.clientY};w.onpointerup=w.onpointercancel=()=>x0=null;
  const f=t=>{if(w.isConnected)seen=1;else if(seen||++tick>90)return;if(w.isConnected){if(x0===null)az+=(t-last)*.022;g3draw(c,m,{az,el,rim:rimOf(g.r)})}last=t;requestAnimationFrame(f)};requestAnimationFrame(f);return}
 const b=w.firstChild;let x0=null,y0=0,ry=0,rx=0,moved=false;w.onpointerdown=e=>{x0=e.clientX-ry/.8;y0=e.clientY+rx/.5;moved=false;w.setPointerCapture?.(e.pointerId)};
 w.onpointermove=e=>{if(x0===null)return;const ny=(e.clientX-x0)*.8,nx=clamp((y0-e.clientY)*.5,-45,45);if(!moved&&Math.abs(ny-ry)+Math.abs(nx-rx)<6)return;moved=true;ry=ny;rx=nx;b.style.animation='none';b.style.transform=`rotateX(${rx}deg) rotateY(${ry}deg)`};
 w.onpointerup=w.onpointercancel=()=>x0=null;w.onclick=e=>{if(moved)e.stopPropagation()}}
const motes=n=>lite()?'':`<div class="gmotes">${Array.from({length:n},()=>`<i style="left:${rnd(100)}%;width:${3+rnd(6)}px;animation-duration:${(1.6+Math.random()*2).toFixed(2)}s;animation-delay:-${(Math.random()*3).toFixed(2)}s"></i>`).join('')}</div>`;
function gachaShow(guns,title){const many=guns.length>1,best=Math.max(...guns.map(g=>g.r));
 const o=el('div','gfx',`<div class="gbg"></div><div class="gtape top"><span>${'WEAPON SUPPLY // HOSHIKUZU ARMS // '.repeat(6)}</span></div><div class="gtape low"><span>${'STAR SHOOTER // SUPPLY DROP // '.repeat(6)}</span></div><div class="gstage"></div><button type="button" class="gskip">SKIP ▶▶</button><div class="gtap">タップで進む</div>`);
 const stage=o.querySelector('.gstage');let timers=[],step=0,born=0,gone=false;
 const later=(f,t)=>timers.push(setTimeout(()=>o.isConnected&&f(),t)),stop=()=>{timers.forEach(clearTimeout);timers=[]};
 const col=c=>o.style.setProperty('--c',c);
 const shake=()=>{o.classList.remove('shake');void o.offsetWidth;o.classList.add('shake')};
 const burst=c=>{const f=el('div','gflash');f.style.setProperty('--f',c);o.append(f);setTimeout(()=>f.remove(),700)};
 const finish=()=>{if(gone)return;gone=true;stop();o.remove();if(many)result(guns,title,true);else lobby()};
 function crate(){step=-1;col(GCOL[0]);stage.className='gstage';
  stage.innerHTML=`<div class="ghead"><small>SUPPLY DROP</small><b>補給ケース到着</b></div><div class="gcase"><div class="gbox"><div class="gtray"><i></i></div><div class="gfront"><span>HOSHIKUZU ARMS</span><u></u></div><div class="gside l"></div><div class="gside r"></div><div class="glid"><div class="gout"><em>✦</em><b>${many?'×10':'×1'}</b><span>WEAPON CASE</span><s></s></div><div class="gin"></div><div class="glip"><i></i><i></i></div></div></div></div><div class="gbeam"></div><div class="gmeter">${GR.map((r,k)=>`<i style="--m:${GCOL[k]}">${r}</i>`).join('')}</div>`;
  const meter=stage.querySelectorAll('.gmeter i');
  se('swish',1.2);later(()=>{se('guard',1.3);shake();stage.classList.add('landed');meter[0].classList.add('on')},480);
  for(let k=1;k<=best;k++)later(()=>{col(GCOL[k]);meter[k].classList.add('on');se(k>=3?'crit':'pa',1.1+k*.12);stage.classList.remove('up');void stage.offsetWidth;stage.classList.add('up');if(k>=3)shake()},600+k*470);
  later(openCase,1250+best*470)}
 function openCase(){if(step>=0)return;step=0;stop();born=realNow();col(GCOL[best]);stage.querySelectorAll('.gmeter i').forEach((m,k)=>m.classList.toggle('on',k<=best));stage.classList.add('landed','open');se('capopen',1.4);
  later(()=>{se(best>=3?'blast':'swish',1.2);burst(best>=3?GCOL[best]:'#fff');shake()},520);later(()=>show(0),900)}
 function show(k){stop();step=k+1;born=realNow();const g=guns[k],high=g.r>=3,t=TYPE[g.t],st=gunStat(g);col(GCOL[g.r]);
  stage.className=`gstage reveal r${g.r}${high?' high':''}`;
  stage.innerHTML=`${motes(8+g.r*5)}<div class="gbig">${GR[g.r]}</div><div class="gslash"><i></i><i></i></div>${high?`<div class="gcut"><small>${g.r===4?'ULTRA RARE WEAPON':'SUPER SPECIAL WEAPON'}</small><b>${GR[g.r]}</b></div>`:''}<div class="gcount">${many?`${k+1} / ${guns.length}`:title}</div><div class="ghold"></div><div class="ginfo"><em>${GR[g.r]}</em><b>${esc(g.n)}</b><small>${t.n}・威力${Math.round(st.dmg)}${st.pel>1?'×'+st.pel:''}・連射${st.rps.toFixed(1)}・装弾${st.mag}</small><div class="fab">${abHtml(g)}</div></div>`;
  const w=gun3d(g);spinGun(w);stage.querySelector('.ghold').append(w);
  const hit=()=>{se(high?'super':g.r===2?'lvup':'shot',high?1.3:1);if(g.r>=2)burst(GCOL[g.r]);if(high)shake()};
  if(high){se('vs',1.2);later(hit,1000)}else later(hit,120);
  if(!many){const b=el('button','fgo gok','OK');b.type='button';b.onclick=e=>{e.stopPropagation();se('bsel',1.4);finish()};later(()=>stage.append(b),high?1500:600);o.classList.add('last')}
  else if(g.r<2&&k<guns.length-1)later(()=>show(k+1),1200)}
 o.onclick=e=>{e.stopPropagation();if(e.target.closest('.gskip,.gok'))return;if(step<0)return openCase();if(step===0||!many)return;if(realNow()-born<(guns[step-1].r>=3?1300:300))return;if(step<guns.length)show(step);else finish()};
 o.querySelector('.gskip').onclick=e=>{e.stopPropagation();se('bsel',1.2);if(many)return finish();stop();show(0);o.querySelector('.gskip').remove()};
 root.append(o);crate()}
function result(guns,title,quiet){const o=el('div','fres',`<h3>${title}</h3><div></div><button type="button" class="fgo">OK</button>`),box=o.children[1];if(guns.length>1)box.className='many';
 guns.forEach((g,k)=>{const d=el('div','fgun',`<em>${GR[g.r]}</em>`);d.style.setProperty('--c',GCOL[g.r]);d.style.animationDelay=k*.09+'s';d.append(gunImg(g),el('b','',esc(g.n)),el('small','',TYPE[g.t].n),el('div','fab',abHtml(g)));box.append(d)});
 const best=Math.max(...guns.map(g=>g.r));if(quiet)se('pa',1.1);else{se(best>=3?'super':best>=2?'lvup':'capopen',1.2);if(best>=3)flash(GCOL[best],.6,600)}
 o.querySelector('.fgo').onclick=()=>{o.remove();lobby()};root.append(o)}
function pull(n){const g=G(),cost=n===10?PULL10:PULL;if(stats.pt<cost)return lobby('ポイントが足りません');if(g.list.length+n>INV)return lobby(`武器庫がいっぱいです（最大${INV}丁）。いらない銃を売ってね`);
 stats.pt-=cost;const out=[];for(let k=0;k<n;k++){const min=n===10&&k===9&&!out.some(x=>x.r>=2)?2:0;out.push(newGun(null,rollRar(min)))}
 g.list.push(...out);upDone();lobby();gachaShow(out,n===10?'10連の結果':'銃ガチャ')}
function pGacha(m){const a=el('div','fbanner','<b>銃ガチャ</b><small>実在風の銃100種類以上・フルオートショットガンも！能力はランダム</small>');
 const b1=el('button','fgo',`1回引く ${PULL}pt`),b10=el('button','fgo gold',`10連 ${PULL10}pt<small>SR以上が1丁確定</small>`);[b1,b10].forEach((b,k)=>{b.type='button';b.disabled=stats.pt<(k?PULL10:PULL);b.onclick=()=>twice(b,'もう一度タップ',()=>pull(k?10:1))});
 const demo=gun3d({id:'demo',t:'snipe',r:4,a:[],n:''});spinGun(demo);a.prepend(demo);
 m.append(a,b1,b10,el('div','ftable',`<h4>提供割合</h4>${GR.map((r,k)=>`<p><b style="color:${GCOL[k]}">${r}</b><span>能力${GAB[k]}個・威力×${GMUL[k]}</span><em>${GRATE[k]}%</em></p>`).reverse().join('')}<h4>能力（どれも同じ確率）</h4>${Object.values(AB).map(([n,lo,hi,f])=>`<p><b>${n}</b><span>${lo===hi?f(lo):f(lo+'〜'+hi)}</span></p>`).join('')}`))}
// ── お絵描き銃 ──
let draft=null;
function pDraw(m,g){const free=!g.free,cost=free?0:DRAWCOST,n=g.list.filter(x=>x.d).length;
 if(!draft){draft={c:document.createElement('canvas'),undo:[],col:'#2b2f45',w:9,t:'ar',name:'',er:false};draft.c.width=360;draft.c.height=220}
 const d=draft,cv=d.c,x=cv.getContext('2d'),wrap=el('div','fpad','<span>◀ 銃口</span>');wrap.append(cv);
 const gl=MODELS.filter(q=>q.t===d.t);if(d.gi==null)d.gi=-1;if(d.gi>=gl.length)d.gi=-1;
 if(d.gi>=0){const gc=document.createElement('canvas');gc.width=360;gc.height=220;paintGun(gc,gl[d.gi],1,0,'#4fc8ff');const g2=document.createElement('canvas');g2.width=360;g2.height=220;const q=g2.getContext('2d');q.globalAlpha=.5;q.drawImage(gc,0,0);wrap.style.backgroundImage=`url(${g2.toDataURL()})`;wrap.style.backgroundSize='100% 100%';wrap.style.backgroundRepeat='no-repeat'}
 const snap=()=>{d.undo.push(x.getImageData(0,0,360,220));if(d.undo.length>20)d.undo.shift()};
 let last=null;const pos=e=>{const r=cv.getBoundingClientRect();return[(e.clientX-r.left)*360/r.width,(e.clientY-r.top)*220/r.height]};
 const line=(a,b)=>{x.globalCompositeOperation=d.er?'destination-out':'source-over';x.strokeStyle=d.col;x.lineWidth=d.er?d.w*2:d.w;x.lineCap=x.lineJoin='round';x.beginPath();x.moveTo(...a);x.lineTo(b[0]+.01,b[1]);x.stroke();x.globalCompositeOperation='source-over'};
 cv.onpointerdown=e=>{e.preventDefault();cv.setPointerCapture(e.pointerId);snap();last=pos(e);line(last,last)};
 cv.onpointermove=e=>{if(!last)return;const q=pos(e);line(last,q);last=q};cv.onpointerup=cv.onpointercancel=()=>last=null;
 const PALS=[['ベーシック',['#2b2f45','#8c93a8','#ffffff','#e8443c','#ff9a2e','#ffd93d','#46c46a','#35a7ff','#8b5cff','#ff6fb0','#8a5a34']],['ミリタリー',['#3b4228','#5a6b3a','#8a8f5a','#c2b280','#6e5b3f','#2b2b2b','#4a4f55','#8d8d80']],['ネオン',['#ff2d95','#00f0ff','#b6ff00','#ffee00','#9d4dff','#ff6a00','#00ff9c','#ffffff']],['パステル',['#ffd1dc','#ffe5b4','#fff3b0','#c9f2c7','#bde7ff','#d6c8ff','#ffc8f0','#f4f4f4']],['メタル',['#1c1f24','#3a3f47','#6b7280','#9aa3ad','#c9d1d9','#e8ecef','#b08d57','#d4af37']],['ファイア',['#3d0c02','#8b1a0a','#d62d20','#ff6a13','#ffa41b','#ffd23d','#fff3b0','#2a2a2a']],['アイス',['#0b2545','#13315c','#1f6fb5','#35a7ff','#8ad8ff','#d6f3ff','#ffffff','#7a8aa0']],['カモ',['#4b5320','#6b7a3a','#2f3a1c','#8b7d4a','#3b3024','#a69b6a','#1e2414','#59603a']],['ゴールド',['#3a2a05','#7a5a10','#b8860b','#d4af37','#ffd700','#ffe680','#fff6c8','#ffffff']]];
 if(d.pal==null||d.pal>=PALS.length)d.pal=0;
 const row=el('div','ftools');PALS[d.pal][1].forEach(c=>{const b=el('button',!d.er&&d.col.toLowerCase()===c?'on':'');b.type='button';b.style.background=c;b.onclick=()=>{d.col=c;d.er=false;lobby()};row.append(b)});
 const cpk=el('label','fcpick','🎨 好きな色を選ぶ');const cp=document.createElement('input');cp.type='color';cp.value=/^#[0-9a-f]{6}$/i.test(d.col)?d.col:'#2b2f45';cp.oninput=()=>{d.col=cp.value;d.er=false;row.querySelectorAll('button').forEach(b=>b.classList.remove('on'));cpk.style.setProperty('--cc',cp.value)};cpk.style.setProperty('--cc',cp.value);cpk.append(cp);
 const pal=el('div','fseg','<small>色のテンプレート</small>');PALS.forEach(([n_],k)=>{const b=el('button',d.pal===k?'on':'',n_);b.type='button';b.onclick=()=>{d.pal=k;lobby()};pal.append(b)});
 const row2=el('div','fseg');const tool=(t,fn,on)=>{const b=el('button',on?'on':'',t);b.type='button';b.onclick=fn;row2.append(b)};
 [['細',4],['中',9],['太',20]].forEach(([t,w])=>tool(t,()=>{d.w=w;lobby()},d.w===w));tool('消しゴム',()=>{d.er=!d.er;lobby()},d.er);tool('戻す',()=>{const u=d.undo.pop();if(u)x.putImageData(u,0,0)});
 tool('左右反転',()=>{snap();const t=document.createElement('canvas');t.width=360;t.height=220;t.getContext('2d').drawImage(cv,0,0);x.clearRect(0,0,360,220);x.save();x.translate(360,0);x.scale(-1,1);x.drawImage(t,0,0);x.restore()});
 tool(d.gi>=0?'下絵:'+gl[d.gi].n:'下絵(お手本)',()=>{d.gi=d.gi+1>=gl.length?-1:d.gi+1;lobby()},d.gi>=0);tool('全部消す',()=>{snap();x.clearRect(0,0,360,220)});
 const file=el('label','ffile','📷 紙に描いた銃の写真を使う（白い紙は透明になる）<input type="file" accept="image/*">');
 file.querySelector('input').onchange=e=>{const f=e.target.files[0];if(!f)return;const im=new Image(),u=URL.createObjectURL(f);im.onload=()=>{snap();x.clearRect(0,0,360,220);const s=Math.min(360/im.width,220/im.height),w=im.width*s,h=im.height*s;x.drawImage(im,(360-w)/2,(220-h)/2,w,h);URL.revokeObjectURL(u);cutPaper(x)};im.src=u};
 const types=el('div','fseg','<small>銃のタイプ（性能の元になる）</small>');Object.entries(TYPE).forEach(([k,t])=>{const b=el('button',d.t===k?'on':'',t.n);b.type='button';b.onclick=()=>{d.t=k;d.gi=-1;lobby()};types.append(b)});
 const nm=el('input','fname');nm.maxLength=12;nm.placeholder='銃の名前（12文字まで）';nm.value=d.name;nm.oninput=()=>d.name=nm.value;
 const go=el('button','fgo gold',`完成！ 能力を抽選する<small>${free?'初回は無料':cost+'pt'}・レアリティと能力はランダム</small>`);go.type='button';go.disabled=stats.pt<cost;
 go.onclick=()=>{let dots=0;const px=x.getImageData(0,0,360,220).data;for(let i=3;i<px.length;i+=16)if(px[i]>40)dots++;if(dots<60)return lobby('先に銃を描いてね');
  if(n>=DRAWMAX)return lobby(`お絵描き銃は${DRAWMAX}丁まで。武器庫で整理してね`);if(g.list.length>=INV)return lobby('武器庫がいっぱいです');
  twice(go,'もう一度タップ',()=>{if(stats.pt<cost)return;const gun=newGun(d.t,rollRar(),d.name.trim()||'手描きの'+TYPE[d.t].n,true);arts()[gun.id]=crop(cv);if(!saveArt()){delete arts()[gun.id];return lobby('端末の保存容量が足りず、絵を保存できませんでした')}
   stats.pt-=cost;g.free=1;g.list.push(gun);if(g.eq[0]==='base')g.eq[0]=gun.id;draft=null;upDone();lobby();setTimeout(()=>result([gun],'あなたの銃が完成！'),60)})};
 m.append(el('p','fnote','指で銃を描くと、そのまま武器になる。<b>銃口は左向き</b>で描いてね。'),wrap,pal,row,cpk,row2,file,types,nm,go,el('p','fnote',`お絵描き銃 ${n}/${DRAWMAX}丁・描いた絵はこの端末だけに保存されます`))}
function cutPaper(x){const im=x.getImageData(0,0,360,220),p=im.data;let s=[],k=0;for(let i=0;i<p.length;i+=40)if(p[i+3]>200)s.push(p[i]+p[i+1]+p[i+2]);s.sort((a,b)=>a-b);const paper=s[s.length*.75|0]||700,th=paper-90;
 for(let i=0;i<p.length;i+=4){const v=p[i]+p[i+1]+p[i+2],sat=Math.max(p[i],p[i+1],p[i+2])-Math.min(p[i],p[i+1],p[i+2]);if(v>th&&sat<45)p[i+3]=Math.max(0,Math.min(p[i+3],(th+30-v)*8))}x.putImageData(im,0,0)}
function crop(cv){const p=cv.getContext('2d').getImageData(0,0,360,220).data;let a=360,b=220,c=0,d=0;for(let y=0;y<220;y++)for(let x=0;x<360;x++)if(p[(y*360+x)*4+3]>30){a=Math.min(a,x);c=Math.max(c,x);b=Math.min(b,y);d=Math.max(d,y)}
 const o=document.createElement('canvas');o.width=360;o.height=220;const w=c-a+1,h=d-b+1,s=Math.min(344/w,204/h);o.getContext('2d').drawImage(cv,a,b,w,h,(360-w*s)/2,(220-h*s)/2,w*s,h*s);const u=o.toDataURL('image/webp',.85);return u.startsWith('data:image/webp')?u:o.toDataURL('image/png')}
// ════ 武器庫: 銃が飾られた立体の壁。左右になぞると部屋が回る ════
const APER=6,ADEG=54;let aWall=0,aSel='',aFilt='all',aSort='pow',aBulk=[1,1,0,0,0],aOpen=false;
const gPow=g=>{const t=gunStat(g);return t.dmg*(t.pel||1)*t.rps*(1+Math.min(t.mag,40)/200)};
function mounted(g){const w=el('div','amgun');w.append(Object.assign(gunImg(g),{className:'shadow'}));const n=lite()?2:5;for(let k=0;k<n;k++){const c=gunImg(g);c.className=k===n-1?'face':'side';c.style.transform=`translateZ(${10+k*2}px)`;w.append(c)}return w}
function pArm(m,g){const ord=new Map(g.list.map((x,i)=>[x,i])),srt={pow:(a,b)=>gPow(b)-gPow(a),new:(a,b)=>ord.get(b)-ord.get(a),rar:(a,b)=>b.r-a.r||gPow(b)-gPow(a)}[aSort],shown=g.list.filter(x=>aFilt==='all'||x.t===aFilt).sort(srt),list=aFilt==='all'?[BASE,...shown]:shown;
 if(!list.length)list.push(BASE);const walls=Math.max(3,Math.ceil(list.length/APER));
 if(!list.some(x=>x.id===aSel)){aSel=list.some(x=>x.id===g.eq[0])?g.eq[0]:BASE.id;aWall=Math.floor(list.findIndex(x=>x.id===aSel)/APER)}aWall=clamp(aWall,0,walls-1);
 const view=el('div','aview','<div class="aceil"></div><div class="afloor"></div><div class="aroom"></div>'),room=view.querySelector('.aroom'),bar=el('div','abar','<button type="button" aria-label="左の壁">◀</button><span></span><button type="button" aria-label="右の壁">▶</button>'),det=el('div','adet');
 const PW=Math.min(330,Math.max(270,innerWidth-54)),R_=PW/2/Math.tan(ADEG*Math.PI/360),panels=new Map();
 const panel=k=>{const p=el('div','awall',`<i class="alamp"></i><u class="asign">HOSHIKUZU ARMS ／ ${String(k+1).padStart(2,'0')}</u><div class="agrid"></div>`),gr=p.querySelector('.agrid');p.style.width=PW+'px';p.style.marginLeft=-PW/2+'px';
  for(let i=0;i<APER;i++){const gun=list[k*APER+i];if(!gun){gr.append(el('div','ahook empty','<i></i><i></i><small>空きフック</small>'));continue}
   const b=el('button','ahook'+(gun.id===aSel?' on':''),'<i></i><i></i>');b.type='button';b.dataset.id=gun.id;b.style.setProperty('--c',GCOL[gun.r]);
   b.append(mounted(gun),el('span','aplate',`<em>${GR[gun.r]}</em>${esc(gun.n)}${gun.d?' ✎':''}`));const eq=g.eq.indexOf(gun.id);if(eq>=0)b.append(el('b','atag',eq?'サブ':'メイン'));gr.append(b)}
  return p};
 const place=pos=>{for(let k=0;k<walls;k++){const d=k-pos;let p=panels.get(k);if(Math.abs(d)>1.6){if(p){p.remove();panels.delete(k)}continue}if(!p){p=panel(k);panels.set(k,p);room.append(p)}
   p.style.transform=`translateZ(${R_}px) rotateY(${-d*ADEG}deg) translateZ(${-R_}px)`;p.style.filter=`brightness(${(1-Math.min(1,Math.abs(d))*.45).toFixed(2)})`}};
 const turn=k=>{aWall=clamp(k,0,walls-1);view.classList.remove('drag');place(aWall);bar.children[1].textContent=`壁 ${aWall+1} / ${walls}　（左右になぞって回る）`;bar.children[0].disabled=!aWall;bar.children[2].disabled=aWall===walls-1};
 const detail=()=>{const gun=list.find(x=>x.id===aSel)||BASE,s=gunStat(gun);det.innerHTML='';det.style.setProperty('--c',GCOL[gun.r]);const w=gun3d(gun);spinGun(w);
  det.append(w,el('b','aname',`<em>${GR[gun.r]}</em>${esc(gun.n)}${gun.d?' ✎':''}`),el('small','',`${TYPE[gun.t].n}・威力${Math.round(s.dmg)}${s.pel>1?'×'+s.pel:''}・連射${s.rps.toFixed(1)}・装弾${s.mag}`),el('div','fab',abHtml(gun)));
  const a=el('div','fact');const btn=(t,fn,on,dis)=>{const b=el('button',on?'on':'',t);b.type='button';b.disabled=!!dis;b.onclick=()=>fn(b);a.append(b)};
  [0,1].forEach(k=>btn(g.eq[k]===gun.id?(k?'サブ中':'メイン中'):(k?'サブに':'メインに'),()=>{se('pa',1.1);const o=1-k;if(g.eq[o]===gun.id)g.eq[o]=g.eq[k];g.eq[k]=g.eq[k]===gun.id&&k?'':gun.id;if(!g.eq[0])g.eq[0]='base';saveStats();lobby()},g.eq[k]===gun.id));
  if(gun!==BASE){btn('引き直し',b=>twice(b,`${REROLL}pt?`,()=>{if(stats.pt<REROLL)return;stats.pt-=REROLL;gun.a=rollAb(gun.r);upDone();se('lvup',1.2);lobby()}),false,stats.pt<REROLL);
   btn('売る',b=>twice(b,`+${GSELL[gun.r]}pt?`,()=>{g.list=g.list.filter(x=>x!==gun);g.eq=g.eq.map((e,k)=>e===gun.id?(k?'':'base'):e);if(gun.d){delete arts()[gun.id];saveArt()}stats.pt+=GSELL[gun.r];aSel='';ding();upDone();lobby()}))}
  det.append(a)};
 bar.children[0].onclick=()=>{se('swish',1);turn(aWall-1)};bar.children[2].onclick=()=>{se('swish',1);turn(aWall+1)};
 let x0=null,pos=0,moved=false;
 view.onpointerdown=e=>{x0=e.clientX;moved=false};
 view.onpointermove=e=>{if(x0===null)return;const dx=e.clientX-x0;if(!moved&&Math.abs(dx)<10)return;if(!moved){moved=true;view.setPointerCapture?.(e.pointerId);view.classList.add('drag')}pos=clamp(aWall-dx/(PW*.8),-.3,walls-.7);place(pos)};
 view.onpointerup=view.onpointercancel=()=>{if(x0===null)return;x0=null;if(!moved)return;const to=Math.abs(pos-aWall)>.18?(pos>aWall?Math.ceil(pos):Math.floor(pos)):aWall;if(clamp(to,0,walls-1)!==aWall)se('swish',1);turn(to)};
 view.onclick=e=>{if(moved){moved=false;return}const b=e.target.closest('.ahook[data-id]');if(!b)return;se('pa',1.1);aSel=b.dataset.id;view.querySelectorAll('.ahook').forEach(h=>h.classList.toggle('on',h.dataset.id===aSel));detail()};
 const tb=el('div','atools'),chip=(box,t,on,fn)=>{const b=el('button',on?'on':'',t);b.type='button';b.onclick=fn;box.append(b)};
 const f1=el('div','fseg','<small>武器の種類</small>');chip(f1,'全部',aFilt==='all',()=>{aFilt='all';aWall=0;lobby()});Object.entries(TYPE).forEach(([k,t])=>{const n=g.list.filter(x=>x.t===k).length;if(n)chip(f1,`${t.n} ${n}`,aFilt===k,()=>{aFilt=k;aWall=0;lobby()})});
 const f2=el('div','fseg','<small>並び順</small>');[['pow','強い順'],['new','新しい順'],['rar','レア順']].forEach(([k,t])=>chip(f2,t,aSort===k,()=>{aSort=k;aWall=0;lobby()}));
 const cand=g.list.filter(x=>aBulk[x.r]&&(aFilt==='all'||x.t===aFilt)&&!g.eq.includes(x.id)),tot=cand.reduce((a,x)=>a+GSELL[x.r],0);
 const f3=el('div','fseg','<small>まとめて売る（装備中の銃は売れません）</small>');chip(f3,aOpen?'▲ 閉じる':'🗑 一括売却',aOpen,()=>{aOpen=!aOpen;lobby()});
 if(aOpen){GR.forEach((r,i)=>{const n=g.list.filter(x=>x.r===i&&(aFilt==='all'||x.t===aFilt)&&!g.eq.includes(x.id)).length;chip(f3,`${r} ${n}`,aBulk[i],()=>{aBulk[i]=aBulk[i]?0:1;lobby()})});
  const sb=el('button','fgo gold',`選んだ${cand.length}丁を売る<small>+${tot}pt${aFilt==='all'?'':'（表示中の種類のみ）'}</small>`);sb.type='button';sb.disabled=!cand.length;sb.style.flex='1 1 100%';
  sb.onclick=()=>twice(sb,`本当に${cand.length}丁を売る？`,()=>{const ids=new Set(cand.map(x=>x.id));g.list=g.list.filter(x=>!ids.has(x.id));for(const x of cand)if(x.d)delete arts()[x.id];saveArt();stats.pt+=tot;aSel='';ding();upDone();lobby(`${cand.length}丁を売って${tot}pt獲得`)});f3.append(sb)}
 tb.append(f1,f2,f3);
 m.append(el('p','fnote',`${g.list.length}/${INV}丁（表示 ${shown.length}丁）・能力の引き直し ${REROLL}pt・銃をタップで手に取る`),tb,view,bar,det);turn(aWall);detail()}
// ════ 試合 ════
let S=null;
function stopGame(){if(!S)return;const s=S;S=null;s.dead=true;s.netOff?.();s.abort.abort();const x=s.gl?.getExtension('WEBGL_lose_context');x?.loseContext();s.ui?.remove()}
const VS=`attribute vec3 p;attribute vec2 t;attribute float l;uniform mat4 M;uniform vec3 cam;varying vec2 uv;varying float li,fd;void main(){gl_Position=M*vec4(p,1.);uv=t;li=l;fd=length(p-cam);}`;
const FS=`precision mediump float;uniform vec2 fg;uniform sampler2D s;uniform vec4 tint;uniform vec3 fog;uniform float fk,flashy;varying vec2 uv;varying float li,fd;void main(){vec4 c=texture2D(s,uv)*tint;if(c.a<.02)discard;vec3 col=c.rgb*li;col=mix(col,vec3(1.),flashy);col=mix(col,fog,clamp((fd-fg.x)/fg.y,0.,.85)*fk);gl_FragColor=vec4(col,c.a);}`;
const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255);
function canv(w,h,fn){const c=document.createElement('canvas');c.width=w;c.height=h;fn(c.getContext('2d'),w,h);return c}
function wallTex(m){return canv(256,256,(x,w,h)=>{const q=x.createLinearGradient(0,0,0,h);q.addColorStop(0,m.wall);q.addColorStop(1,'#1c2036');x.fillStyle=q;x.fillRect(0,0,w,h);
 for(let i=0;i<900;i++){x.fillStyle=Math.random()<.5?'#ffffff0c':'#0000001a';x.beginPath();x.arc(rand(0,w),rand(0,h),rand(.5,2.5),0,7);x.fill()}
 x.strokeStyle='#0007';x.lineWidth=5;x.strokeRect(2,2,252,252);x.beginPath();x.moveTo(128,0);x.lineTo(128,150);x.moveTo(0,150);x.lineTo(256,150);x.stroke();x.strokeStyle='#fff2';x.lineWidth=2;x.beginPath();x.moveTo(132,4);x.lineTo(132,146);x.moveTo(4,154);x.lineTo(252,154);x.stroke();
 x.shadowColor=m.glow;x.shadowBlur=16;x.fillStyle=m.glow;x.fillRect(0,186,256,6);x.fillRect(22,34,40,5);x.fillRect(22,48,24,5);x.shadowBlur=0;x.fillStyle='#0006';for(let i=0;i<7;i++)x.fillRect(168,40+i*12,64,5);x.fillStyle='#cfd6ee';for(const [a,b] of [[14,14],[114,14],[142,14],[242,14],[14,138],[242,138],[14,240],[242,240]]){x.beginPath();x.arc(a,b,4,0,7);x.fill()}})}
function crateTex(m){return canv(128,128,(x)=>{const q=x.createLinearGradient(0,0,128,128);q.addColorStop(0,'#d7a45c');q.addColorStop(1,'#7a5126');x.fillStyle=q;x.fillRect(0,0,128,128);x.strokeStyle='#4a2d12';x.lineWidth=9;x.strokeRect(5,5,118,118);x.beginPath();x.moveTo(12,12);x.lineTo(116,116);x.moveTo(116,12);x.lineTo(12,116);x.stroke();x.fillStyle=m.glow;x.shadowColor=m.glow;x.shadowBlur=12;star(x,64,64,22)})}
function star(x,cx,cy,r){x.beginPath();for(let k=0;k<10;k++){const a=-Math.PI/2+k*Math.PI/5,q=k%2?r*.45:r;x.lineTo(cx+Math.cos(a)*q,cy+Math.sin(a)*q)}x.closePath();x.fill()}
function floorTex(m){return canv(256,256,(x)=>{x.fillStyle=m.floor;x.fillRect(0,0,256,256);for(let i=0;i<1600;i++){x.fillStyle=Math.random()<.5?'#ffffff0b':'#00000018';x.beginPath();x.arc(rand(0,256),rand(0,256),rand(.5,3),0,7);x.fill()}x.strokeStyle='#0008';x.lineWidth=3;for(const v of [0,128,256]){x.beginPath();x.moveTo(v,0);x.lineTo(v,256);x.moveTo(0,v);x.lineTo(256,v);x.stroke()}x.fillStyle=m.glow+'55';for(const a of [14,142])for(const b of [14,142])x.fillRect(a,b,18,3)})}
function skyTex(m){return canv(1024,512,(x,w,h)=>{const q=x.createLinearGradient(0,0,0,h);q.addColorStop(0,m.sky[0]);q.addColorStop(.55,m.sky[1]);q.addColorStop(.72,m.sky[2]);q.addColorStop(1,'#151326');x.fillStyle=q;x.fillRect(0,0,w,h);
 for(let i=0;i<420;i++){x.fillStyle=`rgba(255,255,255,${rand(.2,1)})`;x.beginPath();x.arc(rand(0,w),rand(0,330),Math.random()<.04?2.200:rand(.4,1.2),0,7);x.fill()}
 const p=x.createRadialGradient(700,120,10,730,150,95);p.addColorStop(0,'#fff3d6');p.addColorStop(.5,'#e7a86a');p.addColorStop(1,'#5a2f58');x.fillStyle=p;x.beginPath();x.arc(730,150,76,0,7);x.fill();x.strokeStyle='#ffd9a066';x.lineWidth=7;x.beginPath();x.ellipse(730,154,132,22,-.25,0,7);x.stroke();
 for(let i=0;i<46;i++){const bw=rand(18,54),bh=rand(24,104),bx=i*23;x.fillStyle='#0e1028';x.fillRect(bx,372-bh,bw,bh+40);x.fillStyle=m.glow+'99';for(let k=0;k<7;k++)if(Math.random()<.6)x.fillRect(bx+rand(3,bw-6),372-bh+rand(6,bh),3,4)}})}
function charTex(i,team,cb){const col=team?'#ff5468':'#3fb4ff';const c=canv(256,384,x=>{const draw=im=>{x.clearRect(0,0,256,384);x.shadowColor=col;x.shadowBlur=18;x.fillStyle=col;x.beginPath();x.roundRect(28,24,200,300,20);x.fill();x.shadowBlur=0;x.save();x.beginPath();x.roundRect(38,34,180,280,12);x.clip();x.fillStyle=faceSrc(i)?'#1a1838':R[C[i][2]][0];x.fillRect(38,34,180,280);
   if(im){const s=Math.max(180/im.width,280/im.height),w=im.width*s,h=im.height*s,fy=FOCUS[C[i][1]];x.drawImage(im,128-w/2,fy!=null?34-(h-280)*fy/100:174-h/2,w,h)}else{x.fillStyle=R[C[i][2]][0];star(x,128,160,70)}
   const q=x.createLinearGradient(0,230,0,314);q.addColorStop(0,'#0000');q.addColorStop(1,'#000d');x.fillStyle=q;x.fillRect(38,230,180,84);x.restore();x.fillStyle='#fff';x.font='900 24px sans-serif';x.textAlign='center';x.fillText(C[i][0].slice(0,8),128,300,168);x.strokeStyle='#ffffffcc';x.lineWidth=3;x.beginPath();x.roundRect(38,34,180,280,12);x.stroke()};
  draw();const src=faceSrc(i)||mobSrc();if(src){const im=new Image();im.onload=()=>{draw(im);cb()};im.src=src}});return c}
function brMap(){const N=300,g=Array.from({length:N},()=>Array(N).fill('.')),occ=Array.from({length:N},()=>Array(N).fill(0));
 const put=(c,r,k)=>{if(r>0&&c>0&&r<N-1&&c<N-1&&g[r][c]==='.')g[r][c]=k},set=(c,r,k)=>{if(r>0&&c>0&&r<N-1&&c<N-1)g[r][c]=k};
 for(let i=0;i<N;i++){g[0][i]=g[N-1][i]=g[i][0]=g[i][N-1]='#'}
 const lm=[];
 const ring=(c0,r0,w,h,gate)=>{for(let r=r0;r<r0+h;r++)for(let c=c0;c<c0+w;c++)if(r===r0||r===r0+h-1||c===c0||c===c0+w-1)set(c,r,'#');
  for(let k=0;k<4;k++){const mc=c0+(w>>1),mr=r0+(h>>1);for(let o=-gate;o<=gate;o++){if(k===0)set(mc+o,r0,'.');else if(k===1)set(mc+o,r0+h-1,'.');else if(k===2)set(c0,mr+o,'.');else set(c0+w-1,mr+o,'.')}}};
 const house=(c0,r0,w,h)=>{for(let r=r0;r<r0+h;r++)for(let c=c0;c<c0+w;c++)if(r===r0||r===r0+h-1||c===c0||c===c0+w-1)set(c,r,'#');const side=rnd(4),t=side<2?c0+2+rnd(Math.max(1,w-5)):r0+2+rnd(Math.max(1,h-5));for(let o=0;o<2;o++){if(side===0)set(t+o,r0,'.');else if(side===1)set(t+o,r0+h-1,'.');else if(side===2)set(c0,t+o,'.');else set(c0+w-1,t+o,'.')}for(let k=0;k<(w*h>>5);k++){const c=c0+2+rnd(Math.max(1,w-4)),r=r0+2+rnd(Math.max(1,h-4));if(g[r][c]==='.')set(c,r,Math.random()<.2?'P':'B')}};
 const castle=(c0,r0,w,h)=>{ring(c0,r0,w,h,2);for(const [a,b] of [[c0,r0],[c0+w-6,r0],[c0,r0+h-6],[c0+w-6,r0+h-6]])for(let r=b;r<b+6;r++)for(let c=a;c<a+6;c++)set(c,r,'#');house(c0+(w>>1)-8,r0+(h>>1)-8,16,16);for(let k=0;k<30;k++)put(c0+8+rnd(w-16),r0+8+rnd(h-16),Math.random()<.4?'P':'B')};
 const city=(c0,r0,w,h)=>{for(let r=r0;r+11<=r0+h;r+=14)for(let c=c0;c+10<=c0+w;c+=13)house(c+rnd(2),r+rnd(2),9+rnd(3),8+rnd(3))};
 const arena=(c0,r0,w,h)=>{const cx=c0+w/2,cz=r0+h/2,R=w/2;for(let a=0;a<720;a++){const t=a/720*6.2832,gap=Math.abs(Math.sin(t*2))<.1;if(!gap)for(const rr of [R,R-1])set(Math.round(cx+Math.cos(t)*rr),Math.round(cz+Math.sin(t)*rr),'#');if(a%30===0)for(const rr of [R*.62])set(Math.round(cx+Math.cos(t)*rr),Math.round(cz+Math.sin(t)*rr),'P')}for(let k=0;k<22;k++)put(Math.round(cx-8+rnd(16)),Math.round(cz-8+rnd(16)),'B')};
 const fort=(c0,r0,w,h)=>{ring(c0,r0,w,h,1);for(let r=r0+5;r<r0+h-5;r+=6)for(let c=c0+5;c<c0+w-5;c++)if(((c-c0)%11)>1)set(c,r,'B');for(let k=0;k<18;k++)put(c0+3+rnd(w-6),r0+3+rnd(h-6),'P')};
 const ruins=(c0,r0,w,h)=>{for(let k=0;k<26;k++)house(c0+rnd(w-12),r0+rnd(h-10),6+rnd(6),6+rnd(5));for(let k=0;k<(w*h>>4);k++)put(c0+rnd(w),r0+rnd(h),Math.random()<.5?'B':'P')};
 const tower=(c0,r0,w,h)=>{ring(c0,r0,w,h,2);for(let r=r0+(h>>1)-3;r<r0+(h>>1)+3;r++)for(let c=c0+(w>>1)-3;c<c0+(w>>1)+3;c++)set(c,r,'#');for(let k=0;k<14;k++)put(c0+3+rnd(w-6),r0+3+rnd(h-6),'P')};
 const LMS=[['ほしくず城',castle,56,56],['ネオンシティ',city,72,60],['スターアリーナ',arena,52,52],['ひみつ基地',fort,46,46],['廃墟のまち',ruins,64,52],['月見の塔',tower,34,34],['ミラージュ市場',city,60,48],['鉄の要塞',fort,50,44]];
 const secs=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++)secs.push([a,b]);for(let k=secs.length-1;k>0;k--){const j=rnd(k+1);[secs[k],secs[j]]=[secs[j],secs[k]]}
 LMS.forEach(([n,fn,w,h],k)=>{const [a,b]=secs[k],sw=(N-20)/3,c0=Math.floor(10+a*sw+rnd(Math.max(1,Math.floor(sw-w-4)))+2),r0=Math.floor(10+b*sw+rnd(Math.max(1,Math.floor(sw-h-4)))+2);
  for(let r=r0-3;r<r0+h+3;r++)for(let c=c0-3;c<c0+w+3;c++)occ[r][c]=1;fn(c0,r0,w,h);lm.push({n,x:(c0+w/2)*CS,z:(r0+h/2)*CS,r:Math.max(w,h)*CS/2})});
 let tries=0,made=0;while(made<260&&tries++<3200){const w=rnd(11)+8,h=rnd(9)+8,c0=rnd(N-w-8)+4,r0=rnd(N-h-8)+4;let ok=true;for(let r=r0-3;r<r0+h+3&&ok;r++)for(let c=c0-3;c<c0+w+3;c++)if(occ[r][c]){ok=false;break}if(!ok)continue;
  for(let r=r0-3;r<r0+h+3;r++)for(let c=c0-3;c<c0+w+3;c++)occ[r][c]=1;made++;house(c0,r0,w,h)}
 for(let k=0;k<2300;k++){const c=rnd(N-8)+4,r=rnd(N-8)+4;if(occ[r][c])continue;const n=1+rnd(3),v=Math.random()<.5;for(let i=0;i<n;i++)put(v?c+i:c,v?r:r+i,'B')}
 for(let k=0;k<650;k++){const c=rnd(N-8)+4,r=rnd(N-8)+4;if(!occ[r][c])put(c,r,'P')}
 for(let k=0;k<170;k++){const c=rnd(N-30)+4,r=rnd(N-30)+4,len=5+rnd(9),v=Math.random()<.5;if(occ[r][c])continue;for(let i=0;i<len;i++){if(i===len>>1)continue;if(!occ[v?r:r+i][v?c+i:c])put(v?c+i:c,v?r:r+i,'#')}}
 const clear=(c,r)=>{for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)if(g[r+a][c+b]!=='.')return false;return true};
 const sp=(ch,n)=>{let m=0,t=0;while(m<n&&t++<4000){const c=rnd(N-8)+4,r=rnd(N-8)+4;if(clear(c,r)){g[r][c]=ch;m++}}};
 sp('a',6);sp('b',6);
 return{n:'バトルロイヤル島',sky:['#0b1c44','#4a8cc8','#f6c8a0'],floor:'#4d5e48',wall:'#9aa0ae',glow:'#ffd23d',lm,g:g.map(r=>r.join(''))}}
function startGame(on){const g=G(),surv=!on&&g.mode===1,br=!on&&g.mode===2,map=br?brMap():MAPS[on?on.map:g.map],diff=on?{n:'',react:1,acc:0,dmg:1,mul:1}:DIFF[g.diff],me=myCard(),side=on&&on.role==='g'?1:0;if(me===undefined)return;
 const ui=el('div','fgame');ui.innerHTML=`<canvas class="gl"></canvas><div class="vig"></div><div class="fxl"></div><div class="vm"></div><div class="muz"></div><div class="xh"><i></i><i></i><i></i><i></i><b></b></div><div class="scope"></div>
 <div class="top"><span class="sa">0</span><span class="tm">3:00</span><span class="sb">0</span></div><canvas class="mini" width="168" height="168"></canvas><button type="button" class="pz">Ⅱ</button><div class="feed"></div><div class="ctr"></div>
 <div class="stick hide"><i></i></div><button type="button" class="fire">撃つ</button><button type="button" class="rl">リロード</button><button type="button" class="sw">持ち替え</button><button type="button" class="zm">スコープ</button><button type="button" class="au"></button><button type="button" class="gn"><span>💣</span>グレネード<b>2</b></button><button type="button" class="po"><span>🧪</span>ポーション<b>2</b></button><button type="button" class="ul"><span>0%</span></button><button type="button" class="jp">ジャンプ</button><button type="button" class="cr">しゃがみ</button><button type="button" class="pr">伏せ</button><button type="button" class="ds">ダッシュ</button><div class="stam"><i></i></div>
 <div class="bot"><div class="hp"><i></i><span></span></div><div class="ammo"><b></b><small></small></div></div><div class="menu hide"></div>`;
 root.className='playing';root.innerHTML='';root.append(ui);
 const q=s=>ui.querySelector(s),cv=q('.gl'),gl=cv.getContext('webgl',{antialias:!isLite(),alpha:false});
 if(!gl){lobby('この端末ではFPSを表示できませんでした（WebGLが使えません）');return}
 const abort=new AbortController(),sig={signal:abort.signal},s=S={ui,gl,abort,map,diff,t:surv||br?1e9:180,score:[0,0],ents:[],fx:[],keys:{},paused:false,over:false,zoom:false,shake:0,last:realNow(),mini:0,on,count:on?3.5:0,goal:on?WINK:12,gr:[],ul:0,ult:0,wx:[]};
 const sh=(type,src)=>{const o=gl.createShader(type);gl.shaderSource(o,src);gl.compileShader(o);return o},pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(pr);gl.useProgram(pr);
 const A={p:gl.getAttribLocation(pr,'p'),t:gl.getAttribLocation(pr,'t'),l:gl.getAttribLocation(pr,'l')},U=Object.fromEntries(['M','cam','tint','fog','fk','flashy','fg'].map(n=>[n,gl.getUniformLocation(pr,n)]));
 Object.values(A).forEach(a=>gl.enableVertexAttribArray(a));const LT=STY[map.st||'city'].lt;gl.uniform2f(U.fg,STY[map.st||'city'].fg[0],STY[map.st||'city'].fg[1]);
 const tex=(img,rep)=>{const t=gl.createTexture(),up=()=>{if(s.dead)return;gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,img);if(rep)gl.generateMipmap(gl.TEXTURE_2D)};
  gl.bindTexture(gl.TEXTURE_2D,t);const w=rep?gl.REPEAT:gl.CLAMP_TO_EDGE;gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,w);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE===w?w:gl.REPEAT);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,rep?gl.LINEAR_MIPMAP_LINEAR:gl.LINEAR);up();return{t,up}};
 const mesh=(data)=>{const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(data),gl.STATIC_DRAW);return{b,n:data.length/6}};
 const dyn=gl.createBuffer();
 // 地形
 const grid=map.g,W=grid[0].length,H=grid.length,cell=(x,z)=>{const r=grid[Math.floor(z/CS)];return r?r[Math.floor(x/CS)]||'#':'#'},hAt=(x,z)=>HGT[cell(x,z)]||0;
 const quad=(o,a,b,c,d,u,v,l)=>{const P=[[a,0,v],[b,u,v],[c,u,0],[a,0,v],[c,u,0],[d,0,0]];for(const [p,tu,tv] of P)o.push(p[0],p[1],p[2],tu,tv,l)};
 const geo={f:[],sh:[]},spawns=[[],[]];
 for(let r=0;r<H;r++)for(let c=0;c<W;c++){const k=grid[r][c],x0=c*CS,x1=x0+CS,z0=r*CS,z1=z0+CS;if(k==='a')spawns[0].push([x0+1,z0+1]);if(k==='b')spawns[1].push([x0+1,z0+1]);const h=HGT[k];if(!h)continue;const o=geo[k]||(geo[k]=[]),vr=h<2?1:h/3.2,u=1,n=(dc,dr)=>HGT[(grid[r+dr]||[])[c+dc]]>=h;
  if(!n(0,1))quad(o,[x0,0,z1],[x1,0,z1],[x1,h,z1],[x0,h,z1],u,vr,.9);if(!n(0,-1))quad(o,[x1,0,z0],[x0,0,z0],[x0,h,z0],[x1,h,z0],u,vr,.62);if(!n(1,0))quad(o,[x1,0,z1],[x1,0,z0],[x1,h,z0],[x1,h,z1],u,vr,.76);if(!n(-1,0))quad(o,[x0,0,z0],[x0,0,z1],[x0,h,z1],[x0,h,z0],u,vr,.7);
  quad(o,[x0,h,z1],[x1,h,z1],[x1,h,z0],[x0,h,z0],1,1,1.05);
  // 足元の影
  const e=.55,sq=(a,b,cc,d)=>{for(const [p,l] of [[a,1],[b,1],[cc,0],[a,1],[cc,0],[d,0]])geo.sh.push(p[0],.012,p[1],.5,l?.02:.98,1)};
  if(!HGT[(grid[r+1]||[])[c]])sq([x0,z1],[x1,z1],[x1,z1+e],[x0,z1+e]);if(!HGT[(grid[r-1]||[])[c]])sq([x1,z0],[x0,z0],[x0,z0-e],[x1,z0-e]);if(!HGT[grid[r][c+1]])sq([x1,z1],[x1,z0],[x1+e,z0],[x1+e,z1]);if(!HGT[grid[r][c-1]])sq([x0,z0],[x0,z1],[x0-e,z1],[x0-e,z0])}
 const WX=W*CS,WZ=H*CS;quad(geo.f,[0,0,WZ],[WX,0,WZ],[WX,0,0],[0,0,0],W/2,H/2,1);
 const sky=[];for(let k=0;k<48;k++){const a=k/48*Math.PI*2,b=(k+1)/48*Math.PI*2,rr=90;const p=(an,y)=>[Math.cos(an)*rr,y,Math.sin(an)*rr],P=[[p(a,-30),k/48,1],[p(b,-30),(k+1)/48,1],[p(b,62),(k+1)/48,0],[p(a,-30),k/48,1],[p(b,62),(k+1)/48,0],[p(a,62),k/48,0]];for(const [v,u,t] of P)sky.push(...v,u,t,1)}
 const T={f:tex(worldTex(map,'f'),true),
  sky:tex(skyTex2(map),false),white:tex(canv(4,4,x=>{x.fillStyle='#fff';x.fillRect(0,0,4,4)})),dot:tex(canv(64,64,x=>{const g=x.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'#fff');g.addColorStop(.35,'#ffffffcc');g.addColorStop(1,'#fff0');x.fillStyle=g;x.fillRect(0,0,64,64)})),
  shade:tex(canv(4,64,x=>{const g=x.createLinearGradient(0,0,0,64);g.addColorStop(0,'#000b');g.addColorStop(1,'#0000');x.fillStyle=g;x.fillRect(0,0,4,64)})),
  leg:tex(canv(64,128,x=>{x.fillStyle='#262a44';x.beginPath();x.roundRect(18,0,28,96,13);x.fill();x.fillStyle='#e8ecff';x.beginPath();x.roundRect(8,90,48,34,15);x.fill();x.fillStyle='#5b628c';x.fillRect(22,6,7,78)}))};
 gl.bindTexture(gl.TEXTURE_2D,T.sky.t);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);
 gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
 const M3={f:mesh(geo.f),sh:mesh(geo.sh),sky:null};for(const k of Object.keys(geo))if(!M3[k])M3[k]=mesh(geo[k]);const USED=Object.keys(geo).filter(k=>k!=='f'&&k!=='sh');for(const k of USED)T[k]=tex(worldTex(map,k),true);
 // 空は2回繰り返すので、半分ずつ貼る
 M3.sky=mesh(sky);
 // 出場者
 const pool=C.map((c,i)=>i).filter(i=>C[i][2]!=='SECRET'&&inPool(i)&&faceSrc(i)),mates=owned().filter(i=>i!==me);
 const used_=new Set([me]),take=src=>{let a=src.filter(i=>!used_.has(i));if(!a.length)a=pool.filter(i=>!used_.has(i));const i=pickA(a);used_.add(i);return i};
 const botGun=(bonus=0)=>{const r=clamp(rnd(2)+g.diff+bonus,0,3);const t=pickA(['ar','ar','smg','pistol','shot','snipe','lmg','dmr','asg','revolver']),b={id:'bot'+t+r+rnd(40),t,r,a:[],n:'支給品'};b.n=modelOf(b).n;return b};
 const C_TX={},mk=(card,team,gun,isMe)=>{const e={card,team,me:!!isMe,name:C[card][0],max:isMe?hpOf(card):team?Math.round(100+g.diff*25+rnd(30)):140,x:0,z:0,yaw:0,hp:1,alive:true,resp:0,k:0,d:0,walk:0,flash:0,slow:0,cd:0,reload:0,react:0,path:[],pt:0,strafe:1,st:0,hurt:99,inv:0,fall:0,gn:2,po:2,heal:0,gcd:0};
  e.guns=gun.map(x=>({gun:x,s:gunStat(x),ammo:gunStat(x).mag}));e.cur=0;if(!isMe){if(br){const ck=C_TX[card]||(C_TX[card]=tex(charTex(card,team,()=>C_TX[card]&&C_TX[card].up())));e.tx=ck;const gc=gunCanvas(gun[0],'side');if(!gc.__gt){gc.__gt=tex(gc);gc.addEventListener('art',()=>gc.__gt.up())}e.gtx=gc.__gt}else{const c=charTex(card,team,()=>e.tx.up());e.tx=tex(c);const gc=gunCanvas(gun[0],'side'),gt=tex(gc);e.gtx=gt;gc.addEventListener('art',()=>gt.up())}}s.ents.push(e);return e};
 const P=mk(me,0,g.eq.map(gunById).filter(Boolean),true);let F=null;if(!P.guns.length)P.guns=[{gun:BASE,s:gunStat(BASE),ammo:12}];
 const m2=mates.slice(0,12);if(!on&&!br)for(let k=0;k<2;k++)mk(take(m2.length?m2:pool),0,[botGun()]);
 const strong=pool.filter(i=>g.diff===0?['N','R','SR'].includes(C[i][2]):g.diff===2?['SSR','UR','XR','LR'].includes(C[i][2]):true);if(!on&&!surv&&!br)for(let k=0;k<3;k++)mk(take(strong),1,[botGun()]);
 else if(on){F=mk(on.foe.card,1,on.foe.guns);F.remote=true;F.name=on.foe.name;F.max=on.foe.hp}
 s.me=P;P.pitch=0;P.stance=0;P.jy=0;P.vy=0;P.eyeH=1.55;P.sh=1;
 // ── 当たり判定 ──
 const solid=(x,z,r=.42,hh=0)=>hAt(x-r,z-r)>hh||hAt(x+r,z-r)>hh||hAt(x-r,z+r)>hh||hAt(x+r,z+r)>hh;
 function cast(ox,oy,oz,dx,dy,dz,range){for(let d=0;d<range;d+=.16){const x=ox+dx*d,y=oy+dy*d,z=oz+dz*d;if(y<0||y<hAt(x,z))return Math.max(0,d-.1)}return range}
 function openYaw(x,z){const mid=Math.atan2(WX/2-x,-(WZ/2-z));let best=mid,bv=-1;for(let k=0;k<16;k++){const a=k/16*Math.PI*2,v=cast(x,1.5,z,Math.sin(a),0,-Math.cos(a),18)+Math.cos(a-mid)*5;if(v>bv){bv=v;best=a}}return best}
 function spawn(e){const sp=spawns[e.team^side],foes=s.ents.filter(o=>o.team!==e.team&&o.alive);let best=sp[0],bd=-1;for(const p of sp){const d=Math.min(99,...foes.map(o=>Math.hypot(o.x-p[0],o.z-p[1])),99)+rand(0,6)+Math.min(3,...s.ents.filter(o=>o!==e&&o.alive).map(o=>Math.hypot(o.x-p[0],o.z-p[1])),3)*5;if(d>bd){bd=d;best=p}}
  Object.assign(e,{x:best[0],z:best[1],hp:e.max,alive:true,inv:1.6,fall:0,path:[],reload:0,slow:0,gn:2,po:2,heal:0,yaw:openYaw(best[0],best[1])});e.guns.forEach(w=>w.ammo=w.s.mag);if(e.me){e.pitch=0;s.zoom=false}}
  if(br)for(let k=0;k<90;k++)mk(pickA(pool),3+k,[botGun(k%6===0?1:0)]);
  if(br)brSpawn();else s.ents.forEach(spawn);
 if(surv){s.sv={w:0,t:2.5,pend:true};s.goal=1e9;s.endNow=()=>endSurv()}
 const ZONE={name:'ゾーン',team:2,k:0,me:false},BRP=[[60,45,200,2],[45,35,120,4],[40,30,70,7],[30,25,35,11],[25,20,8,16]];
 if(br){s.goal=1e9;const R0=Math.hypot(WX,WZ)*.68;s.br={ph:0,mode:'wait',t:BRP[0][0],tot:1,cx:WX*(.36+Math.random()*.28),cz:WZ*(.36+Math.random()*.28),r:R0,from:R0,to:R0,zt:0};s.endNow=()=>endBR(false);lootInit();brPlan();slotsInit();P.guns.length=1;P.cur=0;P.po=0;P.gn=0;P.sp=0;P.arm=0;q('.mini').style.pointerEvents='auto';q('.mini').addEventListener('pointerdown',e=>{e.stopPropagation();e.preventDefault();mapToggle()},sig);setTimeout(()=>{if(!s.dead&&s.br)airDrop()},25000);setTimeout(()=>{if(s.dead)return;center('<small>生き残れ！ 敵90人<br>宝箱を開けて武器を集めろ</small>',2200);fx.bars('#ffd23d',1800);fx.text('BATTLE ROYALE','#ffd23d',1800,40,'22%')},500)}
 // ══ バトロワ大型アプデ2: 宝箱・5スロット・ポーション/シールド・全体マップ ══
 function lrar(){const LRC=[40,30,17,9,4];let x=Math.random()*100;for(let k=0;k<5;k++){if(x<LRC[k])return k;x-=LRC[k]}return 0}
 function lcol(l){return l.k==='hp'?[.35,1,.5]:l.k==='sp'?[.4,.7,1]:l.k==='gn'?[1,.6,.3]:hex(GCOL[l.g?.r|0]||GCOL[0])}
 function lopen(x,z){return x>3&&z>3&&x<WX-3&&z<WZ-3&&!hAt(x,z)&&!hAt(x+.8,z)&&!hAt(x-.8,z)&&!hAt(x,z+.8)&&!hAt(x,z-.8)}
 function lootAdd(x,z,k,g){const l={x,z,k,g,taken:false,t0:Math.random()*6};(s.loot||(s.loot=[])).push(l);return l}
 function slotsUsed(){return P.guns.length+(P.po>0?1:0)+(P.sp>0?1:0)+(P.gn>0?1:0)}
 function chestLoot(x,z,air){const items=[['gun',newGun(null,air?(Math.random()<.5?4:3):lrar())]];const n=air?4:3;for(let k=1;k<n;k++){const r=Math.random();items.push(r<.22&&!air?['gun',newGun(null,lrar())]:r<.55?['hp']:r<.85?['sp']:['gn'])}
  items.forEach((it,k)=>{const a=k/items.length*6.283+Math.random()*.6;const px=x+Math.cos(a)*1.4,pz=z+Math.sin(a)*1.4;lootAdd(lopen(px,pz)?px:x,lopen(px,pz)?pz:z,it[0],it[1])})}
 function lootInit(){s.loot=[];s.chests=[];const mkc=(x,z)=>s.chests.push({x,z,t0:Math.random()*6});
  for(const L of map.lm||[]){let c=0,t=0;while(c<10&&t++<500){const a=Math.random()*6.283,r=Math.sqrt(Math.random())*L.r*.85,x=L.x+Math.cos(a)*r,z=L.z+Math.sin(a)*r;if(lopen(x,z)){mkc(x,z);c++}}}
  let n=0,t=0;while(n<240&&t++<9000){const x=3+Math.random()*(WX-6),z=3+Math.random()*(WZ-6);if(lopen(x,z)){mkc(x,z);n++}}}
 function airDrop(){const b=s.br;if(!b)return;for(let k=0;k<30;k++){const a=Math.random()*6.283,r=Math.random()*b.r*.6,x=clamp(b.cx+Math.cos(a)*r,6,WX-6),z=clamp(b.cz+Math.sin(a)*r,6,WZ-6);if(lopen(x,z)){s.air={x,z,t:9,h:60};center('<small>📦 エアドロップ投下！<br>地図の金マーカーへ</small>',2200);se('x_swoosh2',.7);fx.flash('#ffd23d',160,.2);return}}}
 function airLand(){const a=s.air;if(!a)return;s.air=null;part(a.x,1,a.z,[1,.85,.3],40,5,.3,1.2);s.chests.push({x:a.x,z:a.z,t0:0,air:true});if(Math.hypot(a.x-P.x,a.z-P.z)<45)center('<small>📦 エアドロップ着地！</small>',1200)}
 function lootStep(dt){if(s.air){s.air.t-=dt;s.air.h=Math.max(0,s.air.t/9*60);if(s.air.t<=0)airLand()}
  if(!s.loot||!P.alive)return;P.arm=P.arm||0;
  for(const c of s.chests){if(Math.hypot(c.x-P.x,c.z-P.z)<2.3){c.open=true;se('capopen',.9);part(c.x,.8,c.z,[1,.85,.35],28,4,.25,.9);fx.flash('#ffd23d',90,.16);chestLoot(c.x,c.z,c.air)}}
  if(s.chests.some(c=>c.open))s.chests=s.chests.filter(c=>!c.open);
  for(const l of s.loot){if(l.taken||Math.hypot(l.x-P.x,l.z-P.z)>1.6)continue;let ok=false,msg='';const used=slotsUsed();
   if(l.k==='hp'){if(P.po>0?P.po<5:used<5){P.po++;ok=true;msg='🧪 ポーション'}}
   else if(l.k==='sp'){if(P.sp>0?P.sp<5:used<5){P.sp++;ok=true;msg='🛡 シールドポーション'}}
   else if(l.k==='gn'){if(P.gn>0?P.gn<5:used<5){P.gn++;ok=true;msg='💣 グレネード'}}
   else if(l.g){const w={gun:l.g,s:gunStat(l.g),ammo:gunStat(l.g).mag};if(used<5){P.guns.push(w);ok=true;msg=`🔫 ${l.g.n} をゲット`}else{let wi=0;for(let k=1;k<P.guns.length;k++)if(P.guns[k].gun.r<P.guns[wi].gun.r)wi=k;if(l.g.r>P.guns[wi].gun.r){P.guns[wi]=w;if(wi===P.cur){P.reload=0;showGun()}ok=true;msg=`🔫 ${l.g.n} に入れ替え`}}}
   if(ok){l.taken=true;se('pa',1.1);center(`<small>${msg}</small>`,900);if(l.k==='gun'&&l.g.r>=3)fx.flash(GCOL[l.g.r],120,.25)}}
  s.loot=s.loot.filter(l=>!l.taken);
  const b=s.br;if(b&&map.lm){const L=map.lm.find(L=>Math.hypot(L.x-P.x,L.z-P.z)<L.r);const nm=L?L.n:'';if(nm!==s.lmIn){s.lmIn=nm;if(nm)center(`<small>📍 ${nm}</small>`,1500)}}
  slotsHud()}
 function drinkSp(){if(!P.alive||s.over||s.count>0||s.paused||P.sp<=0||(P.arm||0)>=100)return;P.sp--;P.arm=Math.min(100,(P.arm||0)+50);se('lvup',.9);try{flash('#4da8ff',.25,420)}catch{}part(P.x,.6,P.z,[.4,.7,1],24,2.5,.2,.9);q('.vm').animate([{translate:'0 0'},{translate:'0 120px',offset:.25},{translate:'0 120px',offset:.7},{translate:'0 0'}],{duration:800,easing:'ease-in-out'})}
 let slotKey='';
 function slotsHud(){const el_=q('.slots');if(!el_)return;const it=[];P.guns.forEach((w,i)=>it.push({t:'gun',i,w}));if(P.po>0)it.push({t:'po',n:P.po});if(P.sp>0)it.push({t:'sp',n:P.sp});if(P.gn>0)it.push({t:'gn',n:P.gn});
  const key=it.map(o=>o.t+(o.i??'')+(o.n??'')+(o.w?o.w.gun.id:'')).join('|')+P.cur;if(key===slotKey)return;slotKey=key;
  let h='';for(let k=0;k<5;k++){const o=it[k];if(!o){h+='<button type="button" class="slot e" disabled></button>';continue}
   if(o.t==='gun')h+=`<button type="button" class="slot${o.i===P.cur?' on':''}" data-a="g${o.i}" style="--c:${GCOL[o.w.gun.r]}"><small>${o.w.gun.n.slice(0,6)}</small></button>`;
   else h+=`<button type="button" class="slot" data-a="${o.t}" style="--c:${o.t==='po'?'#37e07a':o.t==='sp'?'#58a8ff':'#ff9a4a'}"><span>${o.t==='po'?'🧪':o.t==='sp'?'🛡':'💣'}</span><b>${o.n}</b></button>`}
  el_.innerHTML=h}
 function slotsInit(){const el_=document.createElement('div');el_.className='slots';ui.append(el_);ui.classList.add('brm');
  el_.addEventListener('pointerdown',e=>{e.stopPropagation();e.preventDefault();const b=e.target.closest('.slot');if(!b||!b.dataset.a||!P.alive)return;const a=b.dataset.a;
   if(a[0]==='g'){const i=+a.slice(1);if(i!==P.cur&&P.guns[i]){P.cur=i;P.reload=0;P.cd=.3;showGun();slotKey=''}}else if(a==='po')drink();else if(a==='sp')drinkSp();else if(a==='gn')myThrow();slotsHud()},sig)}
 let mapOn=null;
 function mapToggle(){if(mapOn){clearInterval(mapOn.iv);mapOn.el.remove();mapOn=null;return}
  const o=document.createElement('div');o.className='mapov';o.innerHTML='<canvas></canvas><div class="mz"><button type="button" data-z="1">＋</button><button type="button" data-z="-1">－</button><button type="button" data-z="x">✕</button></div>';ui.append(o);
  const cvm=o.querySelector('canvas'),cx=cvm.getContext('2d'),st={z:1,cx:P.x,cz:P.z,el:o,iv:0};mapOn=st;
  if(!s.mapImg){const im=document.createElement('canvas');im.width=W;im.height=H;const ix=im.getContext('2d'),d=ix.createImageData(W,H);for(let r=0;r<H;r++)for(let c=0;c<W;c++){const k=grid[r][c],h=HGT[k]||0,o4=(r*W+c)*4,col=!h?[58,76,56]:k==='#'?[150,156,174]:k==='P'?[128,138,170]:[168,124,70];d.data[o4]=col[0];d.data[o4+1]=col[1];d.data[o4+2]=col[2];d.data[o4+3]=255}ix.putImageData(d,0,0);s.mapImg=im}
  const draw=()=>{if(s.dead||!mapOn||mapOn!==st)return;const dpr=Math.min(devicePixelRatio||1,2),w=Math.round(cvm.clientWidth*dpr),h=Math.round(cvm.clientHeight*dpr);if(cvm.width!==w||cvm.height!==h){cvm.width=w;cvm.height=h}
   const base=Math.min(w,h)/WX*.98,k=base*st.z,ox=w/2-st.cx*k,oz=h/2-st.cz*k,X=x=>ox+x*k,Z=z=>oz+z*k;cx.fillStyle='#070918';cx.fillRect(0,0,w,h);cx.imageSmoothingEnabled=false;cx.drawImage(s.mapImg,X(0),Z(0),WX*k,WZ*k);
   const b=s.br;cx.lineWidth=3*dpr;cx.strokeStyle='#4fc8ff';cx.beginPath();cx.arc(X(b.cx),Z(b.cz),b.r*k,0,7);cx.stroke();if(b.ph<BRP.length&&b.tcx!=null){cx.strokeStyle='#fff';cx.setLineDash([8*dpr,6*dpr]);cx.lineWidth=2*dpr;cx.beginPath();cx.arc(X(b.tcx),Z(b.tcz),BRP[b.ph][2]*k,0,7);cx.stroke();cx.setLineDash([])}
   for(const c of s.chests||[]){cx.fillStyle=c.air?'#ffd23d':'#ffb62e';const r=(c.air?5:2.2)*dpr*Math.min(2,.6+st.z*.3);cx.fillRect(X(c.x)-r,Z(c.z)-r,r*2,r*2)}
   cx.font=`bold ${13*dpr}px sans-serif`;cx.textAlign='center';for(const L of map.lm||[]){cx.fillStyle='#000a';cx.fillText('📍'+L.n,X(L.x)+1,Z(L.z)+1);cx.fillStyle='#fff';cx.fillText('📍'+L.n,X(L.x),Z(L.z))}
   if(s.air){cx.fillStyle='#ffd23d';cx.fillRect(X(s.air.x)-8*dpr,Z(s.air.z)-8*dpr,16*dpr,16*dpr);cx.fillStyle='#000';cx.fillText('📦',X(s.air.x),Z(s.air.z)+5*dpr)}
   cx.save();cx.translate(X(P.x),Z(P.z));cx.rotate(P.yaw);cx.fillStyle='#ffe27a';cx.strokeStyle='#000';cx.lineWidth=1.5*dpr;cx.beginPath();cx.moveTo(0,-11*dpr);cx.lineTo(8*dpr,8*dpr);cx.lineTo(0,4*dpr);cx.lineTo(-8*dpr,8*dpr);cx.closePath();cx.fill();cx.stroke();cx.restore()};
  st.iv=setInterval(draw,100);draw();
  let drag=null;cvm.addEventListener('pointerdown',e=>{e.stopPropagation();drag=[e.clientX,e.clientY];cvm.setPointerCapture?.(e.pointerId)});cvm.addEventListener('pointermove',e=>{if(!drag)return;const k=Math.min(cvm.clientWidth,cvm.clientHeight)/WX*.98*st.z;st.cx-=(e.clientX-drag[0])/k;st.cz-=(e.clientY-drag[1])/k;drag=[e.clientX,e.clientY];draw()});cvm.addEventListener('pointerup',()=>drag=null);
  o.addEventListener('pointerdown',e=>{e.stopPropagation();const b=e.target.closest('button');if(!b)return;e.preventDefault();const z=b.dataset.z;if(z==='x')return mapToggle();st.z=clamp(st.z*(z==='1'?1.6:1/1.6),1,10);draw()});}
 function brFoes(e){const out=[];for(const o of s.ents)if(o!==e&&o.alive&&Math.abs(o.x-e.x)<62&&Math.abs(o.z-e.z)<62)out.push(o);return out}
 function brRoam(e,dt){const b=s.br;e.react=0;e.pt-=dt;let gt=wp(e);
  if(!e.hunt||e.hunt.t<=0||(e.hunt.o&&!e.hunt.o.alive)){if(Math.random()<.75){let best=null,bd=1e9;for(let k=0;k<10;k++){const o=s.ents[Math.floor(Math.random()*s.ents.length)];if(o===e||!o.alive)continue;const d=Math.hypot(o.x-e.x,o.z-e.z);if(d<bd){bd=d;best=o}}e.hunt={o:best,t:14}}else e.hunt={o:null,t:5}}
  e.hunt.t-=dt;if(e.hunt.o&&e.hunt.o.alive&&Math.hypot(e.x-b.cx,e.z-b.cz)<b.r-6)gt={x:e.hunt.o.x,z:e.hunt.o.z};
  if(e.pt<=0){e.pt=.9+Math.random()*.8;e.path=path(e,gt)}
  let mz=0,mx=0;const n=e.path[0];if(n){const ux=n[0]-e.x,uz=n[1]-e.z,l=Math.hypot(ux,uz);if(l<.35)e.path.shift();else{mx=ux/l;mz=uz/l;const want=Math.atan2(ux,-uz);e.yaw+=clamp(Math.atan2(Math.sin(want-e.yaw),Math.cos(want-e.yaw)),-7*dt,7*dt)}}
  const l2=Math.hypot(mx,mz);if(l2>.05){const sp=(e.slow>0?1.1:4.6)*dt;move(e,mx/l2*sp,mz/l2*sp);e.walk+=dt*9}}
 function brPlan(){const b=s.br;if(b.ph>=BRP.length)return;const to=BRP[b.ph][2],md=Math.max(0,b.r-to)*.85,a=Math.random()*6.283,d=Math.sqrt(Math.random())*md;b.tcx=clamp(b.cx+Math.cos(a)*d,to+4,WX-to-4);b.tcz=clamp(b.cz+Math.sin(a)*d,to+4,WZ-to-4)}
 function brSpawn(){const pts=[];for(const e of s.ents){let best=null;for(let k=0;k<90;k++){const x=6+Math.random()*(WX-12),z=6+Math.random()*(WZ-12);if(!lopen(x,z))continue;let md=1e9;for(const p of pts)md=Math.min(md,Math.hypot(p[0]-x,p[1]-z));best=[x,z];if(md>(e.me?50:18))break}
   if(!best)best=[WX/2,WZ/2];pts.push(best);Object.assign(e,{x:best[0],z:best[1],hp:e.max,alive:true,fall:0,inv:1.6,slow:0,reload:0,path:[],yaw:Math.random()*6.283});e.guns.forEach(w=>w.ammo=w.s.mag);if(e.me){e.pitch=0;s.zoom=false}}}
 function lootDraw(){if(!s.loot&&!s.air)return;const t=realNow()/1000;gl.depthMask(false);
  for(const c of s.chests||[]){const d=Math.hypot(c.x-P.x,c.z-P.z);if(d>85)continue;const sc=c.air?1.7:1;spr(T.white,[c.x,.3*sc,c.z],1.05*sc,.62*sc,[.5,.3,.12,1],{fk:0});spr(T.white,[c.x,.66*sc,c.z],1.1*sc,.2*sc,[1,.8,.28,1],{fk:0});spr(T.white,[c.x,.34*sc,c.z],.22*sc,.26*sc,[1,.9,.4,1],{fk:0})}
  for(const l of s.loot||[]){const d=Math.hypot(l.x-P.x,l.z-P.z);if(d>70)continue;const c=lcol(l),bob=Math.sin(t*2+l.t0)*.08;
   if(l.k==='gun'){if(!l.tx&&(s.txb=(s.txb||0)+1)<=1){const gc=gunCanvas(l.g,'side');l.tx=tex(gc);gc.addEventListener('art',()=>l.tx.up())}spr(l.tx||T.dot,[l.x,.62+bob,l.z],.95,.58,[1,1,1,1],{fk:0})}else spr(T.dot,[l.x,.5+bob,l.z],.55,.55,[...c,1],{fk:0});
   spr(T.dot,[l.x,.12,l.z],1.1,1.1,[...c,.55],{fk:0})}
  gl.blendFunc(gl.SRC_ALPHA,gl.ONE);
  for(const c of s.chests||[]){const d=Math.hypot(c.x-P.x,c.z-P.z);if(d>85)continue;const h=c.air?60:3.4;spr(T.white,[c.x,h/2,c.z],c.air?.5:.16,h,[1,.82,.3,.34+.08*Math.sin(t*3+c.t0)],{fk:0});spr(T.dot,[c.x,.5,c.z],c.air?3.6:1.9,c.air?3.6:1.9,[1,.8,.3,.5],{fk:0})}
  for(const l of s.loot||[]){const d=Math.hypot(l.x-P.x,l.z-P.z);if(d>70)continue;const c=lcol(l),h=l.k==='gun'?2+(l.g.r)*.9:1.7;spr(T.white,[l.x,h/2,l.z],.1+(l.k==='gun'?l.g.r*.02:0),h,[...c,.28],{fk:0})}
  if(s.air){const a=s.air,c=[1,.85,.3];spr(T.white,[a.x,40,a.z],.35,80,[...c,.3],{fk:0});spr(T.white,[a.x,a.h+1.1,a.z],1.8,1.5,[.75,.5,.2,1],{fk:0});spr(T.dot,[a.x,a.h+2.8,a.z],3.4,2.2,[...c,.7],{fk:0})}
  gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);gl.depthMask(true)}
 function brStep(dt){const b=s.br;if(!b||s.over||s.count>0)return;b.t-=dt;b.zt-=dt;lootStep(dt);
  if(b.mode==='wait'){if(b.t<=0){b.mode='shrink';airDrop();b.fcx=b.cx;b.fcz=b.cz;b.from=b.r;b.to=BRP[b.ph][2];b.tot=BRP[b.ph][1];b.t=b.tot;center('<small>ゾーン収縮開始！</small>',1500);se('x_bong',.7);fx.flash('#ff2040',150,.3)}}
  else if(b.mode==='shrink'){const k=1-Math.max(0,b.t)/b.tot;b.r=b.from+(b.to-b.from)*k;b.cx=b.fcx+(b.tcx-b.fcx)*k;b.cz=b.fcz+(b.tcz-b.fcz)*k;if(b.t<=0){b.r=b.to;b.cx=b.tcx;b.cz=b.tcz;b.ph++;if(b.ph<BRP.length){b.mode='wait';b.t=BRP[b.ph][0];brPlan()}else b.mode='done'}}
  const dps=BRP[Math.min(b.ph,BRP.length-1)][3];
  for(const e of s.ents){if(!e.alive||e.remote)continue;if(Math.hypot(e.x-b.cx,e.z-b.cz)>b.r){e.hp-=e.max*dps/100*dt;e.hurt=0;if(e.me&&b.zt<=0){b.zt=.8;s.shake=Math.max(s.shake,.1);fx.flash('#ff0030',140,.25)}if(e.hp<=0)die(e,ZONE,false)}}}
 function endBR(win){if(s.over)return;s.over=true;countKills();const alive=s.ents.filter(e=>e.alive&&!e.me).length,rank=win?1:alive+1,pt=Math.round((win?400:Math.max(20,(26-rank)*9))+P.k*12);stats.pt+=pt;g.brw=(g.brw||0)+(win?1:0);g.brb=Math.min(g.brb||99,rank);upDone();se(win?'win':'lose',1.1);
  if(win){se('x_bell',.8);setTimeout(()=>se('x_shine',.7),500);fx.flash('#ffd23d',300,.6);fx.text('WINNER WINNER!','#ffd23d',2000,40)}
  setTimeout(()=>{if(s.dead)return;const m=q('.menu');m.classList.remove('hide');m.innerHTML=`<div class="end ${win?'win':''}"><h3>${win?'WINNER WINNER!':'第'+rank+'位'}</h3><p class="sc">${win?'最後の1人になった！':'91人中 第'+rank+'位'} ・ ${P.k}キル</p><p>最高順位 第${g.brb}位 ・ 優勝 ${g.brw||0}回</p><p class="get">+${pt}pt</p><button type="button" class="fgo">もう一度</button><button type="button" class="quit">ロビーへ</button></div>`;m.querySelector('.fgo').onclick=()=>{stopGame();startGame()};title();m.querySelector('.quit').onclick=()=>{stopGame();lobby()}},win?900:1800)}
 function wp(e){const b=s.br;if(Math.hypot(e.x-b.cx,e.z-b.cz)>b.r-4)return{x:b.cx,z:b.cz};
  if(!e.wpt||e.wpt.t<=0||Math.hypot(e.wpt.x-e.x,e.wpt.z-e.z)<3){for(let k=0;k<12;k++){const a=Math.random()*6.283,r=Math.random()*b.r*.8,x=clamp(b.cx+Math.cos(a)*r,4,WX-4),z=clamp(b.cz+Math.sin(a)*r,4,WZ-4);if(walk(x/CS|0,z/CS|0)){e.wpt={x,z,t:25};break}}if(!e.wpt)e.wpt={x:b.cx,z:b.cz,t:5}}
  e.wpt.t-=.016;return e.wpt}
 // ── しゃがみ・ジャンプ・伏せ（ひとり用のみ） ──
 function setStance(n){if(on||!P.alive||s.over)return;P.stance=n;q('.cr').classList.toggle('on',n===1);q('.pr').classList.toggle('on',n===2)}
 function jump(){if(on||!P.alive||s.over||s.count>0||P.clm)return;if(P.stance)setStance(0);if(P.jy<=hAt(P.x,P.z)+.03)P.vy=5.8}
 function stanceStep(dt){if(!P.alive||s.over)return;unstick(P);const gh=hAt(P.x,P.z);P.vy-=15*dt;P.jy+=P.vy*dt;if(P.jy<=gh){P.jy=gh;P.vy=0}
  if(!on){const k=s.keys;if(k.KeyC&&!P._c){P._c=1;setStance(P.stance===1?0:1)}if(!k.KeyC)P._c=0;if(k.KeyZ&&!P._z){P._z=1;setStance(P.stance===2?0:2)}if(!k.KeyZ)P._z=0;if(k.KeyV&&!P._v){P._v=1;jump()}if(!k.KeyV)P._v=0}
  moveExtra(dt);
  P.eyeH+=([1.55,1.05,.5][P.stance]-P.eyeH)*Math.min(1,dt*12);P.sh=P.eyeH/1.55}

 // ══ ダッシュ・スタミナ・よじ登り(ひとり用のみ) ══
 function dashToggle(){if(on||!P.alive||s.over||s.count>0||P.clm)return;if(P.tired||(P.stam??100)<12){center('<small>スタミナ切れ！</small>',600);return}if(P.stance)setStance(0);P.dash=P.dash?0:1}
 function dashInit(){if(on){q('.ds').style.display='none';q('.stam').style.display='none';return}q('.ds').addEventListener('pointerdown',e=>{e.stopPropagation();e.preventDefault();dashToggle()},sig)}
 function moveExtra(dt){if(on)return;if(P.stam==null)P.stam=100;const k=s.keys,fx=(k.KeyD?1:0)-(k.KeyA?1:0)+stick.vx,fz=(k.KeyW||k.ArrowUp?1:0)-(k.KeyS||k.ArrowDown?1:0)-stick.vy,l=Math.hypot(fx,fz),sn=Math.sin(P.yaw),cs=Math.cos(P.yaw),dx=(sn*fz+cs*fx)/(l||1),dz=(-cs*fz+sn*fx)/(l||1),live=P.alive&&!s.over&&s.count<=0&&!s.paused;
  if(k.ShiftLeft&&!P._s){P._s=1;dashToggle()}if(!k.ShiftLeft)P._s=0;
  if(P.clm){const c=P.clm;c.t+=dt;const kk=Math.min(1,c.t/c.dur);if(kk<.6){P.jy=c.from+(c.to+.2-c.from)*(kk/.6)}else{P.jy=c.to+.02+Math.max(0,.18*(1-(kk-.6)/.4));const st=c.fw*dt/(c.dur*.4),nx=P.x+c.dx*st,nz=P.z+c.dz*st;if(!solid(nx,nz,.42,c.to+.06)){P.x=nx;P.z=nz}}P.vy=0;if(kk>=1||!P.alive){P.clm=null;P.jy=Math.max(hAt(P.x,P.z),P.jy-.02)}}
  else if(live&&l>.3&&!P.stance&&P.stam>=18&&!P.tired){const h=hAt(P.x+dx*.75,P.z+dz*.75);if(h>P.jy+.25&&h<=3.3&&h-P.jy<=2.6){P.clm={t:0,dur:.62,from:P.jy,to:h,dx,dz,fw:1.3};P.stam-=18;P.stT=0;P.dash=0;se('swish',.7);P.vy=0}}
  if(P.dash){if(!live||l<.3||fz<.2||P.stance||P.clm||s.zoom)P.dash=0;else{P.stam-=26*dt;P.stT=0;const sp2=5.2*.75*dt*Math.min(1,l);move(P,dx*sp2,dz*sp2);P.walk+=dt*5;if(P.stam<=0){P.stam=0;P.dash=0;P.tired=1}}}
  if(!P.dash&&!P.clm){P.stT=(P.stT||0)+dt;if(P.stT>.8)P.stam=Math.min(100,P.stam+22*dt);if(P.tired&&P.stam>=30)P.tired=0}
  const sb=q('.stam');if(sb){sb.firstChild.style.width=P.stam+'%';sb.classList.toggle('low',!!P.tired||P.stam<25);sb.classList.toggle('full',P.stam>=99.5)}const bd=q('.ds');if(bd){bd.classList.toggle('on',!!P.dash);bd.classList.toggle('dis',!!P.tired)}}

 if(on)['.jp','.cr','.pr'].forEach(x=>q(x).classList.add('hide'));
 function waveStart(){const v=s.sv;v.w++;v.pend=false;const w=v.w,n=Math.min(2+w,8),boss=w%5===0;
  for(let k=0;k<n;k++){const e=mk(take(strong),1,[botGun(Math.floor(w/4)+(boss&&k===0?2:0))]);e.max=Math.round((90+g.diff*25+w*13)*(boss&&k===0?4:1));if(boss&&k===0){e.boss=1;e.name='👑 '+e.name}spawn(e)}
  center(`<small>${boss?'ボス登場！':'敵 '+n+' 体'}</small>`,1800);se(boss?'x_bell':'x_swoosh2',.7);fx.bars(boss?'#ff0020':'#62e8ff',1600);fx.flash('#fff',110,.4);fx.text(boss?'BOSS WAVE '+w:'WAVE '+w,boss?'#ff2a4a':'#62e8ff',1500,46,'22%');if(boss){fx.slash(5);fx.jit(10,400)}
  if(w>1&&P.alive){P.hp=Math.min(P.max,P.hp+P.max*.3);P.gn=Math.max(P.gn||0,2);P.po=Math.max(P.po||0,2)}}
 function unstick(e){if(!e.alive||(e.me&&P.clm))return;if(!solid(e.x,e.z,.42,(e.jy||0)+.06))return;for(let r=.5;r<=8;r+=.5)for(let k=0;k<16;k++){const a=k/16*6.283,x=e.x+Math.cos(a)*r,z=e.z+Math.sin(a)*r;if(x>2&&z>2&&x<WX-2&&z<WZ-2&&!solid(x,z,.5,0)){e.x=x;e.z=z;e.jy=hAt(x,z);e.vy=0;e.path=[];return}}}
 function move(e,dx,dz){const hh=(e.jy||0)+.06;if(!solid(e.x+dx,e.z,.42,hh))e.x+=dx;if(!solid(e.x,e.z+dz,.42,hh))e.z+=dz}
 const sees=(a,b)=>{const dx=b.x-a.x,dz=b.z-a.z,d=Math.hypot(dx,dz);return d<46&&cast(a.x,1.5,a.z,dx/d,-.1/d,dz/d,d)>=d-.5};
 function rayEnt(e,ox,oy,oz,dx,dy,dz,max,pad){const a=dx*dx+dz*dz;if(a<1e-6)return null;const t=((e.x-ox)*dx+(e.z-oz)*dz)/a;if(t<0||t>max)return null;const px=ox+dx*t-e.x,pz=oz+dz*t-e.z,y=oy+dy*t-(e.jy||0),sh=e.sh||1;if(px*px+pz*pz>(.58+pad*t)**2||y<-pad*t||y>2.15*sh+pad*t)return null;return{t,head:y>1.5*sh}}
 const snd={};const sfx=(k,v,gap)=>{const t=realNow();if(t-(snd[k]||0)<gap)return;snd[k]=t;se(k,v)};
 const part=(x,y,z,col,n,sp,size,life)=>{for(let i=0;i<n;i++)s.fx.push({k:'dot',x,y,z,vx:rand(-sp,sp),vy:rand(-sp*.4,sp),vz:rand(-sp,sp),size:size*rand(.6,1.4),col,life:life*rand(.6,1.2),max:life,grav:7})};
 function feed(html){const d=el('p','',html);q('.feed').prepend(d);while(q('.feed').children.length>4)q('.feed').lastChild.remove();setTimeout(()=>d.remove(),4500)}
 function center(html,t=1100){const c=q('.ctr');c.innerHTML=html;c.getAnimations().forEach(a=>a.cancel());c.animate([{opacity:0,scale:1.3},{opacity:1,scale:1,offset:.12},{opacity:1,offset:.8},{opacity:0}],{duration:t,fill:'forwards'})}
 const fxo=(css,kf,ms)=>{const l=q('.fxl');if(!l)return;const d=document.createElement('div');d.style.cssText='position:absolute;pointer-events:none;'+css;l.append(d);const a=d.animate(kf,{duration:ms,easing:'ease-out',fill:'forwards'});a.onfinish=()=>d.remove();return d};
 const fx={
  flash(c,ms=120,o=.8){fxo(`inset:0;background:${c}`,[{opacity:o},{opacity:0}],ms)},
  inv(ms=70){if(lite())return;const g=q('.gl');g&&g.animate([{filter:'invert(1) contrast(1.6)'},{filter:'invert(1) contrast(1.6)',offset:.7},{filter:'none'}],{duration:ms})},
  tint(ms=260){const g=q('.gl');g&&g.animate([{filter:'saturate(2.2) hue-rotate(-25deg) contrast(1.3)'},{filter:'none'}],{duration:ms})},
  pulse(k=1.05,ms=220){const g=q('.gl');g&&g.animate([{scale:k},{scale:1}],{duration:ms,easing:'ease-out'})},
  jit(px=10,ms=260){const g=q('.gl');if(!g)return;const kf=[];for(let i=0;i<8;i++)kf.push({translate:`${rand(-px,px)}px ${rand(-px,px)}px`,offset:i/8});kf.push({translate:'0 0'});g.animate(kf,{duration:ms})},
  slash(n=3,col='#ff2040'){for(let i=0;i<n;i++)fxo(`left:-10%;top:${rand(15,85)}%;width:120%;height:${rand(3,7)}px;background:linear-gradient(90deg,#0000,${col},#fff,${col},#0000);rotate:${rand(-18,18)}deg;box-shadow:0 0 14px ${col}`,[{scale:'0 1',opacity:1},{scale:'1 1',opacity:1,offset:.35},{scale:'1 1',opacity:0}],380+i*70)},
  text(t,col='#ff2a4a',ms=1000,size=44,top='30%'){const d=fxo(`left:0;right:0;top:${top};text-align:center;font:900 ${size}px/1 system-ui,sans-serif;letter-spacing:.08em;color:#fff;font-style:italic;text-shadow:-4px 0 #00e5ff,4px 0 ${col},0 0 22px ${col}`,[{opacity:0,scale:1.8},{opacity:1,scale:1,offset:.12},{opacity:1,offset:.75},{opacity:0,scale:1.1}],ms);if(d){d.textContent=t;d.animate([{translate:'0 0'},{translate:'-6px 2px'},{translate:'5px -2px'},{translate:'-3px 0'},{translate:'0 0'}],{duration:ms,easing:'steps(5)'})}},
  bars(col='#ff2040',ms=900){fxo(`left:0;right:0;top:0;height:9%;background:linear-gradient(${col},#0000)`,[{opacity:1,translate:'0 -100%'},{opacity:1,translate:'0 0',offset:.15},{opacity:0}],ms);fxo(`left:0;right:0;bottom:0;height:9%;background:linear-gradient(#0000,${col})`,[{opacity:1,translate:'0 100%'},{opacity:1,translate:'0 0',offset:.15},{opacity:0}],ms)},
  burst(col='#ffd23d'){fxo(`left:50%;top:50%;width:40px;height:40px;margin:-20px;border-radius:50%;border:4px solid ${col};box-shadow:0 0 16px ${col}`,[{scale:.3,opacity:1},{scale:5,opacity:0}],360)}};
 function hurt(v,from,dmg,head,crit,gs){if(!v.alive||v.inv>0||s.over||s.count>0)return false;dmg=Math.round(dmg);if(from.me&&!v.me)s.ul=Math.min(100,s.ul+dmg*.25);if(!v.remote)v.hp-=dmg;else netHit(v,dmg,gs);if(v.arm>0&&!v.remote){const ab=Math.min(v.arm,Math.round(dmg*.7));v.arm-=ab;v.hp+=ab}v.flash=.12;v.hurt=0;
  if(from.me){const h=q('.xh');h.classList.remove('hit','head');void h.offsetWidth;h.classList.add(head||crit?'head':'hit');sfx(head||crit?'crit':'guard',head||crit?.5:.25,110);num(v,dmg,head||crit);if(head||crit){fx.flash('#fff',70,.25);fx.burst()}}
  if(gs?.a.vamp&&from.alive)from.hp=Math.min(from.max,from.hp+dmg*gs.a.vamp/100);
  if(gs?.a.freeze&&Math.random()*100<gs.a.freeze){v.slow=1.4;part(v.x,1,v.z,[.6,.9,1],8,2,.16,.6)}
  if(v.me){s.shake=.25;fx.flash('#ff0030',170,.35);fx.jit(8,220);fx.tint(260);const vg=q('.vig'),ang=Math.atan2(from.x-v.x,-(from.z-v.z))-v.yaw;vg.style.setProperty('--a',ang+'rad');vg.classList.remove('on');void vg.offsetWidth;vg.classList.add('on')}
  else if(!v.target||Math.random()<.5)v.target=from;
  if(v.hp<=0&&!v.remote)die(v,from,head);
  return true}
 function die(v,from,head){{v.hp=0;v.alive=false;if(s.br&&!v.me&&v.guns?.[0]){lootAdd(v.x,v.z,'gun',v.guns[0].gun);if(Math.random()<.5)lootAdd(v.x+.8,v.z+.4,Math.random()<.5?'hp':'sp')}v.resp=3.2;v.d++;from.k++;s.score[from.team]++;v.fall=.001;part(v.x,1.2,v.z,v.team?[1,.45,.55]:[.45,.75,1],26,4.5,.24,1);part(v.x,1.4,v.z,[1,.92,.5],14,3,.18,1.1);
   feed(`<b class="t${from.team}">${esc(from.name)}</b> ▶ <b class="t${v.team}">${esc(v.name)}</b>`);
   if(from.me){s.ul=Math.min(100,s.ul+12);sfx('ko',.8,200);center('<small>撃破！</small>',700);s.stk=(s.stk||0)+1;const sk=s.stk;se('x_katana',.55);if(head)se('x_glass',.5);fx.inv(65);fx.flash(head?'#fff':'#ff2040',140,.5);fx.slash(head||sk>2?5:3,head?'#ffd23d':'#ff2040');fx.pulse(1.06);fx.burst(head?'#ffd23d':'#ff2a4a');fx.text(head?'HEADSHOT':sk===2?'DOUBLE KILL':sk===3?'TRIPLE KILL':sk===4?'QUAD KILL':sk>4?sk+' KILL STREAK':'ELIMINATED',head?'#ffd23d':'#ff2a4a',900,head?48:40)}if(v.me){s.ult=0;se('down',1);s.stk=0;se('x_wasted',.8);fx.inv(90);fx.flash('#ff0020',320,.6);fx.bars('#ff0020',1400);fx.jit(16,420);center(br?'<b>脱落…</b>':`<b>やられた</b><small>3秒で復帰</small>`,2800);s.zoom=false}
   if(s.score[from.team]>=s.goal)end();if(surv&&v.me&&v.d>=3)end();if(br&&!s.over){if(v.me)endBR(false);else if(!s.ents.some(o=>!o.me&&o.alive))endBR(true)}}}
 const nums=[];function num(v,d,big){const n=el('span','dn'+(big?' big':''),d);ui.append(n);nums.push({n,x:v.x+rand(-.3,.3),y:2.2,z:v.z+rand(-.3,.3),t:.75})}
 function shoot(e,dir,w){if(e.me)s.shots=(s.shots||0)+1;const st=w.s,ox=e.x,oy=e.me?(P.eyeH||1.55)+(P.jy||0):1.55,oz=e.z;
  for(let p=0;p<st.pel;p++){const sp=st.spr*(e.me?(s.zoom?.25:1)*[1,.75,.5][P.stance||0]*(P.jy>hAt(P.x,P.z)+.1?1.8:1):1),dx0=dir[0]+rand(-sp,sp),dy0=dir[1]+rand(-sp,sp),dz0=dir[2]+rand(-sp,sp),l=Math.hypot(dx0,dy0,dz0),dx=dx0/l,dy=dy0/l,dz=dz0/l;
   const wd=cast(ox,oy,oz,dx,dy,dz,st.range),pad=e.me?.006*(1+(st.a.aim||0)/18):0,hits=[];for(const o of s.ents)if(o.team!==e.team&&o.alive){const h=rayEnt(o,ox,oy,oz,dx,dy,dz,wd,pad);if(h)hits.push([h.t,o,h.head])}
   hits.sort((a,b)=>a[0]-b[0]);const list=st.a.pierce?hits:hits.slice(0,1);let end_=list.length&&!st.a.pierce?list[0][0]:wd;
   for(const [t,o,head] of list){const fall=st.pel>1?clamp(1.25-t/st.range,.25,1):1,crit=Math.random()*100<(st.a.crit||0);hurt(o,e,st.dmg*fall*(head?1.5:1)*(crit?2:1)*(e.me?(s.ult>0?1.5:1):e.team?s.diff.dmg:.6),head,crit,st);part(ox+dx*t,oy+dy*t,oz+dz*t,[1,.95,.7],5,2.5,.14,.35)}
   const ex=ox+dx*end_,ey=oy+dy*end_,ez=oz+dz*end_;
   if(st.a.boom&&Math.random()*100<st.a.boom&&(list.length||wd<st.range)){part(ex,ey,ez,[1,.6,.2],26,6,.45,.55);sfx('blast',.35,160);for(const o of s.ents)if(o.team!==e.team&&o.alive&&Math.hypot(o.x-ex,o.z-ez)<3)hurt(o,e,st.dmg*.9,false,false,null)}
   if(!list.length&&wd<st.range)part(ex,ey,ez,[.8,.85,1],3,1.6,.1,.3);
   const rx=Math.cos(e.yaw),rz=Math.sin(e.yaw),side=e.me?(s.zoom?0:.28):.45,my=e.me?1.32:1.15;
   s.fx.push({k:'line',a:[ox+dx*.9+rx*side,my+dy*.9,oz+dz*.9+rz*side],b:[ex,ey,ez],col:e.team?[1,.4,.5]:[1,.9,.55],life:.07,max:.07,w:st.pel>1?.018:.03})}
  if(e.me){const v=q('.vm');v.getAnimations().forEach(a=>a.cancel());v.animate([{translate:'14px 18px',rotate:'9deg'},{translate:'0 0',rotate:'0deg'}],{duration:Math.min(230,900/st.rps),easing:'ease-out'});q('.muz').animate([{opacity:1,scale:1.3,rotate:'0deg'},{opacity:0,scale:.4,rotate:'40deg'}],{duration:90});fx.pulse(st.pel>1?1.025:w.gun.t==='snipe'?1.035:1.008,130);e.pitch=Math.min(1.1,e.pitch+(st.pel>1?.014:w.gun.t==='snipe'?.022:.0025));sfx('shot',.42,95)}
  else{const d=Math.hypot(e.x-P.x,e.z-P.z);s.fx.push({k:'dot',x:e.x+Math.sin(e.yaw)*.6,y:1.15,z:e.z-Math.cos(e.yaw)*.6,vx:0,vy:0,vz:0,size:.7,col:[1,.85,.45],life:.06,max:.06,grav:0});if(d<26)sfx('shot',.16*(1-d/30),170)}}
 function trigger(e,dir){const w=e.guns[e.cur];if(e.cd>0||e.reload>0||s.count>0)return;if(w.ammo<=0){reload(e);return}if(!(e.me&&s.ult>0))w.ammo--;e.cd=1/w.s.rps/(e.me&&s.ult>0?1.6:1);shoot(e,dir,w);if(w.s.a.twin&&Math.random()*100<w.s.a.twin)setTimeout(()=>{if(!s.dead&&e.alive&&!s.paused)shoot(e,dir,w)},90);if(w.ammo<=0)reload(e)}
 function reload(e){const w=e.guns[e.cur];if(e.reload>0||w.ammo>=w.s.mag)return;e.reload=w.s.rl;if(e.me){se('swish',.6);q('.vm').animate([{translate:'0 0',rotate:'0deg'},{translate:'10px 90px',rotate:'38deg',offset:.25},{translate:'10px 90px',rotate:'38deg',offset:.75},{translate:'0 0',rotate:'0deg'}],{duration:w.s.rl*1000,easing:'ease-in-out'})}}
 function showGun(){const w=P.guns[P.cur],v=q('.vm'),gi=gunImg(w.gun,1);v.replaceChildren(gi);requestAnimationFrame(()=>{const m=q('.muz');if(!m||!gi.__muz||!gi.isConnected)return;const a=gi.getBoundingClientRect(),u=ui.getBoundingClientRect();m.style.right='auto';m.style.bottom='auto';m.style.left=(a.left-u.left+gi.__muz[0]*a.width)+'px';m.style.top=(a.top-u.top+gi.__muz[1]*a.height)+'px'});q('.zm').classList.toggle('hide',w.gun.t!=='snipe');s.zoom=false}
 function swap(){if(P.guns.length<2||!P.alive)return;P.cur=1-P.cur;P.reload=0;P.cd=.35;showGun();q('.vm').animate([{translate:'0 160px'},{translate:'0 0'}],{duration:300,easing:'ease-out'});se('pa',.8)}
 showGun();
 const fwd=e=>[Math.sin(e.yaw)*Math.cos(e.pitch||0),Math.sin(e.pitch||0),-Math.cos(e.yaw)*Math.cos(e.pitch||0)];
 // ── アイテム（グレネード・ウルト・ポーション）──
 const flashSafe=(c,a,t)=>{try{flash(c,a,t)}catch{}};
 function throwG(e,v){if(e.gn<=0||e.gcd>0||!e.alive)return false;e.gn--;e.gcd=e.me?.8:3.5;s.gr.push({x:e.x,y:e.me?1.45:1.35,z:e.z,vx:v[0],vy:v[1],vz:v[2],t:2.2,team:e.team,own:e,bn:0});
  if(e.me){se('swish',.9);q('.vm').animate([{translate:'0 0'},{translate:'0 80px',rotate:'-12deg',offset:.3},{translate:'0 0'}],{duration:380,easing:'ease-out'})}else{const d=Math.hypot(e.x-P.x,e.z-P.z);if(d<22)sfx('swish',.5*(1-d/26),300)}return true}
 function myThrow(){if(!P.alive||s.over||s.count>0||s.paused)return;const f=fwd(P);throwG(P,[f[0]*12,f[1]*12+3.5,f[2]*12])}
 function stepG(g,dt){g.t-=dt;g.vy-=14*dt;let nx=g.x+g.vx*dt,ny=g.y+g.vy*dt,nz=g.z+g.vz*dt;const gy=hAt(nx,nz);
  if(gy>0&&ny<gy&&g.y<gy-.05){const hx=hAt(nx,g.z)>g.y,hz=hAt(g.x,nz)>g.y;if(hx||!hz){g.vx*=-.4;nx=g.x}if(hz||!hx){g.vz*=-.4;nz=g.z}ny=g.y;g.bn++;if(g.bn<4)sfx('guard',.2,120)}
  else if(ny<Math.max(.12,gy)){ny=Math.max(.12,gy);if(Math.abs(g.vy)>2.5){g.vy=-g.vy*.42;sfx('guard',.15,120)}else g.vy=0;g.vx*=.74;g.vz*=.74}
  g.x=nx;g.y=ny;g.z=nz;if(Math.random()<dt*22)s.fx.push({k:'dot',x:g.x,y:g.y+.1,z:g.z,vx:rand(-.3,.3),vy:rand(0,.5),vz:rand(-.3,.3),size:.09,col:g.t<.7?[1,.3,.2]:[1,.85,.5],life:.3,max:.3,grav:0})}
 function explode(g){const R=5.4,y=Math.max(.3,g.y);
  part(g.x,y,g.z,[1,.75,.3],44,9,.55,.65);part(g.x,y,g.z,[1,.4,.15],28,6,.8,.9);part(g.x,y+.2,g.z,[1,.95,.75],1,0,6,.24);part(g.x,y,g.z,[1,.55,.2],1,0,3.4,.4);
  sfx('blast',.95,40);const dP=Math.hypot(g.x-P.x,g.z-P.z);if(dP<14)s.shake=Math.max(s.shake,.55*(1-dP/14)+.12);if(dP<4.5)flashSafe('#ffffff',.55,450);
  for(const o of s.ents){if(!o.alive||o.team===g.team)continue;const dx=o.x-g.x,dz=o.z-g.z,d=Math.hypot(dx,dz);if(d>R)continue;const vx=dx,vy=1-(y+.25),vz=dz,l=Math.hypot(vx,vy,vz)||1,vis=l<.5||cast(g.x,y+.25,g.z,vx/l,vy/l,vz/l,l)>=l-.45;if(!vis)continue;
   const base=135*Math.pow(1-d/R,1.15)+12,mul=g.own.me?(s.ult>0?1.5:1):(g.own.team?s.diff.dmg+.15:.7);hurt(o,g.own,base*mul,false,false,null)}}
 function ultimate(){if(!P.alive||s.over||s.count>0||s.paused||s.ult>0||s.ul<100)return;s.ul=0;s.ult=8;P.hp=Math.min(P.max,P.hp+P.max*.3);se('super',1.2);flashSafe('#ffcf40',.5,500);s.shake=.4;center('<b>ULTIMATE!</b><small>オーバードライブ 8秒</small>',1300);part(P.x,1,P.z,[1,.8,.3],40,6,.35,.9)}
 function drink(){if(!P.alive||s.over||s.count>0||s.paused||P.po<=0||P.heal>0||P.hp>=P.max-1)return;P.po--;P.heal=60;se('lvup',.9);flashSafe('#4dffa0',.25,420);part(P.x,.6,P.z,[.4,1,.6],24,2.5,.2,.9);q('.vm').animate([{translate:'0 0'},{translate:'0 120px',offset:.25},{translate:'0 120px',offset:.7},{translate:'0 0'}],{duration:900,easing:'ease-in-out'})}
 function botItems(e,t,d,vis,dt){if(e.gn>0&&e.gcd<=0&&vis&&d>8&&d<19&&Math.random()<dt*.3){const T=d/13,vy=(.4-1.35+7*T*T)/T,m=1.4,dx=t.x-e.x+rand(-m,m),dz=t.z-e.z+rand(-m,m),dd=Math.hypot(dx,dz)||1;throwG(e,[dx/dd*d/T,vy,dz/dd*d/T])}
  if(e.po>0&&e.heal<=0&&e.hp<e.max*.38&&Math.random()<dt*1.5){e.po--;e.heal=45;part(e.x,1,e.z,[.4,1,.6],8,2,.16,.6)}}
 function itemsUpdate(dt){for(let i=s.gr.length-1;i>=0;i--){const g=s.gr[i];stepG(g,dt);if(g.t<=0){explode(g);s.gr.splice(i,1)}}
  if(s.count<=0&&!s.over&&P.alive)s.ul=Math.min(100,s.ul+.8*dt);if(s.ult>0){s.ult-=dt;if(s.ult<=0){s.ult=0;center('<b>OVERDRIVE END</b>',700)}}
  // 天気
  const wc=WXC[STY[map.st||'city'].wx];if(wc){const n=isLite()?Math.ceil(wc.n*.4):wc.n;while(s.wx.length<n)s.wx.push({x:P.x+rand(-14,14),y:rand(0,8),z:P.z+rand(-14,14),r:Math.random()});if(s.wx.length>n)s.wx.length=n;
   for(const w of s.wx){w.x+=wc.v[0]*dt+Math.sin(w.r*40+performance.now()/900)*.25*dt;w.y+=wc.v[1]*dt;w.z+=wc.v[2]*dt;if(w.y<0)w.y+=8;if(w.y>8)w.y-=8;while(w.x<P.x-14)w.x+=28;while(w.x>P.x+14)w.x-=28;while(w.z<P.z-14)w.z+=28;while(w.z>P.z+14)w.z-=28}}}
 let itKey='';
 function itemHud(){const k=[P.gn,P.po,Math.floor(s.ul),s.ult>0].join();if(k===itKey)return;itKey=k;q('.gn b').textContent=P.gn;q('.po b').textContent=P.po;q('.gn').classList.toggle('dis',P.gn<=0);q('.po').classList.toggle('dis',P.po<=0);const u=q('.ul');u.style.setProperty('--u',Math.floor(s.ul));u.classList.toggle('ready',s.ul>=100&&!(s.ult>0));u.classList.toggle('run',s.ult>0);u.firstChild.textContent=s.ult>0?'発動中':s.ul>=100?'ULT':Math.floor(s.ul)+'%';ui.classList.toggle('ult',s.ult>0)}
 // 描画：グレネードと天気
 function itemsDraw(){for(const g of s.gr){flat(T.dot,g.x,.03,g.z,.3,[0,0,0,.5]);const blink=g.t<.8&&Math.floor(g.t*14)%2;spr(T.dot,[g.x,g.y,g.z],.3,.3,blink?[1,.25,.2,1]:[.2,.28,.16,1],{fk:1});spr(T.dot,[g.x,g.y+.03,g.z],.12,.12,[.7,.75,.6,1],{fk:1})}
  const wc=WXC[STY[map.st||'city'].wx];if(!wc||!s.wx.length)return;const d=[],rx=Math.cos(P.yaw),rz=Math.sin(P.yaw),sz=wc.sz;
  for(const w of s.wx){const cx=w.x,cy=w.y,cz=w.z,h=wc.line?wc.line:sz,wd=sz,p=[[-wd,0],[wd,0],[wd,h],[-wd,h]],uv=[[0,1],[1,1],[1,0],[0,0]];for(const i of [0,1,2,0,2,3])d.push(cx+rx*p[i][0],cy+p[i][1]-(wc.line?0:h/2),cz+rz*p[i][0],uv[i][0],uv[i][1],1)}
  gl.bindBuffer(gl.ARRAY_BUFFER,dyn);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(d),gl.STREAM_DRAW);draw({b:dyn,n:d.length/6},wc.line?T.white:T.dot,wc.col,0)}
 // ── 経路探索 ──
 const walk=(c,r)=>!HGT[(grid[r]||'')[c]]&&(grid[r]||'')[c]!==undefined;
 const PV=new Int32Array(W*H).fill(-1);
 function path(a,b){const sc=a.x/CS|0,sr=a.z/CS|0,gc=b.x/CS|0,gr=b.z/CS|0,st=sr*W+sc,go=gr*W+gc;if(st<0||go<0||st>=W*H||go>=W*H||sc<0||gc<0||sc>=W||gc>=W)return[];const qu=[st];PV[st]=st;let best=st,bd=Math.abs(sc-gc)+Math.abs(sr-gr);const cap=br?2400:1e9;
  for(let h=0;h<qu.length&&h<cap;h++){const v=qu[h];if(v===go){best=go;break}const c=v%W,r=v/W|0,dd=Math.abs(c-gc)+Math.abs(r-gr);if(dd<bd){bd=dd;best=v}for(const [dc,dr] of [[1,0],[-1,0],[0,1],[0,-1]]){const n=(r+dr)*W+c+dc;if(walk(c+dc,r+dr)&&PV[n]<0){PV[n]=v;qu.push(n)}}}
  const out=[];if(br||PV[go]>=0)for(let v=best;v!==st&&PV[v]>=0;v=PV[v])out.unshift([(v%W)*CS+1,(v/W|0)*CS+1]);for(const v of qu)PV[v]=-1;return out}
 function bot(e,dt){unstick(e);const foes=br?brFoes(e):s.ents.filter(o=>o.team!==e.team&&o.alive);if(!foes.length){if(br)brRoam(e,dt);return}e.pt-=dt;e.st-=dt;
  if(!e.target||!e.target.alive||e.pt<=0){let best=null,bd=1e9;for(const o of foes){const d=Math.hypot(o.x-e.x,o.z-e.z)-(sees(e,o)?20:0)+(o.me?-1:0);if(d<bd){bd=d;best=o}}e.target=best}
  const t=e.target,d=Math.hypot(t.x-e.x,t.z-e.z),vis=sees(e,t),w=e.guns[e.cur],sp=(e.slow>0?1.1:3.5)*dt;let mx=0,mz=0;botItems(e,t,d,vis,dt);

  const gt=br&&d>75?wp(e):t;if(e.pt<=0){e.pt=.7+Math.random()*.6;e.path=vis?[]:path(e,gt)}
  if(vis&&d<w.s.range){const want=Math.atan2(t.x-e.x,-(t.z-e.z));let df=Math.atan2(Math.sin(want-e.yaw),Math.cos(want-e.yaw));e.yaw+=clamp(df,-6*dt,6*dt);e.react+=dt;
   if(e.st<=0){e.st=.5+Math.random();e.strafe=pickA([-1,1,0,1,-1])}const ux=(t.x-e.x)/d,uz=(t.z-e.z)/d,near=w.gun.t==='shot'||w.gun.t==='asg'?4:w.gun.t==='snipe'?20:9,f=d>near+2?1:d<near-3?-1:0;mx=ux*f-uz*e.strafe*.8;mz=uz*f+ux*e.strafe*.8;
   if(e.react>s.diff.react*(w.gun.t==='snipe'?1.9:1)&&Math.abs(df)<.3&&e.cd<=0){const miss=(1-(e.team?s.diff.acc:.45))*.16,ty=1.15+rand(-.25,.3),dd=Math.max(d,.1),vx=(t.x-e.x)/dd+rand(-miss,miss),vy=(ty-1.55)/dd+rand(-miss,miss)*.6,vz=(t.z-e.z)/dd+rand(-miss,miss);trigger(e,[vx,vy,vz]);e.cd*=1.25+Math.random()*.5}}
  else{e.react=0;if(!e.path.length&&(e.pw=(e.pw||0)-dt)<=0){e.path=path(e,gt);e.pw=.5}const n=e.path[0];if(n){const ux=n[0]-e.x,uz=n[1]-e.z,l=Math.hypot(ux,uz);if(l<.35)e.path.shift();else{mx=ux/l;mz=uz/l;const want=Math.atan2(ux,-uz);e.yaw+=clamp(Math.atan2(Math.sin(want-e.yaw),Math.cos(want-e.yaw)),-7*dt,7*dt)}}}
  const l=Math.hypot(mx,mz);if(l>.05){move(e,mx/l*sp,mz/l*sp);e.walk+=dt*9}
  for(const o of s.ents)if(o!==e&&o.alive){const ax=e.x-o.x,az=e.z-o.z,q_=Math.hypot(ax,az);if(q_<.9&&q_>.001)move(e,ax/q_*(.9-q_)*.5,az/q_*(.9-q_)*.5)}}
 // ── 操作 ──
 const stick={id:null,x:0,y:0,vx:0,vy:0},looks=new Map();let firing=new Set();
 const look=(dx,dy)=>{const k=.0056*g.sens*(s.zoom?.4:1);P.yaw+=dx*k;P.pitch=clamp(P.pitch-dy*k*.85,-1.1,1.1)};
 const stickEl=q('.stick'),knob=stickEl.firstChild;
 ui.addEventListener('pointerdown',e=>{if(s.paused||s.over||e.target.closest('.menu,.pz,.rl,.sw,.zm,.au,.jp,.cr,.pr,.gn,.po,.ul'))return;e.preventDefault();try{ui.setPointerCapture(e.pointerId)}catch{}const r=ui.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;
  if(e.target.closest('.fire')){firing.add(e.pointerId);looks.set(e.pointerId,[e.clientX,e.clientY]);q('.fire').classList.add('on')}
  else if(stick.id===null&&x<r.width*.46&&y>r.height*.28&&e.pointerType!=='mouse'){Object.assign(stick,{id:e.pointerId,x:e.clientX,y:e.clientY,vx:0,vy:0});stickEl.classList.remove('hide');stickEl.style.left=x+'px';stickEl.style.top=y+'px';knob.style.translate=''}
  else looks.set(e.pointerId,[e.clientX,e.clientY])},sig);
 ui.addEventListener('pointermove',e=>{if(e.pointerId===stick.id){let dx=e.clientX-stick.x,dy=e.clientY-stick.y;const l=Math.hypot(dx,dy),m=52;if(l>m){dx*=m/l;dy*=m/l}stick.vx=dx/m;stick.vy=dy/m;knob.style.translate=`${dx}px ${dy}px`;return}const q_=looks.get(e.pointerId);if(q_){look(e.clientX-q_[0],e.clientY-q_[1]);looks.set(e.pointerId,[e.clientX,e.clientY])}},sig);
 const up=e=>{if(e.pointerId===stick.id){stick.id=null;stick.vx=stick.vy=0;stickEl.classList.add('hide')}looks.delete(e.pointerId);firing.delete(e.pointerId);if(!firing.size)q('.fire').classList.remove('on')};
 ui.addEventListener('pointerup',up,sig);ui.addEventListener('pointercancel',up,sig);
 for(const n of ['touchstart','touchmove','touchend','gesturestart','dblclick','contextmenu'])ui.addEventListener(n,e=>{if(!e.target.closest('button,.menu'))e.preventDefault()},{passive:false,signal:abort.signal});
 const tap=(sel,fn)=>q(sel).addEventListener('pointerdown',e=>{e.preventDefault();fn()},sig);
 tap('.rl',()=>P.alive&&reload(P));tap('.gn',myThrow);tap('.po',drink);tap('.ul',ultimate);tap('.jp',()=>jump());tap('.cr',()=>setStance(P.stance===1?0:1));tap('.pr',()=>setStance(P.stance===2?0:2));tap('.sw',swap);tap('.zm',()=>s.zoom=!s.zoom);
 dashInit();const autoLabel=()=>{q('.au').textContent='オート射撃 '+(g.auto?'ON':'OFF');q('.au').classList.toggle('on',!!g.auto)};autoLabel();tap('.au',()=>{g.auto=g.auto?0:1;saveStats();autoLabel()});
 function pause(){if(s.over||s.paused)return;s.paused=!on;firing.clear();looks.clear();stick.id=null;stick.vx=stick.vy=0;stickEl.classList.add('hide');const m=q('.menu');m.classList.remove('hide');
  m.innerHTML=`<div><h3>一時停止</h3><p>左の画面をなぞって移動／右の画面をなぞって視点<br>「撃つ」を押したままでも狙えます</p><label>視点の速さ<input type="range" min="0.4" max="2.4" step="0.1" value="${g.sens}"></label><button type="button" class="fgo">再開</button><button type="button" class="quit">${on?'降参する（負けになります）':'やめる（ptはもらえません）'}</button>${on?'<p>オンラインでは試合は止まりません</p>':''}</div>`;
  m.querySelector('input').oninput=e=>{g.sens=+e.target.value;saveStats()};m.querySelector('.fgo').onclick=()=>{m.classList.add('hide');s.paused=false;s.last=realNow()};m.querySelector('.quit').onclick=()=>{if(on)return finishOnline(-1,'降参した');stopGame();lobby()}}
 q('.pz').onclick=pause;document.addEventListener('visibilitychange',()=>{if(document.hidden)pause()},sig);
 addEventListener('keydown',e=>{s.keys[e.code]=1;if(e.code==='KeyR')reload(P);if(e.code==='KeyQ')swap();if(e.code==='KeyG')myThrow();if(e.code==='KeyE')ultimate();if(e.code==='KeyH')drink();if(e.code==='Escape')pause();if(e.code==='Space')e.preventDefault()},sig);addEventListener('keyup',e=>s.keys[e.code]=0,sig);
 function endSurv(){if(s.over)return;s.over=true;countKills();const v=s.sv,cl=v.pend?v.w:Math.max(0,v.w-1),best=cl>(g.sbest||0),pt=Math.round((cl*22+Math.min(150,P.k*3))*s.diff.mul);
  if(best){g.sbest=cl;g.sk=P.k}stats.pt+=pt;g.sn=(g.sn||0)+1;upDone();se(cl>=3?'win':'lose',1.1);pushSurv().catch(()=>{});
  setTimeout(()=>{if(s.dead)return;const m=q('.menu');m.classList.remove('hide');
   m.innerHTML=`<div class="end ${cl>=5?'win':''}"><h3>GAME OVER</h3><p class="sc"><b class="t0">WAVE ${cl}</b> クリア</p>${best?'<p class="get">🎉 自己ベスト更新！</p>':`<p class="fnote">自己ベスト WAVE ${g.sbest||0}</p>`}<table>${[...s.ents].filter(e=>e.team===0).sort((x,y)=>y.k-x.k).map(e=>`<tr class="t0${e.me?' me':''}"><td>${esc(e.name)}${e.me?'（あなた）':''}</td><td>${e.k}キル</td><td>${e.d}デス</td></tr>`).join('')}</table><p class="get">+${pt}pt</p><button type="button" class="fgo">もう一度</button><button type="button" class="quit">ロビーへ</button></div>`;
   m.querySelector('.fgo').onclick=()=>{stopGame();startGame()};title();m.querySelector('.quit').onclick=()=>{stopGame();lobby()}},900)}
 function end(){if(on)return timeUp();if(surv)return endSurv();if(s.over)return;s.over=true;countKills();const [a,b]=s.score,win=a>b,draw=a===b,pt=Math.round(((win?80:draw?45:25)+Math.min(60,P.k*5))*s.diff.mul);
  stats.pt+=pt;if(win)g.w=(g.w||0)+1;else if(!draw)g.l=(g.l||0)+1;upDone();se(win?'win':'lose',1.1);
  setTimeout(()=>{if(s.dead)return;const m=q('.menu');m.classList.remove('hide');const mvp=[...s.ents].sort((x,y)=>y.k-x.k||x.d-y.d)[0];
   m.innerHTML=`<div class="end ${win?'win':''}"><h3>${win?'VICTORY':draw?'DRAW':'DEFEAT'}</h3><p class="sc"><b class="t0">${a}</b> - <b class="t1">${b}</b></p><table>${[...s.ents].sort((x,y)=>x.team-y.team||y.k-x.k).map(e=>`<tr class="t${e.team}${e.me?' me':''}"><td>${e===mvp?'👑':''}${esc(e.name)}${e.me?'（あなた）':''}</td><td>${e.k}キル</td><td>${e.d}デス</td></tr>`).join('')}</table><p class="get">+${pt}pt</p><button type="button" class="fgo">もう一度</button><button type="button" class="quit">ロビーへ</button></div>`;
   m.querySelector('.fgo').onclick=()=>{stopGame();startGame()};title();m.querySelector('.quit').onclick=()=>{stopGame();lobby()}},900)}
 function countKills(){g.k=(g.k||0)+P.k;if(P.k){g.ck={...g.ck,[P.card]:(g.ck?.[P.card]||0)+P.k}}}
 // ── 通信（自分のHPは自分の端末が決める。相手へのダメージは「相手の何回目の命に合計いくつ」で送るので、届き遅れても二重にならない） ──
 const out={life:0,dmg:0,ice:0},seen={life:0,dmg:0,ice:0,shots:0,n:0};let seq=0,sending=false,sentAt=0,okAt=realNow(),gotAt=realNow(),last=null,fin=0;
 function netHit(v,dmg,gs){if(out.life!==v.d){out.life=v.d;out.dmg=0}out.dmg+=dmg;if(gs?.a.freeze&&Math.random()*100<gs.a.freeze)out.ice++}
 function netPush(force){const t=realNow();if(!force&&(sending||t-sentAt<100))return;sending=true;sentAt=t;const r=v=>Math.round(v*100)/100;
  const v=JSON.stringify([++seq,r(P.x),r(P.z),r(P.yaw),r(P.pitch),Math.ceil(P.hp),P.alive?1:0,P.inv>0?1:0,P.d,P.cur,s.shots||0,out.life,out.dmg,out.ice,fin]);
  netReq('PUT',`fpsRooms/${on.code}/p/${on.role}`,v).then(()=>okAt=realNow()).catch(()=>{}).finally(()=>sending=false)}
 function netRead(v){if(typeof v!=='string'||s.dead)return;let a;try{a=JSON.parse(v)}catch{return}if(!Array.isArray(a)||a[0]<=seen.n)return;const f=(k,lo,hi)=>{const x=+a[k];return Number.isFinite(x)?clamp(x,lo,hi):lo};seen.n=a[0];gotAt=realNow();
  const d=f(8,0,99)|0,alive=!!a[6];
  while(F.d<d&&!s.over){F.alive=true;die(F,P,false)}
  if(alive&&!F.alive&&F.d===d){F.alive=true;F.fall=0;F.x=f(1,0,WX);F.z=f(2,0,WZ)}
  last={x:f(1,0,WX),z:f(2,0,WZ),yaw:f(3,-1e6,1e6),pitch:f(4,-1.2,1.2)};F.hp=f(5,0,F.max);F.inv=a[7]?.3:0;F.cur=Math.min(f(9,0,1)|0,F.guns.length-1);
  const shots=f(10,0,1e7)|0;if(shots>seen.shots){if(F.alive&&seen.shots)foeShot();seen.shots=shots}
  const life=f(11,0,99)|0,dm=f(12,0,99999),ice=f(13,0,1e6)|0;if(life!==seen.life){seen.life=life;seen.dmg=0}
  if(dm>seen.dmg){const delta=Math.min(dm-seen.dmg,P.max);seen.dmg=dm;if(life===P.d&&P.alive)hurt(P,F,delta,false,false,null)}
  if(ice>seen.ice){seen.ice=ice;P.slow=1.4}
  if(a[14])seen.fin=true;if(P.d>=s.goal||F.d>=s.goal)end()}
 function foeShot(){const w=F.guns[F.cur],cp=Math.cos(F.pitch||0),dx=Math.sin(F.yaw)*cp,dy=Math.sin(F.pitch||0),dz=-Math.cos(F.yaw)*cp,wd=cast(F.x,1.5,F.z,dx,dy,dz,w.s.range),rx=Math.cos(F.yaw),rz=Math.sin(F.yaw);
  s.fx.push({k:'line',a:[F.x+dx*.9+rx*.45,1.15+dy*.9,F.z+dz*.9+rz*.45],b:[F.x+dx*wd,1.5+dy*wd,F.z+dz*wd],col:[1,.4,.5],life:.09,max:.09,w:.03});F.cd=0;const d=Math.hypot(F.x-P.x,F.z-P.z);if(d<30)sfx('shot',.2*(1-d/34),150)}
 function remote(dt){if(!last)return;const k=Math.min(1,dt*11),dx=last.x-F.x,dz=last.z-F.z,d=Math.hypot(dx,dz);if(d>6){F.x=last.x;F.z=last.z}else{F.x+=dx*k;F.z+=dz*k}if(d>.05)F.walk+=dt*9;F.yaw+=Math.atan2(Math.sin(last.yaw-F.yaw),Math.cos(last.yaw-F.yaw))*k;F.pitch=last.pitch}
 function timeUp(){if(s.over)return;if(P.d>=s.goal||F.d>=s.goal)return decide();if(!fin){fin=1;netPush(true);setTimeout(()=>{if(!s.dead&&!s.over)decide()},1800)}}
 function decide(){const a=F.d,b=P.d;finishOnline(a>b?1:a<b?-1:0,'')}
 function finishOnline(res,why){if(s.over)return;s.over=true;fin=1;netPush(true);countKills();const o=O();o.kill+=P.k;const r=applyOnline(res),pt=res===null?0:res>0?80:res<0?25:45;stats.pt+=pt;upDone();pushRank().catch(()=>{});title();if(res!==null)se(res>0?'win':'lose',1.1);if(r.up)setTimeout(()=>se('lvup',1.3),900);
  if(why==='降参した')netReq('PUT',`fpsRooms/${on.code}/quit/${on.role}`,true).catch(()=>{});
  if(on.role==='h')setTimeout(()=>netReq('DELETE','fpsRooms/'+on.code).catch(()=>{}),15000);
  const m=q('.menu');m.classList.remove('hide');m.innerHTML=`<div class="end ${res>0?'win':''}"><h3>${res===null?'中断':res>0?'VICTORY':res<0?'DEFEAT':'DRAW'}</h3>${why?`<p>${why}</p>`:''}<p class="sc"><b class="t0">${F.d}</b> - <b class="t1">${P.d}</b></p><p>VS ${esc(F.name)} ${tierTag(on.foe.rate)}</p><p>${tierTag(o.rate)} レート <b>${o.rate}</b>（${r.diff>0?'+':''}${r.diff}）</p>${r.up?`<p class="up">⬆ ${r.up}ランクに昇格！ +${r.bonus}pt</p>`:''}<p class="get">+${pt}pt</p><button type="button" class="fgo">もう一度さがす</button><button type="button" class="quit">ロビーへ</button></div>`;
  m.querySelector('.fgo').onclick=()=>{stopGame();page='net';lobby();randomMatch()};m.querySelector('.quit').onclick=()=>{stopGame();page='rank';lobby()}}
 if(on){O().pend=1;saveStats();
  const w1=netWatch(`fpsRooms/${on.code}/p/${on.role==='h'?'g':'h'}`,netRead),w2=netWatch(`fpsRooms/${on.code}/quit/${on.role==='h'?'g':'h'}`,v=>{if(v&&!s.over&&!s.dead)setTimeout(()=>{if(!s.over&&!s.dead)finishOnline(1,'相手が対戦を抜けた')},600)});
  const beat=setInterval(()=>{if(s.dead||s.over)return;netPush();const t=realNow();if(t-gotAt>12000){if(t-okAt<4000)finishOnline(1,'相手の通信が切れた');else finishOnline(null,'通信が切れたため、勝敗はつきません')}},250);
  let hid=0;document.addEventListener('visibilitychange',()=>{if(document.hidden)hid=Date.now();else if(hid&&Date.now()-hid>11000&&!s.over)finishOnline(-1,'画面を長く離れたため負けになりました');else{gotAt=okAt=realNow()}},sig);
  s.netOff=()=>{w1();w2();clearInterval(beat);if(!s.over){applyOnline(-1);saveStats();netReq('PUT',`fpsRooms/${on.code}/quit/${on.role}`,true).catch(()=>{})}};
  s.net={read:netRead,out,F}}
 s.api={P,pause,end,hurt,sees,spawn};
 // ── 更新 ──
 let aimOn=false;
 function update(dt){if(s.count>0){const n=Math.ceil(s.count-.5);s.count-=dt;const m=Math.ceil(s.count-.5);if(m!==n&&m>=0&&!(s.br&&!m))center(m?`<b>${m}</b>`:'<b>FIGHT!</b>',800)}
  if(on){remote(dt);netPush()}
  if(!s.over&&s.count<=0){s.t-=dt;if(s.t<=0){s.t=0;end()}}
   if(surv&&!s.over&&s.count<=0){const v=s.sv;if(s.ents.some(e=>e.gone))s.ents=s.ents.filter(e=>{if(e.gone){used_.delete(e.card);return false}return true});
    if(v.pend){v.t-=dt;if(v.t<=0)waveStart()}else if(!s.ents.some(e=>e.team===1&&e.alive)){v.pend=true;v.t=3.5;center(`<b>WAVE ${v.w} CLEAR!</b>`,1600);sfx('ko',.8,200)}}
  brStep(dt);stanceStep(dt);
  for(const e of s.ents){e.flash=Math.max(0,e.flash-dt);e.slow=Math.max(0,e.slow-dt);e.cd-=dt;e.inv-=dt;e.hurt+=dt;e.gcd-=dt;if(e.heal>0&&e.alive){const h=Math.min(e.heal,45*dt);e.heal-=h;e.hp=Math.min(e.max,e.hp+h)}
   if(e.remote){if(!e.alive)e.fall+=dt;continue}
   if(!e.alive){e.fall+=dt;e.resp-=dt;if(br)continue;if(surv&&e.team===1){if(e.fall>4)e.gone=1;continue}if(e.resp<=0&&!s.over)spawn(e);continue}
   if(e.reload>0){e.reload-=dt;if(e.reload<=0){const w=e.guns[e.cur];w.ammo=w.s.mag}}
   if(e.hurt>5)e.hp=Math.min(e.max,e.hp+e.max*.07*dt);
   if(!e.me&&!s.over)bot(e,dt)}
  itemsUpdate(dt);
  if(P.alive&&!s.over&&s.count<=0){const k=s.keys;let fx=(k.KeyD?1:0)-(k.KeyA?1:0)+stick.vx,fz=(k.KeyW||k.ArrowUp?1:0)-(k.KeyS||k.ArrowDown?1:0)-stick.vy;P.yaw+=((k.ArrowRight?1:0)-(k.ArrowLeft?1:0))*2.4*dt;
   const l=Math.hypot(fx,fz);if(l>.08){const m=Math.min(1,l)*[1,.55,.25][P.stance||0],w=P.guns[P.cur],sp=5.2*(1+(w.s.a.speed||0)/100)*(s.ult>0?1.22:1)*(P.heal>0?.85:1)*(s.zoom?.5:1)*(P.slow>0?.4:1)*m*dt/l,sn=Math.sin(P.yaw),cs=Math.cos(P.yaw);move(P,(sn*fz+cs*fx)*sp,(-cs*fz+sn*fx)*sp);P.walk+=dt*9*m}
   // 照準補正と自動射撃
   const w=P.guns[P.cur],f=fwd(P);let near=null,na=9;const help=1+(w.s.a.aim||0)/60;
   for(const o of s.ents)if(o.team&&o.alive){const dx=o.x-P.x,dz=o.z-P.z,d=Math.hypot(dx,dz),ang=Math.atan2(Math.sin(Math.atan2(dx,-dz)-P.yaw),Math.cos(Math.atan2(dx,-dz)-P.yaw));if(Math.abs(ang)<na&&d<w.s.range&&Math.abs(ang)<(.12+.5/Math.max(d,3))*help&&sees(P,o)){na=Math.abs(ang);near={o,ang,d}}}
   if(near&&(stick.id!==null||looks.size||firing.size||k.Space)){P.yaw+=near.ang*Math.min(1,dt*3.2*help);const tp=Math.atan2(-.4,near.d);P.pitch+=(tp-P.pitch)*Math.min(1,dt*1.8*help)}
   aimOn=false;if(near){const f2=fwd(P);aimOn=!!rayEnt(near.o,P.x,1.55,P.z,f2[0],f2[1],f2[2],w.s.range,.012*help)}
   if(firing.size||k.Space||g.auto&&aimOn)trigger(P,fwd(P))}
  for(const f of s.fx){f.life-=dt;if(f.k==='dot'){f.x+=f.vx*dt;f.y+=f.vy*dt;f.z+=f.vz*dt;f.vy-=f.grav*dt;f.vx*=.95;f.vz*=.95}}
  s.fx=s.fx.filter(f=>f.life>0).slice(-420);s.shake=Math.max(0,s.shake-dt)}
 // ── 描画 ──
 const mul=(a,b)=>{const o=new Float32Array(16);for(let c=0;c<4;c++)for(let r=0;r<4;r++)o[c*4+r]=a[r]*b[c*4]+a[4+r]*b[c*4+1]+a[8+r]*b[c*4+2]+a[12+r]*b[c*4+3];return o};
 let VP,cam,fov=1.15;
 function bind(b){gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.vertexAttribPointer(A.p,3,gl.FLOAT,false,24,0);gl.vertexAttribPointer(A.t,2,gl.FLOAT,false,24,12);gl.vertexAttribPointer(A.l,1,gl.FLOAT,false,24,20)}
 const draw=(m,t,tint=[1,1,1,1],fk=1,fl=0)=>{if(!m.n)return;bind(m.b);gl.bindTexture(gl.TEXTURE_2D,t.t);gl.uniform4fv(U.tint,tint);gl.uniform1f(U.fk,fk);gl.uniform1f(U.flashy,fl);gl.drawArrays(gl.TRIANGLES,0,m.n)};
 function zoneRing(){const b=s.br,N=150,d=[];for(let i=0;i<N;i++){const a0=i/N*6.2832,a1=(i+1)/N*6.2832,x0=b.cx+Math.cos(a0)*b.r,z0=b.cz+Math.sin(a0)*b.r,x1=b.cx+Math.cos(a1)*b.r,z1=b.cz+Math.sin(a1)*b.r;for(const [x,y,z] of [[x0,0,z0],[x1,0,z1],[x1,40,z1],[x0,0,z0],[x1,40,z1],[x0,40,z0]])d.push(x,y,z,.5,.5,1)}
  gl.bindBuffer(gl.ARRAY_BUFFER,dyn);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(d),gl.STREAM_DRAW);draw({b:dyn,n:N*6},T.white,[.3,.7,1,.26],0)}
 function spr(t,c,w,h,tint,opt={}){const rx=Math.cos(P.yaw),rz=Math.sin(P.yaw),rl=opt.roll||0,cr=Math.cos(rl),sr=Math.sin(rl),pt=(a,b)=>{const u=a*cr-b*sr,v=a*sr+b*cr;return[c[0]+rx*u,c[1]+v,c[2]+rz*u]},p=[pt(-w/2,-h/2),pt(w/2,-h/2),pt(w/2,h/2),pt(-w/2,h/2)],uv=opt.flip?[[1,1],[0,1],[0,0],[1,0]]:[[0,1],[1,1],[1,0],[0,0]],d=[];for(const i of [0,1,2,0,2,3])d.push(...p[i],...uv[i],1);
  gl.bindBuffer(gl.ARRAY_BUFFER,dyn);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(d),gl.STREAM_DRAW);draw({b:dyn,n:6},t,tint,opt.fk??1,opt.fl||0)}
 function flat(t,x,y,z,r,tint){const d=[],p=[[x-r,y,z+r,0,1],[x+r,y,z+r,1,1],[x+r,y,z-r,1,0],[x-r,y,z-r,0,0]];for(const i of [0,1,2,0,2,3])d.push(...p[i],1);gl.bindBuffer(gl.ARRAY_BUFFER,dyn);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(d),gl.STREAM_DRAW);draw({b:dyn,n:6},t,tint)}
 function render(){s.txb=0;const dpr=Math.min(devicePixelRatio||1,isLite()?1:1.6),w=Math.round(cv.clientWidth*dpr),h=Math.round(cv.clientHeight*dpr);if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}gl.viewport(0,0,w,h);
  const asp=w/Math.max(h,1),wantF=(s.zoom?.34:asp<1?1.22:.98);fov+=(wantF-fov)*.28;const f=1/Math.tan(fov/2),near=.08,far=220,proj=[f/asp,0,0,0,0,f,0,0,0,0,(far+near)/(near-far),-1,0,0,2*far*near/(near-far),0];
  const bobv=P.alive?Math.sin(P.walk*1.1)*.045:0,eye=P.alive?(P.eyeH||1.55)+(P.jy||0)+bobv:Math.max(.35,1.55-P.fall*2.4),shk=s.shake*.05;cam=[P.x+rand(-shk,shk),eye+rand(-shk,shk),P.z];
  const cy=Math.cos(P.yaw),sy=Math.sin(P.yaw),cp=Math.cos(P.pitch),sp=Math.sin(P.pitch);
  const view=mul([1,0,0,0,0,cp,-sp,0,0,sp,cp,0,0,0,0,1],mul([cy,0,-sy,0,0,1,0,0,sy,0,cy,0,0,0,0,1],[1,0,0,0,0,1,0,0,0,0,1,0,-cam[0],-cam[1],-cam[2],1]));VP=mul(proj,view);
  const fogc=hex(STY[map.st||'city'].fog);gl.clearColor(...fogc,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.uniform3fv(U.fog,fogc);
  gl.disable(gl.DEPTH_TEST);gl.disable(gl.BLEND);gl.uniformMatrix4fv(U.M,false,mul(VP,[1,0,0,0,0,1,0,0,0,0,1,0,cam[0],0,cam[2],1]));gl.uniform3f(U.cam,0,0,0);draw(M3.sky,T.sky,[1,1,1,1],0);
  gl.enable(gl.DEPTH_TEST);gl.uniformMatrix4fv(U.M,false,VP);gl.uniform3fv(U.cam,cam);draw(M3.f,T.f,LT);for(const k of USED)draw(M3[k],T[k],LT);
  gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);gl.depthMask(false);draw(M3.sh,T.shade);if(s.br)zoneRing();
  for(const e of s.ents)if(!e.me&&e.alive&&(!s.br||Math.abs(e.x-P.x)<110&&Math.abs(e.z-P.z)<110))flat(T.dot,e.x,.02,e.z,.75,[0,0,0,.6]);
  gl.depthMask(true);
  const others=s.ents.filter(e=>!e.me&&(e.alive||e.fall<.7)&&(!s.br||Math.abs(e.x-P.x)<110&&Math.abs(e.z-P.z)<110)).sort((a,b)=>Math.hypot(b.x-P.x,b.z-P.z)-Math.hypot(a.x-P.x,a.z-P.z));
  for(const e of others){const a=e.alive?1:Math.max(0,1-e.fall/.7),bob=Math.abs(Math.sin(e.walk))*.09+Math.sin(realNow()/420+e.card)*.015,drop=e.alive?0:e.fall*1.4,fl=e.flash>0?.7:0,roll=(e.alive?Math.sin(e.walk)*.05:e.fall*2),rx=Math.cos(P.yaw),rz=Math.sin(P.yaw),tx=(P.x-e.x),tz=(P.z-e.z),tl=Math.hypot(tx,tz)||1,fx=tx/tl,fz=tz/tl,ghost=e.inv>0&&e.alive?.55:1;
   for(const k of [-1,1]){const sw=Math.sin(e.walk+(k>0?Math.PI:0));spr(T.leg,[e.x+rx*k*.2-fx*.03,.34+Math.max(0,sw)*.14-drop*.3,e.z+rz*k*.2-fz*.03],.34,.68,[1,1,1,a],{roll:sw*.16,fl})}
   spr(e.tx,[e.x,1.22+bob-drop,e.z],1.12,1.68,[1,1,1,a*ghost],{roll,fl});
   if(e.alive){const side=Math.sin(e.yaw-P.yaw),toRight=side>=0;spr(e.gtx,[e.x+rx*(toRight?.34:-.34)+fx*.12,.9+bob,e.z+rz*(toRight?.34:-.34)+fz*.12],.98,.6,[1,1,1,1],{flip:toRight,roll:toRight?.05:-.05,fl:fl*.5})}}
  lootDraw();gl.depthMask(false);
  for(const e of others)if(e.alive&&(!e.team||e.hurt<4)){const wd=1,hp=e.hp/e.max,y=2.38,rx=Math.cos(P.yaw),rz=Math.sin(P.yaw);spr(T.white,[e.x,y,e.z],wd,.09,[0,0,0,.65],{fk:0});spr(T.white,[e.x-rx*wd*(1-hp)/2,y,e.z-rz*wd*(1-hp)/2],wd*hp,.065,e.team?[1,.3,.38,1]:[.3,.8,1,1],{fk:0});if(!e.team)spr(T.dot,[e.x,y+.24,e.z],.26,.26,[.4,.85,1,1],{fk:0})}
  itemsDraw();
  gl.blendFunc(gl.SRC_ALPHA,gl.ONE);
  for(const p of s.fx){const a=Math.min(1,p.life/p.max*1.6);if(p.k==='dot')spr(T.dot,[p.x,p.y,p.z],p.size,p.size,[...p.col,a],{fk:0});else{const [ax,ay,az]=p.a,[bx,by,bz]=p.b,dx=bx-ax,dy=by-ay,dz=bz-az,vx=cam[0]-ax,vy=cam[1]-ay,vz=cam[2]-az;let nx=dy*vz-dz*vy,ny=dz*vx-dx*vz,nz=dx*vy-dy*vx;const l=Math.hypot(nx,ny,nz)||1;nx*=p.w/l;ny*=p.w/l;nz*=p.w/l;const q_=[[ax+nx,ay+ny,az+nz,.5,.2],[ax-nx,ay-ny,az-nz,.5,.8],[bx-nx,by-ny,bz-nz,.5,.8],[bx+nx,by+ny,bz+nz,.5,.2]],d=[];for(const i of [0,1,2,0,2,3])d.push(...q_[i],1);gl.bindBuffer(gl.ARRAY_BUFFER,dyn);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(d),gl.STREAM_DRAW);draw({b:dyn,n:6},T.dot,[...p.col,a],0)}}
  gl.depthMask(true)}
 // ── HUD ──
 const mini=q('.mini').getContext('2d');let hudKey='';
 function miniBR(){const V=90,k=168/(V*2),ox=P.x-V,oz=P.z-V,b=s.br;mini.clearRect(0,0,168,168);mini.fillStyle='#070918b0';mini.fillRect(0,0,168,168);
  const c0=Math.max(0,Math.floor(ox/CS)),c1=Math.min(W-1,Math.ceil((P.x+V)/CS)),r0=Math.max(0,Math.floor(oz/CS)),r1=Math.min(H-1,Math.ceil((P.z+V)/CS));
  for(let r=r0;r<=r1;r++)for(let c=c0;c<=c1;c++){const h_=HGT[grid[r][c]];if(h_){mini.fillStyle=h_<2?'#a87c46':'#8d97c4';mini.fillRect((c*CS-ox)*k,(r*CS-oz)*k,CS*k+.5,CS*k+.5)}}
  mini.strokeStyle='#4fc8ff';mini.lineWidth=2;mini.beginPath();mini.arc((b.cx-ox)*k,(b.cz-oz)*k,b.r*k,0,7);mini.stroke();
  if(b.mode==='wait'&&b.ph<BRP.length){mini.strokeStyle='#ffffffaa';mini.lineWidth=1;mini.beginPath();mini.arc(((b.tcx??b.cx)-ox)*k,((b.tcz??b.cz)-oz)*k,BRP[b.ph][2]*k,0,7);mini.stroke()}
  for(const e of s.ents){if(!e.alive||e.me||Math.abs(e.x-P.x)>V||Math.abs(e.z-P.z)>V)continue;if(!(e.cd>-.9||sees(P,e)))continue;mini.fillStyle='#ff5468';mini.beginPath();mini.arc((e.x-ox)*k,(e.z-oz)*k,4.5,0,7);mini.fill()}
  for(const c of s.chests||[]){if(Math.abs(c.x-P.x)>V||Math.abs(c.z-P.z)>V)continue;mini.fillStyle='#ffb62e';mini.fillRect((c.x-ox)*k-2,(c.z-oz)*k-2,4,4)}
  for(const l of s.loot||[]){if(Math.abs(l.x-P.x)>V||Math.abs(l.z-P.z)>V)continue;const c=lcol(l);mini.fillStyle=`rgb(${c.map(v=>v*255|0)})`;mini.fillRect((l.x-ox)*k-1.5,(l.z-oz)*k-1.5,3,3)}
  if(s.air){const a=s.air,x=clamp((a.x-ox)*k,6,162),y=clamp((a.z-oz)*k,6,162);mini.fillStyle='#ffd23d';mini.fillRect(x-5,y-5,10,10);mini.strokeStyle='#fff';mini.lineWidth=1.5;mini.strokeRect(x-5,y-5,10,10)}
  mini.save();mini.translate(84,84);mini.rotate(P.yaw);mini.fillStyle='#ffe27a';mini.beginPath();mini.moveTo(0,-8);mini.lineTo(6,6);mini.lineTo(0,3);mini.lineTo(-6,6);mini.fill();mini.restore()}
 function hud(dt){itemHud();const w=P.guns[P.cur],tm=Math.ceil(s.t),sv=s.sv,left=sv?s.ents.filter(e=>e.team===1&&e.alive).length:0,key=[tm,sv?sv.w+'/'+left+'/'+P.d:0,s.br?Math.ceil(s.br.t)+s.br.mode+s.br.ph+'/'+s.ents.filter(e=>e.alive&&!e.me).length+'/'+P.k:0,s.score,Math.ceil(P.hp),Math.ceil(P.arm||0),w.ammo,P.reload>0,P.cur,s.zoom].join();
  if(key!==hudKey){hudKey=key;if(s.br){const b=s.br;q('.tm').textContent=b.mode==='shrink'?'収縮中':b.mode==='done'?'最終ゾーン':'収縮まで'+(Math.ceil(b.t)/60|0)+':'+String(Math.ceil(b.t)%60).padStart(2,'0');q('.sa').textContent='🔫'+P.k;q('.sb').textContent='生存'+(1+s.ents.filter(e=>e.alive&&!e.me).length)}else if(sv){q('.tm').textContent='WAVE '+sv.w;q('.sa').textContent='❤'+Math.max(0,3-P.d);q('.sb').textContent='敵'+left}else{q('.tm').textContent=(tm/60|0)+':'+String(tm%60).padStart(2,'0');q('.sa').textContent=s.score[0];q('.sb').textContent=s.score[1]}q('.hp i').style.width=Math.max(0,P.hp/P.max*100)+'%';q('.hp span').textContent=`HP ${Math.ceil(P.hp)} / ${P.max}${P.arm>0?'　🛡'+Math.ceil(P.arm):''}`;q('.hp').classList.toggle('low',P.hp<P.max*.3);
   q('.ammo b').textContent=P.reload>0?'装填中':w.ammo+' / '+w.s.mag;q('.ammo small').textContent=w.gun.n;ui.classList.toggle('zoom',s.zoom)}
  q('.xh').classList.toggle('on',aimOn);q('.vm').style.setProperty('--b',(P.alive?Math.sin(P.walk*1.1)*5:0)+'px');q('.vm').classList.toggle('off',!P.alive);
  for(let i=nums.length-1;i>=0;i--){const n=nums[i];n.t-=dt;n.y+=dt*.9;const X=VP[0]*n.x+VP[4]*n.y+VP[8]*n.z+VP[12],Y=VP[1]*n.x+VP[5]*n.y+VP[9]*n.z+VP[13],Wp=VP[3]*n.x+VP[7]*n.y+VP[11]*n.z+VP[15];if(n.t<=0){n.n.remove();nums.splice(i,1);continue}n.n.style.display=Wp>0?'':'none';n.n.style.left=(X/Wp*.5+.5)*100+'%';n.n.style.top=(.5-Y/Wp*.5)*100+'%';n.n.style.opacity=Math.min(1,n.t*3)}
  s.mini-=dt;if(s.mini>0)return;s.mini=.1;if(s.br){miniBR();return}const k=168/WX;mini.clearRect(0,0,168,168);mini.fillStyle='#070918b0';mini.fillRect(0,0,168,168);for(let r=0;r<H;r++)for(let c=0;c<W;c++){const h_=HGT[grid[r][c]];if(h_){mini.fillStyle=HC[grid[r][c]]||'#8d97c4';mini.fillRect(c*CS*k,r*CS*k,CS*k+.5,CS*k+.5)}}
  for(const e of s.ents){if(!e.alive||e.me)continue;if(e.team&&!(e.cd>-.9||s.ents.some(o=>!o.team&&o.alive&&sees(o,e))))continue;mini.fillStyle=e.team?'#ff5468':'#3fb4ff';mini.beginPath();mini.arc(e.x*k,e.z*k,4.5,0,7);mini.fill()}
  mini.save();mini.translate(P.x*k,P.z*k);mini.rotate(P.yaw);mini.fillStyle='#ffe27a';mini.beginPath();mini.moveTo(0,-8);mini.lineTo(6,6);mini.lineTo(0,3);mini.lineTo(-6,6);mini.fill();mini.restore()}
 function loop(){if(s.dead)return;const now=realNow(),dt=Math.min(.05,(now-s.last)/1000);s.last=now;try{if(!s.paused){update(dt);if(s.dead)return;render();hud(dt)}else render()}catch(e){console.error('fps loop',e)}realRAF(loop)}
 gl.canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();if(!s.dead){stopGame();lobby('描画が止まったため試合を中断しました')}},sig);
 if(!s.br)center(on?`<b>VS ${esc(F.name)}</b><small>先に${WINK}回倒した方の勝ち</small>`:'<b>FIGHT!</b><small>先に12回倒したチームの勝ち</small>',1600);se('open',.8);realRAF(loop)}
window.FPS={open,close,get state(){return S},G,gunStat,newGun,start:()=>startGame(),O,applyOnline,get net(){return N}};
setTimeout(title,800);
})();
