// 完成品の中を歩き、曲を回す。完成品（runs/<回>/app/）は書き換えず、外から1コマずつ描かせる
import deckUrl from "./deck.ts?worker&url";
import type { Order, Report } from "./deck.ts";
import { split } from "./split.ts";
import { keepInHall, keepOnRoof, move, type Spot } from "./walk.ts";

interface App extends Window {
  /** 1コマ描く。view を渡さなければ、動画と同じカメラで写す */
  show?: (beat: number, view?: number[], free?: boolean) => void;
  stage: { fit: (scale: number) => void };
  HALL: { FROM: number };
  DANCE: {
    CREW: unknown[];
    pose: (beat: number, who: number, free: boolean) => { P: number[] };
  };
  makeParts: () => Promise<Float32Array<ArrayBuffer>[][]>;
}

const $ = <T extends HTMLElement>(id: string) => document.getElementById(id) as T;
const all = <T extends HTMLElement>(selector: string) => [
  ...document.querySelectorAll<T>(selector),
];
const sleep = (ms: number) => new Promise((done) => setTimeout(done, ms));

const world = $("world");
const guide = $<HTMLDialogElement>("guide");
const start = $<HTMLButtonElement>("start");
const desk = $("desk");
const plate = $("plate");
const seek = $<HTMLInputElement>("seek");
const speed = $<HTMLInputElement>("speed");
const parts = all(".part").map((part) => ({
  part,
  button: part.querySelector("button")!,
  fader: part.querySelector("input")!,
  level: 0,
}));
const loops = all<HTMLButtonElement>("#loops button");
const scenes = all<HTMLButtonElement>(".scenes button");

const RATE = 44100;
/** 1拍の長さ（サンプル数） */
const BEAT = (RATE * 60) / Number(desk.style.getPropertyValue("--bpm"));
/** 曲は66拍と少しで終わる。小節の数がそろう所まで待って、頭へ戻る */
const LAP = 68;

let app: App;
let sounds: Float32Array<ArrayBuffer>[][];
let context: AudioContext | undefined;
let node: AudioWorkletNode | undefined;
let report: Report = [0, 0, 0, [0, 0, 0, 0]];
let playing = false;
let film = false; // 動画と同じカメラで見ているか
let loop: [number, number] | null = null; // くり返す拍

const roof: Spot = { at: [0, 1.45, 3.4], yaw: 0, pitch: -3, lens: 50 };
const hall: Spot = { at: [0, 1.5, 3], yaw: 0, pitch: -6, lens: 40 };
let spot = roof;

const send = (order: Order) => node?.port.postMessage(order);

/** いま聞こえている拍。音が耳に届くまでの遅れの分だけ、レコードの場所より手前になる */
const beatNow = () => {
  const [time, at, turning] = report;
  const late = context ? context.currentTime - (context.outputLatency || 0) - time : 0;
  const beat = (at + late * turning * RATE) / BEAT;
  const [from, to] = loop ?? [0, LAP];
  if (beat >= to) return beat - (to - from);
  return beat < from && at / BEAT >= from ? beat + (to - from) : Math.max(0, beat);
};

// 歩く
const STEPS: Record<string, readonly [number, number, number]> = {
  KeyW: [0, 0, -1],
  ArrowUp: [0, 0, -1],
  KeyS: [0, 0, 1],
  ArrowDown: [0, 0, 1],
  KeyA: [-1, 0, 0],
  KeyD: [1, 0, 0],
  KeyE: [0, 1, 0],
  KeyQ: [0, -1, 0],
};
const TURNS: Record<string, number> = { ArrowLeft: 1, ArrowRight: -1 };
const held = new Set<string>();
const pace = [0, 0, 0, 0]; // 右・上・手前へ歩く速さと、向きを変える速さ

const freeCamera = (on: boolean) => {
  film = !on;
  $("film").setAttribute("aria-pressed", String(film));
};
const walk = (seconds: number, beat: number) => {
  const want = [0, 0, 0, 0];
  for (const code of held) {
    STEPS[code]?.forEach((step, i) => (want[i]! += step * (i === 1 ? 1.6 : 2.8)));
    want[3]! += (TURNS[code] ?? 0) * 90;
  }
  // 歩き出しと止まり際を、少しなめらかにする
  pace.forEach((now, i) => (pace[i] = now + (want[i]! - now) * (1 - Math.exp(-seconds * 12))));
  spot = beat < app.HALL.FROM ? roof : hall;
  spot.yaw += pace[3]! * seconds;
  move(
    spot,
    pace.map((step) => step * seconds),
  );
  if (spot === hall) keepInHall(hall, world.clientWidth / world.clientHeight);
  else
    keepOnRoof(
      roof,
      app.DANCE.CREW.map((_, i) => app.DANCE.pose(beat, i, true).P),
    );
};

let grip: [number, number] | undefined;
world.addEventListener("pointerdown", (event) => {
  if (event.target !== world) return;
  world.setPointerCapture(event.pointerId);
  grip = [event.clientX, event.clientY];
});
world.addEventListener("pointermove", (event) => {
  if (!grip) return;
  const degrees = spot.lens / world.clientHeight;
  spot.yaw += (event.clientX - grip[0]) * degrees;
  spot.pitch += (event.clientY - grip[1]) * degrees;
  grip = [event.clientX, event.clientY];
  freeCamera(true);
});
world.addEventListener("lostpointercapture", () => (grip = undefined));
world.addEventListener(
  "wheel",
  (event) => {
    event.preventDefault();
    const step = event.deltaY * 0.004;
    const tilt = (spot.pitch * Math.PI) / 180;
    move(spot, [0, -step * Math.sin(tilt), step * Math.cos(tilt)]);
    freeCamera(true);
  },
  { passive: false },
);

// 回す
const turn = (on: boolean) => {
  playing = on;
  send({ speed: on ? Number(speed.value) : 0 });
  $("play").textContent = on ? "一時停止" : "再生";
};
/** くり返している間に飛んだら、くり返す所も一緒に移す。2回に分けて送ると、間で元の所へ引き戻される */
const jump = (time: number) => {
  const to = time * RATE;
  if (loop) repeat(loop[1] - loop[0], to / BEAT, to);
  else send({ jump: to });
};
/** いまの拍から beats 拍をくり返す。0 なら、くり返しをやめる */
const repeat = (beats: number, near = loop?.[0] ?? beatNow(), to?: number) => {
  const from = Math.min(Math.round(near), LAP - beats);
  loop = beats ? [from, from + beats] : null;
  send({ loop: loop && [loop[0] * BEAT, loop[1] * BEAT], jump: to });
  for (const button of loops)
    button.setAttribute("aria-pressed", String(Number(button.dataset.beats) === beats));
  desk.style.setProperty("--again", String((from * BEAT) / RATE));
  desk.style.setProperty("--again-to", String(((from + beats) * BEAT) / RATE));
};
const blend = () =>
  send({
    volumes: parts.map(({ button, fader }) =>
      button.ariaPressed === "true" ? Number(fader.value) : 0,
    ),
  });

$("play").addEventListener("click", () => turn(!playing));
seek.addEventListener("input", () => jump(Number(seek.value)));
for (const button of scenes)
  button.addEventListener("click", () => jump(Number(button.dataset.time)));
for (const button of loops)
  button.addEventListener("click", () =>
    repeat(button.ariaPressed === "true" ? 0 : Number(button.dataset.beats)),
  );
for (const { button, fader } of parts) {
  button.addEventListener("click", () => {
    button.setAttribute("aria-pressed", String(button.ariaPressed !== "true"));
    blend();
  });
  fader.addEventListener("input", () => {
    button.setAttribute("aria-pressed", "true");
    blend();
  });
}
speed.addEventListener("input", () => {
  // 元の速さに戻しやすいよう、近くでは吸い付ける
  if (Math.abs(Number(speed.value) - 1) < 0.03) speed.value = "1";
  $("rate").textContent = `${Number(speed.value).toFixed(2)}倍`;
  if (playing) turn(true);
});

/** レコードの真ん中から見た、指の向き */
const angle = ({ clientX, clientY }: PointerEvent) => {
  const { left, top, width } = plate.getBoundingClientRect();
  return Math.atan2(clientY - top - width / 2, clientX - left - width / 2);
};
let finger: number | undefined;
plate.addEventListener("pointerdown", (event) => {
  plate.setPointerCapture(event.pointerId);
  finger = angle(event);
  send({ hold: true });
});
plate.addEventListener("pointermove", (event) => {
  if (finger === undefined) return;
  const next = angle(event);
  const turned = Math.atan2(Math.sin(next - finger), Math.cos(next - finger));
  finger = next;
  // 1回りで1小節（4拍）
  send({ push: (turned / (Math.PI * 2)) * 4 * BEAT });
});
plate.addEventListener("lostpointercapture", () => {
  finger = undefined;
  send({ hold: false });
});

// キー。押した物に当てたままだと、次のスペースや矢印がそちらに効いてしまうので外す
document.addEventListener("pointerup", () =>
  (document.activeElement as HTMLElement | null)?.blur(),
);
document.addEventListener("keydown", (event) => {
  const { code, target, repeat: again } = event;
  if (guide.open || event.metaKey || event.ctrlKey || event.altKey) return;
  const digit = parts[Number(/^Digit(\d)$/.exec(code)?.[1]) - 1];
  if (digit) {
    if (!again) digit.button.click();
  } else if ((code in STEPS || code in TURNS) && !(target instanceof HTMLInputElement)) {
    held.add(code);
    freeCamera(true);
    event.preventDefault();
  } else if (code === "Space" && !(target instanceof HTMLButtonElement)) {
    if (!again) turn(!playing);
    event.preventDefault();
  }
});
document.addEventListener("keyup", ({ code }) => held.delete(code));
addEventListener("blur", () => held.clear());
$("film").addEventListener("click", () => freeCamera(film));
$("help").addEventListener("click", () => guide.showModal());

const paint = (beat: number) => {
  const time = (beat * BEAT) / RATE;
  const scene = scenes.findLast((button) => Number(button.dataset.time) <= time + 0.02);
  desk.style.setProperty("--at", String(time));
  desk.style.setProperty("--turn", `${beat * 90}deg`);
  seek.value = String(time);
  for (const button of scenes) button.setAttribute("aria-current", String(button === scene));
  parts.forEach((part, i) => {
    part.level = Math.max(report[3][i]!, part.level * 0.85);
    part.part.style.setProperty("--level", String(Math.min(1, part.level * 1.8)));
  });
};

let last = 0;
let slow = 0;
let scale = 0;
const tick = (now: number) => {
  requestAnimationFrame(tick);
  const ms = now - last;
  last = now;
  const beat = beatNow();
  if (film) app.show!(beat);
  else {
    walk(Math.min(ms, 100) / 1000, beat);
    app.show!(beat, [...spot.at, spot.yaw, spot.pitch, spot.lens], true);
  }
  paint(beat);
  // 毎秒45コマを下回り続けたら、描く細かさを一段ずつ下げる（完成品と同じやり方）
  if (ms > 250) return;
  slow = slow * 0.97 + (ms > 22 ? 0.03 : 0);
  if (slow > 0.6 && scale > 0.7) {
    scale *= 0.8;
    app.stage.fit(scale);
    slow = 0;
  }
};

const say = (text: string) => ($("note").textContent = text);
/** 完成品を読み込み、曲を4つの部品に分けて作らせる */
const prepare = async () => {
  const frame = document.createElement("iframe");
  frame.src = world.dataset.app!;
  frame.title = "AI の書いたコードの画面";
  frame.inert = true;
  world.prepend(frame);
  for (let i = 0; !(frame.contentWindow as App | null)?.show; i++) {
    if (i > 400) throw new Error("完成品が動き出しません");
    await sleep(100);
  }
  app = frame.contentWindow as App;
  const { innerWidth: width, innerHeight: height, devicePixelRatio: ratio } = app;
  scale = Math.min(ratio, 2, Math.sqrt(2.1e6 / (width * height)));
  app.show!(12.2, [1.5, 0.75, 3.3, 20, 6, 50], true);
  frame.classList.add("ready");
  const script = app.document.createElement("script");
  script.textContent = split(await (await fetch(`${world.dataset.app}sound.js`)).text());
  app.document.head.append(script);
  sounds = await app.makeParts();
};

const fail = (error: unknown) => {
  console.error(error);
  start.disabled = true;
  say("このブラウザでは、コードを動かせませんでした。");
  if (!guide.open) guide.showModal();
};
const begin = async () => {
  context = new AudioContext({ sampleRate: RATE });
  await context.audioWorklet.addModule(deckUrl);
  node = new AudioWorkletNode(context, "deck", {
    numberOfInputs: 0,
    outputChannelCount: [2],
    processorOptions: { parts: sounds, end: LAP * BEAT },
  });
  node.port.onmessage = ({ data }: MessageEvent<Report>) => (report = data);
  node.connect(context.destination);
  start.textContent = "続ける";
  say("");
  turn(true);
  requestAnimationFrame(tick);
};
start.addEventListener("click", () => {
  if (!context) begin().catch(fail);
});
guide.addEventListener("cancel", (event) => {
  if (!context) event.preventDefault();
});

guide.showModal();
// 完成品は、組み立てに数秒、動かすのにも重い計算が要る。スマホでは固まるので、読み込まない
if (matchMedia("(pointer: coarse)").matches) {
  start.hidden = true;
  say("スマホでは重くて動かせません。パソコンで開いてください。");
  // 窓を開くと、中の最初のリンクが選ばれ、iPhone の Safari は枠を付ける。見出しから始め、枠はキーで移ったときだけ出す
  const title = $("title");
  title.tabIndex = -1;
  title.focus();
} else {
  prepare().then(() => {
    say("音が出ます。");
    start.disabled = false;
    start.focus();
  }, fail);
}
