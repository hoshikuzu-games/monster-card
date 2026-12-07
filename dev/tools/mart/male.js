(()=>{
// ══ 男性店員「レン」バージョン(女性のお客さん向け)。絵は自作ベクター。セリフ・名前を差し替え ══
const NAME={f:'ミオ',m:'レン'};window.clerkName=()=>NAME[stats.clerk==='m'?'m':'f'];
const LM=[
{am:['おはようございます。いらっしゃいませ。|g'],pm:['いらっしゃいませ。|g'],night:['こんばんは。いらっしゃいませ。|g'],
 idle:['（棚の商品を整えている）','レジ横のくじ、いかがですか。|g','何かお探しですか？','新しいカード、入荷してますよ。'],
 talk:['あ、はい。いい天気……ですね。|n,0,d','当店は年中無休です。|g','お買い物のご相談なら承ります。|g','ポイントカード、作りましょうか。|g'],
 praise:['あ、ありがとうございます……？|o,0,d','お上手ですね。どうも。|g'],stare:['あの……何か付いてますか？|o,0,d','そんなに見られると、困ります。|y,1,d'],
 pat:['お、お客様！？ 困ります！|o,0,e','きゅ、急に何ですか。|a,1,x'],wave:['（小さく会釈した）またどうぞ。|g'],
 gift:['えっ、自分に？ ……いいんですか。|o,0,e','お気づかい、ありがとうございます。|g'],buy:['ありがとうございます。','お買い上げありがとうございます。'],poor:'ポイントが少し足りないようです。'},
{am:['おはようございます！ 今日も早いですね。|s'],pm:['いらっしゃいませ！ また来てくれたんですね。|s'],night:['こんばんは。そろそろ来る頃かなって思ってました。|g'],
 idle:['いつもの、入ってますよ。|g','常連さんが来ると、ほっとします。|g','くじ、補充したばっかりです。こっそり。|w','ふぁ……あ、見ました？|o,1,d'],
 talk:['実は、夜空を見るのが好きなんです。|s,0,k','休憩中にパック開けてるの、内緒ですよ。|w','図鑑、どこまで埋まりました？|g','新商品のプリン、うまかったですよ。|s,0,m'],
 praise:['へへ、ありがとうございます。|s,1','ほ、本当ですか？ うれしいです。|o,1'],stare:['……なんでしょう？ ふふ。|y,1','そんなに見られると照れますよ。|y,1,d'],
 pat:['わっ……！ びっくりした。|o,1,e','ちょ、レジ中ですよ？|a,1,d','……一回だけですからね。|y,1'],wave:['（手を振り返してくれた）またどうぞ！|s','お気をつけて！|s'],
 gift:['えっ、いいんですか？ うれしいです！|s,1,k','ちょうど欲しかったんです！|s,0,m'],buy:['ありがとうございます！','いつもありがとうございます！'],poor:'あ、ちょっと足りないみたいです。パック開けてきます？'},
{am:['{n}さん、おはよう。朝から会えてうれしいな。|s,0,m'],pm:['あ、{n}さん。待ってたよ。|s,1'],night:['{n}さん、おつかれ。今日もがんばったね。|g,1'],
 idle:['ねえ、{n}さんの推しカードって誰？|g','バイト終わったら、あったかいの飲みたいな。|g','{n}さんといると、時間が早いんだよね。|y,1','これ、お気に入りのヘアワックス。|w,0,k'],
 talk:['実はね、今日ちょっと失敗しちゃって。聞いてくれる？|f,0,d','休みの日は、公園でぼーっとしてる。|g','{n}さんが来る曜日、もう覚えちゃった。|w,1','名札、よく見ると手書きなんだよ。|s'],
 praise:['も、もう……ほめすぎ。|y,2,z','ほんと？ じゃあ明日もこの髪型にする。|s,1,h','{n}さんもすてきだよ。……言っちゃった。|y,2'],
 stare:['じー……。ふふ、おかえし。|g,1','そ、そんなに見ないで……ほっぺ熱い。|y,2,z','にらめっこ？ 負けないよ。|a,1'],
 pat:['へへ……ちょっと気持ちいいかも。|s,2,h','わ、髪くずれる……でも、いいよ。|y,2','子どもじゃないんだぞ？|a,1,x'],wave:['またね！ ぜったい来てね。|s,1','いってらっしゃい、{n}さん！|w,0,k'],
 gift:['えー！ いいの！？ 大好き、これ！|s,1,k','一緒に食べよ？ 半分こ。|w,1,h','もらってばっかりだ……今度お返しする。|t,1'],
 invite:['星を見に？ ……うん、バイトのあとなら。|y,2','行く行く！ 毛布持っていくね。|s,1,m','ふたりで？ ……ふ、ふたりで。|o,2,z'],
 buy:['まいど、{n}さん！','ありがと！ また来てね。'],poor:'足りないみたい。立て替え……は、だめか。'},
{am:['{n}さん、おはよう。夢に出てきて、びっくりした。|y,2'],pm:['来た！ ……今の顔、見なかったことにして。|o,2,d'],night:['こんな時間に会いに来てくれたの？ ……うれしい。|t,2,h'],
 idle:['自動ドアが開くたび、{n}さんかなって見ちゃう。|y,1','ねえ、次はいつ来る？|f,1','……別に、待ってたわけじゃないけど。|a,1'],
 talk:['{n}さんの話、もっと聞きたいな。|f,1','最近、シフトを増やしちゃった。理由は内緒。|y,2','手、冷たいんだ。レジの中、寒くて。|f,1'],
 praise:['そういうの、ずるい……。|y,2,z','おれにだけ言ってる？ ほんと？|t,2','かわいいって……もう一回言って。|y,2,h'],
 stare:['目、そらせなくなる……。|f,2,h','{n}さんの目、きれいだね。|f,1,k','ち、近いって……！|o,2,z'],
 pat:['ん……それ、好き。|f,2,h','もっと……あ、いまのなし！|o,2,z','{n}さんの手、あったかいね。|s,2,h'],
 wave:['もう帰っちゃうの？ ……また明日ね。|t,1','気をつけて。着いたら連絡して。|g,1'],
 gift:['大事にする。ぜったい大事にする。|t,2,h','おれのこと、考えて選んでくれたの？|y,2'],
 invite:['うん。……いちばんいい服で行くよ。|y,2,h','その日、ずっと空けておく。|s,2'],love:['えっ……！ い、いま、なんて？|o,2,z','待って、心の準備が……。|y,2,d'],
 buy:['ありがと。袋、ていねいに詰めるね。','また来てくれる？'],poor:'足りないみたい。……でも、お話するのは無料だよ。'},
{am:['おはよう、{n}さん。朝いちばんに会いたかった。|f,1,h'],pm:['おかえり。……「おかえり」って言いたくなっちゃった。|y,2'],night:['夜遅いよ、心配した。顔見たら安心した。|f,2'],
 idle:['ここだけの話。{n}さんがいると頑張れる。|f,2','秘密の合図、覚えてる？ ……ウインク。|w,1,h','レジの下で、こっそりVサイン。|w,1,m'],
 talk:['しんどい日も、{n}さんの顔見ると平気になる。|t,1','将来ね、星の見える部屋に住みたいんだ。……となりに誰かいたらいいな。|y,2'],
 praise:['そうやって甘やかすと、離れられなくなるよ？|w,2,h','うれしい。……今日の日記、これで一行目決まり。|s,2'],
 stare:['このまま、時間止まらないかな。|f,2,h','おれも見る。ずーっと見る。|g,2','だめ、心臓の音、聞こえちゃう。|y,2,z'],
 pat:['ふにゃ……仕事にならない……。|f,2,h','もっとして。今日がんばったから。|s,2,h'],wave:['またね。……やっぱり、あと一分だけ。|t,2','さみしくなったら、いつでも来て。|f,1'],
 gift:['泣きそう……こんなに思ってもらえて。|t,2,h','これ、毎日つけるね。|s,2,k'],invite:['星空デート、だよね。……デートって言っていい？|y,2,h','手、つないでもいい？ 暗いから。|y,2,z'],
 love:['……おれも。おれも好きです。|t,2,h','何回言われても、慣れないよ……。|y,2,z'],buy:['ありがと。{n}さんの好きそうなの、取っておいたんだ。','はい、おつり。……手、さわっちゃった。'],poor:'今日は節約デー？ じゃあ、おしゃべりだけでも。'},
{am:['おはよう、{n}。今日も大好き。|s,2,h'],pm:['おかえり、{n}！ ぎゅってしたいけど、レジが邪魔。|a,2'],night:['おそーい。……うそ、来てくれてありがと。|w,1,h'],
 idle:['ねえ{n}、帰り道、コンビニ寄らない？ ……ここか。|s,0,d','次の休み、どこ行こうか。|s,1,m','{n}の写真、休憩室でこっそり見てる。|y,2'],
 talk:['{n}といると、普通の日が特別になる。|f,1,h','けんかしても、ちゃんと仲直りしようね。|g,1'],
 praise:['知ってる。{n}の彼氏だもん。……言ってて恥ずかしい。|y,2,z','もっと言って。全部覚えるから。|s,2,h'],
 stare:['なあに？ ちゅーはお店では禁止です。|w,2,h','見すぎ。……でも、よそ見はもっと禁止。|a,2'],
 pat:['それされると、なんでも許しちゃう。|f,2,h','おれもなでたい。かがんで？|w,1,m'],wave:['いってらっしゃい。早く帰ってきてね。|g,1,h','投げキッス！ ……受け取った？|w,2,h'],
 gift:['また甘やかす！ ……大好き。|s,2,h','世界でいちばんの宝物がまた増えた。|t,2,k'],invite:['もちろん。{n}となら、どこでも星がきれい。|s,2,k','おしゃれしていくから、ちゃんと気づいてね。|w,1'],
 love:['おれのほうが好きだよ。勝負する？|w,2,h','……ずるい。泣くからやめて。もう一回言って。|t,2,h'],buy:['ありがと、{n}。むだづかいはだめだよ？','はい、愛情たっぷりレジ打ち。'],poor:'お財布ピンチ？ 無理しないでね。一緒にためよう。'},
{am:['おはよう。となりにいるのが、当たり前になったね。|f,1,h'],pm:['おかえり、{n}。ここは、{n}の帰る場所だよ。|s,1,h'],night:['今夜の星、約束の日と同じ並びだよ。|f,2,k'],
 idle:['何も話さなくても、あったかいね。|f,1','あの星の約束、一日も忘れたことないよ。|s,1,k','これからも、毎日「いらっしゃい」って言わせて。|g,1,h'],
 talk:['最初は敬語だったの、覚えてる？ なつかしいね。|s,1','どんなカードより、{n}との毎日がいちばんのレアだよ。|w,2,k'],
 praise:['{n}が言ってくれるから、自分を好きになれた。|t,2,h','何年たっても照れるものは照れるの！|y,2,z'],stare:['ずっと見てていいよ。ずっと。|f,2,h','……愛してる。目で言ってみた。伝わった？|f,2,h'],
 pat:['この手があれば、何でもがんばれる。|f,2,h','安心する……このまま寝ちゃいそう。|f,2,z'],wave:['いってらっしゃい。ずっと待ってる。|g,1,h','また会える。それがうれしいんだ。|s,1,k'],
 gift:['物もうれしいけど、{n}が来てくれるのが一番の贈り物。|t,2,h','ありがとう。一生大事にする。|t,2,k'],invite:['行こう。約束の丘へ。|s,2,k','何百回目でも、初めてみたいにどきどきする。|y,2,h'],
 love:['おれも愛してる。これからも、ずっと。|t,2,h','……はい。何度でも「はい」って言うよ。|t,2,h'],buy:['ありがとう、{n}。','はい、いつもの笑顔つき。'],poor:'足りなくても大丈夫。また一緒にためよう。'}];
const UPM=['','「顔見知り」ですね。お名前……聞いてもいいですか？|g,1','もう立派な常連さんです。|s,0,k','おれたち、仲良しってことで……いいよね？|y,1','親友って呼んでいい？ へへ。|s,1,h','{n}さんは、特別なお客様……ううん、特別な人。|y,2,h','最近、気になって仕方ないんだ。{n}さんのこと。|y,2,z','{n}さんは、おれの心の支えです。|t,2,h','これは、ふたりだけの秘密ね。|w,2,h','これって……両想い、なのかな。|y,2,z','{n}は、おれの大切な人。|t,2,h','今日から、恋人……だね。よろしくお願いします。|t,2,h','代わりなんていないよ。{n}じゃなきゃだめ。|t,2,k','あの星に約束しよう。ずっと一緒って。|s,2,k','永遠に、となりにいさせてください。|t,2,h'];
// 退避と切り替え
const Lw=window.mio.lines,UPw=window.mio.up,LF=Lw.map(o=>({...o})),UPF=UPw?[...UPw]:null;
function applyVoice(){const m=stats.clerk==='m';Lw.forEach((o,t)=>{const src=m?LM[Math.min(t,LM.length-1)]:LF[t];if(m){for(const k of Object.keys(o))if(k!=='buy'&&k!=='poor'&&!(k in src)&&LF[t][k])o[k]=LF[t][k]}for(const [k,v] of Object.entries(src))o[k]=v;if(m&&t>=5)for(const k of ['night'])if(!src[k])o[k]=LF[t][k]});if(UPw)UPw.splice(0,UPw.length,...(m?UPM:UPF));
 // 男性: ミオ固有の追加セリフ(MORE)は女性口調なので使わない
 try{document.documentElement.classList.toggle('mclerk',m)}catch{}
 try{document.querySelector('[data-view=shop]').dataset.clerk=m?'m':'f'}catch{}}
// ── 男性店員の絵(半リアル・陰影つきベクター) ──
const SK='url(#mSk)',LASH='#2b1d22',HC='#2f2528';
const defs=`<defs><linearGradient id="mSk" gradientUnits="userSpaceOnUse" x1="0" y1="66" x2="0" y2="192"><stop offset="0" stop-color="#fbdcc7"/><stop offset=".5" stop-color="#f5cfb5"/><stop offset="1" stop-color="#e9b99c"/></linearGradient>
<linearGradient id="mNeck" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d49d83"/><stop offset=".5" stop-color="#eebfa3"/><stop offset="1" stop-color="#f3cbb2"/></linearGradient>
<linearGradient id="mHair" gradientUnits="userSpaceOnUse" x1="0" y1="36" x2="0" y2="160"><stop offset="0" stop-color="#4a4d70"/><stop offset=".45" stop-color="#2a2b40"/><stop offset="1" stop-color="#171826"/></linearGradient>
<radialGradient id="mIris" cx=".5" cy=".35" r=".75"><stop offset="0" stop-color="#8fa3d6"/><stop offset=".45" stop-color="#425a94"/><stop offset="1" stop-color="#18204a"/></radialGradient>
<linearGradient id="mEw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfd0da"/><stop offset=".4" stop-color="#f4f3f6"/><stop offset="1" stop-color="#fbfafb"/></linearGradient>
<linearGradient id="mApron" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6f5bdf"/><stop offset="1" stop-color="#3a2b92"/></linearGradient>
<linearGradient id="mShirt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#cfd4ea"/></linearGradient>
<filter id="mBlur" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="2"/></filter><filter id="mBlur2" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="4"/></filter></defs>`;
const eyeOpen=(cx,dx=0,dy=0,r=1,side=1)=>{const x=cx,ir=5.8*r,id='mc'+Math.round(cx);const W=`M${x-10} 125.500Q${x-5.500} 117 ${x+.5} 116.600Q${x+7} 117 ${x+10.500} 123.500Q${x+5.500} 130 ${x} 130.400Q${x-5.500} 130 ${x-10} 125.500Z`;return `<g transform="rotate(${-side*4} ${x} 124)"><clipPath id="${id}"><path d="${W}"/></clipPath><path d="${W}" fill="url(#mEw)"/>
<g clip-path="url(#${id})"><circle cx="${x+dx}" cy="${123.800+dy}" r="${ir}" fill="url(#mIris)"/><circle cx="${x+dx}" cy="${123.800+dy}" r="${ir*.46}" fill="#0b0f26"/><ellipse cx="${x+dx}" cy="${118.500+dy}" rx="${ir+1}" ry="4" fill="#0b0f26" opacity=".45"/><ellipse cx="${x+dx+1.500}" cy="${127.200+dy}" rx="3" ry="1.500" fill="#b9c8ee" opacity=".55"/></g>
<ellipse cx="${x+dx-1.800}" cy="${121.600+dy}" rx="1.500" ry="1.900" fill="#fff" opacity=".95"/><circle cx="${x+dx+2}" cy="${125.600+dy}" r=".8" fill="#fff" opacity=".7"/>
<path d="M${x-10.500} 125.500Q${x-5.500} 117 ${x+.5} 116.800Q${x+7.500} 117.200 ${x+10.800} 122.500" fill="none" stroke="${LASH}" stroke-width="2.300" stroke-linecap="round"/><path d="M${x+side*10} 122.800Q${x+side*13} 121.800 ${x+side*14.500} 119.500" fill="none" stroke="${LASH}" stroke-width="1.500" stroke-linecap="round"/><path d="M${x-8} 128.600Q${x} 130.400 ${x+8} 127.800" fill="none" stroke="#b98672" stroke-width=".9" opacity=".6"/><path d="M${x-9} 115.500Q${x} 111.800 ${x+10} 116" fill="none" stroke="#a8725f" stroke-width="1" opacity=".55"/></g>`};
const brow=(cx,t=0)=>{const s=cx<180?-1:1,ix=cx-s*10,ox=cx+s*12;return `<path d="M${ix} ${110+t}Q${cx+s*4} ${102.500+t/2} ${ox} ${105.500-t}L${ox} ${107.500-t}Q${cx+s*3} ${106+t/2} ${ix} ${112.500+t}Z" fill="${HC}" stroke="${HC}" stroke-width="1" stroke-linejoin="round"/>`};
const patch=inner=>`<rect x="143" y="98" width="74" height="42" fill="${SK}"/>${inner}`;
const arc=(cx,up,side=1)=>`<path d="M${cx-9} ${up?126:122}Q${cx} ${up?116:131} ${cx+9} ${up?126:122}" fill="none" stroke="${LASH}" stroke-width="2.600" stroke-linecap="round"/>`;
const mouthP=inner=>`<rect x="158" y="150" width="44" height="22" fill="${SK}"/>${inner}`;
const lock=(x1,y1,x2,y2,w,b=.2,c='url(#mHair)')=>{const mx=(x1+x2)/2,my=(y1+y2)/2,dx=x2-x1,dy=y2-y1,nx=-dy*b,ny=dx*b;return `<path d="M${x1-w/2} ${y1}Q${mx+nx-w/2} ${my+ny} ${x2} ${y2}Q${mx+nx+w/2} ${my+ny} ${x1+w/2} ${y1}Z" fill="${c}"/>`};
const strand=(x1,y1,x2,y2,b=.2,c='#9aa3d8',o=.5,w=1.100)=>{const mx=(x1+x2)/2,my=(y1+y2)/2,dx=x2-x1,dy=y2-y1;return `<path d="M${x1} ${y1}Q${mx-dy*b} ${my+dx*b} ${x2} ${y2}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" opacity="${o}"/>`};
const lipsClosed=`<path d="M171.500 160.800Q176 158.800 180 159.800Q184 158.800 188.500 160.800Q180 162.200 171.500 160.800Z" fill="#d79a8e"/><path d="M172.500 161.200Q180 162.600 187.500 161.200Q185 165.500 180 165.800Q175 165.500 172.500 161.200Z" fill="#e3ada0"/><path d="M171 160.900Q180 162.500 189 160.900" fill="none" stroke="#a8645f" stroke-width=".9" stroke-linecap="round"/>`;
function maleG(){return defs+`<g class="chead">
 <path d="M134 134Q114 70 156 44Q184 32 212 44Q250 64 228 134Q230 150 224 158L214 130Q180 116 146 130L136 158Q132 146 134 134Z" fill="#1b1c2c"/>
 <path d="M76 262Q86 206 144 198L180 216L216 198Q274 206 284 262Z" fill="url(#mShirt)"/>
 <path d="M146 200L176 216L158 232L140 212Z" fill="#fff"/><path d="M214 200L184 216L202 232L220 212Z" fill="#fff"/><path d="M146 200L176 216L158 232" fill="none" stroke="#c5cae0" stroke-width="1.200"/><path d="M214 200L184 216L202 232" fill="none" stroke="#c5cae0" stroke-width="1.200"/>
 <path d="M150 236Q180 226 210 236L228 262H132Z" fill="url(#mApron)"/><path d="M150 236L142 200L152 199L162 232Z" fill="#4a39b0"/><path d="M210 236L218 200L208 199L198 232Z" fill="#4a39b0"/><path d="M146 246Q180 236 214 246" stroke="#ffd23d" stroke-width="2.600" fill="none"/>
 <rect x="188" y="246" width="30" height="13" rx="2" fill="#fff"/><text x="203" y="256" text-anchor="middle" font-size="8.500" font-weight="900" fill="#241d5c">${NAME.m}</text>
 <path d="M164 168H196L199 208Q180 222 161 208Z" fill="url(#mNeck)"/><path d="M164 176Q180 200 196 176L196 192Q180 208 164 192Z" fill="#c98a70" opacity=".5" filter="url(#mBlur)"/><path d="M170 196Q176 204 180 214" stroke="#d9a58e" stroke-width="1.300" fill="none" opacity=".7"/>
 <ellipse cx="139" cy="131" rx="5.500" ry="10" fill="${SK}"/><ellipse cx="221" cy="131" rx="5.500" ry="10" fill="${SK}"/><path d="M137 124Q140 131 137 137" stroke="#d99f86" stroke-width="1.300" fill="none"/><path d="M223 124Q220 131 223 137" stroke="#d99f86" stroke-width="1.300" fill="none"/>
 <path d="M140 112Q138 72 180 66Q222 72 220 112Q222 140 214 160Q202 184 180 192Q158 184 146 160Q138 140 140 112Z" fill="${SK}"/>
 <g class="base">${brow(158)}${brow(202)}${eyeOpen(158,0,0,1,-1)}${eyeOpen(202,0,0,1,1)}${lipsClosed}</g>
 <g class="pt e-lookl">${patch(`${brow(158)}${brow(202)}${eyeOpen(158,-3,0,1,-1)}${eyeOpen(202,-3,0,1,1)}`)}</g>
 <g class="pt e-lookr">${patch(`${brow(158)}${brow(202)}${eyeOpen(158,3,0,1,-1)}${eyeOpen(202,3,0,1,1)}`)}</g>
 <g class="pt e-half">${patch(`${brow(158)}${brow(202)}${eyeOpen(158,0,0,1,-1)}${eyeOpen(202,0,0,1,1)}<path d="M146 110H214V122H146Z" fill="${SK}"/><path d="M148 123Q158 119 168 124M192 124Q202 119 212 123" stroke="${LASH}" stroke-width="2.400" fill="none" stroke-linecap="round"/>`)}</g>
 <g class="pt e-shut">${patch(`${brow(158)}${brow(202)}<path d="M148 123Q158 129 169 123M191 123Q202 129 212 123" stroke="${LASH}" stroke-width="2.400" fill="none" stroke-linecap="round"/>`)}</g>
 <g class="fx f-joy">${patch(`${brow(158,-1)}${brow(202,-1)}${arc(158,1,-1)}${arc(202,1,1)}`)}</g>
 <g class="fx f-wink">${patch(`${brow(158)}${brow(202,-1)}${eyeOpen(158,0,0,1,-1)}${arc(202,1,1)}`)}</g>
 <g class="fx f-wide">${patch(`${brow(158,-3)}${brow(202,-3)}${eyeOpen(158,0,0,1.12,-1)}${eyeOpen(202,0,0,1.12,1)}`)}</g>
 <g class="fx f-angry">${patch(`<path d="M146 101L170 110M214 101L190 110" stroke="${HC}" stroke-width="3.400" stroke-linecap="round"/>${eyeOpen(158,0,1,.92,-1)}${eyeOpen(202,0,1,.92,1)}`)}</g>
 <g class="fx f-shy">${patch(`${brow(158,2)}${brow(202,2)}${eyeOpen(158,-1,2.500,.95,-1)}${eyeOpen(202,-1,2.500,.95,1)}`)}</g>
 <g class="fx f-wet">${patch(`${brow(158,2)}${brow(202,2)}${eyeOpen(158,0,0,1.1,-1)}${eyeOpen(202,0,0,1.1,1)}<circle cx="156" cy="125" r="2.600" fill="#fff" opacity=".85"/><circle cx="200" cy="125" r="2.600" fill="#fff" opacity=".85"/><ellipse cx="158" cy="130" rx="6" ry="1.600" fill="#fff" opacity=".6"/><ellipse cx="202" cy="130" rx="6" ry="1.600" fill="#fff" opacity=".6"/>`)}</g>
 <g class="fx f-soft">${patch(`${brow(158,1)}${brow(202,1)}${eyeOpen(158,0,1.500,.95,-1)}${eyeOpen(202,0,1.500,.95,1)}<path d="M146 110H214V120H146Z" fill="${SK}"/><path d="M148 121Q158 117 168 122M192 122Q202 117 212 121" stroke="${LASH}" stroke-width="2.200" fill="none" stroke-linecap="round"/>`)}</g>
 <g class="fx mSmile">${mouthP(`<path d="M171 159.500Q180 161.800 189 159.500Q187.500 166.500 180 167Q172.500 166.500 171 159.500Z" fill="#9a4a4c"/><path d="M172.500 160Q180 162 187.500 160L187 162.300Q180 164.200 173 162.300Z" fill="#fbf7f4"/><path d="M170 159Q180 161.800 190 159" fill="none" stroke="#b46f68" stroke-width="1.100" stroke-linecap="round"/><path d="M170 159Q168.500 158 168 156.800M190 159Q191.500 158 192 156.800" fill="none" stroke="#d9a090" stroke-width=".8" stroke-linecap="round"/>`)}</g>
 <g class="fx mO">${mouthP(`<ellipse cx="180" cy="162.500" rx="3.200" ry="4.200" fill="#9a4a4c"/><ellipse cx="180" cy="164.200" rx="2" ry="1.500" fill="#d9777b"/><path d="M175.500 160Q180 157.500 184.500 160" fill="none" stroke="#c98277" stroke-width="1"/>`)}</g>
 <g class="fx mPout">${mouthP(`<path d="M173 162.500Q180 159.500 187 162.500" fill="none" stroke="#b9736a" stroke-width="2" stroke-linecap="round"/>`)}</g>
 <g class="pt m1">${mouthP(`<ellipse cx="180" cy="162" rx="4" ry="2.200" fill="#9a4a4c"/><path d="M172 160.800Q180 159 188 160.800" fill="none" stroke="#c98277" stroke-width="1"/>`)}</g>
 <g class="pt m2">${mouthP(`<ellipse cx="180" cy="163" rx="5" ry="4.600" fill="#9a4a4c"/><path d="M175.500 159.500Q180 161 184.500 159.500" stroke="#fbf7f4" stroke-width="1.600" fill="none"/><ellipse cx="180" cy="165.500" rx="3" ry="1.700" fill="#d9777b"/>`)}</g>
 <path d="M175 143Q174 148 178 149.500Q180 150.500 182.500 149.500Q186 148 185 143" fill="none" stroke="#c98a74" stroke-width="1.100" stroke-linecap="round" opacity=".55"/><ellipse cx="176.500" cy="148.800" rx="1.400" ry=".8" fill="#a8624f" opacity=".6"/><ellipse cx="183.500" cy="148.800" rx="1.400" ry=".8" fill="#a8624f" opacity=".6"/>
 <path d="M183.500 122Q187 134 185.500 144" fill="none" stroke="#d9a38b" stroke-width="3" opacity=".5" filter="url(#mBlur)"/><path d="M178.500 122L178 141" stroke="#fff" stroke-width="2.600" opacity=".35" stroke-linecap="round" filter="url(#mBlur)"/><ellipse cx="180" cy="144" rx="2.600" ry="1.800" fill="#fff" opacity=".4" filter="url(#mBlur)"/><ellipse cx="180" cy="152" rx="9" ry="2.200" fill="#cf8f7a" opacity=".3" filter="url(#mBlur)"/>
 <ellipse cx="158" cy="116" rx="13" ry="5" fill="#c58068" opacity=".28" filter="url(#mBlur)"/><ellipse cx="202" cy="116" rx="13" ry="5" fill="#c58068" opacity=".28" filter="url(#mBlur)"/>
 <path d="M146 142Q144 162 160 182Q150 164 150 142Z" fill="#cf8f78" opacity=".4" filter="url(#mBlur)"/><path d="M214 142Q216 162 200 182Q210 164 210 142Z" fill="#cf8f78" opacity=".5" filter="url(#mBlur)"/><path d="M158 184Q180 196 202 184Q180 190 158 184Z" fill="#c9866e" opacity=".5" filter="url(#mBlur)"/>
 <ellipse cx="153" cy="138" rx="7" ry="4" fill="#fff" opacity=".22" filter="url(#mBlur)"/><ellipse cx="207" cy="138" rx="7" ry="4" fill="#fff" opacity=".16" filter="url(#mBlur)"/><ellipse cx="180" cy="184" rx="6" ry="2.200" fill="#fff" opacity=".22" filter="url(#mBlur)"/><ellipse cx="180" cy="88" rx="18" ry="7" fill="#fff" opacity=".2" filter="url(#mBlur)"/>
 <path d="M142 98Q180 122 218 98L218 112Q180 130 142 112Z" fill="#a8685a" opacity=".3" filter="url(#mBlur2)"/>
 <g class="bl b1"><ellipse cx="151" cy="143" rx="8" ry="4" fill="#ff9a9a" opacity=".3" filter="url(#mBlur)"/><ellipse cx="209" cy="143" rx="8" ry="4" fill="#ff9a9a" opacity=".3" filter="url(#mBlur)"/></g>
 <g class="bl b2"><ellipse cx="151" cy="143" rx="10" ry="5.500" fill="#ff5f7a" opacity=".5" filter="url(#mBlur)"/><ellipse cx="209" cy="143" rx="10" ry="5.500" fill="#ff5f7a" opacity=".5" filter="url(#mBlur)"/></g>
 <path d="M138 134Q118 88 138 58Q160 36 190 38Q228 40 240 76Q250 106 224 138Q228 116 222 104Q214 78 190 74Q162 78 151 100Q147 114 142 126Q140 130 138 134Z" fill="url(#mHair)"/>
 ${lock(176,56,142,126,15,.2)}${lock(164,60,141,150,10,.12)}${lock(198,62,150,104,16,.24)}${lock(194,60,168,110,13,.2)}${lock(190,62,179,113,9,.15,'#23243a')}${lock(204,62,226,110,13,-.2)}${lock(212,68,223,132,11,-.12)}${lock(218,100,220,152,8,.1)}${lock(144,100,143,152,8,.1)}
 ${strand(196,64,152,100,.24)}${strand(190,62,170,106,.2)}${strand(174,58,145,120,.2,'#8a92c8',.45)}${strand(206,64,226,108,-.2,'#8a92c8',.4)}${strand(166,50,214,52,.3,'#aeb8f0',.35,1.500)}${strand(148,86,176,56,.2,'#aeb8f0',.4,1.300)}
 <path d="M150 80Q178 56 222 68" fill="none" stroke="#a9b3ee" stroke-width="6" stroke-linecap="round" opacity=".28" filter="url(#mBlur)"/>
</g>`}
const _svg=storeSvg;storeSvg=function(){const s=_svg();if(stats.clerk!=='m')return s;const a=s.indexOf('<g class="cbreath">'),b=s.indexOf('<rect y="258"');return s.slice(0,a)+'<g class="cbreath">'+maleG()+'</g>'+s.slice(b)};
const _sb=storeBuild;storeBuild=function(){_sb();if(stats.clerk==='m'){const h=document.querySelector('#store .scene .chead');h&&h.querySelectorAll('image.fx,image.bl').forEach(e=>e.remove())}applyVoice()};
// 切り替え
function setClerk(c){stats.clerk=c;saveStats();const st=$('store');st&&st.remove();applyVoice();storeEnter()}
document.addEventListener('click',e=>{const b=e.target.closest('[data-clerk]');if(b&&b.closest('#shelves')&&b.tagName==='BUTTON'){const c=b.dataset.clerk;if(c!==(stats.clerk==='m'?'m':'f'))setClerk(c)}},true);
const _d=shopDraw;shopDraw=function(){_d();const box=$('shelves');if(!box)return;const m=stats.clerk==='m';box.insertAdjacentHTML('afterbegin',`<section id="mwho"><h4>👤 店員さんをえらぶ</h4><div class="mrow"><button type="button" class="mbtn${m?'':' go'}" data-clerk="f">${NAME.f}（女性）</button><button type="button" class="mbtn${m?' go':''}" data-clerk="m">${NAME.m}（男性）</button></div></section>`);
 // 名前の置き換え(ミオの依頼など)
 if(m){box.querySelectorAll('h4,small,b').forEach(n=>{if(n.children.length===0&&n.textContent.includes('ミオ'))n.textContent=n.textContent.replaceAll('ミオ',NAME.m)});const lp=$('lovepanel');}};

// ── レンの声(録音)。セリフの文字列から音声を探して再生 ──
{const norm=t=>String(t).replace(/\s/g,'');let cur=null,el=null,cache={},urls={};window.__vstat='';
const stop=()=>{try{cur&&cur.stop()}catch{}cur=null;try{el&&el.pause()}catch{}};
const u8=b64=>{const bin=atob(b64),u=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);return u};
const viaEl=(k,b64)=>{try{if(!urls[k])urls[k]=URL.createObjectURL(new Blob([u8(b64)],{type:'audio/mp4'}));if(!el){el=new Audio();el.preload='auto'}el.src=urls[k];el.volume=1;const pr=el.play();if(pr&&pr.catch)pr.catch(e=>{window.__vstat='HTML再生NG:'+(e&&e.name)});window.__vstat='HTML再生'}catch(e){window.__vstat='HTML例外:'+e}};
window.__voice=function(text){try{stop();window.__vstat='';
 if(stats.clerk!=='m'){window.__vstat='女性店員';return}if(typeof muted!=='undefined'&&muted){window.__vstat='ミュート中';return}
 const D=window.__voiceData;if(!D){window.__vstat='データなし';return}const k=norm(text),b64=D[k];if(!b64){window.__vstat='声なしセリフ';return}
 const A=audio();if(A&&ac.state==='running'&&out){
  const play=buf=>{if(stats.clerk!=='m')return;stop();const n=ac.createBufferSource(),g=ac.createGain();n.buffer=buf;g.gain.value=1.5;n.connect(g);g.connect(out);n.start();cur=n;n.onended=()=>{if(cur===n)cur=null};window.__vstat='WebAudio再生'};
  if(cache[k]){play(cache[k]);return}
  ac.decodeAudioData(u8(b64).buffer.slice(0),buf=>{cache[k]=buf;play(buf)},()=>viaEl(k,b64))
 }else{viaEl(k,b64)}}catch(e){window.__vstat='例外:'+e}};
document.addEventListener('click',e=>{const t=e.target.closest('[data-vtest]');if(!t)return;window.__voice('いらっしゃいませ。');const o=document.getElementById('vtres');setTimeout(()=>{if(o)o.textContent=window.__vstat||'?'},600)},true)}
applyVoice();
})();
