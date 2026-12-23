// README・tasks/・runs/ を読み、ページの HTML と、配るファイルの一覧を作る
import { existsSync, readFileSync, readdirSync } from "node:fs";
import { resolve } from "node:path";
import { marked } from "marked";

// コマンドはどれも site/ で動かす（compose.yaml の working_dir）
const ROOT = resolve("..");
const REPOSITORY = "https://github.com/hayashiii-ghub/inmu-bench";
const SITE = "https://inmu-bench.shigoto.dev/";
const read = (path: string) => readFileSync(resolve(ROOT, path), "utf8");

/** お題の動画の長さと、場面の始まり（秒）。どの回もこの時刻で見比べる */
const LENGTH = 34.2;
const SCENES: [number, string][] = [
  [0, "ソファ"],
  [4.17, "大写し"],
  [6.04, "キック"],
  [7.84, "横顔"],
  [9.4, "親指"],
  [13.04, "回転"],
  [16.77, "横顔"],
  [18.57, "行進"],
  [20.34, "横ステップ"],
  [27.64, "倒立"],
  [31.07, "食堂"],
];

export interface Run {
  id: string;
  name: string;
  effort: string;
  status?: string;
  /** 作った範囲。お題の動画の何秒から何秒までか */
  range: [number, number];
  hours: number;
  toolCalls: number;
  tokens: { output: number };
  fps?: Record<string, Record<string, number>>;
}

export const runs = (): Run[] =>
  readdirSync(resolve(ROOT, "runs"))
    .filter((id) => existsSync(resolve(ROOT, "runs", id, "record.json")))
    .sort()
    .map((id) => ({ id, ...(JSON.parse(read(`runs/${id}/record.json`)) as Omit<Run, "id">) }));

/** 結果の表の1行。README の表もこの書き方に揃える */
export const cells = (run: Run): string[] => {
  const fps = Object.values(run.fps?.["1280x720"] ?? {});
  return [
    `[${run.id.slice(0, 10)}](runs/${run.id}/)${run.status ? `（${run.status}）` : ""}`,
    `${run.name}・${run.effort}`,
    `${run.hours.toFixed(1)}時間`,
    `${Math.round(run.tokens.output / 1e4)}万トークン`,
    `${run.toolCalls.toLocaleString("ja-JP")}回`,
    fps.length ? `${Math.min(...fps)}〜${Math.max(...fps)}` : "—",
  ];
};

/** サイトで配るファイル。公開する場所 → 手元の場所 */
export const files = (): Map<string, string> => {
  const paths = ["tasks/dance/dance.mp4", "tasks/dance/web.mp4"];
  for (const { id } of runs()) {
    const app = readdirSync(resolve(ROOT, `runs/${id}/app`), {
      recursive: true,
      withFileTypes: true,
    });
    paths.push(
      `runs/${id}/web.mp4`,
      `runs/${id}/compare.jpg`,
      ...app
        .filter((entry) => entry.isFile())
        .map((entry) => resolve(entry.parentPath, entry.name).slice(ROOT.length + 1)),
    );
  }
  return new Map(
    paths
      .filter((path) => existsSync(resolve(ROOT, path)))
      .map((path) => [path, resolve(ROOT, path)]),
  );
};

export const section = (name: string): string => {
  const found = read("README.md")
    .split(/^## /m)
    .find((part) => part.startsWith(`${name}\n`));
  if (!found) throw new Error(`README.md に「## ${name}」がありません`);
  return found.slice(name.length + 1).trim();
};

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

const results = (): string => {
  const [head = "", tail = ""] = section("結果").split(TABLE);
  const titles = (TABLE.exec(section("結果"))?.[0].split("\n")[0] ?? "").split("|").slice(1, -1);
  const rows = runs().map(
    (run) =>
      `<tr>${cells(run)
        .map((cell, i) => `<td data-title="${titles[i]?.trim()}"><span>${inline(cell)}</span></td>`)
        .join("")}</tr>`,
  );
  return `${html(head)}<table><thead><tr>${titles.map((title) => `<th scope="col">${title.trim()}</th>`).join("")}</tr></thead><tbody>${rows.join("")}</tbody></table><div>${html(tail)}</div>`;
};

export const page = (): string => {
  const prompt = read("tasks/dance/prompt.txt").trim();
  const lead = read("README.md").split("\n\n")[1] ?? "";
  const about = section("お題").split("\n\n").at(-1) ?? "";
  const shown = runs().filter(({ id }) => files().has(`runs/${id}/web.mp4`));
  // 最初に映すのは、いちばん新しい回。参考記録は、ほかに無いときだけ
  const first = shown.findLast((run) => !run.status) ?? shown.at(-1);
  const title = (run: Run) => `${run.name}・${run.effort}`;
  const place = (time: number) => `left:${((time / LENGTH) * 100).toFixed(3)}%`;

  return `<!doctype html>
<html lang="ja">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>inmu-bench</title>
    <meta name="description" content="${escape(lead)}" />
    <meta name="theme-color" content="#cdccd4" />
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
    <link rel="preload" href="/src/paint.woff2" as="font" type="font/woff2" crossorigin />
    <link rel="stylesheet" href="/src/style.css" />
    <script type="module" src="/src/client.ts"></script>
  </head>
  <body>
    <header>
      <h1 class="paint">inmu-bench</h1>
      <a href="${REPOSITORY}">GitHub</a>
    </header>
    <main>
      <section id="compare" aria-label="見比べる" style="--still:url(/runs/${first?.id}/compare.jpg);--from:${(first?.range[0] ?? 0) / LENGTH};--to:${(first?.range[1] ?? 0) / LENGTH}">
        <div class="pair">
          <figure>
            <figcaption>
              <p><b>元の動画</b> <small>原曲：YAJU-MC「INMU KING」</small></p>
              <button type="button" class="sound" aria-pressed="false">音を出す</button>
            </figcaption>
            <div class="screen"><video muted playsinline preload="metadata"></video></div>
          </figure>
          <figure>
            <figcaption>
              <p>
                <b>${
                  shown.length > 1
                    ? `<select id="run" aria-label="見比べる回">${shown.map((run) => `<option value="${run.id}"${run === first ? " selected" : ""}>${title(run)}${run.status ? `（${run.status}）` : ""}</option>`).join("")}</select>`
                    : first && title(first)
                }</b>
                <small>が書いたコード</small>
                ${shown.length === 1 && first?.status ? `<a href="#results">${first.status}</a>` : ""}
              </p>
              <button type="button" class="sound" aria-pressed="false">音を出す</button>
            </figcaption>
            <div class="screen"><video muted playsinline preload="metadata"></video><p id="missing" hidden>この場面は作っていない</p></div>
          </figure>
        </div>
        <div class="rail">
          <div class="bars"></div>
          <div class="bars done"></div>
          ${SCENES.map(([time]) => `<i style="${place(time)}"></i>`).join("")}
          <input id="seek" type="range" min="0" max="${LENGTH}" step="0.01" value="${first?.range[0] ?? 0}" aria-label="再生する時刻" />
        </div>
        <div class="wall">
          <div class="scenes">${SCENES.map(([time, name]) => `<button type="button" data-time="${time}" style="${place(time)}">${name}</button>`).join("")}</div>
          <div class="controls">
            <button type="button" id="play">再生</button>
            <span id="now"></span>
            <p id="source" role="status"></p>
            <button type="button" id="live" hidden>ここでコードを動かす</button>
            <a id="app" href="/runs/${first?.id}/app/" target="_blank">完成品だけを開く</a>
          </div>
        </div>
      </section>

      <div class="floor">
        <p class="lead">${inline(lead)}</p>
        <section id="task">
          <h2 class="paint">お題</h2>
          <blockquote class="paint">${prompt.replace(/、|など|完璧に/g, "$&<wbr>")}</blockquote>
          <div>
            <p>元の動画（${LENGTH}秒）と、この文だけを渡す。</p>
            <p class="actions">
              <button type="button" id="copy" data-text="${escape(prompt)}">文をコピー</button>
              <a class="button" href="/tasks/dance/dance.mp4" download>動画を保存（22MB）</a>
            </p>
          </div>
          <div>${html(about)}</div>
        </section>
        <section id="rules"><h2 class="paint">ルール</h2>${html(section("ルール"))}</section>
        <section id="steps"><h2 class="paint">試し方</h2>${html(section("試し方"))}</section>
        <section id="results"><h2 class="paint">結果</h2>${results()}</section>
        <section id="terms"><h2 class="paint">利用条件</h2><div>${html(section("利用条件"))}</div></section>
      </div>
    </main>
    <script type="application/json" id="runs">${JSON.stringify(shown.map(({ id, range }) => ({ id, range }))).replaceAll("<", "\\u003c")}</script>
  </body>
</html>
`;
};
