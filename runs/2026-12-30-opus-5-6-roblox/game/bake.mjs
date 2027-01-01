// INMU BENCH の完成品（読むだけ）から、踊り・カメラ・口・街の並びを数字で取り出し、Roblox に入れる文字列にする
import { createRequire } from "node:module";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { zstdCompressSync, constants } from "node:zlib";
import vm from "node:vm";
import assert from "node:assert";
const APP = fileURLToPath(new URL("../../2026-12-22-opus-5-6/app/", import.meta.url));
const DANCE = createRequire(import.meta.url)(APP + "dance.js"), { math: m, ik } = DANCE;
export { APP, DANCE, OUT, UP, FORE, ik, m };
const FPS = 30, N = Math.round((DANCE.BEATS * 60) / DANCE.BPM * FPS), beat = (f) => (f / FPS) * (DANCE.BPM / 60);
const OUT = 0.055, UP = 0.29, FORE = 0.27;   // 肩を外へ出す量と腕の長さ(m)。腕を太い箱にするぶん、体から離す

export const quat = (x, y, z) => m.qbasis(x, y, z);
export const along = (a, b, side) => { const y = m.unit(m.sub(a, b)), x = m.unit(m.mad(side, y, -m.dot(side, y))); return quat(x, y, m.cross(x, y)); };
/** 1人ぶんの骨: [位置, 向き] を 腰・胸・頭・(左右の 上腕・前腕・手・もも・すね・足) の順に返す */
function bones(b, i, linked) {
  const o = DANCE.pose(b, i, linked), X = m.qrot(o.qC, [1, 0, 0]), list = [[o.P, o.qP], [o.C, o.qC], [o.HC, o.qH]], grip = [];
  [1, -1].forEach((g, j) => {
    const side = g * m.dot(m.sub(o.W[j], o.C), X), S = m.mad(o.S[j], X, g * OUT); let T = m.mad(o.W[j], X, g * OUT * m.smooth(side, 0, 0.24));
    // 箱の頭は人の頭より奥行きがあるので、頭のうしろで組む手が横へはみ出して耳に見える。そのぶん手をうしろへ下げる
    const [hx, hy, hz] = m.qrot(m.qinv(o.qH), m.sub(T, o.HC)), behind = m.smooth(-hz, 0, 0.06) * (1 - m.smooth(Math.abs(hx), 0.2, 0.3)) * (1 - m.smooth(Math.abs(hy), 0.12, 0.2));
    T = m.mad(T, m.qrot(o.qH, [0, 0, 1]), -0.095 * behind);
    const pole = m.sub(o.E[j], m.mul(m.add(o.S[j], o.W[j]), 0.5)), [E, W, n] = ik(S, T, UP, FORE, m.len(pole) > 0.012 ? pole : m.cross(o.An[j], m.sub(o.W[j], o.S[j])));
    const h = o.hand[j], L = m.mul(o.Ln[j], -1);
    list.push([S, along(S, E, n)], [E, along(E, W, n)], [W, quat(m.mul(h.N, -g), m.mul(h.F, -1), h.T)], [o.J[j], along(o.J[j], o.K[j], L)], [o.K[j], along(o.K[j], o.A[j], L)], [o.A[j], o.qT[j]]);
    grip.push(h.curl, h.thumb, h.spread);
  });
  return { list, grip };
}
export const pack = (rows) => {   // [コマ][値] → 値ごとに差分をとって圧縮
  const C = rows[0].length, F = rows.length, raw = Buffer.alloc(C * F * 2);
  for (let c = 0; c < C; c++) { let p = 0, d = 0; for (let f = 0; f < F; f++) { const v = Math.round(rows[f][c]); assert(Math.abs(v) < 32768, `値が大きすぎる ${c} ${v}`); const e = (v - p - d) & 0xffff; d = v - p; p = v; const o = c * F + f; raw[o] = e & 255; raw[C * F + o] = e >> 8; } }
  return { F, C, text: zstdCompressSync(raw, { params: { [constants.ZSTD_c_compressionLevel]: 19 } }).toString("base64") };
};
// 箱の頭は人の頭より大きい。大写しのカットだけ、顔の収まりが元の動画と同じになるように画角を広げる
const WIDE = [1.28, 1, 1.25, 1.25, 1, 1, 1, 1.3, 1, 1, 1, 1], shot = (b) => DANCE.SHOTS.findLastIndex((s) => s[0][0] <= b);
const zoom = (b) => WIDE[shot(b)] * (shot(b) === 10 ? 1 + 0.2 * m.smooth(b, 46, 48.5) : 1);
const take = (linked) => {
  const last = [], rows = [];
  for (let f = 0; f < N; f++) {
    const b = beat(f), row = [];
    for (let i = 0; i < 5; i++) {
      const { list, grip } = bones(b, i, linked);
      // 横顔のカットで手前を横切る2人は、箱の頭がセンターの顔を隠すので、カメラのうしろへ下げる
      if (!linked && (i === 1 || i === 3) && shot(b) === 7) for (const e of list) e[0] = m.add(e[0], [0, 0, 1.4]);
      list.forEach(([p, q], k) => { const id = i * 100 + k, l = last[id]; if (l && l[0] * q[0] + l[1] * q[1] + l[2] * q[2] + l[3] * q[3] < 0) q = q.map((v) => -v); last[id] = q; row.push(...p.map((v) => v * 4000), ...q.map((v) => v * 32000)); });
      row.push(...grip.map((v) => v * 1000));
    }
    const [x, y, z, yaw, pitch, fov] = DANCE.camera(b);
    row.push(x * 4000, y * 4000, z * 4000, yaw * 100, pitch * 100, fov * zoom(b) * 100, DANCE.face(b, 2)[0] * 1e5);
    rows.push(row);
  }
  return rows;
};
const cut = take(false), free = take(true);

// 動画のカットの切れ目。ここをまたいでコマの間を埋めない
const cuts = DANCE.SHOTS.slice(1).map((s) => Math.ceil((s[0][0] * 60) / DANCE.BPM * FPS - 1e-6));

// 街: 元のコードの街づくりの部分だけを動かし、箱と屋根の並びを受け取る
const src = readFileSync(APP + "stage.js", "utf8"), town = src.slice(src.indexOf("const DOWN = -11;"), src.indexOf("  const ground = new THREE.Mesh"));
const box = { console, BODY: { NOISE: "" }, TREES: [], LISTS: [] }; box.globalThis = box.window = box.self = box; vm.createContext(box);
vm.runInContext(readFileSync(APP + "three.min.js", "utf8"), box);
vm.runInContext(`const TAU = Math.PI * 2; let seed = 7; const rand = (a = 0, b = 1) => { seed = seed * 16807 % 2147483647; return a + (b - a) * seed / 2147483647; }, pick = a => a[rand(0, a.length) | 0];
const std = (color, roughness = .8, o) => new THREE.MeshStandardMaterial({ color, roughness, ...o }), patch = m => m;
` + town.replace(/const tree = \(x, z, top, r, n, tone = 1\) => \{/, "const tree = (x, z, top, r, n, tone = 1) => { TREES.push([x, top, z, r, tone]); return;").replace(/const inst = \(geo, mat, list\) => \{/, "const inst = (geo, mat, list) => { LISTS.push(list.map(([m, c]) => [...m.elements, ...c.clone().convertLinearToSRGB().toArray()])); return;") + "\n return scene; }\nmakeTown({ add() {} });", box);
const far = 270, round = (v) => +v.toFixed(2), hex = (c) => c.map((v) => Math.round(Math.min(1, Math.max(0, v)) * 255).toString(16).padStart(2, "0")).join("");
const houses = box.LISTS.map((l) => l.filter((e) => Math.hypot(e[12], e[14]) < (l.length < 12 ? 999 : far)).map((e) => [e[12], e[13], e[14], Math.hypot(e[0], e[1], e[2]), Math.hypot(e[4], e[5], e[6]), Math.hypot(e[8], e[9], e[10]), Math.atan2(-e[2], e[0])].map(round).join(" ") + " " + hex(e.slice(16))).join("\n"));
const trees = box.TREES.filter((t) => Math.hypot(t[0], t[2]) < far).map((t) => t.map(round).join(" ")).join("\n");

const values = { trees, flats: houses[0], walls: houses[1], roofs: houses[2], plain: houses[3] };
const meta = { FPS, N, BPM: DANCE.BPM, bones: 15, cuts };
for (const [k, rows] of Object.entries({ cut, free })) { const p = pack(rows); meta.C = p.C; for (let i = 0; i * 150000 < p.text.length; i++) values[k + i] = p.text.slice(i * 150000, (i + 1) * 150000); }
values.meta = JSON.stringify(meta);
const body = Object.entries(values).map(([k, v]) => `put(${JSON.stringify(k)}, [==[\n${v}]==])`).join("\n");
export const luau = `local S = game:GetService("ReplicatedStorage") local o = S:FindFirstChild("Inmu") if o then o:Destroy() end
local F = Instance.new("Folder") F.Name = "Inmu"
local function put(k, v) local s = Instance.new("StringValue") s.Name = k s.Value = v s.Parent = F end
${body}
F.Parent = S
local n = 0 for _, c in F:GetChildren() do n += #c.Value end return #F:GetChildren() .. " 個 " .. n .. " 文字"`;
