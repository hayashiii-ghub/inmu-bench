// 完成品（runs/<回>/app/）を読み込んで、動かせる形にする。重い準備は、裏（prep.ts）と小分けで済ませ、画面を止めない
import { shave, split } from "./split.ts";

/** 裏（prep.ts）への頼みごと */
export interface Job {
  urls: string[];
  make: "hair" | "song";
}
/** 髪ひとり分。頂点ごとの値は [名前、中身、1つあたりの数] */
export interface Hair {
  points: [string, Float32Array<ArrayBuffer>, number][];
  index: Uint32Array<ArrayBuffer>;
}
/** 曲の部品ごとの、左右の音 */
export type Song = Float32Array<ArrayBuffer>[][];

interface Attribute {
  array: ArrayLike<number> | null;
  onUpload: (done: (this: Attribute) => void) => Attribute;
}
interface Mesh {
  parent: Mesh | null;
  isLight?: boolean;
  material?: { side: number };
  customDepthMaterial?: { side: number };
  visible: boolean;
  frustumCulled: boolean;
  userData: { count?: number };
  layers: { enable: (layer: number) => void; disable: (layer: number) => void };
  geometry: {
    attributes: object;
    setAttribute: (name: string, attribute: Attribute) => void;
    setIndex: (index: Attribute) => void;
    computeBoundingSphere: () => void;
  };
}
type Walk = (visit: (object: Mesh) => void) => void;
interface Scene {
  traverse: Walk;
  traverseVisible: Walk;
}
interface Camera {
  layers: { set: (layer: number) => void };
}
interface Step {
  scene: Scene;
  camera: Camera;
  target: object | null;
}
export interface Stage {
  /** 1コマ描く。free なら、動画のカットごとの細工をしない */
  draw: (beat: number, view: number[], free: boolean) => void;
  /** 描く細かさ。画面の1ピクセルを、何画素で描くか */
  fit: (scale: number) => void;
  gl: {
    properties: {
      get: (material: object) => { currentProgram: { id: number; isReady: () => boolean } };
    };
    getRenderTarget: () => object | null;
    setRenderTarget: (target: object | null) => void;
    compile: (scene: Scene, camera: Camera) => void;
    render: (scene: Scene, camera: Camera) => void;
    readRenderTargetPixels: (
      target: object,
      ...area: [x: number, y: number, width: number, height: number, into: Uint16Array]
    ) => void;
  };
}
declare global {
  interface Window {
    THREE: { BufferAttribute: new (array: ArrayLike<number>, size: number) => Attribute };
    HALL: { FROM: number };
    DANCE: {
      CREW: unknown[];
      camera: (beat: number) => number[];
      pose: (beat: number, who: number, free: boolean) => { P: number[] };
    };
    makeStage: (canvas: HTMLCanvasElement) => Stage;
    /** 毛のない頭を受け取る（split.ts の shave） */
    plant: (head: Mesh) => Mesh;
  }
}

const FILES = ["three.min", "take", "dance", "face", "body", "hall", "stage", "sound"];
const EDITS: Record<string, (source: string) => string> = { body: shave, sound: split };
const sleep = (ms: number) => new Promise((done) => setTimeout(done, ms));

const run = (src: string) =>
  new Promise((onload, onerror) => {
    document.head.append(Object.assign(document.createElement("script"), { src, onload, onerror }));
  });

/** 毛のない頭に、裏で生やした髪を植える */
const wear = ({ geometry, userData }: Mesh, { points, index }: Hair) => {
  const { BufferAttribute } = window.THREE;
  // GPU へ送ったら、手元の分（全部で約300MB）は捨てる
  const once = (array: ArrayLike<number>, size: number) =>
    new BufferAttribute(array, size).onUpload(function () {
      this.array = null;
    });
  for (const [name, array, size] of points) geometry.setAttribute(name, once(array, size));
  geometry.setIndex(once(index, 1));
  geometry.computeBoundingSphere(); // 描く順を決めるのに使う。捨てたあとでは測れない
  userData.count = index.length;
};

/** beat 拍の場面を、描く前に支度する。初めて描く物は、プログラムの組み立てと最初の1回とで、0.1秒ほどずつ止まる。
 *  組み立ては全部を並べて進め、最初の1回は、出来た物から1種類ずつ済ませる */
export const warm = async ({ gl, draw }: Stage, beat: number) => {
  /** 1コマ分の描く命令を、描かずに集める。遠くから見て、全部を画面に入れる */
  const steps = () => {
    const list: Step[] = [];
    const { render } = gl;
    gl.render = (scene, camera) => list.push({ scene, camera, target: gl.getRenderTarget() });
    draw(beat, [0, 1, 40, 0, 0, 50], true);
    gl.render = render;
    return list as [Step, ...Step[]];
  };
  const all = steps();
  const [{ scene, camera, target }] = all;
  // 影は、光が同じで材質だけが違う場面として組み立てる。面の向きは、three.js が影を描くときに替えるのと同じにする
  const shadows: Scene = {
    traverseVisible: (visit) => scene.traverseVisible(visit),
    traverse: (visit) =>
      scene.traverse((mesh) => {
        const material = mesh.customDepthMaterial;
        if (!material) return;
        material.side = [1, 0, 2][mesh.material!.side]!;
        visit(Object.create(mesh, { material: { value: material } }) as Mesh);
      }),
  };
  for (const step of [{ scene: shadows, camera, target }, ...all]) {
    gl.setRenderTarget(step.target);
    gl.compile(step.scene, step.camera);
  }

  const program = (material: object) => gl.properties.get(material).currentProgram;
  const kinds = new Map<string, Mesh>();
  scene.traverse((object) => {
    if (object.isLight) object.layers.enable(1);
    if (!object.material) return;
    const { id } = program(object.material);
    const kind = [id, ...Object.keys(object.geometry.attributes)].join();
    if (!kinds.has(kind)) kinds.set(kind, object);
  });
  for (const mesh of kinds.values()) {
    const { material, customDepthMaterial } = mesh;
    for (const need of [material, customDepthMaterial])
      while (need && !program(need).isReady()) await sleep(5);
    // 待つあいだに、窓の大きさや人の居場所が変わっていることがある
    const [now] = steps();
    const hidden: Mesh[] = [];
    for (let at: Mesh | null = mesh; at; at = at.parent) if (!at.visible) hidden.push(at);
    for (const object of hidden) object.visible = true;
    mesh.layers.enable(1);
    camera.layers.set(1);
    gl.setRenderTarget(now.target);
    gl.render(scene, camera);
    gl.readRenderTargetPixels(now.target!, 0, 0, 1, 1, new Uint16Array(4)); // 描き終わるまで待つ
    camera.layers.set(0);
    mesh.layers.disable(1);
    for (const object of hidden) object.visible = false;
    await sleep(0);
  }
};

/** 完成品を読み込み、屋上の場面と曲の支度ができたら返す */
export const load = async (canvas: HTMLCanvasElement, base: string) => {
  const urls = await Promise.all(
    FILES.map(async (name) => {
      const source = await (await fetch(`${base}${name}.js`)).text();
      const code = EDITS[name]?.(source) ?? source;
      return URL.createObjectURL(new Blob([code], { type: "text/javascript" }));
    }),
  );
  const ask = (make: Job["make"]) => {
    const worker = new Worker(new URL("./prep.ts", import.meta.url));
    worker.postMessage({ urls, make } satisfies Job);
    return worker;
  };
  const hair = ask("hair");
  const song = ask("song");
  const broken = new Promise<never>((_, fail) => (hair.onerror = song.onerror = fail));
  const sounds = new Promise<Song>((done) => (song.onmessage = ({ data }) => done(data)));

  // 毛のない頭と、裏から届く髪は、どちらも完成品が作る順に並ぶ
  const bald: Mesh[] = [];
  const grown: Hair[] = [];
  const plant = () => {
    while (bald.length && grown.length) wear(bald.shift()!, grown.shift()!);
  };
  hair.onmessage = ({ data }) => {
    grown.push(data);
    plant();
  };
  window.plant = (head) => {
    head.frustumCulled = false;
    head.userData.count = 0;
    bald.push(head);
    plant();
    return head;
  };

  const prepare = async () => {
    for (const url of urls) await run(url);
    const stage = window.makeStage(canvas);
    stage.fit(0.01); // 支度では絵を見せないので、小さく描く
    await warm(stage, 0);
    while (bald.length) await sleep(20);
    return { stage, sounds: await sounds };
  };
  return Promise.race([broken, prepare()]);
};
