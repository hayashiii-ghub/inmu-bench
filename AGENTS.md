# AGENTS.md

お題、ルール、結果は [README.md](README.md)。ここには1回分の手順と、守ることだけを書く。

## 1回分の手順

`<回>` は `<開始日>-<モデル>`（例 `2026-12-22-opus-5-6`）。

1. `~/work/sandbox/<日付>/<名前>` に空のフォルダを作り、`tasks/dance/dance.mp4` だけを写す。このリポジトリの中では作らせない（前の回の答えが見えるため）。
2. ネット検索を切り、考える深さ（effort）をいちばん上にして、そのフォルダで新しい会話を始め、動画と `tasks/dance/prompt.txt` の文だけを渡す。返事が終わった所までを結果にし、続けて注文しない（1ショット）。
3. 納品されたら、直さずに `runs/<回>/app/` へ写す。
4. 会話の記録（Claude Code なら `~/.claude/projects/` の下の `.jsonl`。標準では30日で消える）と中間ファイルを `.archives/<回>/` へ写し、`node measure.mjs <記録.jsonl>` で時間と使用量を出す。
5. 0.8・3.5・4.1・4.8・7.3・10.0・13.7・16.0・21.2・23.0・27.7・29.4 秒の画面を元の動画と並べた画像を作り、`.archives/<回>/` に置く。README に載せる `runs/<回>/compare.jpg` は 0.8・10.0・21.2・27.7 秒の4場面で、上を元の動画にする。
6. サイト用に、完成品を曲つきで録画し（前の回の撮り方は `runs/2026-12-22-opus-5-6/tools/shot/movie.mjs`）、次の命令で軽くして `runs/<回>/web.mp4` に置く。作った範囲だけでよい。`tasks/dance/web.mp4` も、お題の動画から同じ命令で作った物。
   ```
   ffmpeg -i <録画> -vf "scale=1280:720:flags=lanczos,setsar=1" -c:v libx264 -preset veryslow -crf 30 -pix_fmt yuv420p -g 30 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 128k -map_metadata -1 -movflags +faststart web.mp4
   ```
7. `runs/<回>/record.json` に書き、README の結果の表に1行足す。`name` は画面に出すモデルの名前、`range` は作った範囲がお題の動画の何秒から何秒までか。1コマずれると見比べられないので、場面の変わり目で合わせる。使った道具で測れない数字は書かない（表では「—」になる）。今のルールと違う回には、`status`（参考記録など）と、サイトの表の下に1行で出す `remark`（違いと、数字に入れていない物）も書く。完成品に、外から時刻を渡して1コマを描かせられるなら、前の回にならって `live.js` も置く。
8. `.archives/<回>/` を ZIP にして `~/work/drive/archive/inmu-bench/` に置き、クラウドの大きさが手元と同じか確かめる。

## サイト

README は GitHub で読む人の物、トップページは初めて来た人の物と分けてある。トップページの並びと文は `site/src/page.ts` に書き、README の節をそのまま流さない。

次の物は元の方を読んで組み立てるので、`site/` には写さず、元を直す。

- README：前書き（画面に出すのは1文目だけ）、「ルール」、「利用条件」（three.js の一言は除く）。
- `runs/<回>/record.json`：表の数字と、表の下の1行（`status` と `remark`）。`runs/<回>/` を足せば表に載り、`web.mp4` があれば見比べる画面にも出る。
- `tasks/dance/`：お題の文と動画、場面の名前、原曲の表記。

動かし方と決まり：

- 最初に映すのは、いちばん新しい回。`record.json` に `status`（参考記録など）を書いた回は、後ろに回る。
- 1つの回を指す URL は `https://inmu-bench.shigoto.dev/#<回>`。`#` が無いと、新しい回が増えたときに映る物が変わるので、動画の説明などには `#<回>` まで書く。
- 動かす：`docker compose run --rm --service-ports dev bun run dev` で http://localhost:8798/ を開く。初回は先に `docker compose run --rm dev bun install --frozen-lockfile`。
- 検査：`docker compose run --rm dev sh -c 'bun run check && bun run test && bun run cf:build:production'`。
- 公開：`main` への merge で Workers Builds が行う（`inmu-bench-site` → `inmu-bench.shigoto.dev`、本番の workers.dev は閉じている）。`site/` の中で `bun run check && bun run test && bun run cf:build:production`、続けて `node node_modules/cf/bin/cf deploy --prebuilt --mode production --worker inmu-bench-site` を動かす。
- 書体のファイルには、ページに出る字しか入っていない。ページに新しい字が増えるとテストが落ちるので、足りない字を足して作り直す。
  - 本文と見出し（`gothic.woff2`・`mincho.woff2`）：`site/` の中で `uv run --offline --with fonttools fonts.py <足りない字>`。元の書体は `~/work/projects/shigoto-video/` にあるので、Mac で動かす。
  - ロゴとお題の文（`paint.woff2`）：`paint.txt` に字を足し、Google Fonts の `css2?family=WDXL+Lubrifont+JP+N&text=<paint.txt の中身>` から取り直す。
- 見た目は、説明の動画に合わせてある。紺の地に白い字、左の元の動画と右のコードを分ける白い縦線、名前の札。目立たせる順は、見比べる画面、2つの入口、結果と試し方。白く塗るボタンは、1つの画面に1つを目安にする。
- 最初の画面には、スマホ（390×664）では説明と2つの画面、パソコン（1440×790）ではさらに再生ボタンまでを収める。
- 2つの入口の絵は、`site/src/video.jpg` が YouTube のサムネ、`site/src/play.jpg` が `/play/` の7秒の「親指」。元が変わったら取り直す。
- 遊ぶページ `/play/` は、`site/src/page.ts` の `PLAY` の回の完成品を、外から1コマずつ描かせて動かす。`app/` には手を入れず、読み込むときに直す（`split.ts`）。曲は4つの部品を別々に返す形に、髪は毛のない頭だけを先に渡す形にする。
- 遊ぶページの重い計算（髪と曲）は、Worker（`prep.ts`）が完成品のコードを読み込んで済ませる。髪の並びは乱数で決まるので、生やす順を変えると別の髪になる。描く物の支度は `load.ts` の `warm` が1種類ずつ済ませ、画面を長く止めない。
- 遊ぶページをほかの回に替えるなら、`split.ts`・`prep.ts`・`load.ts` と、歩ける範囲（`walk.ts`）を合わせ直す。
- SNS で共有したときの画像 `site/public/og.jpg`（1200×630）は、7秒の「親指」を並べた物。最初に映す回が変わったら作り直す。
- 再生まわりを変えたら、パソコンの Chrome と iPhone の Safari（シミュレータで足りる）の両方で、音を切り替えたあと、場面へ飛んだあと、終わりから頭へ戻ったあとに、2本が揃うか見る。片方でしか起きないずれがある。

## 守ること

- `.archives/` は Git に入れない。会話の記録には本人のメールアドレスなどが入っている。
- `tasks/dance/dance.mp4` は書き出し直さない。中身が変わると、前の回と比べられなくなる。
- お題の文かルールを変えたら、それまでの結果は参考記録にする。
