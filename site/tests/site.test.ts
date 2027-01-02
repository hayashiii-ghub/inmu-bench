import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import { resolve } from "node:path";
import { expect, test, vi } from "vite-plus/test";
import type { Order, Report } from "../src/deck.ts";
import type { Hair, Job } from "../src/load.ts";
import { cells, files, page, PLAY, play, ranked, runs } from "../src/page.ts";
import { shave, split } from "../src/split.ts";
import { keepInHall, keepOnRoof, type Spot } from "../src/walk.ts";

const root = resolve(import.meta.dirname, "../..");
const output = resolve(import.meta.dirname, "../.cloudflare/output/v1/workers/default/assets");
const readme = readFileSync(resolve(root, "README.md"), "utf8");

test("README の結果の表が、記録と同じ数字になっている", () => {
  const rows = readme.split("\n").filter((line) => line.startsWith("| [20"));
  expect(rows).toEqual(ranked().map((run) => `| ${cells(run).join(" | ")} |`));
});

test("番外は、見比べる画面の最後に出て、最初の画面には出ない", () => {
  const [id, ...others] = runs()
    .filter(({ status }) => status === "番外")
    .map((run) => run.id);
  expect(others).toEqual([]);
  const html = page();
  const tabs = [...html.match(/<nav id="tabs".*?<\/nav>/)![0].matchAll(/href="#([^"]+)"/g)];
  expect(tabs.at(-1)![1]).toBe(id);
  expect(html).toContain(`--still:url(/runs/${ranked().at(-1)!.id}/compare.jpg)`);
  expect(html).toContain(`<div data-run="${id}" hidden>`);
});

test("お題の文が、README・ページ・prompt.txt で同じ", () => {
  const prompt = readFileSync(resolve(root, "tasks/dance/prompt.txt"), "utf8").trim();
  expect(readme).toContain(`\n> ${prompt}\n`);
  expect(page()).toContain(`data-text="${prompt}"`);
});

test("測れなかった数字がある回や、短い回も、表に出せる", () => {
  const run = { id: "2027-01-01-x", name: "X", range: [0, 30] as [number, number] };
  expect(cells({ ...run, hours: 0.12 })).toEqual([
    "[2027-01-01](runs/2027-01-01-x/)",
    "X",
    "8分",
    "—",
    "—",
    "—",
  ]);
  expect(cells({ ...run, hours: 1, tokens: { output: 8200 } })[3]).toBe("8,200トークン");
});

/** 書体に入っていない字 */
const missing = (text: string, list: string) => {
  const letters = readFileSync(resolve(root, "site/src", list), "utf8");
  return [...new Set(text)]
    .filter((letter) => !letters.includes(letter) && letter !== "\n")
    .join("");
};

test("ページに出る字が、どれも書体に入っている", () => {
  const said = ["client.ts", "play.ts"]
    .flatMap((name) =>
      readFileSync(resolve(root, "site/src", name), "utf8").match(/"[^"\n]*"|`[^`]*`/g),
    )
    .join("");
  expect(missing(page() + play() + said, "letters.txt")).toBe("");

  const painted = (page() + play()).match(/(?<=class="paint">).*?(?=<\/)/g)!.join("");
  expect(missing(painted, "paint.txt")).toBe("");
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
    // Cloudflare に置けるのは、1つ 25MiB まで
    expect(statSync(source).size, path).toBeLessThanOrEqual(25 * 1024 ** 2);
    expect(readFileSync(resolve(output, path)).equals(readFileSync(source)), path).toBe(true);
  }
  const extra = readdirSync(output, { recursive: true, withFileTypes: true })
    .filter((entry) => entry.isFile())
    .map((entry) => resolve(entry.parentPath, entry.name).slice(output.length + 1))
    .filter((path) => !files().has(path) && !path.startsWith("assets/"));
  expect(extra.sort()).toEqual(["favicon.svg", "index.html", "og-2.jpg", "play/index.html"]);
});

test("4つの部品に分けた曲を足すと、完成品の曲と同じになる", async () => {
  const source = readFileSync(resolve(root, "runs", PLAY, "app/sound.js"), "utf8");
  const whole: Float32Array[] = [];
  const window: Record<string, () => Promise<Float32Array[][]>> = {};
  const AudioBuffer = class {
    copyToChannel = (side: Float32Array, i: number) => (whole[i] = side);
  };
  const { runInNewContext } = await import("node:vm");
  for (const code of [source, split(source)])
    runInNewContext(code, {
      window,
      AudioBuffer,
      setTimeout,
      DANCE: { BPM: 133 },
      HALL: { TO: 66.53 },
    });
  const [parts] = await Promise.all([window.makeParts!(), window.makeSound!()]);
  expect(parts).toHaveLength(4);
  const worst = whole.map((side, s) =>
    side.reduce((far, value, i) => {
      const sum = parts.reduce((total, part) => total + part[s]![i]!, 0);
      return Math.max(far, Math.abs(sum - value));
    }, 0),
  );
  expect(Math.max(...worst)).toBeLessThan(1e-5);
}, 30_000);

test("裏で生やした髪は、完成品と同じ髪が、毛のない頭と同じ順に届く", async () => {
  const { runInThisContext } = await import("node:vm");
  vi.stubGlobal("window", globalThis);
  /** 完成品のコードを読み込む。髪は、数だけ減らす */
  const open = () => {
    for (const name of ["three.min", "take", "dance", "face", "body", "hall"]) {
      const code = readFileSync(resolve(root, "runs", PLAY, `app/${name}.js`), "utf8");
      const few = code.replace("Math.floor(H.n * 1.75)", "Math.min(H.n, 90)");
      runInThisContext(name === "body" ? shave(few) : few);
    }
  };
  /** 完成品が髪を生やす順。食堂の分は、その人が初めて描かれるときに生える */
  const grow = () =>
    runInThisContext(`
      DANCE.CREW.flatMap((_, i) => {
        const { hair, hair3 } = new Dancer(new THREE.Scene(), i, FACE.KEYS[0]);
        return hair3 ? [hair, hair3] : [hair];
      }).concat(HALL.CAST.filter(({ who }) => BODY.HAIR2[who]).map(({ who }) =>
        BODY.makeHair(BODY.HAIR2[who], FACE.KEYS[0])))
    `) as { geometry: { attributes: { position: { array: Float32Array } } } }[];
  open();
  const original = grow();
  const bald: unknown[] = [];
  vi.stubGlobal("plant", (head: unknown) => (bald.push(head), head));
  expect(grow()).toEqual(bald);
  vi.stubGlobal("plant", undefined);

  const sent: Hair[] = [];
  vi.stubGlobal("Math", Object.create(Math)); // prep.ts が hypot を差し替える
  vi.stubGlobal("self", { postMessage: (hair: Hair) => sent.push(hair), close: () => {} });
  vi.stubGlobal("importScripts", open);
  await import(resolve(root, "site/src/prep.ts"));
  const data: Job = { urls: [], make: "hair" };
  await (self.onmessage as unknown as (event: { data: Job }) => Promise<void>)({ data });
  vi.unstubAllGlobals();
  expect(sent).toHaveLength(bald.length);
  sent.forEach(({ points }, i) => {
    const [, array] = points.find(([name]) => name === "position")!;
    const whole = original[i]!.geometry.attributes.position.array;
    expect(array.length).toBe(whole.length);
    expect(array.every((value, k) => Math.abs(value - whole[k]!) < 1e-6)).toBe(true);
  });
}, 30_000);

test("レコードは、元の速さなら曲をそのまま鳴らし、手で戻せて、くり返せる", async () => {
  const rate = 1000;
  let last: Report = [0, 0, 0, []];
  const port = {
    postMessage: (report: Report) => (last = report),
    onmessage: undefined as unknown as (event: { data: Order }) => void,
  };
  vi.stubGlobal("sampleRate", rate);
  vi.stubGlobal("currentTime", 0);
  vi.stubGlobal("registerProcessor", () => {});
  vi.stubGlobal(
    "AudioWorkletProcessor",
    class {
      port = port;
    },
  );
  const { Deck } = await import("../src/deck.ts");
  const tone = Float32Array.from({ length: 9000 }, (_, i) => Math.sin(i / 20));
  const none = new Float32Array(9000);
  const deck = new Deck({
    processorOptions: { parts: [[tone, tone], ...Array(3).fill([none, none])], end: 9000 },
  });
  /** 8回ぶん（1024サンプル）鳴らして、左の音を返す */
  const run = () => {
    const heard: number[] = [];
    for (let i = 0; i < 8; i++) {
      const out: [Float32Array, Float32Array] = [new Float32Array(128), new Float32Array(128)];
      deck.process(undefined, [out]);
      heard.push(...out[0]);
    }
    return heard;
  };
  const order = (data: Order) => port.onmessage({ data });

  order({ speed: 1 });
  run();
  run();
  const [, from, speed] = last;
  expect(speed).toBe(1);
  run().forEach((value, i) => expect(value).toBeCloseTo(Math.sin((from + i) / 20), 3));

  order({ loop: [2000, 2300] });
  for (let i = 0; i < 6; i++) run();
  expect(last[1]).toBeGreaterThanOrEqual(2000);
  expect(last[1]).toBeLessThan(2300);

  order({ loop: null, hold: true });
  const held = last[1];
  order({ push: -500 });
  run();
  expect(last[1]).toBeCloseTo(held - 500, 0);
  expect(run().every((value) => Math.abs(value) < 1e-3)).toBe(true);

  // 3倍の速さで回しながら離すと、回り続けてから、元の速さへ戻る
  for (let i = 0; i < 40; i++) {
    order({ push: 30 });
    deck.process(undefined, [[new Float32Array(10)]]);
  }
  const [, thrown] = last;
  order({ hold: false });
  run();
  expect(last[1] - thrown).toBeGreaterThan(1024 + 300);
  expect(last[2]).toBe(1);

  order({ volumes: [0, 1, 1, 1] });
  run();
  expect(Math.max(...run())).toBeLessThan(1e-3);
});

test("屋上では壁の内側に留まって人を避け、食堂では奥の壁の外を見せない", () => {
  const crew = [[0, 0.9, -0.5]];
  for (let i = 0; i < 360; i += 7) {
    const [x, z] = [Math.cos(i), Math.sin(i)].map((v) => v * (i / 12)) as [number, number];
    const spot: Spot = { at: [x, 1.5, z], yaw: 0, pitch: 0, lens: 50 };
    keepOnRoof(spot, crew);
    keepOnRoof(spot, crew);
    expect(Math.abs(spot.at[0])).toBeLessThanOrEqual(6.96);
    expect(spot.at[2]).toBeLessThanOrEqual(8.56);
    // 奥の角へ向かって、左右の壁が斜めにせばまる
    expect(spot.at[2]).toBeGreaterThan(-4.08 + Math.abs(spot.at[0]) * 0.57);
    expect(Math.hypot(spot.at[0], spot.at[2] + 0.5)).toBeGreaterThan(0.59);

    const seat: Spot = { at: [x, 1.5, z], yaw: i - 180, pitch: 0, lens: 40 };
    keepInHall(seat, 2);
    const edge = Math.abs(seat.yaw) + (Math.atan(Math.tan(Math.PI / 9) * 2) * 180) / Math.PI;
    const reach = Math.tan((edge * Math.PI) / 180) * (seat.at[2] + 4.4);
    expect(reach + Math.sign(-seat.yaw) * seat.at[0]).toBeLessThan(12.01);
  }
});
