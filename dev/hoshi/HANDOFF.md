# 引き継ぎメモ（ほしくず召喚録）

## 状況
- 完成物は index.html 1ファイル（約2MB、画像と音はbase64で埋め込み）。全部読み込まず、grep / Python置換で編集する
- ユーザーはiPhoneのみ（PCなし）。GitHub Pagesに自分でアップロードする。日本語で会話
- ファイルは SendUserFile の display=render で送る（プレビューをなくさない）
- 頼まれていない機能は消さない・変えない

## 現在の仕様
- 縦長の3Dパウチ（素のWebGL、失敗時は2D表示）。点線をなぞると開封音に合わせてちぎれる。下部スライドで360度回転
- 開ける前のパックと光の色は中身に関係なく青
- 1枚引き: 毎回昇格演出。点線をなぞる→開封→暗転して開いたパックが灰→R→SR→SSRと段階的に光る（各段階で登場音、SSRは放射光。Nは昇格なし）→パックが弾ける→レア度の大文字→カード
- 3/5/10連: ptで一度解放（50/150/500）。昇格演出なし
- pt: N3 R8 SR25 SSR80 UR250 XR800、実績解除50
- キャラ70種（N26 R20 SR13 SSR5 UR4 XR2）。SR・SSRは全員イラスト付き、N・Rは人影モブ、URもユーザー提供イラスト（IMG 58〜60）。URは全員女性。N「瑠紀」(Cの末尾, IMG['62'])はユーザーの手描き絵で力は常に0。キャラは全員大人。追加は必ずCの末尾
- 図鑑は全キャラ表示、未入手は？
- 排出率 N59.4 R27 SR10 SSR3 UR0.5 XR0.1、提供割合の表示あり、天井なし
- 実績21個、解除音はユーザー提供の音声。開封音・めくり音・R/SR/SSR音もユーザー提供
- 保存: localStorage の hoshi2（図鑑）と hoshi2stats（pt・実績など）

## コードの目印
C（キャラ表） R（確率） IMG（画像） RIP/FLIP/STING/DING（音） ACH（実績） COST/PT（pt）
FXS（開封演出） / build / charge（昇格）/ showRank / next / burst、「// 3Dパウチ」以降がWebGL

- 効果音（ユーザー提供、SE）: kira（きらーん）=SR以上入りの開封でパックを破き始めた瞬間（開封音と同時、音量1.8倍）だけ。SSR入りは0.5秒あけて2回（関数 kira）（枚数問わず、他では流さない）。papa（パパッ）=もう1パックボタン。pa（パッ）=1枚引きでNの大文字が出た時（低いドンという合成音はNでは鳴らさない）

- 開封演出: ちぎる（無料）/ 爆発・斬り裂き・銃撃・宇宙崩壊・次元ゲート（各100ptで一度解放、切替自由）。stats.fx / stats.fxOwn。コードは FXS・FXRUN。音はユーザー提供: 斬り裂き=sword×3 / 爆発=blast / 銃撃=shot（1発ごと、計4発）。次元ゲート=gate / 宇宙崩壊=collapse（長い元音声の冒頭4.5秒を切り出し、最後はフェードアウト）、開封後の流れ（昇格など）は共通

- 開封開始から結果画面まで、パック（とカード）を画面中央に固定しスクロール不可（lockView / centerShow / unlockView）

- 画面上部にタブ（ガチャ / 図鑑 / 実績 / 提供割合）。setTab と data-view

- UR専用音: 登場音は STING.UR（ユーザー提供）。UR入りは破き始めにキラーンの代わりに shakin を1回

- 「ちぎる」で点線をなぞると指の位置までちぎれる（fing / finishTear / ripFollow）。開封音は指の進みに合わせて小分けに再生。途中で離すと続きから。ボタンは自動開封。他の演出はなぞると自動再生

- 指でちぎる場合は v>=.9 で待ち時間なしに開く。「ちぎる」のちぎれた直後の音は SE.open（ユーザー提供、合成のドンから差し替え）

- お楽しみ要素（「ちぎる」の時だけ、ヒント表示なし）: 点線付近を右へ=通常。上ギザギザ/点線付近から下へ（途中でそれても）=指の通りに縦に裂ける。袋の本体(y95〜200)を切る=ハサミ登場、出たカードも真っ二つ（見た目だけ、所持・ptは通常通り）。下半分(y>200)は切れず回転。コードは startFree / finishFree / pieces / sliceCard
- URのカードは専用の登場（urEntrance: 暗転→影が3回点滅→公開。点滅は1秒3回未満を保つ）

- XR: 確定音なし。昇格・大文字はNのふり（disguise）→カード表示で偽のNカード→ひび3段階→画面が割れて公開（xrEntrance、割れる音は合成）。絵はユーザー提供（IMG['61']）
- URの点滅音は昇格の登場音（R→SR→SSR）

- 結果画面の「もう1パック」は #msgbar 内で文字の隣、sticky。左上に「𝕏で共有」（#share / shareLink、URLは github.io の時だけ付ける）

- 演出スキップ（stats.skip、#skip、burstで結果画面へ直行）
- きせかえタブ: LOOKS（背景150pt / パックの色150pt / 形200pt、各1つ目は無料）。stats.look / lookOwn。色は dye()、形はシェーダーの shape（色と形は3D表示のみ。2D代替表示は丸型だけ対応）

- 入れもの「カプセル」(LOOKS.box, 300pt): capsule フラグ、seam()/zone()、3Dは dome() とシェーダー capsuleColor()。カプセルではお楽しみの自由切りは無効


- 色: 2色グラデーション3種(200pt)と虹(300pt)。skinBodyが配列ならグラデーション
- カプセルの宇宙表現: paintSky()の星空テクスチャ、渦巻く銀河(part3)、星の輪(orbit, part4)

- ガチャガチャ: カプセル時は showMachine()→ハンドル(#mgrip)を回すかタップ→dispense()でカプセルが出る。演出スキップON時は出さない

- 音: SE.gacha（ガチャガチャを回す〜落ちる、ユーザー提供）、SE.capopen（カプセル開封、ユーザー提供）。カプセル用の合成音は削除済み

- SE.capout: ガチャからカプセルが出てくる音（ユーザー提供）

- XR: SE.crack（ひび3段階、ユーザー提供）、SE.shatter（ユーザー提供の動画の0.18〜1.9秒の音声）。合成音は削除

- iPhoneで開封時に画面が広がる不具合の対策: body は横を clip（520px以下）、.bit/.ring は documentElement に追加。大きい演出要素を足す時は scripts の方法で innerWidth が広がらないか確認

- バトルタブ: コマンド式ターン制。NPCS(4人, ai:0〜3)、bMenu/bDeck/bStart/bOpen(全画面#bfull)/bCommand/bTurn/bAct/bFaint/bEnd。3対3、属性EL(elemOf)、技movesOf、道具ITEMS、必殺ゲージ。演出 moveFx/hitFx。テストは BQ=0 で高速化。戦績は stats.battle。カードは消費しない（旧3すくみ3ラウンド制は廃止）


- バトル画面は本物の3D(WebGL, init3d/draw3d)。キャラは立て看板(model3d/boardTex。両面に絵、絵のないN/Rとトレーナーは描いたカード)。部品で組んだ人形はユーザーに不評で廃止。ドラッグで回転。技は strike()

## 未確認
- 実機での音量や操作感

- バトルの宇宙: bakeSpace() が天の川・星雲・星を立方体テクスチャに一度だけ焼く。惑星/輪/小惑星はシェーダー kind 1〜4、光の粒は spark()(kind5)。四角い星や破片はユーザーに不評なので使わない

- バトルの操作音: SE.bsel(選ぶ=カーソル移動1) / SE.bok(決定=決定ボタンを押す13)。決定音は編成画面の「勝負！」だけ(ユーザー指定)。他のボタンは選ぶ音

- 音はユーザー提供/元からある音声ファイルだけ。tone()/noise() などの合成音は使わない（ユーザー指定）。master() は音声の低音強調・残響・音割れ防止のみ

- 当たりの音(ユーザー提供動画の音): SE.kira(確定キラーン)を差し替え / SE.ssrhit=SSRが当たった時(ssrHit: キューインで空間が凹む→1.07秒の銃声でボヨンと戻る→揺れ) / SE.srhit=SRが当たった時。昇格途中の通過やUR演出内は元の登場音

- 隠し要素: 開封前のパック/カプセルを指で回して8回真後ろを向かせると星形に(左右に振るだけでは数えない。frame内 backs/armed/starAt、頂点シェーダー starR)。次のパックで戻る。3D表示のみ

- 星形は専用の絵柄 paintStar()（切り取り線 y=150=STAR_Y、seam()/zone() が追従）。見つけると stats.lookOwn['shape:star'] が付き、きせかえの形に「ほしがた（隠し）」が出る（未発見の間は非表示、ptでは買えない）

- 開封前のパック/カプセルを回すと SE.swish（ユーザー提供 Motion-Swish07-1 の1種類だけ・音量一定。複数を順に鳴らすのは不評）。約半回転ごと

- Twitter友達カード(Cの末尾): くどしん(SSR, IMG['63'], 558フォロワー) / まるげりーた(UR, 5000フォロワー, アイコンは本人の許可待ちで未設定=IMG['64']を足せば表示される)。力=追加時のフォロワー数から固定: 〜100人×0.5、101〜500×0.08、501〜2000×0.01、2001〜×0.001、上限110
- くどしんの画像は既存の人気作品のキャラに似ているため、公開前に権利の確認が必要
- ちびしん(R, IMG['65'], 144フォロワー)を追加。友達の情報はFRIEND（キー=IMG番号、followers / x=Xのユーザー名）。くどしん・ちびしんはx=kudsin_1919
- 図鑑と開封結果でカードを押すと詳細(showDetail, #detail)が出る。バトルのカードは選択操作のまま

- 瑠紀のXリンク x=ruki0750（フォロワーは反映しない・力0のまま）
- バトルの力は所持枚数に関係なく固定。合成(merge/mergeBox、図鑑・開封結果の詳細画面)でのみ+2/回、最大★5。1回で使う重複枚数 NEED: N8 R6 SR4 SSR3 UR2 XR1。力0は合成不可。レベルは localStorage hoshi2 の lv に保存。実績dupは合成で使った分も数える

- 合成は確率: RATE=[90,75,60,45,30]%（今の★で決まる）。失敗は★維持・カードは消費。成功音 SE.lvup（ユーザー提供ラッパのファンファーレ）。失敗は無音。使った枚数は hoshi2 の used
- バトルのカットイン cutin()/cutRow(): 開始時(VS)、攻撃が決まる時、引き分け(両者)。必殺は金色で長め。音は追加していない

- 合成の溜め音: kyuiin() = SE.ssrhitの先頭約1.02秒（銃声の手前まで）。溜めは1秒
- 一括合成: 図鑑の#bulk → bulkOpen()で確認 → bulkRun()が全対象を重複切れ/★最大まで合成 → 結果一覧。確認なしでは実行しない

- カード詳細は立体カード card3d()/spin3d()（CSS 3D）。ドラッグで回転（上下の傾きは±40°）、はじくと惰性、タップで裏返し。触るまではゆっくり揺れる

- 起動中は#bootの目隠し（読み込み中／起動エラー内容／読み込み中断を表示）。初期化の最後の行で削除する
- 友達追加: kaeru 既に(R,214,IMG66) / まさみ(SR,815,IMG67) / プチ(SR,689,IMG68)。正方形の絵はSQUAREに番号を入れる
- 友達カードのレア度はフォロワー数で自動決定(followerRank): N 0〜99 / R 100〜499 / SR 500〜999 / SSR 1000〜1999 / UR 2000〜4999 / XR 5000〜。瑠紀はフォロワー反映なしでNのまま
- まるげりーた: followers 5084、x=maruger1_ta（力100・XRのまま）。アイコンは許可待ち
- 友達カード(FRIENDにあるもの)の合成成功率は通常の1/5: 18/15/12/9/6%（rateOf。キラ持ちはさらに倍率）
- 設定タブ(#settings): 音楽/効果音の音量(stats.set)、曲選択(both/0/1/off)、使用楽曲の表示。効果音の音量はmaster()末尾のsfxG
- 音楽: SHUNTAさんの3曲(Lucid/CAPTIVATE/Adorable、OpenTracks)。128kbpsにしてXOR変換した proj/music/t1〜t3.txt（XOR後にbase64）（unlockTrackで戻す）。index.htmlと一緒にmusicフォルダが必要、file://では鳴らない
- OpenTracksの条件: ゲームBGMは無料・クレジット任意。取り出しにくくする工夫か、抽出禁止のルール表示（設定タブに両方入れてある）。違反を見つけたら対応する
- NCSの2曲はゲーム利用にライセンスが必要なので外した
- まるげりーたのアイコン: 本人の使用許可が下りたので IMG['64'] を設定（以前の「許可待ち」は解消）
- こーチン(UR, 2871, x=kou______1012, IMG['69']は未設定=人影。画像が来たら追加しSQUAREも確認)。まさみのリンクは x=asami_mikel に変更済み
- らて(SR, 894, x=fuya_245)。IMG['70']は未設定=人影。送られたアイコンは市販アニメの場面画像だったので埋め込んでいない（本人のオリジナル画像が来たら設定し、SQUAREも確認）

## 3D開封演出（fx3d）
- 自作WebGLの全画面レイヤー `#fx3`（`fx3d()` エンジン）。`stand()` で今のパックを写して立体の破片にし、`handBack()` で本物へ戻す（`blown=true` の間は3Dパックの上側を描かない）。
- 演出: ちぎる(`open3d`) / 爆発 / 斬り裂き / 銃撃 / 宇宙崩壊 / 次元ゲート / 流星直撃(`meteor`・新規100pt) 。裂き・ハサミは `cut3d`、全演出の締めは `finale3d`。
- `ring()` `bits()` も3D表示の端末では立体の輪と紙吹雪になる。WebGLが使えない端末は旧2D演出（流星は爆発で代用）。
- 効果音は既存の提供音源だけ（流星は collapse + blast + shatter）。

## パウチの3D強化
- 形: ふくらみ27、圧着部のジワ(gather)、背中の貼り合わせ(fin)、脇のくびれ。
- 質感(FS): アルミ箔のしわ(起動時に焼いた法線画像 nmap=TEXTURE1)、圧着部の溝、印刷の盛り上がり、照明の映り込み env()、虹色、丸いラメ、傾けるとずれる奥の星、ちぎれ口の銀色、裏側の銀箔。
- 足元の光の台座(part 5、待機中のみ)。.three #pack は下余白52px。
- 音楽の基本音量を半分に（musicG = 音量/100*.35）。
- 友達追加: あ行(UR,2000,IMG71,リンクなし) / 殺戮兵器オタマンジャクシ(SR,988,IMG72) / ロ口ロ口ロ(SSR,1146,絵なし)。らて・ロ口ロ口ロは市販アニメの画面だったので埋め込んでいない（本人のオリジナル絵が来たら IMG70/73）
- ロ口ロ口ロの絵(IMG73): 本人提供の手描きファンアート(ずんだもん)。公式ガイドライン上、非商用は申請不要だが描いた人の許可が必要。商用化する場合は要確認
- 友達追加: 青色インク(UR,3536,IMG74未設定=シルエット。提供画像は市販系イラストの加工に見えたので埋め込んでいない)
- らての絵(IMG70): 本人提供の猫の写真に決定
- 友達追加: ねふりむ(SR,740,IMG75未設定=シルエット。提供画像は市販作品の絵に見えたので埋め込んでいない)
- 青色インクの絵(IMG74): 本人提供の自転車の写真に決定

- カード詳細の「画像付きで𝕏に共有」: cardPicture()で1080x1350のPNGを作り、navigator.share(files)。非対応なら#spanelで画像保存+投稿画面

- カードの質感: CSS「カードの質感」節（金属枠・箔・粒）。#bigは tiltBig() で傾く。登場は cardCharge()/cardFx()（SR以上は立体の魔法陣と輪、occlude()でカードの奥を隠す）。結果一覧は dealResults()

- 図鑑: WebGLの3Dカードラック(rackFill/rackInit/rackDraw、#rackgl)。ランクごとに段を分け1段5枚。上下で奥へ、左右で回転、タップで引き抜いて詳細。WebGL不可なら一覧。「一覧で見る」で従来のグリッド(stats.bookView)。開封結果は sortedGot() で最高ランク順
- ねふりむ(IMG['75']): 本人写真(ユーザーが許可取得済みと確認)
- まん(IMG['76']): XR 力102、フォロワー6918、x:tenseia1cr
- ほろ(IMG['77']): SR 力84、フォロワー680、x:hrlool
- まんのアイコンをオレンジ背景のイラストに差し替え
- ドラトピ(IMG['78']なし→シルエット): SSR 力87、フォロワー1000、x:doratopi_mix。アイコン待ち（市販作品キャラの絵は不採用）
- ドラトピのアイコンを追加（ブルーアーカイブの二次創作。https://bluearchive.jp/fankit/guidelines 非営利・日本国内が条件。2027年1月の運営移管で新ガイドラインになる予定なので要再確認）

## オンライン（Firebase Realtime Database, プロジェクト hoshikuzu-bf29e, Spark無料）
- SDKは使わず REST + EventSource（FB, netToken/netReq/netWatch）。匿名ログイン
- ルールは database.rules.json（コンソールの Realtime Database → ルール に貼って公開）。データ形式を変える時はルールも直す
- rank/{uid}（ニックネーム登録した人だけ）、rooms/{6桁}（host, guest, seed, m/t{n}|r{n}/{h|g}, quit）
- 対戦は両端末で同じ乱数(seeded)と同じ順(bt.canon)で計算する。勝敗に関わる乱数は brnd() を使う（Math.randomは演出だけ）。技や数値を変えたら NETV を上げる
- カード/ptは端末保存なので改ざんは防げない（友達向け）。実際のFirebaseとの通信は開発環境から未確認（模擬サーバーで確認）
- ランダム対戦(netRandom/qStep/qClaim/qJoin, QCFG): queue/{uid}={name,rate,power,icon,t,match?:{by,code}}。match は作成のみ(ルールの.validate)。申込側は自分の match を先に埋め(予約)→部屋作成→相手の match。uidが大きい側が申し込む。
  RESTなので onDisconnect は無し: pagehide/裏に回った時に keepalive DELETE、20秒ごとに t 更新、60秒超は無効(ルールでも拒否)、75秒超は誰でも削除可。2分で打ち切り。database.rules.json の queue をコンソールに公開する必要あり
- 音: 裏に回して戻った後の無音対策 audioWake/audioRebuild（iOSは次のタップでAudioContextを作り直し、曲は続きから）。常駐のノードを新しく作る場合は作り直しに追加すること
- 設定「シンプルテクスチャモード」(stats.set.lite, html.lite, isLite()/DPR()): 解像度1倍(3Dパックは.75)、3Dパック/バトルは約30fps、宇宙背景・惑星なし、粒を削減、カードは単色、図鑑は一覧が基本(stats.liteBook)。新しい重い演出はこのモードでも減らすこと
- 設定タブに要望箱(#wishbox, マシュマロへの外部リンク。URLはユーザー指定)
- キャラ追加: lomx (index/img '79', UR97, フォロワー2029, x ___lomx, アイコンはユーザー提供画像)
- バトル演出強化: vsIntro/summonFx/chargeFx/impactFx/koFx/bword/camSwing。効果音の差し込み口 bse(名前): SE にユーザー提供の音を同名で入れれば鳴る(vs summon charge cutin super weak crit guard miss heal up down ko win lose hit_属性)。合成音は使わない。乱数は Math.random のみ(brnd を使うとオンラインがずれる)
- Android対策: WebGLコンテキスト喪失時は白い箱を残さない。3Dパックは startPouch() を作り直し(最大3回, el0のリスナーは AbortController)、バトルは A.lost3d で再構築、図鑑ラックは喪失中は一覧表示
- バトル効果音(ユーザー提供)を SE に追加: win lose cutin crit weak miss heal up down hit_light hit_fire hit_dark(末尾無音カットと音量調整のみ)。未提供: vs summon charge super ko guard hit_water hit_wood
- hit_water(ユーザーの波の音を2秒に切り出し) hit_wood(草木の音を2秒に切り出し、音量上げ)を追加。未提供: vs summon charge super ko guard
- 残りの効果音 ko guard super summon charge(発射前の0.97秒だけ) vs を追加。差し込み口はすべて埋まった
- ptショップ(#shopbtn, shopOpen): 確定パック(queue先頭に割り込み)/合成お守り(stats.charm, 単発合成のみ消費)/道具の持ち込み(stats.bag, NPC戦のみ)/一括覚醒・一括交換。完凸後は覚醒 aw(hoshi2に保存, 最大10, 力+1)か余りをpt交換。カード詳細から持っているカードをpt購入。オンラインは NETV b2 (力の上限にAWMAX)
- サイトのアイコン(自作の星と輪)を head に data URI で埋め込み(favicon 32/192, apple-touch-icon 180)
- 今後はアップデートのたびに、公式X用のツイート文(日本語・140字目安)を返信に添える(ユーザー指定)
- ツイート文には①②などの番号を付けない(ユーザー指定)
- 道具の持ち込み+をオンラインにも反映(ユーザー選択)。データ形式変更: rooms/{code}/host と guest に bag:{potion,power,revive} を追加(ルール変更不要)。NETV b3
- 着せ替え追加: bg+20, skin+, 新カテゴリ acc(ボタン色)/title/float(舞うもの)/tap。LOOKS item[5]=必要実績数。実績を大幅追加(addAch/tiers, ACH_CAT, 回数は stats.cnt と count())
- ptスロット追加: ptショップ横の#slotbtn→slotOpen()。配当 SLOT_PAY（還元約94%、画面に確率を表示）。結果はレバー時に確定・保存。効果音は手持ちのみ。回数は stats.cnt.slot/slot777/slotbest、実績カテゴリ「スロット」
- スロットを3Dに作り直し: 絵柄はレア度ごとのカード1枚(slotLine, 持っているカード優先・入れ替えボタン)。CSS 3D（筐体.cabはドラッグで回転、12面ドラム、レバー、当たりでカードとコイン）。配当と確率は同じ。cnt.slot777はXR3枚揃いの回数
- スロットを目押し式に変更: 抽選なし。SLOT_SPEED=150度/秒、押下(pointerdown)の瞬間に最寄りの面へ停止。当たりは slotHit(真ん中3つ)。倍率 XR20/UR15/SSR8/SR6/R4/N3/R2つ1。上手い人はptが増える仕様（上限なし）
- スロットの音（ユーザー提供）: SE.slotspin=回転中ループ(slotSpinSound, loop .1-2.139184s) / SE.slotstop=リール停止。元ファイル se_slot/
- 友達カード追加: 猫花 index79 img'80' UR 力98 followers3344 x:nekohana_0427
- NPC戦大型アップデート: NPCS2(6人)/BOSSES(4体, 第2形態bPhase, 固有技sig)/DIFFS(stats.diff)/bTalk/bThink刷新(ai 0-4)。ストーリー CHAPTERS 5章20ステージ(stats.story)、勝ち抜きタワー(stats.tower={best,run})。npcの拡張フック: foes/begin/back/setup/isFirst/onEnd/lines/color/boss。オンラインのデータ形式は変更なし
- 友達カード追加: ネストロネーゼ index80 img'81' SR 力86 followers901 x:kotonemeigen
- 修正: スロットCSSの .win / .th が全体に当たって、NPCボタン・勝敗画面・小さい絵が崩れていた → .rwin / .spay .th に限定。新しいCSSは必ず親クラスで限定する
- ストーリー改訂: キャラは描きカード(CAST, face)。bScene(title,[[カード番号|'me'|'narr',台詞,'dark'?]],done,color)。
- ガチャ大型アップデート: PACKS(stats.pack, stats.pq), 天井 stats.pity(80/300), キラ stats.kira, スタンプ stats.stamp/stars, 毎日 stats.daily/login, レベル stats.lvPaid, セット stats.sets, 予告 omen(), 画面 hubOpen()。確定チケットは giveTicket→stats.gifts→giftFlush

## シークレット
- ゆーでぃ(SECRET, 力110, index81 img'82'は未設定=人影)。Cの末尾。確率 SECRET_RATE=1e-7(0.00001%、全パック・確定パックでもカード1枚ごと)
- RANKSに入れない別枠(R.SECRETは列挙されない)。順位の比較は rankIdx() を使う。手に入れるまで図鑑・提供割合・図鑑の総数に出ない。コンプリート実績の対象外。ptで購入・星のしるし交換は不可
- 登場(ユーザー指定): 開封中は普通のNカードのふり(secretFake)→結果画面で ゆーでぃのカードが奥から飛んできて蹴り飛ばし(ドカッ！！)、その場に鎮座(👑と光 .enthroned)。secretResult()。蹴るまでpt表示・図鑑更新を伏せ、.kickblockで操作を止める。演出スキップON時は出さない。音は swish/shatter/UR。pt 3000

- くどしん（擬人）追加: index82 img'83' LR(FRIEND.rankで上書き) 力120(全カード最強。フォロワー式を使わないユーザー指定。これより強いカードを足さない) followers4470 x:kudsin_1919。絵はユーザー提供(640x1136を上176px切って480x720)。妖怪ウォッチのジバニャンの擬人化イラストに見える→描いた人の許可と権利(レベルファイブ。二次創作ガイドラインは未確認)の確認を案内済み。C全体は83種(通常82＋シークレット1)

## LRランク
- XRの上。0.05%(Nを59.4→59.35%に。一度0.1%にしたが「違う」と言われ戻した。ユーザーが言いたかったのは力の計算倍率)。通常のRANKSに含む(天井・プレミアムも対象)。昇格はR→SR→SSR→UR→LR(XRは通らない)、登場はURと同じ演出で金色、音もUR用。pt1500/交換900/購入40000/星のしるし5000。LR専用の実績とスロットの絵柄は無し

- 友達追加: びくり index83 img'84'(ユーザー提供の絵。2:3に余白調整、SQUAREにも追加) R 力78 followers448 x:gontu_no。C全体は84種(通常83＋シークレット1)

- 修正: 開封中の連打で結果一覧のカード詳細が開く不具合 → newGuard(結果表示から0.7秒、連打中は0.45秒ずつ延長。図鑑は対象外)

- くどしん（擬人）の絵(IMG83)をユーザー提供のアップの絵に差し替え
- 友達追加: なるとダンス index84 img'85' LR(FRIEND.rank) 力102(友達の通常式。擬人の120を超えない) followers7060 x:naruto_dance。絵はユーザー提供(いらすとや風の人物＋なるとの合成、SQUARE)。C全体は85種(通常84＋シークレット1)
- ゆーでぃの絵として性的な描写のあるイラストが送られたが不採用(人影のまま)

- カットインの顔位置: FOCUS(画像番号→顔の高さ%)と posAttr()。新しい絵で顔が中央でない時はFOCUSに足す

## LR専用3D演出
- showRankLR()(厚みのある立体文字+ジャイロ+結晶)、lrEntrance()(金の渦→3回の脈打ち→爆発→card3dが回りながら登場→立体の王冠。指で回せる)。WebGL不可・ハサミ時はUR演出を流用。音は gate/R/SR/SSR/blast/UR
- ユーザー要望「演出をもっとかっこよく、全部3D立体を目指して」: まずLRに実施。他の演出の立体化は今後の候補

- ユーザー評「3Dキモい、カクカクさせず現実寄りに」→ LR演出を作り直し: fx3dに金属質感(kind9)と高精細メッシュ(crownOut/In/Rim, hoop, wire, gem)。角ばった石(rock)・太い単色の輪・四角い紙吹雪は使わない。動きはゆっくり滑らかに

- ユーザー指定(開封演出): 昇格の輪っかと集中線はダサいので廃止。開けたら宇宙に放り出されてふわふわ浮いて昇格→結果。SPACE(専用WebGL: 星雲・星・惑星)、body.inspace中は ring/x.wave/gyro/魔法陣を出さない、.rays は非表示
- ユーザー訂正(最新・参考動画あり): 「にゅるっと」は伸び縮みではなく、大きな地球の前を物がゆっくり回転しながら横切る無重力の動き。charge()で立体パック(x.stand)を左から漂入→漂いながら昇格→右へ流れて退出→結果カードをそのまま表示(asIs)。背景はSPACEの地球シェーダー。参考動画は他社ゲーム映像なのでキャラ・素材は使わない。LR/XR専用演出とシークレット蹴り飛ばしは残す。自動クローズなし、指で端まで切る操作は残す

- ユーザー指定: 開封前の流れ星の予告は廃止(激アツ！カットインのみ残す)。レアで地球が動くのは気持ち悪い→地球は完全に静止、inSpace中は画面shakeしない。開けた瞬間の輪も廃止

- ユーザー要望: 開封の背景を選べる(きせかえ「開封の背景」無料 LOOKS.space: earth/galaxy/blackhole/star/random)。背景ごとに退出演出が違う: 地球=右上へ流れる、銀河=中心へ遠ざかりカードが中心から、BH=引き寄せ→渦で吸い込まれ→カードが吐き出される、恒星=フレアで吹き飛ぶ。中身は任された。選ぶとpreviewSpace

- ユーザー要望: 30連を追加(解放1500pt・仮の値。有料パックは単価×30)

- ユーザー指定: キラ=元の確率の1/3、キラキラ=元の確率の1/7(条件付き確率と解釈。KIRA={n:[1/3,1/7],p:[1/2,1/5]}、プレミアム値は仮)。stats.kira(キラ以上)/stats.kira2(キラキラ)、kiraAt=0/1/2、kiraSkin()。初回ボーナス100ptはそのまま(確率が上がりptが増える点はユーザーに確認中)

- ユーザー指定: 図鑑をふつう/キラ/キラキラの別々の場所に(タブ #booktabs ＋ 一覧の左右スライド)。stats.bookKind、kindCount()。キラ/キラキラは一覧表示のみ(3Dラックはふつうだけ)

- ユーザー指定(最新): カードラック(WebGL, rack*)は撤廃・削除済み。図鑑は3D展示室(gal*, #galwrap): 厚みのあるカードのカルーセル+床の映り込み、3ページ共通。stats.bookGridで一覧表示に切替。以前のラック・「キラは一覧のみ」の記述は古い

- ユーザー指定: 提供割合にキラ/キラキラの確率表。キラ・キラキラの合成成功率は下げる(KIRA_HARD=[1,.7,.5]は仮の値。持っている最高段階で適用)

- 友達カードの合成は一度1/20にしたが、ユーザー指定で1/5に戻した(FRIEND_HARD=5)

- ユーザー指定: 道具の持ち込みは消費式。POUCH=[キー,名前,単価(100/150/300=仮),1戦の追加上限3/2/1]、stats.bag=手持ち、bagUse()は無料分を先に使う。旧永久分はpt全額返却(stats.bagV2)。オンラインの通信形式・Firebaseルールは変更なし

- ユーザー指定: バトルは5体対5体(const TEAM)。必要カード5種類、NETV='b5-'+C.length(Firebaseルール変更なし)。3体で挑戦中のタワーはtowerGrow()で2枚自動追加。ランキング戦力と戦力称号は上位3枚のまま

- ユーザー指定「ポケモンと同じ数」→6対6(TEAM=6, NETV='b6-')。直前の5対5を置き換え

- ユーザー指定: 瑠紀(N)を所持1万枚(RUKI_NEED)でLR昇格(stats.ruki)。LR版はC末尾(index85,力102=仮)。排出は inPool/poolOf で片方だけ。図鑑は未昇格だと「？」。LR版は種類数系の実績・セットに数えない。昇格で枚数は消費しない。一括交換は未昇格の瑠紀を除外

- ログイン実装済み: ID+パスワード(id@id.hoshikuzu.example.com)とGoogle(GCID)+クラウドセーブ saves/$uid={v,t,d}。Firebase設定とルール公開はユーザー(Muse)が完了と報告。匿名アカウントは引き継ぎ(link)。競合時は #cloudask で選択、上書き前の控えは localStorage hoshi_backup。実サーバーでは未確認(模擬サーバーのみ)

- 友達カード7枚追加(C末尾): 麦茶86 UR100/居眠りができる夢87 SSR91/色々p88 UR98/暴君ディオニス89 SSR88(画像なし=人影。送られた画像が商用アニメの画面のため)/モナリゾート90 UR98/ひヨ91 SR83/びんだ〜92 SR84。レア度はフォロワー数から自動

- 友達カード追加: ゆっすぃ(index93, IMG['93'], SR87, 953フォロワー, x=yusswidayo)

- ユーザー指定: 公式ツイート文は毎回、一番最初に【アップデート！】を付ける

- 友達カード追加: はげちゃびん(index94, XR103, 7558, x=ha9___tt0。画像が公式キャラ絵でないかはユーザー確認待ち)、ぷくぷく(index95, R55, 167, x=pukupukutakox)

- ユーザー指定: シークレット(ゆーでぃ)の確率を0.001%(SECRET_RATE=1e-5)に変更。アイコンはXプロフィール画面の写真から切り抜いてIMG['82'](低解像度。元画像待ち、公式作品の絵でないかも確認待ち)

- 不具合修正: ログイン追加時の関数名 snapshot() が開封用 snapshot() を上書きし、開封が固まっていた→クラウド側を cloudData() に改名。burst() は失敗しても結果画面へ進む。今後、関数を足したら同名の重複を確認し、開封テストも流す

- キラ/キラキラの見た目を刷新(kiraSkin: .kt1=金の地と枠, .kt2=虹の放射の地と虹枠, 斜め帯の札, 曲線の4点星)。.kshine/.rkira は廃止

- 友達カード追加: ミーアキャット(index96, N, 力94=フォロワー等倍はユーザー指定, 94, x=nemiina_majide)

- 修正: ハサミで切った時にキラの地が元の枠に残る(sliceCard/kiraSkinがhalfに対応)。開封中のカードは今回引いた段階の見た目\n- 設定に「開封の速さ」(spd 0/1/2=1/2/4倍)と「自動でめくる」(turn)。開封中だけ performance.now/rAF/setTimeout/animate を倍速化(SPACEは realNow/realRAF)\n\n- めくりを高速化: 倍率1/3/8、N/R/SRの登場アニメと待ちを短縮、開封中はどこをタップしても次へ、次の絵を先読み。自動めくりが前回の#bigに反応してカードが飛ぶ不具合を修正\n\n- 公開URLが https://lomxgame.github.io/monster-card/ に変更(昔: https://hoshikuzu-games.github.io/monster-card/)。昔のURLに置く引っ越しページが #move= でセーブを渡し、head内のスクリプトが取り込む(referrer確認)\n\n- コスト制: cost(i)は元の力から1〜10(COST_STEP)、上限COST_MAX=40(安い6枚が超える人はその合計)。味方の編成のみ制限(NPCは制限なし)。bestTeamでおまかせ。進行中のタワーは対象外。NETV='b6c-'\n\n- 友達カード追加: いっぴの(index97, SSR89, 1200, リンクなし, 送られた写真)、たろーくん(index98, R63, 262, x=kpxjr6enva36058, 画像なし=人影。送られた画像が市販ゲームの公式絵の合成のため)

- UI刷新: </body>直前の <style id=ui2>(全て html.ui2 内)。タブは下部固定バー(z-index7, .bstickはその上, 戦闘中と宇宙表示中は非表示)。固定の要素を下に置く時はバーの高さ(約70px)を考慮\n\n- GUI刷新: <style id=gui2> と #hud(h1の直後、Lv/経験値/pt/図鑑を表示、#ptlineは非表示)。バトル操作盤・ガチャ画面・実績・提供割合の見た目\n\n- バトルGUI刷新: <style id=bgui>(html.ui2 #bfull内, 黒鉄+金)。HP札に顔(.face)と遅れて減る<var>。コマンドは自作SVGアイコン\n- チュートリアル: #tut(4ページ)。初回(所持0かつlocalStorage hoshi_tutなし)に表示、設定の「あそびかた」から再表示\n\n- 修正(再発): 演出スキップONでカプセルをタップすると同じタップで結果のカード詳細が開く。重い端末では描画に0.7秒以上かかり旧newGuardが切れていた → guardNewは画面に出てから数え、#newのpointerdownのtimeStampで判定(newReady/newDown)

- 修正: 図鑑一覧のカードがひしゃげる → #bookのperspectiveをやめ各カードのtransformにperspective(900px)
- 合成はふつう/キラ/キラキラ別々: varN(i,k)=枚数, vlv(i,k)=★(ふつうはlv, キラ側はstats.klv[i]=[k1,k2]), 力はtopLv。覚醒はふつう側のみ。詳細に.mtabs、一括合成は開いている図鑑の種類だけ。オンラインの形式は変更なし
- たろーくんの画像=ユーザー提供の手描き

- 完凸は★10(LVMAX=10, RATE=[90,75,60,45,30,25,20,15,12,10])。覚醒◆10の上に神化✦5(stats.god, GODCOST=NEED×3, 力+2ずつ)。NETV='b6d-'

- 覚醒と神化は確率制: AWRATE=[80,70,60,50,45,40,35,30,25,20], GODRATE=[40,30,20,15,10]。失敗はカード消費のみ(段階は下がらない)。友達/キラの補正やお守りは掛からない

- 凸演出と凸画面・図鑑の見た目(ZZZの方向性、素材は自作): zfilm(10コマで絵が現れる)/zpanel/zshow(#zfx全画面)。CSSは<style id=zui>(html.ui2)

- 修正: 図鑑一覧でiPhoneが落ちる(メモリ不足) → <style id=bookmem>: #book .cに立体/影/アニメを付けない+content-visibility、画像lazy、一覧中は展示室のカードを作らない。#bookに常時アニメや3D変形を足さないこと

- 図鑑一覧は仮想表示: bookFill/bookCard, #book>.vcell を IntersectionObserver で出し入れ(1回目の軽量化後もキラ切替でiPhoneが落ちたため)。一覧のキラは<style id=bookvirt>の軽い描き方

- ユーザーの希望(お試し): 一覧の見た目(立体・影・キラの動き)は元に戻し、落ちない工夫は仮想表示(rootMargin 150px)・長い一覧を丸ごと動かさない・一覧中は展示室を作らない だけ。また落ちたら pre_restore の軽い描き方(bookmem/bookvirt)に戻す

- ptショップはタブ「ショップ」= ほしくずマート(<script id=store-js>, <style id=storecss>)。店員ミオ(大人。ゲーム寄りの美女・ナチュラルメイク=ユーザー指定。自作描画のWebPをMIOに埋め込み、まばたき/視線/口は差分画像)。新しい使い道: 大合成お守り/覚醒お守り/キラ確率アップ券(1.4倍)/レジ横くじ/キラ加工/差し入れ(仲良し度 stats.fav)。値段と確率は仮

- ミオの声はユーザーが人に読んでもらう予定(依頼した8+2セリフ: いらっしゃいませ！/こんばんは。いらっしゃいませ。/ありがとうございます！/またのご利用をお待ちしています！/はい、なんでしょう？/そんなに見られると照れます。/えっ、いいんですか？ うれしいです！/来てくれるのを待ってました。/ポイントが少し足りないみたいです。/おめでとうございます！)。音声が届いたら say() で再生する(読み手の許可を確認)

- FPS「STAR SHOOTER」(<script id=fps-js>/<style id=fpscss>、バトルタブ上部のバナーから)。CPU対戦3対3(先に12キル/3分)。カードキャラ=脚つきカード。銃ガチャ(150/1350pt, N45/R32/SR16/SSR5.5/UR1.5)・能力12種・お絵描き銃(初回無料/200pt, 12丁)・引き直し120pt。銃は stats.guns(クラウドに乗る)、描いた絵は localStorage hoshi_gunart(端末だけ)。効果音は既存の音を流用。値段・報酬は仮。元ソースは作業環境 tools/fps/(fps.js/fps.css/apply.py。apply.pyは pre_fps.html から index.html を作り直すので、変更はこの3つに入れる)

- FPSオンライン1対1(先に5キル/3分、ランダム/6けた部屋、FPSV)とランキング。Firebaseの新パス fpsRank/fpsQueue/fpsRooms(database.rules.json。ルール公開は Muse AI に依頼中、公開前はオンラインだけ使えない)。レート+25/-15、ティア6段階。反映: カードの愛用枠とキル数バッジ、カード詳細、既存ランキングのティア札、タイトル下の称号、ミオのセリフ。偽FirebaseでのブラウザテストOK、本物のFirebaseとiPhone実機は未確認。通信は端末同士の申告なのでチート対策は弱い。数値は仮

- 凸ページの切り替え: ふつうの★10完凸で詳細の下が覚醒ページ(zpage, .zpanel.paw)、覚醒◆10で神化ページ(.pgod)。切り替わる瞬間は全画面の凸演出を閉じた後に zturn()。<style id=zpage>。この変更は tools/pre_fps.html(apply.pyの元)に入れてある。キラの種類タブは従来どおり

- 銃ガチャ演出(fps.js gachaShow/gun3d, CSSは #fps .gfx): 補給ケースが落下→レア度の色が段階的に上がる→フタが開く→重ねた絵の立体銃が回りながら登場(指で回せる)。SSR以上はカットイン、10連は1丁ずつ(N/Rは自動で次へ、SKIPで一覧)。音は既存の効果音

- ガチャに キラアップパック(30pt/枚, キラ60%・キラキラ15%) と キラキラアップパック(60pt/枚, キラ30%・キラキラ45%) を追加(PACKS kiraup/kkiraup, KIRA)。レア度の確率は通常と同じ。キラ確率アップ券と重ねると合計100%まで。値段と確率は仮。変更は tools/pre_fps.html

- ミオの親密度拡張(<script id=love-js>/<style id=lovecss>, 元は tools/love/ → apply_love.py で pre_fps.html に入れてから tools/fps/apply.py)。Lv999・称号15段階・差し入れ5種と×10・ふれあい7種(1日30まで)・セリフ7段階(約240)・表情差分と頬の赤らみ(tools/mio/faces.py→faces.json)・赤面時は顔にズーム。既存の stats.fav は引き継ぎ、未受領のお礼は stats.love.got を基準に渡す。ミオは大人のキャラ、内容は健全な範囲。数値は仮

- カードレベル: パックで引くと stats.xp[i] に自動加算。Lv L に必要な通算枚数は L(L+1)/2（Lv2=3, Lv3=6, Lv4=10, Lv10=55）、上限なし。1レベルごとに力+2（CLVUP）、HP+約4。コストは不変。初回起動時に所持数+消費数を移行。オンラインの版は NETV b7- / FPSV fps2-（ルール変更なし）。ソースは tools/clv/（apply_clv.py → fps/apply.py）

- ユーザー指定: アップデートのたびに、直前の説明をまとめた公式ツイート文と、特筆点のスクショ画像(基本2枚)を毎回必ず付ける。画像のフレンドカード絵は写さず、オリジナル絵を使う(作り方: tools/compose3.py)

- ミオの恋愛シミュレーション「ミオと星降る九日間」(ショップの #romentry から全画面 #romance)。全9日・エンディング6種(初回pt 500〜20000+親密度10、数値は仮)・恋人系エンディングに停電のじゃれ合い場面。保存は stats.romance。ソース tools/romance/(apply_romance.py → fps/apply.py)。親密度の恋人以上にドキドキ系セリフ追加(love.js の MORE)。R-18・性的な匂わせは入れない方針

- 恋愛シミュレーションの反応は親密度で変化: mood()=ゲーム中の好感度段階+お店の親密度ぶん(0〜4)で、毎日の第一声・選択後の反応・右下の「ふれる」ボタンが変わる。はじめからの時はお店の親密度段階ぶん💗/🤝ボーナス

- 恋愛シミュレーション強化: 私服2種(tools/mio/outfits.py→outfits.json)、背景は写真寄りの手続き描画10枚(romance/bg_real.py→bgs.json)、ミオはWebGLの奥行き変形で立体表示(romance/mio3d.js。顔の絵は変えない・指でなぞると向きが変わる・非対応端末はSVG)、特別な思い出アニメ8種(memorial.js、stats.romance.mem)

- 武器庫(FPS)は立体の壁(fps.js pArm/mounted)。1面6丁、左右スワイプ/◀▶で回る。銃タップで下の詳細(回転3D・装備・引き直し・売る)。
- レア度GRを追加(提供0.03%、Nから差し引き)。カード「ミオ」(画像番号99、力200、体力50＋力の上昇分、属性は光=仮)。定数MIOC。画像はユーザー提供のミオのスクショ。pt: 入手3000/売1800/交換所80000/星のしるし12000/キラ化40000(仮)。

- カードレベルの上昇はレア度別(CLVR): 力/Lv N1,R1.5,SR2,SSR2.5,UR3,XR3.5,SECRET4,LR4,GR5(端数切り捨て)。HPは約2倍(FPSは力×0.55)。xpから毎回計算するので既存レベルにも反映。NETV b8、FPSV fps3。

- ミオ(GR)の速さは500(力が伸びた分×0.2を加算)。NETV b9。

- カード詳細の右上「🎬演出」(tools/replay/、apply_replay.py): そのカードの開封演出を再生するだけで所持・pt・抽選は不変。開封中は不可、「✕演出を閉じる」で戻る。引くボタンはパックの上へ移動(連数の選択は下の元の位置)。レジ横くじ後はミオの位置へスクロールして結果セリフを言い直す。

- 凸ルーム(tools/totsu/、apply_totsu.py): タブには出さない。詳細の「凸ルームへ」ボタンからだけ開く全画面(#detail.totsu)。詳細側の合成欄は非表示。絵は白黒から段階ごとに色が戻る。段階チップ・カード切替・詳細にもどる。合成/覚醒/神化/交換の処理と確率は変更なし。巨大な明朝体の文字のみ(ラベル類なし)・キャラは背景抜きの白黒で鮮やかな部分だけ色(totsu.jsのcutout。縁が一色の絵だけ背景抜き、他は縁をぼかして全体表示)。横画面固定(縦持ちは画面ごと90度回転、fit())。ZZZ風の勢いだが独自デザイン(他作品の素材・画面の丸写しはしない)。

- 友達カード16枚(瑠紀,まるげりーた,まん,まさみ,ネストロネーゼ,はげちゃびん,ひヨ,びんだ〜,ゆっすぃ,色々p,くどしん擬人,ほろ,ねふりむ,いっぴの,らて,青色インク)はユーザー提供の透過WebPに差し替え済み。凸ルームの切り抜きは透過があればそれを使う。

## 別チャットへの引き継ぎ（2026-12-05 時点・まずここを読む）

### ユーザーからの継続指示（守ること）
- 毎回アーティファクトを用意する: 更新のたびに本番プレビューを再公開し、返信にリンクを載せる。試し引き版を作る時もアーティファクトにする
- 試し引き版 artifact: https://claude.ai/artifact/SbHJzhgjMt5GXYA2dBLLgK （slug cf3dce65-3b54-4d23-b622-6df970adbc6c。保存キーは trial_ 付き、オンライン無効。GitHub Pagesには上げない）
- index.html は大きいので全部読まず、必要な部分だけ確認する。1ファイル完結の形式を維持し、頼んでいない既存機能は消さない・変えない
- 効果音はユーザーがくれたものだけ（合成音は使わない）。「決定」音は勝負以外では使わない
- パックの回転音は単調な1種類。四角っぽい星は嫌い。「3D」は回せる・立体に見えるもの
- Firebaseのルール公開はユーザーが行う。オンラインのデータ形式を変える場合は先に連絡する
- アップデートのたびに公式垢用のツイート文も出す（番号①②などは付けない、140字程度、#ほしくず召喚録）
- 公開は GitHub Pages（hoshikuzu-games.github.io）にユーザーが手動で上書き。返答は日本語で、スマホ向けに短く

### 現在の状態
- 最新版: ストーリー立ち絵＋ガチャ大型アップデート。カード84種＋シークレット1種
- プレビュー用 artifact: https://claude.ai/artifact/2Y3utuYZ5GzeARNM7pbpPo （slug 0c6efd77-596a-4b10-99c9-8b3197b19746、版は get_artifact で確認。index.htmlのみ差し替えれば music/ は残る。上限16MiB、現在約6.3MB）
- オンライン: Firebase RTDB（hoshikuzu-bf29e）。NETV='b3-'+C.length

### 未対応・返事待ち
- 目押しスロットは上手い人がptを無限に稼げる（1日上限や高ベット時の速度アップを提案済み、返事なし）
- ガチャの代金・天井・報酬の数値は仮置き
- 実機での見た目と音は未確認。NPC戦の手触りバランスも未調整
- こーチンのアイコン(IMG[69])を設定済み(SQUARE追加)
- ランキングのテスト用データ削除、最新 index.html の GitHub Pages 反映はユーザー作業
- ネストロネーゼの絵は既存キャラが元の可能性あり → 二次創作ガイドライン/許可の確認を案内済み
- 画像の方針: 市販アニメ・ゲームの絵は使わない。オリジナル、本人の写真、ガイドライン内の二次創作、本人同意済みの顔写真はOK

### 作業メモ
- 長い行を省いて検索: awk '{ if (length($0)>700) print substr($0,1,200) "…"; else print }'
- CSSは必ず親クラスで限定する（過去に .win / .th の衝突で表示崩れ）
- テストは Playwright（--use-gl=swiftshader --enable-unsafe-swiftshader、375x720）
- 凸ルーム：一番上の名前は固定表示で、名前が2文字ぶん見切れる大きさに自動調整（tfit。短い名前は高さ上限）
- 凸ルーム：覚醒=赤(#ff2a3c)・神化=金(#ffb81c)。あ行の絵を透過画像に差し替え
- あ行：通常表示は元絵(IMG['71'])、凸ルームの切り抜きだけ透過絵(window.TIMG['71'])を使う
- 透過に差し替えた19枚+あ行は、通常表示は元絵(IMG)、凸ルームの切り抜きだけ透過絵(window.TIMG)に分離

- 一括合成：ダイアログ内で『結果の演出』を 全て表示/最高ランクだけ/友達カードだけ/表示しない から選択（stats.bulkfx）。合成後、カードごとの結果演出(.bfx)をタップで進め、右上『⏭ 残りをスキップ』で途中終了。ガチャのまとめ引きは変更なし- 凸ムービー(tfx): 合成/覚醒/神化の結果演出を全面作り直し。溜め(収束する光線)→衝撃(閃光・斬撃・衝撃波・破片・画面ゆれ)→どデカい文字(限界突破=黄緑/覚醒=赤/神化=金)＋キャラ白黒＋カウントアップ。失敗は亀裂＋赤。canvas2D、横固定(縦持ちは90度回転)。zshow を totsu.js 内で差し替え（lite時は旧演出）。バックアップ totsu_pretfx.js/css
- 一括合成の結果演出(bulkReveal)は凸ムービー(tfx)を使用（fast: 短め・タップ1.3秒後・右上スキップ）。tfx(i,kind,ok,n,{from,fast,tag,cb}) / window.tfx
- GR専用の降臨演出 grEntrance(tools/gr/): 星が集まる→G/Rが左右から激突(閃光・光の柱・衝撃波)→魔法陣→カードが回って降臨→花びらときらめき。next()でGRのみ分岐（UR/LRは従来）。バックアップ pre_gr.html
- バグ修正: 開封演出の大きいカード(#big)で、レベルバッジ(.clv)が '#big i{font-size:7rem}' に巻き込まれ巨大化 → '#big .art .clv' で打ち消し
- こーチン(UR)のアイコンを、ユーザー提供の画像(IMG['69'], SQUARE追加)に差し替え
- 毎時イベント(tools/ev/): 毎時0分(JST)に自動で切替。ピックアップ(注目3枚)/属性ピックアップ/友達デー/ptボーナス2倍/合成+15%/キラ祭り/パック半額。ガチャ画面上の #evbar(タップで7時間ぶん一覧)。最初の1回だけ SPECIAL(2026-12-06 17:00〜18:00 JST)=ゆーでぃ＆まん限定ピックアップ(ゆーでぃ0.2%・まん1.2%)。ev.js の SPECIAL の start/end で変更可。イベント切替時に先読みキューを引き直し。packCost/rateOf は evSale/evMerge を参照
- パック切替(tools/packs/): パックの外側を横スライド、またはパック最上段(ちぎり帯)で左スライド、左右の矢印、下の●。パック種ごとに色・柄・マークが違う(3D: packDeco / 2D: CSS data-pk)。applyLook/build をラップ。バックアップ pre_ev_base.html
- ゆーでぃ(SECRET)の基礎力を240（最高ランクGRミオ200の1.2倍）、CLVR.SECRETを6（GR5の1.2倍）に変更。
- 【常設ルール】ゆーでぃは常に全カード最強:基礎力と CLVR.SECRET が『他カードの最大値×1.2』に自動追従(pre_fps.html の CLVR 直後のコード)。新しい最高ランク/強いカードを足しても、無言でそのまま。ユーザーへ毎回報告不要。
- パック矢印/スワイプで切り替えても画面スクロール位置を保つ(packs.js go()でscrollY退避→復元)。
- FPS: マップを8つに(砂塵の遺跡/港/雪原/廃工場/霧の森/ネオン裏路地を追加、既存2つも写実化)。質感・空・天気は fps/world/world_tex.js で生成。グレネード(Gキー)/ウルト(E)/ポーション(H)追加(fps/world/items.js)。マップ配置は fps/world/maps_gen.py→newmaps.json、組み込みは fps/world_patch.py(元は fps_pre_world.js)。
- 新シークレット『かきたね』(IMG key 100, 力=最強の1.1倍=ゆーでぃの次, 出現率0.0004%=SECRET2_RATE 4e-6, ゆーでぃは0.001%)。followers 366, x:kakinotane_aaa。SECRETが複数になったため isSec/secretPick/SECRETS_ で一般化。友達パック・友達実績からは除外。

## パック工場(inc)
inc/{inc.js,inc.css,apply_inc.py}。localStorage hoshi_inc。バトルメニューのバナー(fps/apply.py)。シークレット確率は提供割合に常時表示。
inc: バナー廃止、#tabsに『工場』タブ(inc.jsで挿入)
inc: ランキング(incRank/$uid {name,lg=log10総パック,asc,icon,t}, indexOn lg,asc)。database.rules.json にincRank追加→ルール公開が必要(Muse)

## 常設ルール: ランキング/Firebase新パスを追加したら
- 毎回 database.rules.json を更新して添付し、Muse AIへの依頼文(ルール公開のお願い)を最初から用意して渡す。ユーザーは毎回Muse AIに頼む。
inc: 順位画面は100msごと再取得(多重実行ガード/エラー時は表示保持)、スコア送信は1秒間隔
inc: 順位タブはパックを小さく表示、タブ5つが収まるよう調整
inc順位: 累計(S.all)をlg小数6桁で送信、GETはcache:no-store+7秒タイムアウト、自分の行は手元の最新値でリアルタイム。FPS: 開いている間だけviewportをuser-scalable=no(Android二度タップ拡大対策)
inc順位: lgがちょうど整数(10の累乗)の記録は表示から除外(手入力/テスト値対策)
inc順位: 10の累乗の除外フィルターは撤回(友達の実データだった)
inc順位: 他プレイヤーのlgを整数に丸めていたバグ(num使用)を修正。t取得+rate推定(20秒以上区間,0〜0.05/秒)で最大60秒補間。自分はmyLg()
キャラ追加: カノープス index101 img'101' SSR 力97 followers1988 x:canopus_005 (ラベルを画像から消去済み・SQUARE)
カノープス: IMG['101']をきれいな元画像に差し替え、window.TIMG['101']=透過WebP(白背景を端から塗りつぶしで透過)を追加
inc: 画面右上に『？あそびかた』ボタン(説明ダイアログ)
inc: あそびかたを詳細版に(カードの入手方法・各タブ・昇天)
inc大型アプデ: 実績30個(+2%/個)、超新星(★合計300〜で✦、✦1つ+30%)、コンボ(最大タップ2倍)、生産カード12→16枚、タブ6つ。保存: S.ach/S.taps/S.gold/S.nova/S.sn/S.stAll

## 常設ルール: アップデートのたびに
- 更新を出したら、毎回『ツイート文(140字以内)』と『告知画像』も一緒に用意して渡す(ユーザー指示。聞かれなくても出す)。画像は tools/vid/ に作る。
FPS大型アプデ1: サバイバル(g.mode=1, fps/surv_patch.py→fps_pre_world.js)。WAVE制/ボス5の倍数/3回やられたら終了/pt=クリアWAVE*22+キル*3。記録g.sbest/g.sk、ランキング fpsSurv/$uid {name,wave,kill,card,t} indexOn wave (fps/apply.pyでルール生成→要ルール公開)

## FPS 武器100種アプデ
- fps/arms/models.js(100種カタログ)・render.js(写実レンダラ paintGun/paintHands)を fps/weapons_patch.py が fps_pre_world.js に注入(冪等)。新タイプ: revolver/lmg/dmr/asg(フルオートショットガン)。
- 旧銃(m無し)は id ハッシュで同タイプ・同レアのモデルに自動対応。ガチャはレア→モデル抽選。手持ち表示は手袋+腕つき(gunImg(g,1))。お絵描きに下絵(お手本)ボタン。
- Firebase形式変更なし(ルール更新不要)。

## FPS エフェクト + 姿勢 + バトロワ
- fx_patch.py(撃破の反転フラッシュ/斬撃/RGB文字/被弾グリッチ/WAVE演出。効果音は未追加=要望待ち)、br_patch.py(brMap 160x160生成・バトロワmode=2・ゾーン収縮・しゃがみC/伏せZ/ジャンプV+ボタン・ひとり用のみ)、polish_patch.py(arms/render.js 変更後に再実行→world_patch→apply)。
- バトロワは敵CPU24人(全員プレイヤーを狙う)、1回勝負。ランキング/Firebase変更なし(g.brb/g.brw はローカル)。

## 全体エフェクト(GFX)
- gfx/gfx.js,gfx.css を gfx/apply_gfx.py で pre_fps.html に注入(冪等)。window.GFX(flash/inv/shake/slash/text/bars/burst/wipe/rarity)。setTab/reveal/koFx/hitFx を包んで演出、ボタン火花、トースト(実績)で演出。levelUp はグローバルでないため未対応。音は既存se()を最小限(タブ'pa'、SSR以上'crit'/'blast'、実績'crit')。

## 効果音(ユーザー提供の3動画から切り出し)
- /tmp/sfx のクリップ→ gfx/sfx.json(SEに x_* として追加, 23個 約300KB)。割当: タブ=x_swoosh / SR=x_shine / SSR=x_shine+x_drop / UR以上=x_drop+x_rah+x_shine / K.O.=x_katana+x_glass / 実績=x_discord / FPS撃破=x_katana(HS+x_glass) / 自分死亡=x_wasted / WAVE=x_swoosh2・ボス=x_bell / ゾーン収縮=x_bong / バトロワ優勝=x_bell+x_shine。未使用: x_soul,x_reverse(2),x_photo,x_mm2,x_right,x_glitch,x_wmglitch,x_offdiscord,x_u2a-c。ラベルは動画の表示から推定(耳では未確認)。
- タブ切替の効果音は全廃(GFX・FPSロビー両方)。実績音=x_ach(ユーザー録画 ScreenRecording_12-06 から切出し)
- GFX: next() を220ms以内の二重呼び出しは無視(『カード2枚一気に』報告への予防策。再現はできず)
- キラ/キラキラ(revealBadge)の音を se('kira')→x_shine(キラーン)に変更
- キラ/キラキラ音 = x_kira (ユーザー提供 シャキーン2.mp3)

- バトル大型アプデ(bat/bat_patch.py → pre_fps.html。冪等。バックアップ pre_before_bat.html): 特性ABIL(abOf(i)でカード固定8種: 威嚇/再生/逆境/鉄壁/吸血/会心/反撃/加速。fighterOf.ab)、戦場FIELDS(bStartで60%、bt.field。同属性技+25%。オンラインはbStartを通らないので戦場なし、特性はあり)。NETVを c1- に上げた(旧版と対戦不可)。カード詳細に特性欄。HPタグに特性名。

- バトロワ大型アプデ(fps/br2_patch.py→fps_pre_world.js。冪等。バックアップ arms/fps_pre_world_before_br2.js): ルート170個(回復/アーマー/武器。武器は newGun(null,lrar()))・歩いて拾う(lootStep, 1.5m以内)・倒した敵の銃/アイテムのドロップ・エアドロップ(ゾーン収縮開始と開始25秒後に投下。着地でSSR〜UR銃+アーマー+回復)・アーマーP.arm(被ダメ70%を肩代わり, 最大100, HPバーに🛡表示)・ミニマップにルート点と金マーカー。world_patch.pyの `if(!v.remote)v.hp-=dmg;` 直前は触らないこと(アーマーは flash=.12 の前で hp を戻す方式)。lootInit は関数宣言にする(TDZ回避)。テスト wtest/br.py, br_loot.py。

- バトロワ大型アプデ2(fps/br3_patch.py→fps_pre_world.js+css。冪等。バックアップ arms/fps_pre_world_before_br3.js): マップ300x300(brMap。ランドマーク8つ map.lm=[{n,x,z,r}]: 城/ネオンシティ/アリーナ/基地/廃墟/塔/市場/要塞)・宝箱(s.chests, 近づくと自動で開く→chestLoot。ランドマークに10個ずつ+全体240)・ボット90人(team=3+k で全員敵同士。brFoes/brRoam/brSpawn。テクスチャはカード別キャッシュ C_TX)・BFSは path() をBR時2400ノード上限+Int32Array PV(W*H>32767のため)・初期武器は編成メイン1丁のみ・5スロット(slotsUsed: 銃+ポーション(P.po)+シールドポーション(P.sp, drinkSp)+グレネード(P.gn))・スロットバー .slots・ミニマップタップで全体地図 .mapov(＋－✕, ドラッグで移動)・安置は毎回ランダム(brPlan: 次の円の中心をwait中に決定。ミニマップに白い円)・BRP=[[60,45,200,2],[45,35,120,4],[40,30,70,7],[30,25,35,11],[25,20,8,16]]。world_patchのアンカー文字列(`let mx=0,mz=0;`, `inv:1.6,fall:0,path:[],reload:0,slow:0,`)を新コードに書かないこと。横向き(landscape)用CSSを追加(jp/cr/pr/slots)。テスト wtest/br.py, br3.py, br_land.py。

- お絵描きにカラーピッカー(input[type=color])+色テンプレート9種(PALS。draft.pal)。FPSにダッシュ(.ds ボタン/Shift)・スタミナ(P.stam 100, ダッシュ26/s消費, 止まって.8秒後に22/s回復, 0で tired→30まで使えない)・よじ登り(前進で高さ≤3.3の障害物に当たると自動, 18消費, P.clm)。fps/move_patch.py→fps_pre_world.js(バックアップ arms/fps_pre_world_before_move.js)。オンライン対戦では無効。テスト wtest/mv.py。

## 2026-12-07 武器庫: 種類絞り込み/並び順/一括売却 + BR勝利判定バグ修正
- BR勝利条件を「自分以外全滅」に修正(旧: team1全滅=bot90人化で即WIN)。BRではFIGHT!表示なし。
- 武器庫(pArm): aFilt/aSort/aBulk/aOpen。filt_patch.py(idempotent 'let aFilt=')。強い順=gPow、新しい順=g.list push順、レア順。一括売却はレア度選択、装備中除外、twiceで確認。FPS.newGunをwindow.FPSに公開。テスト wtest/af.py

## 2026-12-07 左下ボタン2×2(横画面) + 固まり対策
- 横画面(max-height 520)で .jp/.cr/.pr/.ds を左下2×2に(CSS末尾追記)。スタミナバーはその下。
- 固まり対策: gunCanvasのキャッシュキーを非お絵描き銃は 'm'+モデルidx にして(bot90人分の3D描画を共有)、床の銃テクスチャ生成を1フレーム1個に制限(s.txb)。
友達カード追加: D部位 index102 img'102' UR 力98 followers3186 x:ururuzawa / 全分太くん index103 img'103' UR 力97 followers2353 x:zenbuntakun (ユーザー提供アイコン、SQUARE。pre_fps.htmlを直接編集、バックアップ pre_before_dbu.html。C=104種)

## 2026-12-07 連打で画面が空になるバグ修正
- 原因: gfx.jsのnext()二重呼び出しガード(220ms)が、開封開始時のプログラム側next()も捨てていた→#shop非表示のまま#showが空で固まる。対策: 開封開始側は nextF()(window.__nxf=1でガード回避)を使用。ユーザータップのnext()は従来どおり220msガード。

## 2026-12-07 ほしくずマート+ミオ大型アプデ (tools/mart/mart.js,css → pre_fps.html の <script id=mart2> に注入。backup pre_before_mart.html)
- 会員ランク(累計spent=cnt('spent')): ブロンズ0/シルバー5千/ゴールド3万/プラチナ10万/ダイヤ30万/スター100万。割引 ランク%(0/3/5/8/10/15)+ミオ親密度tier%。チケット(tSR/tSSR/tUR)・差し入れは対象外。ランクアップ特典あり(stats.mart.rk)。
- 日替わりセール3品(日付シード・30/40/50%OFF・1〜3個限定, stats.mart.sale)、くじ10連(11回)、スタンプ(100pt以上の買い物で+1、10個で景品, stats.mart.st)、ミオの依頼(日替わり3つ, stats.mart.q: 親密度/pt報酬+全達成ボーナス)。countとkujiShowをラップして集計。ミオがセールを話す。
- stats.mart は日付が変わるとsale/qをリセット。新Firebase無し。
- ptの使い道追加(mart.js拡張): 福袋(小1000/中5000/大20000)、ミオ貯金箱(利息2%/日・最大7日・上限20万)、ミオとじゃんけん(100/1000/10000賭け, 等倍)、星の募金箱(累計特典5段階。会員ランクのspentには入れない)、お店の拡張(レジ増設=割引+2%×5/くじ箱改良=A・B賞UP×3/セール棚拡張=+1品×2)。KUJIの確率はapplyKuji()で書換え。mart/inject.pyで再注入。テスト wtest/mart.py,mart2.py
友達カード追加: らむ index104 img'104' LR 力112(くどしん120を超えない) followers17179 x:raimu_nex。followerRankに「10000以上=LR」を追加(5000〜9999=XR)。backup pre_before_ramu.html。C=105種

## 2026-12-07 男性店員「レン」(mart/male.js → <script id=mart3>, mart/inject.py で mart2と一緒に注入)
- stats.clerk 'f'|'m'。ショップ最上部の「店員さんをえらぶ」で切替。男性版は自作ベクターSVG(storeSvg差し替え、表情クラスはミオと共通)。セリフは window.mio.lines(L) を差し替え(applyVoice)。UPLINEは window.mio.up で差し替え。恋愛シミュ(9日間)はミオのみ。
- 声: ユーザーが後で追加予定。台本=/home/claude/hoshi/レン読み上げ台本.txt(198本、ID例 T1-talk-2)。音声が届いたら IDで割り当て(未実装)。
- Ren 4th redraw: bishounen style (navy hair, sharp eyes w/ clipPath, thin brows, narrower jaw)
- Ren 5th redraw: semi-realistic soft shading

## レンのボイス(録音)
- 録音30本(順番=送信順)のうち8番目は不要(撮り直し)、9番目を使用。先頭の録画音0.5秒をカット、-18LUFSに正規化、AAC 56kbpsモノ。
- mart/voice_data.js(window.__voiceData、セリフ本文(空白除去)→base64)をinject.pyで<script id="mart4">として埋め込み。
- pre_fps.htmlのsay(text)先頭で window.__voice(text) を呼ぶ。male.jsの__voiceがレン選択中&非ミュートのとき、ac(WebAudio)+outで再生。
- 声あり: 29行(台本のT1/T2基本セリフ+UP-1/2)。声なしの行は無音のまま。

## 友達カード+4(豊か2/分裂/えとび/もか)
- C に 105豊か2(LR,18287,力150) 106分裂(GR,24002,力180) 107えとび(R,224) 108もか(R,373)。followerRank に n>=20000→'GR' を追加(20000〜50000はGR)。FRIEND/SQUARE/IMG追加。バックアップ pre_before_friends4.html。
- GRはミオ+分裂の2枚に(GR排出はこの2枚から)。図鑑総数107。告知画像 vid/tweet_friends3.png (arms/ann8.html)。

## パック工場 強化 + レン声テスト削除
- GEN 16→20(時空商会/暗黒物質/終端/特異点)、UPL 22→44(コスト順sort)、MS(覚醒)に1500/2000/3000/5000、AUL オートタップ max40、SHL +4(tp指先/cd値札/cl図鑑/ms目覚め、calc・goldHitに反映)、実績+16。バックアップ pre_before_inc2.html。告知 vid/tweet_inc2.png。
- male.js の声テストボタン削除。

## パック工場: ラボタブ(pre_before_lab.htmlにバックアップ)
- 新タブ「🧪ラボ」(labView): スキル4(タイムワープ/全力タップ/ビッグバン/ゴールデンラッシュ,S.sk)、研究6(S.rs,{lv,end}実時間、スロット1+S.all>=1e15/1e30で最大3、calcに反映)、デイリーミッション5(S.ms,日付リセット、★報酬、全達成+10)。実績+9。mc(k,n)でカウント(tap/buyGen/goldHit/スキル/研究)。

## パック工場 インフレ強化(pre_before_infl.htmlにバックアップ)
- GEN 20→30(〜1e64)、UPL 44→60(a13〜a18で最大×1e8)、MS 7500〜20000追加、研究'rm'倍々(1.06^Lv)、calcのstarに ★指数(1.002^★,上限1e6)とインフレ項(log10(all)-20の2乗*5%)。告知 vid/tweet_infl.png

## パック工場: ツリー(pre_before_tree.htmlにバックアップ)
- 新タブ「🌳ツリー」: 10枝×100段=1000ノード、S.tr[b]=買った段数(一本道・昇天後も残る)、コスト10^(3+2.2j+0.15b)、trEff()をcalc/ascGain/offlineGain/skCd/rsTimeに反映。「世界」枝は他枝合計 j*6 個で解放。実績+6。告知 vid/tweet_tree.png

## フレンド追加(pre_before_friends5.html)
- C に 109廃区(N,83,力24) 110まいくらす(SR,501,力42)。FRIEND/SQUARE/IMG追加。図鑑総数109。

## 画像圧縮(pre_before_compress.htmlにバックアップ)
- pre_fps.html内のdata:image/jpeg 78枚を最大480px/q74/progressiveで再圧縮。index.html 12.5MB→8.0MB。

## フレンド追加(pre_before_friends6.html)
- 111社訓(N,62,力26) 112あじ(UR,2875,力78) 113ちきん(R,110,力44)。図鑑112。告知 vid/tweet_friends5.png

## アイコン差替(pre_before_icons5.html)
- 暴君ディオニス89/らて70/青色インク74/ロ口ロ口ロ73/いっぴの97 のIMGを差替(IMG最終行の後に追記)。

## 力補正: まいくらす83 あじ98 ちきん54(既存SR/UR/Rの基準に合わせた)。pre_before_pow.html
- 廃区力83 社訓力62(Nはフォロワー数=力)

## 詳細の属性行を折り返し(mart.css末尾、mart_prev_dl.cssにバックアップ)

## ツリー v2(pre_before_tree2.html): 枝分かれ構造に刷新。S.tn[枝][ノード]=0/1、親ノード(trPar)を買うと次が開く。放射状マップSVG(ドラッグ/ピンチ/ズームボタン)、タップでノード詳細→購入、買えるだけ買う、枝チップで移動。旧S.trは移行(先頭n個)。
## アイコン差替: カノープス101 / ねふりむ75

## フレンド: 114ゆるふわ(SR,583,力83,x:odyvub) 図鑑113。pre_before_friends7.html

## 大型アプデ『召喚録II 星降りの夜』(mart/big.js, mart5としてinject.pyが注入。バックアップ不要=追加のみ)
- stats.big に保存(クラウド同期対象)。星屑(流れ星🌠タップ/開封ごと/ミッション)、🎡ルーレット(毎日無料1+10星屑)、💪特訓(pt/チケットでカードごとに力+)、📚収集(各レア度25/50/75/100%報酬+図鑑10%ごと力+1%)、🌟週替わりイベント(テーマ4種ローテ・主役カード・ミッション6・全達成)、👑称号15。
- cpow/countPack/rates をラップ。入口ボタン #bigbtn(#hubbtnの下)。CSSはmart.css末尾。

## 召喚録II v2: UIを全面刷新(ネオン/ルーレットLED+結果演出/特訓カード+まとめ特訓/収集リング/今週ヒーロー/称号バッジ/流れ星の尾+火花)。big_v1.js, mart_prev_big1.cssに旧版

## ツリーを全画面化: trOpen()で#inc内にabsolute全画面オーバーレイ(.trfull)、✕で閉じる。ツリータブを押すと自動で開く。pre_before_treefull.html

## パック工場 ♾インフィニティ(3段階めの昇天) (pre_before_inf.htmlにバックアップ)
- カンスト者対策。CAP=1e290 は据え置き(数値をbig number化はしない)。S.run>=CAP で「♾無限」タブ(tab='inf')からインフィニティ可能。
- 新state: inf(回数) ip(∞P) ipAll ipu{} infT(前回時刻)。∞Pの獲得 infGain=max(1,floor(2^ix × 速さボーナス))、速さ=24h/前回からの経過(1〜10倍)。
- ∞でリセット: ★/stAll/✦/sp(ik無しなら)/pk/run/生産/強化/自動化(ia無しなら)。残る: ツリー・研究・実績・累計(all)・昇天/超新星回数。
- IPL 13種: ig生産×3^l, it タップ×5^l, is ★×3^l, iv ✦×3^l, ic 価格×0.5^l, ib 開幕パック1e(6l), ix ∞P×2^l, ia自動化保持, iu強化保持(昇天/超新星), ik★強化保持(超新星/∞), aa自動昇天(★獲得>=手持ち★), an自動超新星, ai自動∞。
- 全体生産 ×(1+inf)。実績+7(∞1/5/25/100回, ∞P 10/100/1000)。昇天/超新星は doAsc(q)/doNova(q) に分離(q=自動時は静かに)。autoP() を1秒ごとに実行。
- ランキング(incRank)は変更なし(カンスト者は lg=290 で並ぶ。∞回数で並べるなら rules に inf を追加が必要)。
- テスト: wtest/inf2.py (python playwright、executable_path=/opt/pw-browsers/chromium)

## ♾ インフィニティ改修: ∞ツリー + 全消し (pre_before_itree.htmlにバックアップ)
- ユーザー指定: ∞専用ポイント(∞P)と∞専用ツリー。インフィニティすると∞P・∞ツリー以外は全部消える。
- 旧IPLリスト(S.ipu)は廃止。読込時 itMig() で使った∞Pを返金し ipu={}。
- ∞ツリー: S.itn[10][30]、ITB 10枝(生産×3/タップ×5/★×2/✦×2/値札×0.6/開幕10^(5n)/∞P×1.5/記憶/自動/無限×10)、コスト ceil((1+.25b)*1.6^j)、枝の解放は∞回数 ITB[b][2]、無限枝は他枝 (n+1)*4。itEff() をcalc/ascGain/novaGain/startPk/infGain/rsTimeに反映。
- 記憶枝 j0-4: 自動化/強化カード/★強化/🌳ツリー/研究を残す(IM(j))。自動枝 j0-3: 自動昇天/超新星/∞/🌳ツリー自動購入(IA(j))。それ以降のノードは研究時間-3% / 生産×1.5。
- trOpen(T) を汎用化: NT(🌳)と IT(♾) の設定オブジェクトで同じ全画面マップを使う。
- 新 S.ia = この∞での累計パック(ゲーム内の解放判定・★インフレ項に使用)。S.all は実績と順位用の生涯記録(∞でも消えない)。
- ∞でリセット: pk/run/ia/生産/強化/自動化/★/✦/★強化/🌳ツリー/研究/スキルCD。残る: ∞P・∞ツリー・実績・順位用記録(all/asc回数)・デイリーミッション・タップ数等の記録。
- 実績 +3(∞ツリー 10/50/150)。告知 vid/tweet_itree.png。テスト wtest/inf3.py

## フレンド追加(pre_before_friends8.html)
- 115ねむ(SR,833,力85,リンクなし) 116黄色いターメリックライス(R,101,力54,x:naaaaan0816)。C=117、図鑑115。画像は480px/q74。告知 vid/tweet_friends8.png。テスト wtest/fr8.py

## ツリー表示修正(🌳/♾共通, pre_before_trtap.html)
- 枝ラベル絵文字を小さく(12px)・半径45・pointer-events:none(iPhoneで大きく描かれ最初のノードを隠していた)。中心アイコンも同様。♾ は '♾️'(VS16)。
- タップ判定: 指の位置から一番近いノード(画面で約30px以内)を選ぶ near()。ドラッグ判定 12px。
- ノード詳細: どの状態でも「買うと：効果」「この枝の合計(いま)」(T.sum、∞ツリーのみ)「ねだん(手持ち)」を表示。テスト wtest/itap.py

## パック工場ランキング: インフィニティ回数を追加(pre_before_rkinf.html)
- RKB に inf。incRank/$uid に inf(数値0〜1e9)を送る。database.rules.json: incRank に inf の validate と .indexOn に inf を追加(公開は Muse AI に依頼)。
- ルール未公開でも壊れないように: inf 付きPUTが 401/403 なら noInf=true で inf なしで送り直す。inf順の取得が400(インデックス無し)なら「準備中」と表示。
- テスト wtest/rkinf.py new|old

## 自動ガチャ(pre_before_autodraw.html)
- ガチャ画面のまとめ引きボタンの下 #autodraw。100万ptで解放(stats.autoBuy)、ON/OFF(stats.autoOn)。無料ほしくずパックを0.5秒に1枚(drawPack('normal',0))。
- 時刻ベース: stats.autoT から経過/500ms 枚を引く。ゲーム内の他タブでも動く。ブラウザが止まっていた間(別アプリ・閉じていた間)は戻った時にまとめて引き、20枚以上ならポップアップ(.autopop)で結果。2万枚ずつsetTimeoutで分割(1週間=約120万枚で約13秒)。
- 1枚ごと: own++、pt(PT+新キラ100)、キラ判定(kiraRoll normal)、stats.packs/autoN。天井・スタンプ・ほしくず・表示中パックのキューには触らない。achievements()は10回に1回とまとめ引き後。
- 告知 vid/tweet_auto.png。テスト wtest/auto.py, auto2.py

## フレンド追加(pre_before_friends9.html)
- 117五等分のソルベ(SSR,1018,力87,x:vaniraaa118) 118いがったね(R,305,力57,x:enattagi_)。C=119、図鑑117。告知 vid/tweet_friends9.png

## 2026-12-07 バトロワ固まり修正 (brfix)
- 原因: 敵を倒すと50%で 'ar' という存在しない種類のアイテムを落とし、lcol() が l.g.r を読んで例外 → loop() の rAF が止まり画面が固まる（DOMのスティックだけ動く）
- 修正は fps/fps_pre_world.js 側（world_patch.py が fps.js を毎回再生成するので fps.js を直接直しても消える）
  - 'ar' → 'sp'（シールド）
  - lcol: l.g が無くても落ちない
  - 拾う処理: else → else if(l.g)
  - loop(): update/render/hud を try/catch、例外でも realRAF を続ける
- テスト: wtest/brfreeze.py / brfreeze2.py（own を与えてから FPS.open → mode=2 → start）

## 2026-12-07 一括強化 (bulk3)
- 図鑑の一括合成ボタン → 「⬆ 一括強化（合成n・覚醒a・神化g）」。ダイアログで「やること」を選ぶ: BMODE
  - all: ふつう・キラ・キラキラ全部まとめて合成（[i,k] の組で mergeable(0/1/2)）
  - one: 今の図鑑タブの種類だけ（従来）
  - aw: canAw を awakenOnce で◆10/重複切れまで。god: canGod を godOnce で✦5/重複切れまで（覚醒お守りは1回ごと消費）
- bulkTargets/bulkMost/bulkMode/bulkRun(m)。行は {i,k,kind:'lb'|'aw'|'god',from,to,ok,fail,cards}。演出 tfx に kind を渡す
- stats.bulkm に最後のモード保存。BMK で★◆✦（TT は別スコープで参照不可）
- テスト: wtest/bulk3.py、告知画像 vid/tweet_bulk.png

## 2026-12-07 カード追加の一括購入 (buyn)
- 詳細の「🛒 ○ptで1枚追加」の下に 10枚 / 100枚 / 買えるだけ を追加（.dbuys > .buyrow、data-n=1|10|100|max）
- buyCopy(i,n): max は floor(pt/BUY)。count('buy',n)。2回押し確認(twice)はそのまま
- ui2 レイアウトの移動対象に .dbuys を追加

## 2026-12-07 ほしくず冒険記（オープンワールド・アクションADV）(adv)
- 新ファイル: tools/adv/adv.js, adv.css, three.min.js（three r150 UMD、先頭のconsole.warn行を削除）、three.LICENSE
- fps/apply.py が fps-js の後に three-js / advcss / adv-js を注入。入口はバトル画面 bMenu の advbanner → ADV.open()
- dup.js は scriptごとに1行出る。main は「functions 88」、adv-js は107。'start' の重複は以前からある別script
- pre_fps.html: window.cutout=cutout を追加（※画像カードは soft 判定ばかりなので、結局キャラはカード型スタンド standee() で描画）
- 世界: 480×480、SEG160 の高さ格子 HG（gh() は三角形補間でメッシュと一致）。地域 bio(): 0草原(南西/村) 1森(南東) 2砂漠(北東) 3雪原(北西) 4山(中央)
- 村 VIL(-135,135): 長老ポラリス(メイン)・よろず屋ミオ(回復薬100pt)・掲示板(日替わり討伐依頼)・たき火(回復/記録/昼夜切替)
- 祠 SHR 4つ（推奨Lv5/10/15/20、守護者は既存モデル拡大版）→星のかけら→中央 星見の山の結界解除→ラスボス 星喰らい Lv26
- 宝箱30個(stats.adv.ch)、昼夜8分周期（夜は敵強化＋影ぼし）、ワープは訪れた祠（クリア済み）と村
- 操作: 左半分スティック/右半分カメラ、⚔3連撃・回避(無敵)・属性魔法(elemOf)・ジャンプ・回復薬。PC: WASD/J/K/L/Space/E/Q
- 保存: stats.adv {lv,xp,q,sh,ch,pot,kills,clear,pos,qual,bt,card,tod}。報酬は stats.pt に加算（祠 3000〜7500、ラスボス 10000）
- テスト: wtest/adv1〜5.py（swiftshader で約1/3速なので待ち時間長め）。ADV.debug に spawnEnemy/gh/hurt/press/SHR
- 予告画像 vid/tweet_teaser_adv.png（匂わせのみ）

## 2026-12-07 冒険記リアル化 (adv real)
- adv.js のグラフィックを刷新: MeshStandardMaterial+ACESトーンマップ+sRGB、太陽の影(PCFSoft, QUALで1024/2048)、PMREM環境光、FogExp2、太陽つき空シェーダ
- 手続きテクスチャ(地面/岩/漆喰/屋根/石/木/葉ノーマル)、なめらか地形(SEG200)、区画分けインスタンスの木・岩、風でゆれる草(プレイヤー周辺)
- プレイヤーは人型騎士 mkHuman+animHuman(盾にカード絵 emblem)。長老・ミオも人型。紙人形(standee/paper)は廃止
- 画質: 軽い=影草なし / ふつう=影1024・草9000 / きれい=影2048・草16000。applyQual()で即時反映
- 冒険記が開かない不具合: カード0枚時の alert(iframeで無効)→画面内メッセージに。THREE無しでも ADV.open がエラー画面を出す
- 元ソース: adv/gfx_a.js gfx_b.js gfx_c.js (組込み済み・参考用)、旧版 adv_before_real.js

## 2026-12-07 人型をなめらか化 (adv human2)
- mkHuman を全面置き換え: 形を距離関数(楕円体・テーパー付きカプセルを smooth-union)で定義 → Surface Nets で継ぎ目のない1枚メッシュ(約2.6万三角) → SkinnedMesh で骨(J.*はBone)に重みづけ
- 色/金属感/粗さは頂点ごと(mr 属性、humanMat の onBeforeCompile)。paint=1 のプリミティブは形を変えず色だけ(バイザー・溝)
- 腕は bind 時 ±0.3rad 開いた姿勢。animHuman は従来どおり Bone の rotation を設定
- 形状は HGEO にキャッシュ(オプションごと)。ADV.debug に dist/yaw/pitch セッタ追加
- 元ソース adv/gfx_d.js

## 2026-12-07 全キャラ高品質化 (adv chars v3)
- 共通基盤 gfx_e.js: PB(部品登録)/surfNet(ブロック単位の部品リストで高速化)/rigMesh(骨+皮膚)/skinMat(頂点ごと金属・粗さ・発光・色づけ + シェーダで細部の凹凸: 金属傷/布目/肌/毛・岩)
- 人型: 顔(目・まぶたのくぼみ・鼻・唇・耳・眉)、手の親指、長老=白ひげ・刺繍ローブ、ミオ=長髪。騎士は鋲・金縁など追加。マントは sheen 布
- 敵: オオカミ/カニ/ゴーレムを骨入りなめらかメッシュに(尻尾ゆれ追加)。スライムはクリアコートの透明ジェル
- 生成形状は IndexedDB(hoshiAdvGeo、GVER で版管理)にキャッシュ → 2回目以降は読み込みのみ。形を変えたら GVER を上げる

## 2026-12-07 冒険記 公開
- main へ push(GitHub Pages)。告知画像 vid/tweet_adv.png

## 2026-12-07 冒険記 軽量化 (perf)
- 自動解像度: フレーム時間を監視し描画解像度を55%〜100%で自動調整(setRS/rsc)
- 影を1フレームおきに更新、HUD更新を3フレームに1回、PMREM(環境光)更新を間引き
- 木・岩にLOD: 近い区画(<105m)=高品質 / 遠い区画=簡易形(三角形約1/4)、250m超は非表示。区画は80m
- キャラ形状の格子を粗く(人.016→.02 等。法線は距離関数の勾配なので見た目ほぼ同じ)、GVER=g4
- 質感シェーダ: 10m超から凹凸計算を省略(距離フェード)、使う成分だけ計算
- 草の本数 9000/16000 → 6000/11000
- 効果(ソフトウェア描画): 812k→523k 三角形/フレーム

## 2026-12-07 冒険記 斬撃・効果音・怯み・スタミナ
- 斬撃エフェクトが背後に出ていた: slash() の rotation.z を -π/2-len/2 に修正(向いている方向に出る)
- 剣の効果音: ユーザー提供mp3(0.52秒に切出し・mono32kHz)を base64 で adv.js に埋め込み(SWB64)。swLoad()/swPlay()、open()で読み込み。読めない時は従来の合成音
- 怯み弱体化: 怯み0.28→0.14秒、怯み後1.1秒は再び怯まない(stagCD)、ノックバック7→4.5
- スタミナ: 剣1〜2撃目13、3撃目22消費(前は4)。使用後0.55秒は回復停止(回避は0.5秒)。8未満では攻撃不可で「スタミナ切れ」表示

## 2026-12-07 冒険記 横画面・ミニマップ・ダブルタップ拡大
- 横画面バグの原因: メインCSSの `.npc`(NPC一覧: display:flex;width:100%;背景)が冒険記のNPCラベルに当たっていた。`.abar/.ach/.arow` も同名衝突 → advnpc/advbar/advch/advrow にリネーム。**冒険記のクラス名は a〜 でもメイン側と衝突しないか確認すること**
- 横画面(orientation:landscape & max-height:520px)用CSS: 会話ウィンドウを左下へ(右はボタン領域を避ける)、クエスト表示をミニマップの左、ボタンを0.88倍、ボスバー上寄せ
- ミニマップ: 132px、地図を384px高解像度化(陰影・砂浜・水深)、色管理で暗かった(linear→sRGB変換)のを修正、視線の扇形・大きな自分の矢印・縁取り付き敵/宝箱/祠アイコン、Nを強調
- ダブルタップ拡大: touch-action:manipulation(#adv全体)、touchendのダブルタップをpreventDefault(会話/モーダル以外)、gesturestart等も抑止(zoomGuard)

## 冒険記: ミオ立ち絵・タイプライター会話
- adv.js: PORT マップ(名前→webp data URI。現在 'よろず屋ミオ' のみ)。showTalk で .aport 画像を名前の上に表示、34ms/文字のタイプライター。タップでスキップ(finishType)、選択肢はタイプ終了後に表示。
- adv.css: .atalk.typing .aport = ピコピコ(apk .36s)、.settle = 終了時のぽんと跳ね(apn)。横画面は .atalk の overflow を外して立ち絵が切れないようにした。
- ワールド内の3Dミオは変更なし。他NPCは立ち絵なし(PORTに追加すれば出る)。
- 立ち絵サイズ調整: 縦 height min(27vh,230px)、下半分(約4.5rem)を会話ウィンドウの背面に。.atalk の背景/枠を ::before(z-index:-1)に移し、.aport は z-index:-2。横画面は 150px。

## 冒険記 大型アップデート(広大マップ・町・ランドマーク・装備・ストーリー)
- マップ: SZ=1500(面積約10倍)、HALF=750、SEG=375、CELL=4。HGは initH() で遅延生成(buildWorld冒頭)。ground テクスチャ repeat=340。instChunks のキーは *100。木の試行 245000(バイオームは10m格子 BQ でキャッシュ)。宝箱90個。
- 配置は fitLand() が候補地の周囲を調べて陸地へ自動補正(TOWNS/SHR/LMS/START)。ROADS(街道)は H() で最低高さ1.3まで盛り上げ、水で分断されないように保証。tcol で道の色。
- TOWNS: ホシミ村(開始)/若葉の里ミドリ/砂の街ソラ/雪あかりの里ユキミ。buildTowns で家6軒・街灯・たき火・掲示板・長老/店。START=目覚めの浜(buildStart)。LMS=ランドマーク18(風車・塔・大樹・野営地・遺跡・洞門・オアシス・石碑)。発見で+200pt(A.lm ビット)、野営地は休憩&ワープ、石碑3つで物語のヒント(A.ob)。
- 装備: A.eq={w,s,h,a}(GEAR表)。最初は丸裸(mkHuman の ar=0 で肌+パンツ、ar=1 布の服、ar≥2 は鎧)。素手は攻撃×0.5。防御は pDef()。buy/giveSet→rebuildPlayer(ジオメトリは IndexedDB キャッシュ、GVER='g5')。
- ストーリー: A.ms(0目覚め→1長老→2腕試し(A.tk)→3鍛冶屋→4自由探索)、A.rg(町ごとの出会い/報告)、A.sq(町ごとのお願い)、MEM(祠クリア時の記憶)、FINTRO(最終戦前会話)。順番は自由。objective()/questText() が道しるべ(📍)を出し、☰→目的地で選択。
- マイグレーション(migrate): 旧セーブ(A.v!==2)は座標・宝箱をリセット、進行があれば ms=4 とレベル相応の装備を付与。タイトルに「最初からやり直す」。
- ダッシュ: 移動し続けると最大×1.4(P.runT)。

## 遠景の軽量化(1フレーム約78万→約25万ポリゴン)
- 地形を25セル(100u)タイルに分割。近く(135u以内)=フル、遠く=5セル間引き。全体を覆う低解像度の下敷き(y-0.7)でひび割れを隠す。world.tiles、loop()内で8フレームごとに切替。
- 木・岩チャンク: 近距離(hi)<90、遠距離(lo)<200、それ以外は非表示(花はhiのみ)。
- NPC(SkinnedMesh)は95u以上離れたら非表示・アニメ停止(frustumCulled=falseで常時描画されていた)。

## 冒険記: 全員リセット・金貨・ワールドマップ
- migrate(): A.v!==3 なら冒険の記録を全消去(qual/card のみ保持)。A.v=3。ptは触らない。
- 独自通貨「金貨」: A.gold。givePt(v)は A.gold に加算(count('adv')は従来どおり)。店・報酬・宝箱・討伐などの表示は「金貨」、HUDは左上の🪙。ガチャのpt(stats.pt)は冒険では増減しない。
- ミニマップをタップ→openMap(): 全画面ワールドマップ。ドラッグ移動・ピンチ/ホイール/＋－で拡大縮小・📍現在地。marks(…,mini=2,fo) で世界座標描画。mapImg は512px。

## 2026-12-08 ミオ立ち絵 表情差分・口パク・まばたき
- 素材(ユーザー提供の1455x2048 JPG 22枚: 体2・顔(髪+目)11・口9)を dev/tools/adv/mio_build.py で 0.4倍WebP化 → adv/mio/mio.js(MIO定数)。adv.js に PORT/MX/mioBuild/mioSet/mioTalk/mioTick を追加(旧PORTの1行は `let typeT=0;` も含んでいたので注意)。
- 合成は CSS `mix-blend-mode:darken`(体の上に目レイヤー・口レイヤーを重ねる)。体は白背景を端からのflood fillで透過。'shy'のみ体b1(頬赤め)。
- セリフ配列の3番目に表情キー: n/e/sad/half/smile/side/wink/wow/cry/shy。省略時 n。台詞表示中は4文字ごとに口が開閉、停止で閉じ口、2〜5秒おきにまばたき(smile/wink/cry/shyは除外)。
- ミオの店セリフに表情を付与(挨拶smile/購入wink/金貨不足sad/所持上限wow)。ADV.debug.talk で試せる。wtest/w9.py。
- index.html 約9.4MB。

## 2026-12-08 ほしくずマート(ショップ)の店員ミオを新立ち絵に差し替え
- mart/male.js の末尾近く(storeBuild上書きの直後)に新ミオ処理を追加(MIO3定数=冒険記と同じ素材)。※pre_fps.htmlのmart2〜5区間はinject.pyが毎回上書きするので、そこに書くこと。
- storeSvg を再上書き: 女性店員のとき、旧 `<g class="cbreath">`(SVG絵)を非表示プレースホルダに置換し、SVGを前後2枚(背景/カウンター)に分けて間にHTMLの `.mio3>.mhead`(体+目11+口9を darken で重ねた<img>群)を挟む。男性店員(レン)は従来のまま。
- 状態は既存の scene.dataset(face/eye/look/mo/mouth/blush)をMutationObserverで読んで切替: joy→smile, wink→wink, wide→wow, angry→half(+mPout=口2), shy→shy(+頬b1), wet→cry, soft→e, eye=shut→blink, half→half, look→side。口パク mouth=1→口19、2→口0、mSmile→口5、mO→口18。
- 恋愛シミュ「星降る九日間」の立体ミオ(WebGL)は旧絵のまま(未対応)。
- wtest/w10.py で全表情のスクショ確認。
- 修正: 旧CSS `#store .scene[data-face] .e-half{opacity:0!important}` と新ミオの画像クラス `e-half` が衝突し、むくれ顔などで目が消えていた → 新ミオの目レイヤーは `ne-` 接頭辞に変更。まばたき(閉じ目)は薄い14番ではなく9番(smile)を使う(店・冒険記とも)。口2(ト字)はむくれ(mPout)専用。
- 怒り口(口2)をユーザー再提供の576px素材に差し替え(mio_build.py の OV。素材順は ORD で固定)。
- 怒り口は透過PNG(3af7af1b, 原寸座標)に再差し替え。
- 修正: 目レイヤーの切り出し範囲が口の手前(y880)で切れ、照れ(15)/泣き(13)に描き込まれた口が欠けていた → y985まで拡張し、本体の透明部分にはアルファでマスク(mio_build.py)。
- 口2(ト字)は本当に怒っている時だけ: 店では face=a かつ怒りマーク(x)が出ている時のみ。それ以外のむくれ(mPout)は口19。冒険記の困り/半目/横目の閉じ口も口19に変更。

## 2026-12-08 バトロワ壁埋まり修正
- 原因候補: よじ登り(P.clm)の終盤で前方1.3mを当たり判定なしで進むため、薄い壁/隣の高い壁の中に着地すると、move()が全方向ブロックで抜け出せなくなる。
- 修正(fps/fps_pre_world.js。バックアップ fps_pre_world_before_unstick.js): ①よじ登りの前進は着地点が solid でない時だけ進む ②unstick(e)を追加: 壁の中(solid)にいたら半径0.5〜8mの最寄りの空きへ移す。プレイヤー(stanceStep)とBOT(bot()冒頭)で毎フレーム判定。
- テスト wtest/w12.py(プレイヤーとBOTを壁の中へ移動→0.7秒後に脱出)。

## 2026-12-10 パック工場: 🌀エターニティ（インフィニティの上・4段階め）
- 名前候補: エターニティ(永劫)/シンギュラリティ/オムニバース/ジェネシス/アポテオーシス → 「エターニティ(永劫)」採用。通貨「🌀P」。
- pre_fps.html の inc-js(OLDCの直前にコード追加、バックアップ pre_before_eternity.html)。状態 S.et/ep/epAll/ie(この周に得た∞P)/etT/etn(6枝×20)。
- 解放: タブ「🌀永劫」はインフィニティ3回で出現。エターニティは ie>=ET_MIN(2e4)で可能。獲得 floor(sqrt(ie/2e4)×etEff.ep)。
- リセット: ∞P・∞ツリー(記憶で選んだ枝以外)・インフィニティ回数(開幕枝で+10/個から再開)・★✦カード🌳研究。実績・順位は残る。
- 効果: 1回ごとに全体の生産+1000%(calc)。永劫ツリー: 生産×20/∞P×3/🌀P×1.5/開幕/記憶(∞ツリー枝を残す・後半🌀P×1.2)/自動(自動エターニティ・∞ツリー自動購入・後半生産×3)。
- trOpen を汎用化(trB=枝数で放射配置)。ET設定オブジェクトで再利用。実績: エターニティ1/3/10/30回・🌀P10/100/1000。
- Firebase新パスなし(順位には未追加)。テスト wtest/w13.py。告知画像 vid/tweet_eternity.png。

## 2026-12-10 パック工場 UI刷新 v2（ネオンHUD/グラス）
- pre_fps.html の inc 用<style>末尾に「UI刷新 v2」ブロックを追加(旧CSSの上書き。バックアップ pre_before_uiv2.html)。背景=星空+走査線、見出しグラデ、数字は発光、行カードは左アクセントバー+グラス+非対称角丸、購入ボタンは発光、ダイアログ・ツリー全画面も統一。
- タブ: アイコン+ラベルの横スクロール(選択タブを中央へ)。パックに オーラ(.paura)と回転リング(.pring)を追加(html.lite では停止)。
- JS変更は open() のタブ生成・パックHTML・build() のタブスクロールのみ。ロジックは不変。テスト wtest/w14.py(各タブのスクショ)。

## 2026-12-10 ミオの公式プロフィール
- mart/male.js(Mio3ブロックの後、「// 切り替え」の前)に追加。ショップの #romentry の下に「📖 ミオのプロフィール」ボタン(女性店員のときのみ)→全画面 #miopf。立ち絵タップで表情+ひとこと5種が切り替わる。window.MIOPF() で直接開ける。バックアップ mart/male_before_profile.js。
- 設定(PF配列)。絵(焦げ茶セミロング・オレンジのインナー・星のヘアピン・紺エプロン+名札)と既存セリフ(わたし/あなた/敬語/星が好き/休憩中にパック/前髪)に合わせて作成。ユーザーから具体的な指定が無かったので、年齢24歳・誕生日7/7・身長160cm・苦手=暗所(停電シーン対応)などは仮案。変更は PF 配列を編集。
- テスト wtest/w15.py。

## 2026-12-11 ミオ立ち絵 v2: ユーザー作成の透過済み「表情つき全身PNG」に差し替え
- 素材: ユーザーが背景透過した1455x2048のPNG 11表情(n/e/sad/half/smile/side/wink/wow/shy/cry/angry。泣きはユーザー版)。adv/mio_build2.py → adv/mio/mio2.js(MIO={W,H,frames{},mouth{}}、約600KB)。旧 mio_build.py/mio.js(体+目パーツ方式)は不使用(残置)。
- 口パクは口パーツ(白背景JPGの白を透過化。怒り口2はユーザーPNGのアルファ)を通常ブレンドで重ねる。閉じ口は絵に描き込み済みなので重ねない(MXの閉じ口指定は無効)。まばたきは'smile'フレーム(NOBLINK: smile/wink/cry/shy/wow/angry は無し)。
- adv.js: MIO定数+mioBuild/mioDraw を差し替え(バックアップ adv_before_mio2.js/css)。adv.css: .mm は normal、.me は未使用。
- mart/male.js: MIO3 を同データに差し替え、sync() はフレーム切替(怒りは 💢 emote が出ている時だけ 'angry' フレーム。mO→口18、mouth=1→19、2→0 を重ねる)。プロフィール画面もフレーム方式。バックアップ male_before_mio2.js。
- 頬赤め体(b1)の独立切替は廃止('shy'フレームのみ赤め)。テスト wtest/w9.py(冒険記) w10.py(ショップ) w15.py(プロフィール) w16.py(口の拡大)。
- index.html 約10.4MB(上限16MiB)。

## 2026-12-11 ミオ(女性店員)の声 10本
- ユーザー提供のm4a(ファイル名=セリフ)を mart/voice_data.js の末尾に window.__voiceDataF として追加(キー=句読点・空白を除いたセリフ。値は文字列、または複数テイクの配列→ランダム)。バックアップ voice_data_before_mio.js。
- mart/male.js の window.__voice を女性にも対応(clerk!=='m'なら __voiceDataF)。完全一致でなくても、10文字以上のキーなら行の先頭/末尾一致で再生(例: 「A賞！…おめでとうございます！」)。キャッシュキーは 'f:'/'m:' で分離。
- 収録: いらっしゃいませ/こんばんは。いらっしゃいませ。/はい、なんでしょう？/そんなに見られると照れます。/えっ、いいんですか？ うれしいです！/来てくれるのを待ってました(2テイク)/ポイントが少し足りないみたいです/またのご利用をお待ちしております(=しています)/おめでとうございます。
- ゲーム側: tier0のpoorを「ポイントが少し足りないみたいです。」に、tier0 talk に「はい、なんでしょう？」、tier1 pm に「来てくれるのを待ってました。」を追加(pre_fps.html。バックアップ pre_before_miovoice.html)。
- 声が無い代表: 「ありがとうございます！」など。追加依頼5本(ありがとうございます！/いつもありがとうございます！/おはようございます！ 今日も早いですね。/わたし、実は星を見るのが好きなんです。/休憩中にパック開けてるんですよ。内緒です。)。録音が届いたら voice_data.js に追加。テスト wtest/w17.py。index.html 約11MB。

## 2026-12-11 ミオ親密度「おためし」(初期ボイスを聞けるように)
- ショップ最上部に「🎚 ミオの親密度（おためし）」(select)。いまの親密度以下の段階を選ぶと、そのころのセリフ・ボイスになる。「（いま）」で元どおり。女性店員のときのみ。
- 実装: pre_fps.html の favLv() を stats.favOv(下げる方向のみ。上限は favReal)で上書き。stats.fav・お礼(l.got)は不変。window.mio に FAV/favReal/favLv を公開。UI は mart/male.js(shopDraw ラップ。「// ── レンの声」の直前)。stats.favOv は saveStats で保存(null=解除)。バックアップ pre_before_favov.html / male_before_favov.js。
- テスト wtest/w18.py。

## 2026-12-10 店員ボイスのエコー除去+ノイズ除去
- 原因: __voice が out(=マスターのコンボルバーリバーブ経由)に接続されていた。sfxG(ドライ)へ変更。ゲインはミオ1.0/レン1.3(ノーマライズ後ピーク保護)
- ミオ録音10本を ffmpeg(highpass80/afftdn/gate/無音トリム/loudnorm -16)で処理し voice_data.js に再埋め込み。処理済みは dev/tools/vid/mio_voice/。元は voice_data_before_denoise.js

## 2026-12-10 昇天ボタンが押せない不具合の修正
- 原因: UI v2 で .iasc/.iinf に overflow:hidden を付けた結果、flex列の中で高さ0近くまで縮み、ボタンが下の行に隠れて押せなかった。`flex-shrink:0` を追加(超新星・インフィニティ・エターニティも同じ)。wtest/w19.py で elementFromPoint がボタン自身になることを確認

## 2026-12-11 ミオ本体をptで購入(持ち歩き)
- ショップ最下部「✨ ミオを連れて歩く」。価格 MIO_PRICE=1e290(ゲームのカンスト値CAP)。カードは付与しない。購入で stats.mioCo=1
- male.js: #mioco(画面左下に固定のミオ、タップでおしゃべり+声)。stats.mioOff で「おるすばん」切替(ショップの miotog)
- pt表示を ptF()(万/億/兆…無量大数、超えると 1.00e290)に変更。mart.js の割引対象から miocard を除外
- 現状 1e290pt を稼ぐ手段はない(実質購入不可)。テスト: wtest/w20.py

## 2026-12-11 ミオ両替所(パック→pt)
- インクリメンタル「永劫」タブ下部に「🌟 ミオ両替所」。所持パックの1%をptに両替(パックは0に)、4時間に1回(実時間)、パック1e6以上で可。stats.mioX={t,n,tot}。定数 MX_RATE/MX_CD/MX_MIN(pre_fps.html)
- 1e290pt(ミオ本体の価格)まで: 最大でも1回 1e288pt なので理論最短は約100回×4時間≒17日以上。調整は MX_RATE/MX_CD
- クラス .imx(.iasc/.iinf と別。updRows の querySelector と衝突するため)。テスト wtest/w21.py

## 2026-12-11 新作「天球儀 ─ 宇宙をぜんぶ集める」(3Dインクリメンタル)
- tools/cosmos/cosmos.js(CSS・UI込み、three.min.js を共用)。apply.py が adv-js の後に <script id="cos-js"> として注入、バトルタブにバナー(COSMOS.open())
- 6スケール(惑星/恒星/銀河/銀河団/宇宙の網/宇宙)。各スケールの総数 N=1e9*10^(3.6t)(t5で1e27)。タップ/船団(5種)/強化(3系統)/図鑑/再誕(暗黒物質DM)/DMショップ。前スケール30%で解放、完全収集で全体×3。放置8hまで
- 3D: Points でスケールごとの天体配置(惑星は恒星系+公転、渦巻銀河、銀河団、宇宙の網、泡宇宙)。収集率に応じて点が点灯
- 保存: localStorage 'hoshi_cosmos'(クラウド同期なし。stats.* は未使用)
- バランス: wtest/w23.py のボットで検証(理想プレイ: 惑星8分〜宇宙完了 約11日)。定数 tools/cosmos/cosmos.js の TI.forEach 行(N/V/Cb/gk)
- 告知画像 vid/tweet_cosmos.png。テスト wtest/w22.py

## 2026-12-11 新作「ほしくずの果て」(スローバーン/アンフォールディング型・独立ゲーム)の第1スライス
- 方向性(ユーザー指定): スローバーン、アンフォールディング、多層プレステージ。宇宙テーマ、ミオが導く、約半月、マルチプレイ、クラウド同期、既存ゲームとは独立(同じブラウザ)。
- ソース: dev/tools/hate/src.html + frames.json(ミオ6表情)→ `python3 dev/tools/hate/build.py` で hate/index.html を生成(単体HTML、Pagesでは /hate/)
- 実装済み(第1層「ほしくず」〜第2層の入口): ボタン1つから開始 → 袋(上限)→ミオ登場 → 世界タブ解放 → 見習い → 観測所 → 望遠鏡 → 光 → 集光鏡 → 夜明け(プレステージ)。夜は光2倍(端末の時刻)。夜明け3回で「つづく」。理想プレイで約4日分(wtest/w24.py のボット)
- マルチ(Firebase RTDB、同じプロジェクト、新パス hate/): 世界の合計ほしくず(.sv increment、60秒ごとに送信、1回5000まで)で世界ボーナス(灯り8段階、+3%ずつ)、ランキング(hate/rank、score)
- クラウド同期: ほしくず召喚録の hoshi_net(同じオリジン)にアカウントログインがあればそのトークンで hate/saves/$uid に保存。なければ匿名(ランキングと世界のみ)
- database.rules.json に hate/ ブロックを追加済み。**Muse AI にルールの公開を依頼する必要あり**(未依頼)
- 未実装(今後): 第3層以降(星座/天球儀/時間…)、半月ぶんのコンテンツ、ミオの声、告知
- 注意: 天球儀(cosmos、3Dインクリメンタル)は方向性違いで保留。main に出てしまっている(要判断)

## 2026-12-11 新作プロトタイプ「ぜんぶ集める ─ 宇宙のほしくず回収員」(3D一人称・作業型インクリメンタル)
- 設計基準 dev/hoshi/DESIGN_3D_INCREMENTAL.md に沿った最初の試作。「宇宙の星・惑星・恒星をぜんぶ集める」の第1区画(小石の野原)
- ソース dev/tools/star3d/src.html → `python3 dev/tools/star3d/build.py` で star3d/index.html(three.min.js とミオ3表情を埋め込み、約800KB、独立)
- 内容: 一人称(左スティック移動/右ドラッグ視点/右下ボタン)。道具=素手(タップで1個)→ちりとり(歩くだけで前方の石を集める)→掃除機(押している間、扇状に吸う)。小石は簡易物理(重力・バウンド・吸引の追尾)。袋に容量、回収ポッド(奥)で自動売却、🛒で強化(袋/足/売値/吸引力)、ドローン(自動回収)。ミオが無線で案内。全回収で「つづく」(次区画は未実装)
- 保存 localStorage 'hoshi_star3d'。マルチ/クラウドは未実装(ほしくずの果ての hate/ 基盤を流用予定)
- テスト wtest/w26.py(headlessのみ、実機未確認)

### 追記: star3d を「宇宙の恒星 1秭(1e24)ぜんぶ」へ拡張(区画システム)
- 区画1 小石の野原(徒歩、素手→ちりとり→掃除機)→区画2 恒星の海→3 星団→4 銀河→5 銀河団→6 宇宙の網。区画2以降は宇宙船で3D自由飛行し、重力ビームで天体を吸う
- 1個が表す恒星数 U=[-,10,1e6,1e11,1e16,1e21]、各1200個 → 全部集めると約1.2e24(推定10^22〜10^24個)。表示は 万/億/兆/京/垓/秭
- 区画ごとに強化レベル(S.up[s])、売値/コストは区画の値で拡大(fcost)。次の区画は UNLOCK 額で解放。区画の移動はショップから
- 注意: 区画ごとの所要時間は未調整(まだ短い)。演出・音・効果は簡易

### 追記: star3d を単一エリア・本物の1e21へ作り直し(2026-12-11)
- 区画/1200個バンドルを廃止。宇宙空間ひとつで、道具の秒間収量(手1→網12→ビーム150→井戸2e3→じょうご3e6→ハーベスタ5e10→圧縮8e15)×強化1.38^Lv で恒星を実数で集め、1e21(10垓)到達で終了画面。
- 経済は dev/hoshi 外の sim3.py(理想プレイ約9日)の係数 F=[1,1,3,30,200,600,1000] を移植。自動回収機・買取価格・貨物室・推進器あり。おるすばん50%(最大12h)。
- 描画: カスタムシェーダの恒星6500点(瞬き・スパイク)、天の川スカイドーム、星雲スプライト、母艦、ビーム/井戸/衝撃波、火花、集めるほど宇宙が暗くなる。音はWebAudio(うなり+ブリップ+チャイム)。
- ソースは dev/tools/star3d/{part_head.tmp,core.js} を結合して src.html を作り build.py でビルド。テスト wtest/w28.py。

### 追記: star3d を本編の「バトルタブ」バナーへ統合 + やること追加(2026-12-11)
- star3d/embed.js(mkembed.py が src.html+three を iframe srcdoc に埋め込む)を apply.py が注入。バナーは旧天球儀の位置に置換(STAR3D.open/close、✕もどる)。apply_before_star3d.py がバックアップ。three は別realmだと WebGL2判定が崩れるため iframe 内に同梱。
- 追加要素: 天体12か所の発見(+5%/個・近くはホットゾーン×2・方位コンパス)、超新星(近づいて回収)、彗星(照準を重ねて回収)、任務(5種ローテ)、推進器強化。

### 追記: star3d にスキルツリー/アップグレード大量追加 + 最大4人マルチ、天球儀を削除(2026-12-11)
- 天球儀(dev/tools/cosmos と tweet_cosmos.png, w22/w23)を削除。バナーは star3d のみ。
- パネルは1枚3タブ(ショップ/スキル/マルチ)。ショップは道具・強化(射程拡張Lv6追加)/自動回収/その他(買取・貨物・推進器・幸運)。
- スキルツリー4系統×7=28ノード(収集/経済/探索/自動)。SP=星の桁数+任務3回ごと+天体発見+超新星(最大10)。効果は ym/cm/aum/tsx/sk() で各所に反映。
- マルチ: Firebase RTDB `star/rooms/$code/$uid`(PUT毎0.9秒+GET)。ルームコード5文字、最大4人(参加時に2回GETして動いている人数を数える)。仲間が150m以内で収量+20%/遠くても+5%(TM)。ルーム中の超新星は時刻(90秒枠)+コードのハッシュで全員同じ場所。エモート4種。ログインは hoshi_net(アカウント)があれば共用、なければ hoshi_star_net の匿名。
- database.rules.json(ルート/dev/hoshi両方)に `star` ブロック追加(dev側には hate も同期)。**Muse AI にルール公開の依頼が必要**。
- テスト: wtest/w31.py(Firebaseをモックして2人合流・スキル・タブ)。mkembed.py: 変数名 FBX (mk.py が `const FB={key:'` の出現数を数えるため衝突回避)。

### 追記: star3d を「STELLAR HARVEST ─ 10垓の星を刈る」に改名(2026-12-11)
- タイトル/バナー文言変更、告知画像 dev/tools/vid/tweet_stellar.png(wtest/w32.py で生成)。

### 追記: STELLAR HARVEST を下部タブ「STELLAR」に(バナー廃止、2026-12-11)
- embed_tpl.js が #tabs に data-tab=star ボタンを追加(工場タブと同じ capture クリックで全画面起動)。アイコンは星。apply.py のバトルバナーは削除。テスト wtest/w33.py。

## フレンド追加(pre_before_friends10.html)
- 119十字架_mania(UR,3980,力99,x:granny_gn) 120エイージャ(SSR,1484,力90,x:eiija64825) 121らい。(UR,3659,力98,x:lai_p01)。C=122。画像は add10.py(480x720ぼかし背景)。告知 vid/tweet_friends10.png。テスト wtest/fr10.py

## ミオの絵をイラストに統一(pre_before_mioart.html / adv/adv_before_mioart.js)
- カード「ミオ」(IMG 99・2か所に定義あり)をイラスト(frames.json の wink)+星空グラデ背景の480x720に差し替え。
- 冒険記のよろず屋ミオ: 3Dモデルを scene と world.humans から外し、MIO.frames.n のスプライト(mioSprite、sRGB・fogなし)に。モデルを visible=false にしても距離で再表示されるので remove が必須。テスト wtest/w34.py
- 宣伝画像 vid/tweet_game.png を再生成(wtest/promo.py)。

### 追記: STELLAR HARVEST 横画面対応(2026-12-11)
- part_head.tmp 末尾の @media(orientation:landscape)and(max-height:560px) でHUD/ボタン/パネルを再配置。パネルの「とじる」を sticky、背景タップでも閉じる。テスト wtest/w35.py(852x393)。

### 修正: STELLAR HARVEST のパネルがスクロールできない(2026-12-12)
- 原因: window の touchmove ハンドラが常に preventDefault していた。パネル表示中は return。.bx に touch-action:pan-y。テスト wtest/w36.py(CDPで実タッチドラッグ)。
