// 完成品の中の、立てる所と見られる向き。長さはメートル、角度は度

export interface Spot {
  /** 左右、高さ、手前と奥 */
  at: [number, number, number];
  /** 向き。左を向くと増える */
  yaw: number;
  pitch: number;
  /** 縦の画角 */
  lens: number;
}

/** 屋上の壁の内側の角。上から見て右回り（完成品の stage.js の ROOF） */
const WALLS = [
  [0, -4.08],
  [7.4, 0.14],
  [7.4, 9],
  [-7.4, 9],
  [-7.4, 0.14],
] as const;
/** 食堂の奥の壁までの距離と、壁の幅の半分。その外は作られていない */
const HALL = { depth: 4.4, half: 12 };

const clamp = (value: number, low: number, high: number) => Math.min(high, Math.max(low, value));
const RAD = Math.PI / 180;

/** 屋上では、壁の手前で止まり、踊っている人を避ける */
export const keepOnRoof = (spot: Spot, crew: readonly (readonly number[])[]): void => {
  const { at } = spot;
  at[1] = clamp(at[1], 0.25, 4);
  spot.pitch = clamp(spot.pitch, -70, 60);
  if (at[1] < 2.1)
    for (const [x = 0, , z = 0] of crew) {
      const gap = Math.hypot(at[0] - x, at[2] - z) || 1e-6;
      const push = Math.max(0, 0.6 - gap) / gap;
      at[0] += (at[0] - x) * push;
      at[2] += (at[2] - z) * push;
    }
  WALLS.forEach(([x, z], i) => {
    const [toX, toZ] = WALLS[(i + 1) % WALLS.length]!;
    const length = Math.hypot(toX - x, toZ - z);
    const inward = [(z - toZ) / length, (toX - x) / length] as const;
    const push = Math.max(0, 0.45 - (at[0] - x) * inward[0] - (at[2] - z) * inward[1]);
    at[0] += inward[0] * push;
    at[2] += inward[1] * push;
  });
};

/** 食堂には、左右と手前の壁がない。奥の壁が画面いっぱいに写る向きだけを見せる */
export const keepInHall = (spot: Spot, aspect: number): void => {
  const { at } = spot;
  at[0] = clamp(at[0], -1.9, 1.9);
  at[1] = clamp(at[1], 0.6, 2.6);
  at[2] = clamp(at[2], 1.1, 3.6);
  spot.pitch = clamp(spot.pitch, -40, 8);
  const half = Math.atan(Math.tan((spot.lens / 2) * RAD) * aspect) / RAD;
  const wall = (edge: number) => Math.atan(edge / (at[2] + HALL.depth)) / RAD;
  spot.yaw = clamp(spot.yaw, half - wall(HALL.half - at[0]), wall(HALL.half + at[0]) - half);
};

/** 向いている方へ進む。step は、右・上・手前へ動く量 */
export const move = ({ at, yaw }: Spot, [right, up, back]: readonly number[]): void => {
  const [sin, cos] = [Math.sin(yaw * RAD), Math.cos(yaw * RAD)];
  at[0] += cos * right! + sin * back!;
  at[1] += up!;
  at[2] += cos * back! - sin * right!;
};
