// 元の動画と、AI の書いたコードの画面を、同じ時刻で動かす。時刻はどれも、元の動画の秒で数える

interface Run {
  id: string;
  range: [number, number];
  live: boolean;
}
/** 完成品に、time 秒の1コマを描かせる。準備ができるまでは false を返す（runs/<回>/live.js） */
type Draw = (app: Window, time: number) => boolean | void;

const $ = <T extends HTMLElement>(id: string) => document.getElementById(id) as T;
const sleep = (ms: number) => new Promise((done) => setTimeout(done, ms));

const compare = $("compare");
const seek = $<HTMLInputElement>("seek");
const [original, made] = compare.querySelectorAll("video") as unknown as [
  HTMLVideoElement,
  HTMLVideoElement,
];
const scenes = [...compare.querySelectorAll<HTMLButtonElement>(".scenes button")];
const sounds = [...compare.querySelectorAll<HTMLButtonElement>("button.sound")];
const runs = JSON.parse($("runs").textContent) as Run[];

// 完成品は、組み立てに数秒、動かすのにも重い計算が要る。スマホでは固まるので、録画だけを見せる
const touch = matchMedia("(pointer: coarse)").matches;
if (touch) {
  // 遊ぶページも、スマホでは動かない。行き止まりへ送らないよう、入口を押せなくする
  $("enter").removeAttribute("href");
  $("enter").querySelector("p")!.innerHTML =
    "パソコンで開くと、<wbr>踊る5人のあいだを歩いて、<wbr>曲を DJ できる。";
}

/** URL の # で名指しされた回。無ければ先頭の回を映す */
const named = () => runs.find(({ id }) => location.hash === `#${id}`);

let run = named() ?? runs[0]!;
let asked: Run | undefined; // 動画を取りに行った回
let loaded = false;
let playing = false;
let started = false; // 一度でも再生できたか
let held = false; // つまみを動かしている間
let shown = true; // 画面の中に見えている間
let tries = 0; // ずれを直すために、続けて始め直した回数
let settled = 0; // 動き出しが落ち着く時刻。ずれは、ここを過ぎてから測る
let turn = 0;
let loud: HTMLVideoElement | undefined;
/** 作った方を何秒先から始めるか。負なら、元の動画の方を先から始める。遅れるのは音を出す方なので、どちらの音を出すかごとに覚える */
const leads = new Map<typeof loud, number>();
let frame: HTMLIFrameElement | undefined;
let draw: ((time: number) => unknown) | undefined;

/** 終わりの1コマで「作っていない」と出さないよう、前後に少し余裕を持たせる */
const covers = (time: number) => time > run.range[0] - 0.05 && time < run.range[1] + 0.05;

const paint = (time: number) => {
  const scene = scenes.findLast((button) => Number(button.dataset.time) <= time + 0.02);
  compare.style.setProperty("--at", String(time));
  if (!held) seek.value = String(time);
  seek.setAttribute("aria-valuetext", `${Math.floor(time)}秒 ${scene?.textContent}`);
  for (const button of scenes) button.setAttribute("aria-current", String(button === scene));
  $("missing").hidden = covers(time);
};

/** 見えない所では、音を出していないかぎり休ませる */
const active = () => loaded && playing && !held && (!!loud || (shown && !document.hidden));

/** 2本を同じ時刻に移し、動かしてよければ同時に始める。始まりさえ揃えば、あとは同じ速さで進む */
const jump = async (time: number, again = false) => {
  paint(time);
  if (!loaded) return pick(run);
  if (!again) tries = 0;
  const mine = ++turn;
  const early = active() && covers(time) ? (leads.get(loud) ?? 0) : 0;
  const both = [original, made];
  for (const video of both) video.pause();
  const done = both.map(
    (video) => new Promise((ok) => video.addEventListener("seeked", ok, { once: true })),
  );
  original.currentTime = time + Math.max(0, -early);
  made.currentTime = Math.min(Math.max(0, time - run.range[0]) + Math.max(0, early), made.duration);
  await Promise.race([Promise.all(done), sleep(1000)]);
  if (mine !== turn || !active()) return;
  settled = performance.now() + 500;
  original.play().then(
    () => (started = true),
    (error: Error) => {
      // 省電力モードなどで自動再生を断られたら、止まった形に戻して、押してもらう
      if (error.name === "NotAllowedError") play(false);
    },
  );
  if (covers(time)) made.play().catch(() => {});
};

/** 白く塗るのは、いま押してほしい1つだけ。止まっている間は「再生」、動いている間は、鳴らしている方かコードの方の音のボタン */
const label = () => {
  const on = loaded && playing;
  $("play").textContent = on ? "一時停止" : "再生";
  const main = !on ? $("play") : loud === original ? sounds[0] : sounds[1];
  for (const button of [$("play"), ...sounds]) button.classList.toggle("main", button === main);
};

/** いまの状態に合わせて、2本を動かすか止める。終わっていたら、この回が作った所の頭へ戻る。音を切り替えたときや、見えないタブから戻ったときは、動いたまま片方だけ遅れるので、ずれも測り直す */
const sync = () => {
  label();
  tries = 0;
  settled = performance.now() + 500;
  if (active()) {
    if (original.paused) void jump(original.ended ? run.range[0] : original.currentTime);
  } else {
    original.pause();
    made.pause();
  }
};

/** ずれたら、2本を始め直す。1回目のずれは、音の出口を開くのにかかった時間などで、次には起きない。始め直しても残る遅れだけを覚え、その分もう片方を待たせる。再生の速さを変えて寄せると、iPhone の Safari は変えるたびに0.1秒止まる */
const align = () => {
  const time = original.currentTime;
  if (!covers(time)) return made.pause();
  if (made.ended || tries > 2) return;
  if (!made.paused) {
    const late = time - run.range[0] - made.currentTime;
    if (performance.now() < settled || Math.abs(late) < 0.05) return;
    if (tries) leads.set(loud, (leads.get(loud) ?? 0) + late);
  }
  tries++;
  void jump(time, true);
};

const tick = (_: number, { mediaTime }: VideoFrameCallbackMetadata) => {
  paint(mediaTime);
  if (!original.paused) align();
  if (covers(mediaTime)) draw?.(mediaTime);
  original.requestVideoFrameCallback(tick);
};

/** 動画を全部読み込んでから渡す。Cloudflare の静的な配信は途中からの読み出し（Range）に応えず、URL のままでは Chrome で時刻を動かせない */
const load = async (url: string, progress: (ratio: number) => void) => {
  const response = await fetch(url);
  if (!response.ok || !response.body) throw new Error(`${response.status} ${url}`);
  const total = Number(response.headers.get("content-length"));
  const parts: Uint8Array<ArrayBuffer>[] = [];
  const reader = response.body.getReader();
  for (let size = 0, part = await reader.read(); !part.done; part = await reader.read()) {
    parts.push(part.value);
    size += part.value.length;
    progress(total ? size / total : 0);
  }
  return URL.createObjectURL(new Blob(parts, { type: "video/mp4" }));
};
/** タグの preload は metadata にしておく。iPhone の Safari は、ほかの値だと、再生する前に時刻を動かしたまま戻ってこなくなる */
const attach = (video: HTMLVideoElement, url: string) =>
  new Promise((ok, fail) => {
    video.addEventListener("loadedmetadata", ok, { once: true });
    video.addEventListener("error", fail, { once: true });
    URL.revokeObjectURL(video.src);
    video.src = url;
  });

const say = (text: string) => ($("source").textContent = text);
const describe = () => {
  say(draw ? "コードの画面は、いまこのブラウザで動いている（音は録画）。" : "コードの画面は録画。");
  $("live").textContent = frame ? "録画に戻す" : "ここでコードを動かす";
  $("live").hidden = touch || !loaded || !run.live;
};

/** 選んだ回の動画を読み込み、つまみの指す時刻から始める。読み込みの間に別の回へ移ったら、古い方は捨てる */
const pick = async (next: Run) => {
  if (asked === next) return;
  asked = run = next;
  loaded = false;
  sync();
  describe();
  const ratios = [original.src ? 1 : 0, 0];
  const progress = (i: number) => (ratio: number) => {
    ratios[i] = ratio;
    if (asked === next)
      $("now").textContent = `${Math.floor(((ratios[0]! + ratios[1]!) / 2) * 100)}%`;
  };
  say("動画を読み込んでいます。");
  try {
    const [left, right] = await Promise.all([
      original.src || load(compare.dataset.original!, progress(0)),
      load(`/runs/${next.id}/web.mp4`, progress(1)),
    ]);
    if (asked !== next) return;
    // 省電力モードの iPhone は、押すまで動画を開かない
    void sleep(1000).then(() => {
      if (asked !== next || loaded) return;
      $("now").textContent = "";
      say("「再生」を押すと動きます。");
    });
    await Promise.all([original.src || attach(original, left), attach(made, right)]);
  } catch (error) {
    if (asked !== next) return;
    console.error(error);
    asked = undefined;
    playing = false;
    sync();
    $("now").textContent = "";
    return say("動画を読み込めませんでした。「再生」を押すと、もう一度読み込みます。");
  }
  if (asked !== next) return;
  loaded = true;
  $("now").textContent = "";
  label();
  describe();
  await jump(Number(seek.value));
};

const stopLive = () => {
  frame?.remove();
  frame = draw = undefined;
  describe();
};

$("live").addEventListener("click", async () => {
  if (frame) return stopLive();
  const mine = (frame = document.createElement("iframe"));
  mine.src = `/runs/${run.id}/app/`;
  mine.title = "AI の書いたコードの画面";
  mine.inert = true;
  $("live").textContent = "録画に戻す";
  say("コードを準備しています。10秒ほど、画面の操作が止まります。");
  made.after(mine);
  const ask = await import(/* @vite-ignore */ `/runs/${run.id}/live.js`).then(
    (file) => file.default as Draw,
    () => undefined,
  );
  for (let i = 0; ask && i < 400 && frame === mine; i++) {
    const [from, to] = run.range;
    const time = Math.min(Math.max(original.currentTime, from), to);
    if (mine.contentWindow && ask(mine.contentWindow, time) !== false) {
      draw = (at) => ask(mine.contentWindow!, at);
      mine.classList.add("ready");
      return describe();
    }
    await sleep(100);
  }
  if (frame !== mine) return;
  stopLive();
  say("このブラウザでは、コードを動かせませんでした。録画を映しています。");
});

for (const [i, button] of sounds.entries()) {
  const video = i ? made : original;
  button.addEventListener("click", () => {
    loud = loud === video ? undefined : video;
    original.muted = loud !== original;
    made.muted = loud !== made;
    for (const [j, other] of sounds.entries()) {
      const on = !!loud && loud === (j ? made : original);
      other.setAttribute("aria-pressed", String(on));
      other.textContent = on ? "音を消す" : "音を出す";
    }
    unlock();
    play(playing || !!loud);
  });
}

const play = (on: boolean) => {
  playing = on;
  if (on) void pick(run);
  sync();
};
/** 省電力モードの iPhone は、押した操作の中で play を呼んだ動画しか動かさない。時刻を揃えてからでは間に合わないので、先に呼んでおく */
const unlock = () => {
  if (started) return;
  for (const video of [original, made]) {
    video.play().catch(() => {});
    video.pause();
  }
};
const toggle = () => {
  unlock();
  play(!(loaded && playing));
};
$("play").addEventListener("click", toggle);
for (const screen of compare.querySelectorAll(".screen")) screen.addEventListener("click", toggle);

seek.addEventListener("input", () => {
  held = true;
  void jump(Number(seek.value));
});
seek.addEventListener("change", () => {
  held = false;
  sync();
});
for (const button of scenes) {
  button.addEventListener("click", () => void jump(Number(button.dataset.time)));
}
original.addEventListener("ended", sync);
document.addEventListener("visibilitychange", sync);

const show = (next: Run) => {
  if (frame) stopLive();
  run = next;
  compare.style.setProperty("--still", `url(/runs/${run.id}/compare.jpg)`);
  compare.style.setProperty("--from", String(run.range[0]));
  compare.style.setProperty("--to", String(run.range[1]));
  const select = document.querySelector<HTMLSelectElement>("#run");
  if (select) select.value = run.id;
};
// 回を選ぶと URL も変わるので、そのまま人に渡せる
document.querySelector<HTMLSelectElement>("#run")?.addEventListener("change", ({ target }) => {
  location.replace(`#${(target as HTMLSelectElement).value}`);
});
addEventListener("hashchange", () => {
  const next = named();
  if (!next || next === run) return;
  show(next);
  void pick(run);
});

$("copy").addEventListener("click", async () => {
  await navigator.clipboard.writeText($("copy").dataset.text!);
  $("copy").textContent = "コピーしました";
  await sleep(2000);
  $("copy").textContent = "文をコピー";
});

new IntersectionObserver(([entry]) => {
  shown = !!entry?.isIntersecting;
  sync();
}).observe(compare.querySelector(".pair")!);

original.requestVideoFrameCallback(tick);
show(run);
paint(run.range[0]);
const saver = (navigator as { connection?: { saveData?: boolean } }).connection?.saveData;
if (matchMedia("(prefers-reduced-motion: reduce)").matches || saver) {
  say("「再生」を押すと、動画を読み込みます。");
} else {
  play(true);
}
