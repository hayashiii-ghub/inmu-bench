// 元の動画と、AI の書いたコードの画面の録画を、同じ時刻で動かす。時刻はどれも、元の動画の秒で数える

interface Run {
  id: string;
  range: [number, number];
  /** 作った方の画面の見出し */
  word: string;
}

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

if (matchMedia("(pointer: coarse)").matches) {
  // 遊ぶページは、スマホでは重くて動かせない。行き止まりへ送らないよう、入口を押せなくする
  $("enter").removeAttribute("href");
}

/** URL の # で名指しされた回。無ければ先頭の回を映す */
const named = () => runs.find(({ id }) => location.hash === `#${id}`);

let run = named() ?? runs[0]!;
let asked: Run | undefined; // 動画を取りに行った回
let ready: Promise<unknown> | undefined; // 元の動画を開き終えるのを待つ
let fetching = new AbortController(); // いまの読み込み。次を始めるときに、古い方を止める
let loaded = false;
let playing = false;
let started = false; // 一度でも再生できたか
let held = false; // つまみを動かしている間
let shown = true; // 画面の中に見えている間
let tries = 0; // ずれを直すために、続けて始め直した回数
let settled = 0; // 動き出しが落ち着く時刻。ずれは、ここを過ぎてから測る
let turn = 0;
let moving = false; // 2本を止めて、時刻を揃えている間
let opening = true; // 題字を出して止まっている、開いてすぐの間
let loud: HTMLVideoElement | undefined;
/** 作った方を何秒先から始めるか。負なら、元の動画の方を先から始める。遅れるのは音を出す方なので、どちらの音を出すかごとに覚える */
const leads = new Map<typeof loud, number>();

/** 終わりの1コマで「作っていない」と出さないよう、前後に少し余裕を持たせる */
const covers = (time: number) => time > run.range[0] - 0.05 && time < run.range[1] + 0.05;

const paint = (time: number) => {
  const scene = scenes.findLast((button) => Number(button.dataset.time) <= time + 0.02);
  compare.style.setProperty("--at", String(time));
  if (!held) seek.value = String(time);
  const clock = (seconds: number) => `0:${String(Math.floor(seconds)).padStart(2, "0")}`;
  $("clock").textContent = `${clock(time)} / ${clock(Number(seek.max))}`;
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
  moving = true;
  for (const video of both) video.pause();
  const done = both.map(
    (video) => new Promise((ok) => video.addEventListener("seeked", ok, { once: true })),
  );
  original.currentTime = time + Math.max(0, -early);
  made.currentTime = Math.min(Math.max(0, time - run.range[0]) + Math.max(0, early), made.duration);
  await Promise.race([Promise.all(done), sleep(1000)]);
  if (mine !== turn) return;
  moving = false;
  if (!active()) return;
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

const SILENT = "いまは音を消してあります。";
const say = (text: string) => ($("source").textContent = text);

/** 開いてすぐに見せる時刻。まん中の人の顔が、線でちょうど半分に割れる */
const CARD = 0.8;
/** 題字を消して、time から始められる形にする */
const raise = (time = run.range[0]) => {
  opening = false;
  compare.classList.remove("opening");
  seek.value = String(time);
  if (loaded) {
    original.currentTime = time;
    say(SILENT);
  }
  label();
};

/** 塗りつぶすのは、いま押してほしい1つだけ。止まっている間は「再生」、音を消して動いている間は、作った方の音のボタン */
const label = () => {
  $("play").textContent = playing ? "一時停止" : opening ? "音を出して再生" : "再生";
  const main = !playing ? $("play") : loud ? undefined : sounds[1];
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

/** requestVideoFrameCallback は使わない。iPhone の Safari で、再生中なのに呼ばれなくなり、時計が止まったことがある */
const tick = () => {
  if (!original.paused) {
    paint(original.currentTime);
    align();
  }
  requestAnimationFrame(tick);
};

/** 動画を全部読み込んでから渡す。Cloudflare の静的な配信は途中からの読み出し（Range）に応えず、URL のままでは Chrome で時刻を動かせない */
const load = async (url: string, signal: AbortSignal, progress: (ratio: number) => void) => {
  const response = await fetch(url, { signal });
  if (!response.ok || !response.body) throw new Error(`${response.status} ${url}`);
  const total = Number(response.headers.get("content-length"));
  const parts: Uint8Array<ArrayBuffer>[] = [];
  const reader = response.body.getReader();
  for (let size = 0, part = await reader.read(); !part.done; part = await reader.read()) {
    parts.push(part.value);
    size += part.value.length;
    progress(total ? size / total : 0);
  }
  return new Blob(parts, { type: "video/mp4" });
};
/** タグの preload は metadata にしておく。iPhone の Safari は、ほかの値だと、再生する前に時刻を動かしたまま戻ってこなくなる */
const attach = (video: HTMLVideoElement, file: Blob) =>
  new Promise((ok, fail) => {
    video.addEventListener("loadedmetadata", ok, { once: true });
    video.addEventListener(
      "error",
      () => {
        // 残しておくと、次に押したときに取り直さない
        video.removeAttribute("src");
        fail(new Error("動画を開けない"));
        if (loaded) giveUp();
      },
      { once: true },
    );
    URL.revokeObjectURL(video.src);
    video.src = URL.createObjectURL(file);
  });

const giveUp = () => {
  fetching.abort();
  asked = undefined;
  loaded = playing = false;
  compare.classList.add("loading");
  sync();
  $("now").textContent = "";
  say("動画を読み込めませんでした。「再生」を押すと、もう一度読み込みます。");
};

/** 選んだ回の動画を読み込み、つまみの指す時刻から始める。読み込みの間に別の回へ移ったら、古い方は捨てる */
const pick = async (next: Run) => {
  if (asked === next) return;
  asked = run = next;
  loaded = false;
  fetching.abort();
  const { signal } = (fetching = new AbortController());
  // 届くまでは、前の版の映像を残さず、見比べの画像を見せる
  compare.classList.add("loading");
  sync();
  const ratios = [original.src ? 1 : 0, 0];
  const progress = (i: number) => (ratio: number) => {
    ratios[i] = ratio;
    if (!signal.aborted)
      $("now").textContent = `${Math.floor(((ratios[0]! + ratios[1]!) / 2) * 100)}%`;
  };
  say("動画を読み込んでいます。");
  try {
    const [left, right] = await Promise.all([
      original.src ? undefined : load(compare.dataset.original!, signal, progress(0)),
      load(`/runs/${next.id}/web.mp4`, signal, progress(1)),
    ]);
    if (signal.aborted) return;
    // 省電力モードの iPhone は、押すまで動画を開かない
    void sleep(1000).then(() => {
      if (signal.aborted || loaded) return;
      playing = false;
      label();
      $("now").textContent = "";
      say("「再生」を押すと動きます。");
    });
    if (left) ready = attach(original, left);
    await Promise.all([ready, attach(made, right)]);
  } catch (error) {
    if (signal.aborted) return;
    console.error(error);
    return giveUp();
  }
  if (signal.aborted) return;
  loaded = true;
  compare.classList.remove("loading");
  $("now").textContent = "";
  label();
  say(loud || opening ? "" : SILENT);
  await jump(opening ? CARD : Number(seek.value));
};

for (const [i, button] of sounds.entries()) {
  const video = i ? made : original;
  button.addEventListener("click", () => {
    if (opening) raise();
    loud = loud === video ? undefined : video;
    original.muted = loud !== original;
    made.muted = loud !== made;
    for (const [j, other] of sounds.entries())
      other.setAttribute("aria-pressed", String(!!loud && loud === (j ? made : original)));
    if (loaded) say(loud ? "" : SILENT);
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
  if (opening) return sounds[1]!.click();
  unlock();
  play(!playing);
};
$("play").addEventListener("click", toggle);

// 線。触ったら、開いたときの動き（style.css の sway）は止め、題字も引く。題字の下のあごまで見比べられる
const wipe = $<HTMLInputElement>("wipe");
const pair = wipe.parentElement!;
wipe.addEventListener("input", () => {
  pair.style.animation = "none";
  pair.style.setProperty("--wipe", `${wipe.value}%`);
  compare.classList.add("touched");
});
// 指では、#wipe を通さず（style.css）、触れた所へ線を直に動かす。iPhone の Safari の #wipe は、まん中の高さの細い溝でしか動かない。縦に送ろうとした指では動かさない
let touch: PointerEvent | undefined;
pair.addEventListener("pointerdown", (event) => (touch = event));
pair.addEventListener("pointermove", ({ pointerType, buttons, clientX, clientY }) => {
  if (pointerType === "mouse" && !buttons) return;
  if (touch && Math.abs(clientX - touch.clientX) <= Math.abs(clientY - touch.clientY)) return;
  touch = undefined;
  const { left, width } = pair.getBoundingClientRect();
  wipe.value = String(((clientX - left) / width) * 100);
  wipe.dispatchEvent(new Event("input"));
});

/** 矢印キーの1回分。つまみの刻みは、手で滑らかに動かせるように細かくしてあり、そのままではほとんど進まない */
for (const [input, step] of [
  [wipe, 5],
  [seek, 1],
] as const) {
  input.addEventListener("keydown", (event) => {
    const way = { ArrowLeft: -1, ArrowDown: -1, ArrowRight: 1, ArrowUp: 1 }[event.key];
    if (!way || event.altKey || event.ctrlKey || event.metaKey) return;
    event.preventDefault();
    input.value = String(Number(input.value) + way * step);
    input.dispatchEvent(new Event("input"));
    input.dispatchEvent(new Event("change"));
  });
}

seek.addEventListener("input", () => {
  held = true;
  const time = Number(seek.value);
  if (opening) raise(time);
  void jump(time);
});
seek.addEventListener("change", () => {
  held = false;
  sync();
});
for (const button of scenes) {
  button.addEventListener("click", () => {
    const time = Number(button.dataset.time);
    if (opening) raise(time);
    void jump(time);
  });
}
original.addEventListener("ended", sync);
// イヤホンを抜いたときや、キーボードの停止キーなど、ページの外から止められたら、止めた形に揃える。放っておくと、ずれと見て鳴らし直す
for (const video of [original, made]) {
  video.addEventListener("pause", () => {
    const ours = moving || video.ended || (video === made && !covers(original.currentTime));
    if (video.paused && active() && !ours && !document.hidden) play(false);
  });
}
document.addEventListener("visibilitychange", sync);

const show = (next: Run) => {
  run = next;
  compare.style.setProperty("--still", `url(/runs/${run.id}/compare.jpg)`);
  compare.style.setProperty("--from", String(run.range[0]));
  compare.style.setProperty("--to", String(run.range[1]));
  $("word").textContent = run.word;
  for (const tab of document.querySelectorAll("#tabs a"))
    tab.setAttribute("aria-current", String(tab.getAttribute("href") === `#${run.id}`));
  for (const part of document.querySelectorAll<HTMLElement>("#about > div"))
    part.hidden = part.dataset.run !== run.id;
};
// 回の札は # へのリンクなので、URL をそのまま人に渡せる
addEventListener("hashchange", () => {
  const next = named() ?? runs[0]!;
  if (next === run) return;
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

requestAnimationFrame(tick);
show(run);
paint(CARD);
const saver = (navigator as { connection?: { saveData?: boolean } }).connection?.saveData;
if (matchMedia("(prefers-reduced-motion: reduce)").matches || saver) {
  label();
} else {
  void pick(run);
}
