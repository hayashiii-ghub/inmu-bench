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
7. `runs/<回>/record.json` に書き、README の結果の表に1行足す。`name` は画面に出すモデルの名前、`range` は作った範囲がお題の動画の何秒から何秒までか。1コマずれると見比べられないので、場面の変わり目で合わせる。使った道具で測れない数字は書かない（表では「—」になる）。今のルールと違う回には、`status`（参考記録など）と、サイトの説明に1行で出す `remark`（違いと、数字に入れていない物）も書く。
8. `.archives/<回>/` を ZIP にして `~/work/drive/archive/inmu-bench/` に置き、クラウドの大きさが手元と同じか確かめる。

## サイト

README は GitHub で読む人の物、トップページは初めて来た人の物と分けてある。トップページの並びと文は `site/src/page.ts` に書き、README の節をそのまま流さない。

次の物は元の方を読んで組み立てるので、`site/` には写さず、元を直す。

- README：前書き（画面に出すのは1文目だけ）、「ルール」、「利用条件」（three.js の一言は除く）。
- `runs/<回>/record.json`：回の説明の数字と1行（`status` と `remark`）。`web.mp4` があれば、見比べる画面の札と説明に出る。
- `tasks/dance/`：お題の文と動画、場面の名前、原曲の表記。

動かし方と決まり：

- 最初に映すのは、いちばん新しい回。`record.json` に `status`（参考記録など）を書いた回は、後ろに回る。
- `status` が「番外」の記録は、お題のルールの外で作った物（今は Roblox 版の1つだけ）。結果の表には並べず、見比べる画面のいちばん後ろの札で選べるようにする。札の名前は「ブラウザ版」と「Roblox 版」（ブラウザで動く回が増えたら、札にモデルの名前を足す）。札を替えると出る説明は `page.ts` の `about`、時間と条件の違いは README の「番外：Roblox」、絵は `site/src/roblox.jpg`（MV の122・104・166・195秒）。
- 1つの回を指す URL は `https://inmu-bench.shigoto.dev/#<回>`。`#` が無いと、新しい回が増えたときに映る物が変わるので、動画の説明などには `#<回>` まで書く。
- 動かす：`docker compose run --rm --service-ports dev bun run dev` で http://localhost:8798/ を開く。初回は先に `docker compose run --rm dev bun install --frozen-lockfile`。
- 検査：`docker compose run --rm dev sh -c 'bun run check && bun run test && bun run cf:build:production'`。
- 公開：`main` への merge で Workers Builds が行う（`inmu-bench-site` → `inmu-bench.shigoto.dev`、本番の workers.dev は閉じている）。`site/` の中で `bun run check && bun run test && bun run cf:build:production`、続けて `node node_modules/cf/bin/cf deploy --prebuilt --mode production --worker inmu-bench-site` を動かす。
- 書体のファイルには、ページに出る字しか入っていない。ページに新しい字が増えるとテストが落ちるので、足りない字を足して作り直す。
  - 本文と見出し（`gothic.woff2`・`mincho.woff2`）：`site/` の中で `uv run --offline --with fonttools fonts.py <足りない字>`。元の書体は `~/work/projects/shigoto-video/` にあるので、Mac で動かす。
  - 題字（`card.woff2`）：Google Fonts の `css2?family=Bodoni+Moda:opsz,wght@24,600&text=INMUBECH` から取った物。
  - レコードと遊ぶページのロゴの字（`paint.woff2`）：`paint.txt` に字を足し、Google Fonts の `css2?family=WDXL+Lubrifont+JP+N&text=<paint.txt の中身>` から取り直す。
- トップページの画面は1つだけ。線の左に元の動画、右に AI の作った物を重ね、線（`#wipe`）を動かして見比べる。下は、いま映している回の説明と、次にできること3つだけにする。足すときは、先に減らせる物を探す。
- 開いてすぐは再生せず、MV の頭と同じ題字を0.8秒の顔に重ねて止めておく（`#compare.opening`）。押すと題字が消え、作り直した音を出して頭から始まる。Roblox 版では、線の右の BENCH だけがブロックの字になる。線に触ると、題字はあごを隠さないように引く。
- 見た目の手本は、説明の動画。地は紺の1色で、色があるのは映像と絵だけ。段ごとに地を変えたり、枠や帯で囲んだりしない。
- 1画面に主役は1つ。上から、顔と題字、作った AI の名前（Roblox 版では MV の4つの場面）、動画の絵。主役は左に大きく置き、説明は右の同じ所（`--side`）に小さく置く。明朝の大きい字は主役と見出しだけに使う。
- 強弱は、大きさ、白の濃さ（`#fff` と `--sub`）、空きで付ける。塗ったボタンは、いま押してほしい1つだけ。どれかを選ぶ物（版・音・場面）は字だけにして、選んである物に下線を引く。字と地の明るさの差は 4.5 倍以上にする。見た目を変えたら、白黒の写真でも見る順番が分かるか確かめる。
- 結果の表は README にだけ置く。サイトでは、回ごとの説明の中に数字を出す。
- 遊ぶページも、説明の動画に合わせた紺の地に白い字。両方で使う物（書体、ボタンの形、つまみの列）は `base.css`、色と並びは `style.css`（トップ）と `play.css`（遊ぶページ）に分けてある。
- 最初の画面には、スマホ（390×664）でもパソコン（1440×790）でも、説明と画面と再生ボタンまでを収める。
- 「動画で見る」の絵 `site/src/video.jpg` は YouTube のサムネ。元が変わったら取り直す。
- 遊ぶページ `/play/` は、`site/src/page.ts` の `PLAY` の回の完成品を、外から1コマずつ描かせて動かす。`app/` には手を入れず、読み込むときに直す（`split.ts`）。曲は4つの部品を別々に返す形に、髪は毛のない頭だけを先に渡す形にする。
- 遊ぶページの重い計算（髪と曲）は、Worker（`prep.ts`）が完成品のコードを読み込んで済ませる。髪の並びは乱数で決まるので、生やす順を変えると別の髪になる。描く物の支度は `load.ts` の `warm` が1種類ずつ済ませ、画面を長く止めない。
- 遊ぶページをほかの回に替えるなら、`split.ts`・`prep.ts`・`load.ts` と、歩ける範囲（`walk.ts`）を合わせ直す。
- SNS で共有したときの画像 `site/public/og-2.jpg`（1200×630）は、開いてすぐの画面（0.8秒の顔と題字）をその大きさで撮った物。題字の見た目か、最初に映す回が変わったら撮り直す。そのときは名前の番号も上げる（同じ名前だと、SNS が覚えている前の絵が出ることがある）。
- 再生まわりを変えたら、パソコンの Chrome と iPhone の Safari（シミュレータで足りる）の両方で、音を切り替えたあと、場面へ飛んだあと、終わりから頭へ戻ったあとに、2本が揃うか見る。片方でしか起きないずれがある。シミュレータの指の操作は safaridriver で送れる（ボタンは、`pointerDown` のあとに `DELETE /actions` で離すと、本物のタップになって音も出る）。

## 守ること

- `.archives/` は Git に入れない。会話の記録には本人のメールアドレスなどが入っている。
- `tasks/dance/dance.mp4` は書き出し直さない。中身が変わると、前の回と比べられなくなる。
- お題の文かルールを変えたら、それまでの結果は参考記録にする。
