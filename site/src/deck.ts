// 曲を4つの部品に分けたまま回すレコード（AudioWorklet）。場所はどれも、曲の頭からのサンプル数
declare const sampleRate: number;
declare const currentTime: number;
declare const registerProcessor: (name: string, processor: unknown) => void;
declare class AudioWorkletProcessor {
  readonly port: MessagePort;
}

export interface Disc {
  /** 部品ごとの、左右の音 */
  parts: Float32Array[][];
  /** ここまで来たら頭へ戻る */
  end: number;
}
export interface Order {
  /** 回す速さ。1 で元の速さ、0 で止まる */
  speed?: number;
  /** 部品ごとの音量 */
  volumes?: number[];
  /** くり返す所 */
  loop?: [number, number] | null;
  /** レコードを手でつかんでいるか */
  hold?: boolean;
  /** つかんだ手が動いた分 */
  push?: number;
  /** 飛び移る先 */
  jump?: number;
}
/** 音の時計の時刻、そのときの場所と速さ、部品ごとの音の大きさ */
export type Report = [time: number, at: number, speed: number, levels: number[]];

/** 手を離れたレコードの速さが、1秒でどれだけ変わるか。止めるとゆっくり止まり、勢いよく回して離すと、しばらく回ってから元の速さへ戻る */
const DRAG = 4;
/** 手に付いてくるまでの時間（秒） */
const GRIP = 0.03;
/** 飛び移るときに、前の音と重ねる長さ（秒）。重ねないとプツッと鳴る */
const FADE = 0.006;

const read = (wave: Float32Array, at: number) => {
  const i = Math.floor(at);
  const t = at - i;
  const a = wave[i - 1] ?? 0;
  const b = wave[i] ?? 0;
  const c = wave[i + 1] ?? 0;
  const d = wave[i + 2] ?? 0;
  return b + 0.5 * t * (c - a + t * (2 * a - 5 * b + 4 * c - d + t * (3 * (b - c) + d - a)));
};

export class Deck extends AudioWorkletProcessor {
  private at = 0;
  private now = 0;
  private speed = 0;
  private volumes = [1, 1, 1, 1];
  private loop: [number, number] | null = null;
  private hand: number | null = null;
  private old = 0;
  private fade = 0;
  /** 針は、レコードが動いた分だけ鳴る。止まりかけは小さくなり、止まると黙る */
  private force = 0;
  private readonly gains = [1, 1, 1, 1];
  private levels = [0, 0, 0, 0];
  private blocks = 0;
  private readonly disc: Disc;

  constructor({ processorOptions }: { processorOptions: Disc }) {
    super();
    this.disc = processorOptions;
    this.port.onmessage = ({ data: { hold, push, jump, ...order } }: MessageEvent<Order>) => {
      Object.assign(this, order);
      if (hold !== undefined) this.hand = hold ? this.at : null;
      if (push !== undefined && this.hand !== null) this.hand += push;
      if (jump !== undefined) this.move(jump);
    };
  }

  private move(to: number) {
    this.old = this.at;
    this.fade = 1;
    this.at = to;
  }

  private mix(at: number, side: number) {
    let sum = 0;
    for (let p = 0; p < 4; p++) {
      const value = read(this.disc.parts[p]![side]!, at) * this.gains[p]! * this.force;
      this.levels[p] = Math.max(this.levels[p]!, Math.abs(value));
      sum += value;
    }
    return sum;
  }

  private turn() {
    if (this.hand === null) {
      const most = DRAG / sampleRate;
      this.now += Math.max(-most, Math.min(most, this.speed - this.now));
    } else {
      const want = Math.max(-8, Math.min(8, (this.hand - this.at) / (GRIP * sampleRate)));
      this.now += (want - this.now) / ((GRIP / 10) * sampleRate);
    }
    const [from, to] = this.loop ?? [0, this.disc.end];
    const next = this.at + this.now;
    // 頭へ戻るのは、終わりを越えたとき。逆回しでは、頭を越えたときに終わりへ回る
    const lap =
      next >= to
        ? -Math.ceil((next - to + 1e-9) / (to - from))
        : this.at >= from && next < from
          ? 1
          : 0;
    if (lap) {
      this.move(next + lap * (to - from));
      if (this.hand !== null) this.hand += lap * (to - from);
    } else this.at = next;
  }

  process(_: unknown, [out]: [Float32Array[]]) {
    const length = out[0]!.length;
    for (let i = 0; i < length; i++) {
      for (let p = 0; p < 4; p++)
        this.gains[p]! += (this.volumes[p]! - this.gains[p]!) / (0.02 * sampleRate);
      this.force = Math.min(1, Math.abs(this.now) * 4);
      for (let side = 0; side < out.length; side++) {
        let value = this.mix(this.at, side);
        if (this.fade > 0) value += (this.mix(this.old, side) - value) * this.fade;
        out[side]![i] = value;
      }
      if (this.fade > 0) {
        this.old += this.now;
        this.fade -= 1 / (FADE * sampleRate);
      }
      this.turn();
    }
    if (++this.blocks % 8 === 0) {
      const time = currentTime + length / sampleRate;
      this.port.postMessage([time, this.at, this.now, this.levels] satisfies Report);
      this.levels = [0, 0, 0, 0];
    }
    return true;
  }
}

registerProcessor("deck", Deck);
