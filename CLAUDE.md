# ほしくず召喚録 プロジェクト引き継ぎ

ユーザーは日本人・iPhoneのみ・Asia/Tokyo。返答は日本語、簡潔に。単一HTMLのガチャゲーム。ユーザーが index.html をGitHub Pagesへ自分でアップロードする。

## 公開アーティファクト(claude.ai)
- 本番 slug 0c6efd77-596a-4b10-99c9-8b3197b19746 (最新 1796990325-a5ef)
- 試し引き版 slug cf3dce65-3b54-4d23-b622-6df970adbc6c (最新 1796990334-70b9)
Claude Code側から公開する場合は同じslugへ publish_files(as: index.html)。公開できない環境ならindex.htmlを渡すだけでよい。

## リポジトリ構成(2026-12-07〜)
- index.html / database.rules.json: 公開用(ビルド成果物をコピー)
- dev/tools: ビルド一式、dev/hoshi: HANDOFF.md 等(hoshi/index.html はgitignore)
- 新環境のセットアップ: `ln -sfn $PWD/dev/tools /home/claude/tools; ln -sfn $PWD/dev/hoshi /home/claude/hoshi`(/home/claude が無ければ mkdir -p)
- ビルド後 `cp dev/hoshi/index.html index.html` してコミット
- 注意: tools/pre_rules.json が欠けているため apply.py は最後の rules 生成で止まる(index.html は書き出し済み)。rules は dev/hoshi/database.rules.json を手で編集
- リポジトリは公開。ソース・音声も見える前提でユーザー了承済み

## ビルド手順(tools/ で実行)
1. 編集対象: tools/pre_fps.html(本体)、tools/mart/{mart.js,male.js,mart.css,voice_data.js,big.js}
2. python3 mart/inject.py  (mart2〜mart5を注入)
3. cd fps; python3 world_patch.py; python3 -I apply.py  → hoshi/index.html を生成(約8.3MB、上限16MiB)
4. node dup.js hoshi/index.html  → main scriptの `functions 88 duplicates []` を確認（scriptごとに出る。'start'重複は既存）
5. python3 mk.py hoshi/index.html trial/index.html  (試し引き版)
※スクリプト内のパスは /home/claude/... 固定。新環境ではシンボリックリンクか sed で調整。
※base64画像行をgrep/printしない(巨大)。
※変更前に pre_before_xxx.html としてバックアップ。

## テスト
tools/wtest の playwright スクリプト(viewport 393x852)。#tut を消してから操作。ヘッドレスなので実機タッチは未検証。

## 毎回のルール
- 【ユーザー指示・必須】大きいアプデのたびに、ツイート文(140字以内)と告知画像(1200×675、vid/tweet_xxx.png)を必ず用意して渡す。小さい更新でもツイート文は出す
- 本番と試し版を両方公開、index.htmlを渡す。GitHub Pages(main)へはClaudeがindex.htmlをpushする(ユーザー依頼 2026-12-07)
- 新Firebaseパスを使ったら database.rules.json 更新とMuse AI依頼文
- チート対策はユーザーが不要と回答済み
- 変更ごとに hoshi/HANDOFF.md に追記

## 新作ゲームの設計基準
- 3D作業型インクリメンタルの設計基準は dev/hoshi/DESIGN_3D_INCREMENTAL.md(ユーザー指定)。新作はこれに従う

## 主要仕様メモ(詳細は HANDOFF.md)
- カード: C=[name,key,rank,power]、own/lv/aw/stats、saveStats()
- 召喚録II: mart/big.js (stats.big、クラウド同期)
- 冒険モード(ほしくず冒険記): tools/adv/{adv.js,adv.css,three.min.js}、apply.pyで注入、stats.adv
- パック工場: pre_fps.html内 inc-js。ツリー v2 は trView/trOpen(全画面 .trfull、✕で閉じる)
- フレンドパワー基準: N=フォロワー数、R≈54-59、SR 83-87、UR 97-100
