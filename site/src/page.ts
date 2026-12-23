// README・tasks/・runs/ を読み、ページの HTML と、配るファイルの一覧を作る
import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import { resolve } from "node:path";
import { marked } from "marked";

// コマンドはどれも site/ で動かす（compose.yaml の working_dir）
const ROOT = resolve("..");
const REPOSITORY = "https://github.com/hayashiii-ghub/inmu-bench";
const SITE = "https://inmu-bench.shigoto.dev/";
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
  status?: string;
  /** 作った範囲。お題の動画の何秒から何秒までか */
  range: [number, number];
  hours: number;
  // ここから下は、使った道具によっては無い
  effort?: string;
  toolCalls?: number;
  tokens?: { output: number };
  fps?: Record<string, Record<string, number>>;
}

export const runs = (): Run[] =>
  readdirSync(resolve(ROOT, "runs"))
    .filter((id) => existsSync(resolve(ROOT, "runs", id, "record.json")))
    .sort()
    .map((id) => ({ id, ...(JSON.parse(read(`runs/${id}/record.json`)) as Omit<Run, "id">) }));

const title = ({ name, effort }: Run) => (effort ? `${name}・${effort}` : name);
const count = (value: number, unit: string) =>
  value < 1e4 ? `${value.toLocaleString("ja-JP")}${unit}` : `${Math.round(value / 1e4)}万${unit}`;

/** 結果の表の1行。README の表もこの書き方に揃える */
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

const PUBLISHED =
  /^(tasks\/[^/]+\/[^/]+\.mp4|runs\/[^/]+\/(app\/.+|web\.mp4|compare\.jpg|live\.js))$/;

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

/** README の節。名前と中身 */
const sections = (): [string, string][] =>
  read("README.md")
    .split(/^## /m)
    .slice(1)
    .map((part) => {
      const end = part.indexOf("\n");
      return [part.slice(0, end), part.slice(end).trim()];
    });

/** リポジトリの中へのリンクを、サイトで配る物はサイトへ、ほかは GitHub へ向ける */
const link = (html: string): string => {
  const published = files();
  return html.replace(/href="(?!https?:|#)([^"]+)"/g, (_, path: string) =>
    published.has(path)
      ? `href="/${path}"${path.endsWith(".mp4") ? " download" : ""}`
      : `href="${REPOSITORY}/${path.endsWith("/") ? "tree" : "blob"}/main/${path}"`,
  );
};
const html = (markdown: string) => link(marked.parse(markdown, { async: false }));
const inline = (markdown: string) => link(marked.parseInline(markdown, { async: false }));
const escape = (text: string) =>
  text.replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll('"', "&quot;");

const TABLE = /(?:^\|.*\|$\n?)+/m;

const results = (body: string): string => {
  const [head = "", tail = ""] = body.split(TABLE);
  const titles = (TABLE.exec(body)?.[0].split("\n")[0] ?? "").split("|").slice(1, -1);
  const rows = runs().map(
    (run) =>
      `<tr>${cells(run)
        .map((cell, i) => `<td data-title="${titles[i]?.trim()}"><span>${inline(cell)}</span></td>`)
        .join("")}</tr>`,
  );
  return `${html(head)}<table><thead><tr>${titles.map((name) => `<th scope="col">${name.trim()}</th>`).join("")}</tr></thead><tbody>${rows.join("")}</tbody></table><div>${html(tail)}</div>`;
};

const challenge = (body: string): string => {
  const prompt = read(`tasks/${TASK}/prompt.txt`).trim();
  const video = `tasks/${TASK}/${TASK}.mp4`;
  return `<blockquote class="paint">${prompt.replace(/、|など|完璧に/g, "$&<wbr>")}</blockquote>
          <div>
            <p>元の動画（${task().length}秒）と、この文だけを渡す。</p>
            <p class="actions">
              <button type="button" id="copy" data-text="${escape(prompt)}">文をコピー</button>
              <a class="button" href="/${video}" download>動画を保存（${Math.round(statSync(resolve(ROOT, video)).size / 1e6)}MB）</a>
            </p>
          </div>
          <div>${html(body.split("\n\n").at(-1) ?? "")}</div>`;
};

/** README の節を、書いてある順に出す。置き場所はリポジトリの中の案内なので出さない */
const floor = (): string =>
  sections()
    .filter(([name]) => name !== "置き場所")
    .map(([name, body]) => {
      const inside =
        name === "お題"
          ? challenge(body)
          : name === "結果"
            ? results(body)
            : `<div>${html(body)}</div>`;
      return `<section id="${name}"><h2>${name}</h2>${inside}</section>`;
    })
    .join("\n        ");

export const page = (): string => {
  const { credit, length, bpm, beat, scenes } = task();
  const lead = read("README.md").split("\n\n")[1] ?? "";
  // 新しい回から並べ、先頭を最初に映す。参考記録は後ろへ回す
  const shown = runs()
    .filter(({ id }) => files().has(`runs/${id}/web.mp4`))
    .reverse()
    .sort((a, b) => Number(!!a.status) - Number(!!b.status));
  const [first] = shown;
  if (!first) throw new Error("web.mp4 のある回が runs/ にありません");
  const data = shown.map(({ id, range }) => ({
    id,
    range,
    live: files().has(`runs/${id}/live.js`),
  }));

  return `<!doctype html>
<html lang="ja">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>inmu-bench</title>
    <meta name="description" content="${escape(lead)}" />
    <meta name="theme-color" content="#0a2055" />
    <link rel="canonical" href="${SITE}" />
    <meta property="og:type" content="website" />
    <meta property="og:url" content="${SITE}" />
    <meta property="og:title" content="inmu-bench" />
    <meta property="og:description" content="${escape(lead)}" />
    <meta property="og:image" content="${SITE}og.jpg" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta property="og:image:alt" content="左が元の動画、右が AI の書いたコードの画面" />
    <meta name="twitter:card" content="summary_large_image" />
    <link rel="icon" href="/favicon.svg" type="image/svg+xml" />
    ${["paint", "gothic", "mincho"].map((name) => `<link rel="preload" href="/src/${name}.woff2" as="font" type="font/woff2" crossorigin />`).join("\n    ")}
    <link rel="stylesheet" href="/src/style.css" />
    <script type="module" src="/src/client.ts"></script>
  </head>
  <body>
    <header>
      <h1 class="paint">inmu-bench</h1>
      <a href="${REPOSITORY}">GitHub</a>
    </header>
    <main>
      <section id="compare" aria-label="見比べる" data-original="/tasks/${TASK}/web.mp4" style="--length:${length};--bpm:${bpm};--beat:${beat};--from:${first.range[0]};--to:${first.range[1]};--still:url(/runs/${first.id}/compare.jpg)">
        <div class="pair">
          <figure>
            <figcaption>
              <p><b>元の動画</b> <small>${credit}</small></p>
              <button type="button" class="sound" aria-pressed="false">音を出す</button>
            </figcaption>
            <div class="screen"><video muted playsinline preload="metadata"></video></div>
          </figure>
          <figure>
            <figcaption>
              <p>
                ${
                  shown.length > 1
                    ? `<select id="run" aria-label="見比べる回">${shown.map((run) => `<option value="${run.id}">${title(run)}${run.status ? `（${run.status}）` : ""}</option>`).join("")}</select>`
                    : `<b>${title(first)}</b>`
                }
                <small>が書いたコード</small>
                ${shown.length === 1 && first.status ? `<a href="#結果">${first.status}</a>` : ""}
              </p>
              <button type="button" class="sound" aria-pressed="false">音を出す</button>
            </figcaption>
            <div class="screen"><video muted playsinline preload="metadata"></video><p id="missing" hidden>この場面は作っていない</p></div>
          </figure>
        </div>
        <div class="rail">
          <div class="bars"></div>
          <div class="bars done"></div>
          ${scenes.map(([time]) => `<i style="--time:${time}"></i>`).join("")}
          <input id="seek" type="range" min="0" max="${length}" step="0.01" value="${first.range[0]}" aria-label="再生する時刻" />
        </div>
        <div class="wall">
          <div class="scenes">${scenes.map(([time, name]) => `<button type="button" data-time="${time}" style="--time:${time}">${name}</button>`).join("")}</div>
          <div class="controls">
            <button type="button" id="play">再生</button>
            <span id="now"></span>
            <p id="source" role="status"></p>
            <button type="button" id="live" hidden>ここでコードを動かす</button>
            <a id="app" href="/runs/${first.id}/app/" target="_blank">完成品だけを開く</a>
          </div>
        </div>
      </section>

      <div class="floor">
        <div class="lead">${lead.replace(/[^。]+。/g, (text) => `<p>${inline(text)}</p>`)}</div>
        ${floor()}
      </div>
    </main>
    <script type="application/json" id="runs">${JSON.stringify(data).replaceAll("<", "\\u003c")}</script>
  </body>
</html>
`;
};
