// ページの HTML と、配るファイルの一覧を作る。数字・ルール・利用条件は、README・tasks/・runs/ から読む
import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import { resolve } from "node:path";
import { marked } from "marked";

// コマンドはどれも site/ で動かす（compose.yaml の working_dir）
const ROOT = resolve("..");
/** 目に見える名前。リポジトリとアドレスは inmu-bench のままにする */
const NAME = "INMU BENCH";
const REPOSITORY = "https://github.com/hayashiii-ghub/inmu-bench";
const SITE = "https://inmu-bench.shigoto.dev/";
/** 説明の動画 */
const FILM = "https://youtu.be/iBdjt_iy9W4";
const read = (path: string) => readFileSync(resolve(ROOT, path), "utf8");

const TASK = "dance";

/** お題。時刻はどれも、お題の動画の秒 */
interface Task {
  credit: string;
  length: number;
  /** 曲の速さと、拍を数え始める時刻。つまみの列のマス目になる */
  bpm: number;
  beat: number;
  /** 場面の始まりと名前 */
  scenes: [number, string][];
}
const task = () => JSON.parse(read(`tasks/${TASK}/task.json`)) as Task;

export interface Run {
  id: string;
  name: string;
  /** 参考記録など。remark は、今のルールとの違い。サイトの説明に出る */
  status?: string;
  remark?: string;
  /** 作った範囲。お題の動画の何秒から何秒までか */
  range: [number, number];
  hours: number;
  // ここから下は、使った道具によっては無い
  effort?: string;
  toolCalls?: number;
  tokens?: { output: number };
  fps?: Record<string, Record<string, number>>;
}

/** お題のルールの外で作った物の status。見比べる画面には出すが、結果の表には並べない */
const EXTRA = "番外";

export const runs = (): Run[] =>
  readdirSync(resolve(ROOT, "runs"))
    .filter((id) => existsSync(resolve(ROOT, "runs", id, "record.json")))
    .sort()
    .map((id) => ({ id, ...(JSON.parse(read(`runs/${id}/record.json`)) as Omit<Run, "id">) }));

/** 結果の表に並べる回 */
export const ranked = (): Run[] => runs().filter(({ status }) => status !== EXTRA);

const title = ({ name, effort }: Run) => (effort ? `${name}・${effort}` : name);
const count = (value: number, unit: string) =>
  value < 1e4 ? `${value.toLocaleString("ja-JP")}${unit}` : `${Math.round(value / 1e4)}万${unit}`;

/** README の結果の表の1行。サイトの説明の数字も、ここから取る */
export const cells = (run: Run): string[] => {
  const { hours, tokens, toolCalls } = run;
  const fps = Object.values(run.fps?.["1280x720"] ?? {});
  return [
    `[${run.id.slice(0, 10)}](runs/${run.id}/)${run.status ? `（${run.status}）` : ""}`,
    title(run),
    hours < 1 ? `${Math.ceil(hours * 60)}分` : `${hours.toFixed(1)}時間`,
    tokens ? count(tokens.output, "トークン") : "—",
    toolCalls === undefined ? "—" : count(toolCalls, "回"),
    fps.length ? `${Math.min(...fps)}〜${Math.max(...fps)}` : "—",
  ];
};

const PUBLISHED = /^(tasks\/[^/]+\/[^/]+\.mp4|runs\/[^/]+\/(app\/.+|web\.mp4|compare\.jpg))$/;

/** サイトで配るファイル。公開する場所 → 手元の場所 */
export const files = (): Map<string, string> =>
  new Map(
    [`tasks/${TASK}`, ...runs().map(({ id }) => `runs/${id}`)]
      .flatMap((folder) =>
        readdirSync(resolve(ROOT, folder), { recursive: true, withFileTypes: true }),
      )
      .filter((entry) => entry.isFile())
      .map((entry) => resolve(entry.parentPath, entry.name).slice(ROOT.length + 1))
      .filter((path) => PUBLISHED.test(path))
      .map((path) => [path, resolve(ROOT, path)]),
  );

/** README の節の中身 */
const section = (name: string): string => {
  const body = read("README.md")
    .split(/^## /m)
    .find((part) => part.startsWith(`${name}\n`));
  if (!body) throw new Error(`README.md に「${name}」の節がありません`);
  return body.slice(name.length);
};
/** リポジトリの中へのリンクは、GitHub へ向ける */
const html = (markdown: string) =>
  marked
    .parse(markdown, { async: false })
    .replace(/href="(?!https?:)/g, `$&${REPOSITORY}/blob/main/`);
const escape = (text: string) =>
  text.replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll('"', "&quot;");

const words = new Intl.Segmenter("ja", { granularity: "word" });
/** 字の並びに、行を折ってよい所（言葉の頭）を入れる。CSS の word-break: auto-phrase は iPhone の Safari に無い */
const phrase = (markup: string) =>
  markup.replace(/(?<=>|^)[^<>]+/g, (text) =>
    Array.from(words.segment(text), ({ segment }) => segment)
      .map((word, i, all) =>
        /^[^ぁ-んー、。」）・\s]/.test(word) &&
        /^(?![おご]$).*[ぁ-ん、。）」]$/.test(all[i - 1] ?? "")
          ? `<wbr />${word}`
          : word,
      )
      .join(""),
  );

/** いま映している回の説明。主役を1つ（AI の名前か絵）と、その右の静かな説明。画面の版を替えると、これも替わる */
const about = (run: Run): string => {
  const [, , time] = cells(run);
  const code = (path: string) => `<a href="${REPOSITORY}/tree/main/${path}">コードを見る</a>`;
  const more = (section: string) => `<a href="${REPOSITORY}#${section}">ルールとの違いを読む</a>`;
  return run.status === EXTRA
    ? `<img src="/src/roblox.jpg" width="1280" height="720" loading="lazy" alt="Roblox の中に作った MV の4つの場面。渋谷の交差点、大聖堂、王の間、暗い広間" />
          <div class="note">
            <h2>同じ踊りを、Roblox の中にも作った</h2>
            <p>4分3秒の MV も全部。人も建物もカメラも、Claude Opus 5.6 の書いたコードで動く。</p>
            <p>お題のルールの外で作った番外。ゲームは、まだ公開していない。</p>
            <p>${code(`runs/${run.id}/game`)}${more("番外roblox")}</p>
          </div>`
    : `<h2 class="maker"><span>コードを書いた AI</span>${run.name.replace(" ", "<br />")}</h2>
          <div class="note">
            <p>${run.range[1] - run.range[0]}秒の映像を作るのに、AI が動いていた時間は、<b>${time}</b>。</p>
            <p>${run.status ? `${run.status}。` : ""}${run.remark ?? ""}</p>
            <p>${code(`runs/${run.id}`)}${run.status ? more("結果") : ""}</p>
          </div>`;
};

const challenge = (): string => {
  const prompt = read(`tasks/${TASK}/prompt.txt`).trim();
  const video = `tasks/${TASK}/${TASK}.mp4`;
  const size = Math.round(statSync(resolve(ROOT, video)).size / 1e6);
  const rules = html(section("ルール"));
  return `<ol>
          <li>お題の動画を保存して、空のフォルダに入れる。<br /><a class="button" href="/${video}" download>動画を保存（${size}MB）</a></li>
          <li>そのフォルダで AI エージェントを開き、ルールのとおりに設定してから、動画と次の文だけを渡す。
            <blockquote>${prompt}</blockquote>
            <button type="button" id="copy" data-text="${escape(prompt)}">文をコピー</button>
            <h4>ルール</h4>
            ${rules}</li>
          <li>返事が終わったら、できた物を元の動画と見比べる。</li>
        </ol>`;
};

const head = (
  title: string,
  lead: string,
  path: string,
  color: string,
  files: string,
  ...fonts: string[]
) => `<meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>${title}</title>
    <meta name="description" content="${escape(lead)}" />
    <meta name="theme-color" content="${color}" />
    <link rel="canonical" href="${SITE}${path}" />
    <meta property="og:type" content="website" />
    <meta property="og:url" content="${SITE}${path}" />
    <meta property="og:title" content="${title}" />
    <meta property="og:description" content="${escape(lead)}" />
    <meta property="og:image" content="${SITE}og-2.jpg" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta property="og:image:alt" content="左が元の動画、右が AI の書いたコードの画面" />
    <meta name="twitter:card" content="summary_large_image" />
    <link rel="icon" href="/favicon.svg" type="image/svg+xml" />
    ${["gothic", "mincho", ...fonts].map((name) => `<link rel="preload" href="/src/${name}.woff2" as="font" type="font/woff2" crossorigin />`).join("\n    ")}
    <link rel="stylesheet" href="/src/base.css" />
    ${files}`;

/** 再生位置のつまみ */
const rail = ({ length, scenes }: Task, from: number) => `<div class="rail">
          <div class="bars"></div>
          <div class="bars done"></div>
          ${scenes.map(([time]) => `<i style="--time:${time}"></i>`).join("")}
          <input id="seek" type="range" min="0" max="${length}" step="0.01" value="${from}" aria-label="再生する時刻" />
        </div>`;
const names = ({ scenes }: Task) =>
  `<div class="scenes">${scenes.map(([time, name]) => `<button type="button" data-time="${time}" style="--time:${time}">${name}</button>`).join("")}</div>`;

export const page = (): string => {
  const { length, bpm, beat } = task();
  const lead = read("README.md").split("\n\n")[1] ?? "";
  // 新しい回から並べ、先頭を最初に映す。参考記録は後ろへ、番外はいちばん後ろへ回す
  const order = ({ status }: Run) => (status === EXTRA ? 2 : status ? 1 : 0);
  const published = files();
  const shown = runs()
    .filter(({ id }) => published.has(`runs/${id}/web.mp4`))
    .reverse()
    .sort((a, b) => order(a) - order(b));
  const [first] = shown;
  if (!first) throw new Error("web.mp4 のある回が runs/ にありません");
  const data = shown.map(({ id, range, status }) => ({
    id,
    range,
    word: status === EXTRA ? "Roblox" : "AI が書いたコード",
  }));
  const tabs = shown.map(
    ({ id, status }) =>
      `<a href="#${id}"${status === EXTRA ? ` class="extra"` : ""}>${status === EXTRA ? "Roblox 版" : "ブラウザ版"}</a>`,
  );

  return `<!doctype html>
<html lang="ja">
  <head>
    ${head(
      NAME,
      lead,
      "",
      "#0a2055",
      `<link rel="stylesheet" href="/src/style.css" />
    <script type="module" src="/src/client.ts"></script>`,
      "card",
    )}
  </head>
  <body>
    <main>
      <section id="compare" class="opening" aria-label="見比べる" data-original="/tasks/${TASK}/web.mp4" style="--length:${length};--bpm:${bpm};--beat:${beat};--from:${first.range[0]};--to:${first.range[1]};--still:url(/runs/${first.id}/compare.jpg)">
        <div class="show">
          <div class="pair">
            <div class="screen"><video muted playsinline preload="metadata"></video></div>
            <div class="screen"><video muted playsinline preload="metadata"></video><p id="missing" hidden>この場面は作っていない</p></div>
            <div class="card" aria-hidden="true"><span>INMU</span><span>BENCH</span></div>
            <div class="line"><p>元の動画</p><p id="word">${data[0]!.word}</p></div>
            <input id="wipe" type="range" min="0" max="100" step="0.1" value="50" aria-label="元の動画を見せる幅" />
          </div>
          <div class="seek">${rail(task(), first.range[0])}<span id="clock" aria-hidden="true"></span></div>
          ${names(task())}
        </div>
        <div class="side">
          <h1>${NAME}</h1>
          <p class="lead">${phrase(lead.slice(0, lead.indexOf("。") + 1))}</p>
          <div class="controls">
            <p id="source" role="status"></p>
            <span id="now"></span>
            <button type="button" id="play" class="main">再生</button>
            <button type="button" class="sound" aria-pressed="false">元の音を聞く</button>
            <button type="button" class="sound" aria-pressed="false">作り直した音を聞く</button>
          </div>
          <nav id="tabs" aria-label="見比べる版"><span>右の画面</span>${tabs.join("")}</nav>
        </div>
      </section>

      <section id="about" aria-live="polite">
        ${shown.map((run) => `<div data-run="${run.id}"${run === first ? "" : " hidden"}>${phrase(about(run))}</div>`).join("")}
      </section>

      <section id="next" aria-label="次にできること">
        <a href="${FILM}" tabindex="-1" aria-hidden="true"><img src="/src/video.jpg" width="1280" height="720" loading="lazy" alt="" /></a>
        <ul>
          <li><a class="door" href="${FILM}">
            <h2>動画で見る</h2>
            <p>${phrase("作り方と、ベンチマークにした理由。YouTube&nbsp;で8分。")}</p>
          </a></li>
          <li><a class="door" id="enter" href="/play/">
            <h3>中に入って遊ぶ（パソコン用）</h3>
            <p>${phrase("ブラウザで再現した屋上を歩いて、曲を DJ できる。")}</p>
          </a></li>
          <li><details>
            <summary class="door">
              <h3>自分の AI で試す</h3>
              <p>お題の動画と文、ルールを見る。</p>
            </summary>
            ${phrase(challenge())}
          </details></li>
        </ul>
      </section>
    </main>
    <footer>
      <p><a href="${REPOSITORY}">GitHub</a></p>
      ${phrase(html(section("利用条件").replace(/[^。]*three\.js[^。]*。/, "")))}
    </footer>
    <script type="application/json" id="runs">${JSON.stringify(data).replaceAll("<", "\\u003c")}</script>
  </body>
</html>
`;
};

/** 遊ぶページで動かす回。曲を部品に分ける所（split.ts）は、この回のコードに合わせてある */
export const PLAY = "2026-12-22-opus-5-6";

const keys = (names: string) =>
  names
    .split("")
    .map((name) => `<kbd>${name}</kbd>`)
    .join("");
const list = (rows: [string, string][]) =>
  `<dl>${rows.map(([key, what]) => `<div><dt>${key}</dt><dd>${what}</dd></div>`).join("")}</dl>`;

/** 完成品の中を歩き、曲を回すページ */
export const play = (): string => {
  const { credit, length, bpm, beat } = task();
  const { name } = runs().find(({ id }) => id === PLAY)!;
  const lead = `${name} が書いたコードの中を歩いて、曲を DJ できる。`;
  return `<!doctype html>
<html lang="ja">
  <head>
    ${head(
      `中に入って遊ぶ - ${NAME}`,
      lead,
      "play/",
      "#0a2055",
      `<link rel="stylesheet" href="/src/play.css" />
    <script type="module" src="/src/play.ts"></script>`,
      "paint",
    )}
  </head>
  <body>
    <main id="world" data-app="/runs/${PLAY}/app/">
      <canvas role="img" aria-label="AI の書いたコードの画面"></canvas>
      <a class="logo paint" href="/">${NAME}</a>
      <div class="corner">
        <button type="button" id="film" aria-pressed="false">動画のカメラ</button>
        <button type="button" id="help">操作</button>
      </div>
    </main>
    <section id="desk" aria-label="曲を回す卓" style="--length:${length};--bpm:${bpm};--beat:${beat};--from:0;--to:${length}">
      ${rail(task(), 0)}
      ${names(task())}
      <div class="table">
        <div class="parts">
          ${["太鼓", "低音", "伴奏", "歌"]
            .map(
              (part, i) => `<div class="part">
            <button type="button" aria-pressed="true"><kbd>${i + 1}</kbd>${part}</button>
            <input type="range" min="0" max="1" step="0.01" value="1" aria-label="${part}の音量" />
          </div>`,
            )
            .join("\n          ")}
        </div>
        <div class="slot"><div id="plate"><div class="record"><p class="paint">INMU KING</p><p class="paint">YAJU-MC</p></div></div></div>
        <div class="turn">
          <label>速さ<input id="speed" type="range" min="0.5" max="1.5" step="0.01" value="1" /><output id="rate">1.00倍</output></label>
          <div class="repeat">
            <div id="loops" role="group" aria-label="くり返し"><span>くり返し</span>${[1, 2, 4, 8].map((beats) => `<button type="button" data-beats="${beats}" aria-pressed="false">${beats}拍</button>`).join("")}</div>
            <button type="button" id="play">再生</button>
          </div>
        </div>
      </div>
    </section>
    <dialog id="guide" aria-labelledby="title">
      <h1 id="title">中に入って遊ぶ</h1>
      <p>${name} が書いたコードを、このブラウザでそのまま動かす。</p>
      <div class="two">
        <section>
          <h2>歩く</h2>
          ${list([
            [keys("WASD"), "前後と左右に歩く"],
            ["ドラッグ", "見回す"],
            [keys("EQ"), "上がる、下がる"],
            ["ホイール", "見ている方へ進む"],
          ])}
        </section>
        <section>
          <h2>皿を回す</h2>
          ${list([
            ["皿をドラッグ", "曲と踊りを手で動かす"],
            [keys("1234"), "太鼓・低音・伴奏・歌を消す"],
            ["<kbd>スペース</kbd>", "止める、回す"],
          ])}
        </section>
      </div>
      <form method="dialog">
        <button id="start" disabled>はじめる</button>
        <p id="note" role="status">準備しています。数秒かかります。</p>
      </form>
      <p class="credit"><a href="/">元の動画と見比べる</a><small>${credit}</small></p>
    </dialog>
  </body>
</html>
`;
};
