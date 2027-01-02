# INMU BENCH

AI に踊りの動画を1本見せて、映像と曲を全部コードで作り直させるベンチマーク。渡す動画と文はいつも同じで、出来は元の動画と並べて見比べる。

動かして見比べるサイト：https://inmu-bench.shigoto.dev/

中を歩いて、曲を DJ できるページ（パソコン用）：https://inmu-bench.shigoto.dev/play/

説明の動画（YouTube、8分）：https://youtu.be/iBdjt_iy9W4

![上が元の動画、下が Claude Opus 5.6 の書いたコードの画面](runs/2026-12-22-opus-5-6/compare.jpg)

上が元の動画、下が Claude Opus 5.6 の書いたコードをブラウザで動かした画面。

## お題

**dance**：[`tasks/dance/dance.mp4`](tasks/dance/dance.mp4)（30秒）を渡し、次の文だけを送る（[`tasks/dance/prompt.txt`](tasks/dance/prompt.txt)）。

> この動画のダンス、見た目、曲など全て完璧にコードで再現して。

動画は YAJU-MC「INMU KING」の MV（修正版）のうち、「お前やりますねすぎ」と歌う大写しから、食堂で皿が顔に当たるまでの30秒。画面を収録した物なので、YouTube の枠を切り落とし、左上の再生速度の表示を周りの色で埋めてある。

## ルール

- 1ショットで作らせる。渡す動画と文はいつも同じで、途中で注文を足さない。
- モデルが返事を終えるまでに作った物を、結果にする。
- 元の映像や音は貼らず、絵も曲もすべてコードで作る。
- ネット検索は切る。ここに載せた答えを、AI が見てしまうため。
- 考える深さ（effort）は、選べるいちばん上にする。Claude なら max。
- 時間と使用量は制限せず、測る。

## 試し方

1. このリポジトリの外に空のフォルダを作り、`dance.mp4` だけを入れる。
2. そのフォルダで AI エージェントを開き、ネット検索を切り、考える深さをいちばん上にして、動画とお題の文を渡す。
3. 返事が終わったら、できた物を開いて元の動画と見比べる。

結果を残すときの手順は [AGENTS.md](AGENTS.md)。

## 結果

| 回 | モデル | 作業時間 | 出力 | 道具を使った回数 | 毎秒のコマ数 |
|---|---|---|---|---|---|
| [2026-12-22](runs/2026-12-22-opus-5-6/)（参考記録） | Claude Opus 5.6・max | 14.8時間 | 493万トークン | 2,710回 | 47〜60 |

参考記録は、お題の文とルールを決める前の回。今のルールとは次の所が違う。

- 途中で注文が2回加わった。
- 渡したのは、YouTube の枠が写ったままの36秒の収録。作る範囲は、足した注文で今のお題と同じ30秒に決めた。
- ネット検索を切っていなかった。ただし、この答えはまだ公開していなかった。
- 元の曲の再現は、納品のあとで頼んだ。表の数字には含めていない（曲の分は 0.9時間、28万トークン、179回）。

作業時間は、AI が動いていた時間。

コマ数は 1280×720 で測った。

## 置き場所

| 場所 | 置く物 |
|---|---|
| `tasks/dance/` | お題の動画と文。`task.json` は、動画の長さ、曲の速さ、場面の名前 |
| `runs/<回>/app/` | 完成品。フォルダごと手元に落とし、`index.html` をブラウザで開く |
| `runs/<回>/compare.jpg` | 元の動画と並べた画像 |
| `runs/<回>/web.mp4` | 完成品の録画。サイトで見比べるための軽い版 |
| `runs/<回>/tools/` | 作業に使ったコード。当時のままなので、中のパスは今の場所と合わない |
| `runs/<回>/record.json` | 時間、使用量、気づいたこと |
| `site/` | 結果を見比べるサイト |

## Roblox 版を自分で組む

同じ MV を、Roblox の中を歩いて遊べるゲームにしたコードが [`runs/2026-12-30-opus-5-6-roblox/game/`](runs/2026-12-30-opus-5-6-roblox/game/) にある。Claude Opus 5.6 が書いた物で、踊りとカメラの動きは 2026-12-22 の回のコードから数字で取り出す。

1. [Roblox Studio](https://create.roblox.com/) と [Node.js](https://nodejs.org/) 24 を入れ、このリポジトリを手元に落とす。
2. Studio で新しい Baseplate を開き、File の「Publish」で自分のアカウントに保存する。一般公開の設定をするまでは、自分しか入れない。
3. Studio の Assistant で「…」→「Manage MCP Servers」を開き、「Enable Studio as MCP server」を入れる。
4. 次の命令を動かす。形と絵を約250個、自分のアカウントに上げながら組むので、初回は10分ほどかかる見込み。終わったら、Studio の「プレイ」で遊べる。
   ```
   node runs/2026-12-30-opus-5-6-roblox/game/build.mjs
   ```

曲だけは、自分で上げる。次の命令でできる `song.mp3` を Studio の Asset Manager から上げ、その番号（Asset ID）を付けて `build.mjs song=<番号>` で組み直すと鳴る。

```
node runs/2026-12-30-opus-5-6-roblox/game/song.mjs
ffmpeg -i song.wav -b:a 320k song.mp3
```

Mac で作った。Windows では試していない。

## 利用条件

- 原曲：YAJU-MC「INMU KING」。[MV](https://www.youtube.com/watch?v=RkcI7ase0H0) と [曲](https://commons.nicovideo.jp/works/nc499430) は、作者のやじゅまんさんが非商用での利用を許可している。お題の動画と、それを再現した踊り・絵・曲を使うときは、その条件に従う。
- コードは [MIT ライセンス](LICENSE)。同梱の three.js も MIT ライセンス。
