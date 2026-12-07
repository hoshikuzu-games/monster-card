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
 try{document.querySelector('[data-view=shop]').dataset.clerk=m?'m':'f'}catch{}}
// ── 男性店員の絵(陰影つきベクター) ──
const SK='url(#mSk)',EYE='#26306b',LASH='#2a1f2f',HC='#3a2d44',HH='#8a7a9c';
const defs=`<defs><linearGradient id="mSk" gradientUnits="userSpaceOnUse" x1="0" y1="68" x2="0" y2="188"><stop offset="0" stop-color="#ffeadb"/><stop offset=".55" stop-color="#ffdcc8"/><stop offset="1" stop-color="#f6c3a8"/></linearGradient>
<linearGradient id="mNeck" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6ad93"/><stop offset="1" stop-color="#f6c9b0"/></linearGradient>
<linearGradient id="mHair" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#56649a"/><stop offset=".4" stop-color="#2c3158"/><stop offset="1" stop-color="#14162e"/></linearGradient>
<radialGradient id="mIris" cx=".5" cy=".7" r=".7"><stop offset="0" stop-color="#8fe0ff"/><stop offset=".4" stop-color="#3f86e8"/><stop offset="1" stop-color="#162a78"/></radialGradient>
<linearGradient id="mEw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9dcee"/><stop offset=".35" stop-color="#fff"/><stop offset="1" stop-color="#fff"/></linearGradient>
<linearGradient id="mApron" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6f5bdf"/><stop offset="1" stop-color="#3a2b92"/></linearGradient>
<linearGradient id="mShirt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#cfd4ea"/></linearGradient>
<filter id="mBlur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.2"/></filter></defs>`;
const eyeOpen=(cx,dx=0,dy=0,r=1,side=1)=>{const x=cx,iw=5.8*r,ih=7.6*r,id='mc'+Math.round(cx)+'_'+r;const W=`M${x-11} 125Q${x-7} 116.500 ${x} 115.500Q${x+8} 116 ${x+11.500} 122.500Q${x+8} 130.500 ${x} 131Q${x-7} 130.500 ${x-11} 125Z`;return `<g transform="rotate(${-side*6} ${x} 124)"><clipPath id="${id}"><path d="${W}"/></clipPath><path d="${W}" fill="url(#mEw)"/>
<g clip-path="url(#${id})"><ellipse cx="${x+dx}" cy="${124.500+dy}" rx="${iw}" ry="${ih}" fill="url(#mIris)"/><ellipse cx="${x+dx}" cy="${124+dy}" rx="${iw*.45}" ry="${ih*.5}" fill="#0a0d30"/><ellipse cx="${x+dx}" cy="${117+dy}" rx="${iw}" ry="5" fill="#0a0d30" opacity=".5"/><ellipse cx="${x+dx+2.800}" cy="${129.500+dy}" rx="3" ry="1.600" fill="#bfeaff" opacity=".8"/></g>
<ellipse cx="${x+dx-2.300}" cy="${120.300+dy}" rx="2.500" ry="2.900" fill="#fff"/><circle cx="${x+dx+2.700}" cy="${126.800+dy}" r="1.200" fill="#fff"/>
<path d="M${x-12.500} 125.500Q${x-10} 113.500 ${x} 112.800Q${x+9} 113.200 ${x+12} 121" fill="none" stroke="${LASH}" stroke-width="3.600" stroke-linecap="round"/><path d="M${x+side*10.500} 119.500Q${x+side*14.500} 118 ${x+side*17.500} 114.500Q${x+side*15.500} 120.500 ${x+side*11.500} 123Z" fill="${LASH}"/><path d="M${x-9} 132Q${x} 134 ${x+9} 131.500" fill="none" stroke="#c98f7b" stroke-width="1" opacity=".5"/><path d="M${x-10} 109.500Q${x} 106.500 ${x+10} 109.500" fill="none" stroke="#c99a86" stroke-width="1" opacity=".5"/></g>`};
const brow=(cx,t=0)=>{const s=cx<180?-1:1,ox=cx+s*11,ix=cx-s*10;return `<path d="M${ix} ${108.500+t}Q${cx+s*1} ${103.500+t/2} ${ox} ${102.500-t}Q${cx+s*2} ${106+t/2} ${ix} ${110.500+t}Z" fill="${HC}" stroke="${HC}" stroke-width="1" stroke-linejoin="round"/>`};
const patch=inner=>`<rect x="143" y="98" width="74" height="42" fill="${SK}"/>${inner}`;
const arc=(cx,up,side=1)=>`<path d="M${cx-10} ${up?127:122}Q${cx} ${up?114:134} ${cx+10} ${up?127:122}" fill="none" stroke="${LASH}" stroke-width="3.600" stroke-linecap="round"/>`;
const mouthP=inner=>`<rect x="163" y="143" width="34" height="22" fill="${SK}"/>${inner}`;
function maleG(){return defs+`<g class="chead">
 <path d="M132 130Q116 68 158 46Q184 36 210 46Q248 64 230 130Q232 146 224 156L214 124Q180 110 146 124L136 156Q130 142 132 130Z" fill="url(#mHair)"/>
 <path d="M76 262Q86 206 144 198L180 216L216 198Q274 206 284 262Z" fill="url(#mShirt)"/>
 <path d="M146 200L176 216L158 232L140 212Z" fill="#fff"/><path d="M214 200L184 216L202 232L220 212Z" fill="#fff"/><path d="M146 200L176 216L158 232" fill="none" stroke="#c5cae0" stroke-width="1.200"/><path d="M214 200L184 216L202 232" fill="none" stroke="#c5cae0" stroke-width="1.200"/>
 <path d="M150 236Q180 226 210 236L228 262H132Z" fill="url(#mApron)"/><path d="M150 236L142 200L152 199L162 232Z" fill="#4a39b0"/><path d="M210 236L218 200L208 199L198 232Z" fill="#4a39b0"/><path d="M146 246Q180 236 214 246" stroke="#ffd23d" stroke-width="2.600" fill="none"/>
 <rect x="188" y="246" width="30" height="13" rx="2" fill="#fff"/><text x="203" y="256" text-anchor="middle" font-size="8.500" font-weight="900" fill="#241d5c">${NAME.m}</text>
 <path d="M163 168H197L199 208Q180 224 161 208Z" fill="url(#mNeck)"/><path d="M163 176Q180 196 197 176L197 190Q180 206 163 190Z" fill="#d79b82" opacity=".55" filter="url(#mBlur)"/><path d="M168 192Q176 202 180 214" stroke="#e4b09b" stroke-width="1.500" fill="none" opacity=".7"/>
 <ellipse cx="139" cy="130" rx="6" ry="10" fill="${SK}"/><ellipse cx="221" cy="130" rx="6" ry="10" fill="${SK}"/><path d="M137 124Q140 130 137 136" stroke="#e0a58c" stroke-width="1.500" fill="none"/><path d="M223 124Q220 130 223 136" stroke="#e0a58c" stroke-width="1.500" fill="none"/>
 <path d="M141 112Q138 72 180 67Q222 72 219 112Q221 138 212 156Q201 180 180 191Q159 180 148 156Q139 138 141 112Z" fill="${SK}"/><path d="M219 112Q221 138 212 156Q201 180 180 191Q196 176 206 152Q214 132 212 112Z" fill="#eeb89f" opacity=".45" filter="url(#mBlur)"/>
 <path d="M177 140Q176 146 180 147.500Q183 147.500 184.500 145.500" fill="none" stroke="#d48f78" stroke-width="1.400" stroke-linecap="round"/><path d="M179.500 128L178.500 140" stroke="#fbd9c6" stroke-width="2.400" opacity=".6" stroke-linecap="round"/>
 <g class="base">${brow(158)}${brow(202)}${eyeOpen(158,0,0,1,-1)}${eyeOpen(202,0,0,1,1)}<path d="M172 156Q180 159 189 154" fill="none" stroke="#bf5a4a" stroke-width="2.400" stroke-linecap="round"/><path d="M175 158Q181 160 186 157" stroke="#f0a090" stroke-width="1.800" fill="none" opacity=".55" stroke-linecap="round"/></g>
 <g class="pt e-lookl">${patch(`${brow(158)}${brow(202)}${eyeOpen(158,-3.5,0,1,-1)}${eyeOpen(202,-3.5,0,1,1)}`)}</g>
 <g class="pt e-lookr">${patch(`${brow(158)}${brow(202)}${eyeOpen(158,3.5,0,1,-1)}${eyeOpen(202,3.5,0,1,1)}`)}</g>
 <g class="pt e-half">${patch(`${brow(158)}${brow(202)}${eyeOpen(158,0,0,1,-1)}${eyeOpen(202,0,0,1,1)}<path d="M146 110H214V123H146Z" fill="${SK}"/><path d="M147 123Q158 118 169 124M191 124Q202 118 213 123" stroke="${LASH}" stroke-width="3.800" fill="none" stroke-linecap="round"/>`)}</g>
 <g class="pt e-shut">${patch(`${brow(158)}${brow(202)}<path d="M147 124Q158 131 170 123M190 123Q202 131 213 124" stroke="${LASH}" stroke-width="3.800" fill="none" stroke-linecap="round"/>`)}</g>
 <g class="fx f-joy">${patch(`${brow(158,-1)}${brow(202,-1)}${arc(158,1,-1)}${arc(202,1,1)}`)}</g>
 <g class="fx f-wink">${patch(`${brow(158)}${brow(202,-1)}${eyeOpen(158,0,0,1,-1)}${arc(202,1,1)}`)}</g>
 <g class="fx f-wide">${patch(`${brow(158,-3)}${brow(202,-3)}${eyeOpen(158,0,0,1.1,-1)}${eyeOpen(202,0,0,1.1,1)}`)}</g>
 <g class="fx f-angry">${patch(`<path d="M146 102L170 112M214 102L190 112" stroke="${HC}" stroke-width="3.400" stroke-linecap="round"/>${eyeOpen(158,0,1,.9,-1)}${eyeOpen(202,0,1,.9,1)}`)}</g>
 <g class="fx f-shy">${patch(`${brow(158,2)}${brow(202,2)}${eyeOpen(158,-1,3.500,.92,-1)}${eyeOpen(202,-1,3.500,.92,1)}`)}</g>
 <g class="fx f-wet">${patch(`${brow(158,2)}${brow(202,2)}${eyeOpen(158,0,0,1.08,-1)}${eyeOpen(202,0,0,1.08,1)}<circle cx="156" cy="127" r="3.200" fill="#fff"/><circle cx="200" cy="127" r="3.200" fill="#fff"/><ellipse cx="158" cy="136" rx="6" ry="1.800" fill="#fff" opacity=".6"/><ellipse cx="202" cy="136" rx="6" ry="1.800" fill="#fff" opacity=".6"/>`)}</g>
 <g class="fx f-soft">${patch(`${brow(158,1)}${brow(202,1)}${eyeOpen(158,0,1.5,.95,-1)}${eyeOpen(202,0,1.5,.95,1)}<path d="M146 110H214V119H146Z" fill="${SK}"/><path d="M147 120Q158 116 169 121M191 121Q202 116 213 120" stroke="${LASH}" stroke-width="3.400" fill="none" stroke-linecap="round"/>`)}</g>
 <g class="fx mSmile">${mouthP(`<path d="M171 152Q180 163 190 151Z" fill="#a8403f"/><path d="M173 152Q180 154 188 151L187 153Q180 155.500 174 154Z" fill="#fff"/><path d="M177 158Q181 160.500 185 157" fill="#e8747a"/>`)}</g>
 <g class="fx mO">${mouthP(`<ellipse cx="180" cy="156" rx="4.500" ry="6.500" fill="#a8403f"/><ellipse cx="180" cy="159" rx="2.800" ry="2.300" fill="#e8747a"/>`)}</g>
 <g class="fx mPout">${mouthP(`<path d="M172 158Q180 150 189 158" fill="none" stroke="#bf5a4a" stroke-width="2.800" stroke-linecap="round"/>`)}</g>
 <g class="pt m1">${mouthP(`<ellipse cx="180" cy="154" rx="5" ry="3.500" fill="#a8403f"/><ellipse cx="180" cy="156" rx="2.800" ry="1.500" fill="#e8747a"/>`)}</g>
 <g class="pt m2">${mouthP(`<ellipse cx="180" cy="155" rx="6.500" ry="7" fill="#a8403f"/><path d="M175 150Q180 152 185 150" stroke="#fff" stroke-width="2.200" fill="none"/><ellipse cx="180" cy="159" rx="4" ry="2.800" fill="#e8747a"/>`)}</g>
 <path d="M152 168Q164 186 180 189Q196 186 208 168Q196 180 180 182Q164 180 152 168Z" fill="#e3a98f" opacity=".5"/><path d="M142 100Q180 120 218 100L218 112Q180 128 142 112Z" fill="#c98b78" opacity=".35" filter="url(#mBlur)"/>
 <path d="M136 132Q116 88 138 58Q160 36 190 40Q226 42 238 76Q248 104 224 134Q227 116 220 104L218 126L212 100L204 118L196 94L188 114L180 92L172 110L164 96L158 114L150 98L146 124L142 106Q138 118 136 132Z" fill="url(#mHair)"/>
 <path d="M144 112Q139 132 143 152Q148 138 149 120Z" fill="url(#mHair)"/><path d="M216 112Q221 132 217 152Q212 138 211 120Z" fill="url(#mHair)"/>
 <path d="M146 100Q142 130 143 150" stroke="#6b7bb8" stroke-width="1.600" fill="none" opacity=".55" stroke-linecap="round"/><path d="M214 100Q218 130 217 150" stroke="#6b7bb8" stroke-width="1.600" fill="none" opacity=".55" stroke-linecap="round"/>
 <path d="M150 94Q152 72 172 60M170 96Q174 72 196 58M190 96Q200 74 222 66M210 100Q228 86 232 72" fill="none" stroke="#1a1c3a" stroke-width="2" stroke-linecap="round" opacity=".7"/>
 <path d="M146 74Q172 52 214 64" fill="none" stroke="#a9b8f0" stroke-width="4" stroke-linecap="round" opacity=".5"/><path d="M154 86Q166 70 186 64" fill="none" stroke="#c7d2ff" stroke-width="2.200" stroke-linecap="round" opacity=".55"/>
 <path d="M182 50Q168 28 194 22Q190 38 206 54Z" fill="url(#mHair)"/><path d="M186 46Q186 36 194 28" stroke="#8a9ad8" stroke-width="1.800" fill="none" opacity=".6"/>
 <g class="bl b1"><ellipse cx="152" cy="141" rx="7" ry="3.800" fill="#ff9aa8" opacity=".34" filter="url(#mBlur)"/><ellipse cx="208" cy="141" rx="7" ry="3.800" fill="#ff9aa8" opacity=".34" filter="url(#mBlur)"/></g>
 <g class="bl b2"><ellipse cx="152" cy="141" rx="10" ry="5.500" fill="#ff5f8a" opacity=".55" filter="url(#mBlur)"/><ellipse cx="208" cy="141" rx="10" ry="5.500" fill="#ff5f8a" opacity=".55" filter="url(#mBlur)"/></g></g>`}
const _svg=storeSvg;storeSvg=function(){const s=_svg();if(stats.clerk!=='m')return s;const a=s.indexOf('<g class="cbreath">'),b=s.indexOf('<rect y="258"');return s.slice(0,a)+'<g class="cbreath">'+maleG()+'</g>'+s.slice(b)};
const _sb=storeBuild;storeBuild=function(){_sb();if(stats.clerk==='m'){const h=document.querySelector('#store .scene .chead');h&&h.querySelectorAll('image.fx,image.bl').forEach(e=>e.remove())}applyVoice()};
// 切り替え
function setClerk(c){stats.clerk=c;saveStats();const st=$('store');st&&st.remove();applyVoice();storeEnter()}
document.addEventListener('click',e=>{const b=e.target.closest('[data-clerk]');if(b&&b.closest('#shelves')&&b.tagName==='BUTTON'){const c=b.dataset.clerk;if(c!==(stats.clerk==='m'?'m':'f'))setClerk(c)}},true);
const _d=shopDraw;shopDraw=function(){_d();const box=$('shelves');if(!box)return;const m=stats.clerk==='m';box.insertAdjacentHTML('afterbegin',`<section id="mwho"><h4>👤 店員さんをえらぶ</h4><div class="mrow"><button type="button" class="mbtn${m?'':' go'}" data-clerk="f">${NAME.f}（女性）</button><button type="button" class="mbtn${m?' go':''}" data-clerk="m">${NAME.m}（男性）</button></div></section>`);
 // 名前の置き換え(ミオの依頼など)
 if(m){box.querySelectorAll('h4,small,b').forEach(n=>{if(n.children.length===0&&n.textContent.includes('ミオ'))n.textContent=n.textContent.replaceAll('ミオ',NAME.m)});const lp=$('lovepanel');}};
applyVoice();
})();
