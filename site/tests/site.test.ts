import { existsSync, readFileSync, readdirSync } from "node:fs";
import { resolve } from "node:path";
import { expect, test } from "vite-plus/test";
import { cells, files, page, runs } from "../src/page.ts";

const root = resolve(import.meta.dirname, "../..");
const output = resolve(import.meta.dirname, "../.cloudflare/output/v1/workers/default/assets");
const readme = readFileSync(resolve(root, "README.md"), "utf8");

test("README の結果の表が、記録と同じ数字になっている", () => {
  const rows = readme.split("\n").filter((line) => line.startsWith("| [20"));
  expect(rows).toEqual(runs().map((run) => `| ${cells(run).join(" | ")} |`));
});

test("お題の文が、README・ページ・prompt.txt で同じ", () => {
  const prompt = readFileSync(resolve(root, "tasks/dance/prompt.txt"), "utf8").trim();
  expect(readme).toContain(`\n> ${prompt}\n`);
  expect(page()).toContain(`data-text="${prompt}"`);
});

test("見比べる回には、作った範囲とモデルの名前がある", () => {
  for (const { id, name, range } of runs()) {
    if (!existsSync(resolve(root, `runs/${id}/web.mp4`))) continue;
    expect(name, id).toBeTruthy();
    expect(range?.[1], id).toBeGreaterThan(range?.[0] ?? Infinity);
  }
});

test("動画と完成品を書き換えずに配り、ほかの物は配らない", () => {
  for (const [path, source] of files()) {
    expect(readFileSync(resolve(output, path)).equals(readFileSync(source)), path).toBe(true);
  }
  const extra = readdirSync(output, { recursive: true, withFileTypes: true })
    .filter((entry) => entry.isFile())
    .map((entry) => resolve(entry.parentPath, entry.name).slice(output.length + 1))
    .filter((path) => !files().has(path) && !path.startsWith("assets/"));
  expect(extra.sort()).toEqual(["favicon.svg", "index.html", "og.jpg"]);
});
