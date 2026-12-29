// 始める前の重い計算（髪と曲）を、画面を止めずに裏で済ませる（Worker）。計算は、完成品のコードにさせる。
// importScripts が使える形の Worker なので、型だけでも import・export の文を書くと、開発サーバーで動かない
type Hair = import("./load.ts").Hair;
type Song = import("./load.ts").Song;
type Job = import("./load.ts").Job;
interface Mesh {
  geometry: {
    attributes: Record<string, { array: Float32Array<ArrayBuffer>; itemSize: number }>;
    index: { array: Uint32Array<ArrayBuffer> };
  };
}

declare const importScripts: (...urls: string[]) => void;
declare const THREE: { Scene: new () => object };
declare const DANCE: { CREW: unknown[] };
declare const FACE: { KEYS: unknown[] };
declare const BODY: { HAIR2: unknown[]; makeHair: (style: unknown, light: unknown) => Mesh };
declare const Dancer: new (
  scene: object,
  who: number,
  light: unknown,
) => { hair: Mesh; hair3?: Mesh };
declare const makeParts: () => Promise<Song>;

const give = (made: Hair | Song, arrays: ArrayBufferView<ArrayBuffer>[]) =>
  self.postMessage(made, { transfer: arrays.map(({ buffer }) => buffer) });
const grow = ({ geometry: { attributes, index } }: Mesh) => {
  const points = Object.entries(attributes).map(
    ([name, { array, itemSize }]): Hair["points"][number] => [name, array, itemSize],
  );
  give({ points, index: index.array }, [...points.map(([, array]) => array), index.array]);
};

// そのままでは、待っているあいだの失敗が、ページへ伝わらない
self.onunhandledrejection = ({ reason }) => {
  throw reason;
};
self.onmessage = async ({ data: { urls, make } }: MessageEvent<Job>) => {
  Object.assign(self, { window: self });
  // 元の Math.hypot は、桁あふれに備えるぶん遅く、髪の計算の半分近くを占める。ここの値はどれも小さい
  Math.hypot = (a = 0, b = 0, c = 0, d = 0) => Math.sqrt(a * a + b * b + c * c + d * d);
  importScripts(...urls);
  if (make === "song") {
    const song = await makeParts();
    give(song, song.flat());
  } else {
    // 髪の並びは乱数で決まり、乱数は前の人から続く。完成品と同じ順に生やさないと、違う髪になる
    DANCE.CREW.forEach((_, who) => {
      const { hair, hair3 } = new Dancer(new THREE.Scene(), who, FACE.KEYS[0]);
      grow(hair);
      if (hair3) grow(hair3);
    });
    for (const style of BODY.HAIR2) grow(BODY.makeHair(style, FACE.KEYS[0]));
  }
  self.close();
};
