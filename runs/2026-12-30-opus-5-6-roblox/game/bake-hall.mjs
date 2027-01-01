// 食堂（曲の最後の場面）を完成品（読むだけ）から取り出す。食卓と小物の形、9人と皿の動き、カメラを、Roblox に入れる文字列にする
import { readFileSync } from "node:fs";
import { zstdCompressSync, constants } from "node:zlib";
import vm from "node:vm";
import assert from "node:assert";
import { APP, OUT, UP, FORE, ik, m, quat, along, pack } from "./bake.mjs";

const box = { console }; box.globalThis = box.window = box.self = box; vm.createContext(box);
const load = (f, fix = (s) => s) => vm.runInContext(fix(readFileSync(APP + f, "utf8")), box, { filename: f });
for (const f of ["three.min.js", "take.js", "dance.js", "face.js", "body.js"]) load(f);
// 元の形は映画なみに細かい。スマホでも動くよう、面の数だけ減らす（形の式はそのまま）
const FEWER = [["U = 200, W = 90", "U = 96, W = 42"], ["(p, n = 48) => new THREE.Lathe", "(p, n = 26) => new THREE.Lathe"], ["TorusGeometry(r, w, 6, 96)", "TorusGeometry(r, w, 4, 32)"], ["TorusGeometry(.0392, .0013, 6, 56)", "TorusGeometry(.0392, .0013, 4, 22)"], ["SphereGeometry(1, 56, 36, -Math.PI / 2)", "SphereGeometry(1, 20, 13, -Math.PI / 2)"], ["8, rand(.0016, .0030), 5)", "3, rand(.0016, .0030), 3)"], ["V2(r, y)), 40);", "V2(r, y)), 26);"], ["Math.abs(c), r, 10, 40, 1.1", "Math.abs(c), r, 7, 18, 1.1"]];
load("hall.js", (s) => FEWER.reduce((t, [a, b]) => (assert(t.includes(a), a), t.replace(a, b)), s.replace("window.HALL = {", "window.HALL = { room, table, chair, dolly, tilt, px, unit, curve,")));
const { THREE, HALL } = box;

// ───── 動かない形 ─────
const parts = {};   // 名前 → { v, n, c, f }
const sheet = (name) => (parts[name] ??= { v: [], n: [], c: [], f: [] });
/** 形の点・向き・色を、名前ごとに1つへまとめる */
function gather(root, nameOf) {
  root.updateMatrixWorld(true);
  root.traverse((o) => {
    const name = o.isMesh && nameOf(o); if (!name) return;
    const g = o.geometry, P = g.attributes.position, N = g.attributes.normal, C = o.material.vertexColors && g.attributes.color, t = sheet(name), at = t.v.length, q = new THREE.Vector3(), nm = new THREE.Matrix3().getNormalMatrix(o.matrixWorld), tint = new THREE.Color();
    for (let i = 0; i < P.count; i++) {
      t.v.push(q.fromBufferAttribute(P, i).applyMatrix4(o.matrixWorld).toArray()); t.n.push(q.fromBufferAttribute(N, i).applyMatrix3(nm).normalize().toArray());
      tint.copy(o.material.color ?? new THREE.Color(1, 1, 1)); if (C) tint.setRGB(C.getX(i), C.getY(i), C.getZ(i));
      t.c.push(tint.clone().convertLinearToSRGB().toArray());
    }
    const id = g.index ? Array.from(g.index.array) : Array.from({ length: P.count }, (_, i) => i);
    for (let i = 0; i < id.length; i += 3) t.f.push([id[i] + at, id[i + 1] + at, id[i + 2] + at]);
  });
}
const KIND = { e9e6df: "linen", "22160e": "wood", b9b9b4: "pewter", e8e6e0: "china", b5b4b0: "china", "33363b": "china", a57359: "food", "1b1b1a": "steel", "4e3416": "wood" };
const furniture = new THREE.Scene(), kit = HALL.table(furniture);
for (const [x, z, a, w, d] of [[-1.375, -0.665, Math.PI / 2, 0.3, 0.35], [0.6, -1.25, 0, 0.34, 0.33], [-0.689, -1.25, 0, 0.36, 0.34], [1.44, -0.7, -0.5, 0.36, 0.35], [-0.03, -1.25, 0, 0.34, 0.33]]) HALL.chair(furniture, x, z, a, w, d);
gather(furniture, (o) => (o.material.vertexColors ? "food" : KIND[o.material.color.getHexString()]));
const single = (o, name) => { const s = new THREE.Scene(); s.add(o); gather(s, () => name); };
single(kit.plate(), "dish"); { const c = kit.goblet([0, 0, 0], 0.88); c.position.set(0, 0, 0); single(c, "cup"); }
// 壁・窓・柱。絵の具で描いた明るさは使わず、形だけもらう（光は Roblox に任せる）
const hallRoom = new THREE.Scene(); HALL.room(hallRoom);
{ let k = 0; const names = { 0: "frame", 2: "frame", 4: "frame", 1: "glass", 3: "glass", 5: "glass", 6: "splay", 7: "wall" }; gather(hallRoom, (o) => { const i = k++; return names[i] ?? (i >= 11 && i <= 18 ? "pillar" : i >= 19 && i <= 34 ? "candle" : null); }); }

const pieces = [], head = []; let size = 0;
for (const [name, t] of Object.entries(parts)) {
  assert(t.f.length <= 20000 && t.v.length <= 60000, `${name} が大きすぎる ${t.f.length}面`);
  const lo = [0, 1, 2].map((a) => Math.min(...t.v.map((p) => p[a]))), hi = [0, 1, 2].map((a) => Math.max(...t.v.map((p) => p[a]))), b = Buffer.alloc(t.v.length * 12 + t.f.length * 6); let o = 0;
  for (const p of t.v) for (let a = 0; a < 3; a++, o += 2) b.writeUInt16LE(Math.round(((p[a] - lo[a]) / (hi[a] - lo[a] || 1)) * 65535), o);
  for (const p of t.n) for (let a = 0; a < 3; a++, o++) b.writeInt8(Math.round(p[a] * 127), o);
  for (const p of t.c) for (let a = 0; a < 3; a++, o++) b.writeUInt8(Math.round(Math.min(1, Math.max(0, p[a])) * 255), o);
  for (const f of t.f) for (const i of f) { b.writeUInt16LE(i, o); o += 2; }
  head.push({ name, at: size, v: t.v.length, f: t.f.length, lo, hi }); pieces.push(b); size += b.length;
}

// ───── 9人と皿の動き ─────
const FIRST = 933, LAST = 1027, F = Math.ceil(HALL.frameOf(68)) - FIRST + 1, folk = HALL.CAST.map((L) => ({ L, play: HALL.act(L.keys, !L.scarf) }));
function hallBones(s, L, i) {
  const o = HALL.figure(s, L), X = m.qrot(o.qC, [1, 0, 0]), side = m.qrot(o.qP, [1, 0, 0]), list = [[o.P, o.qP], [o.C, o.qC], [o.HC, o.qH]], grip = [];
  [1, -1].forEach((g, j) => {
    const S = m.mad(o.S[j], X, g * OUT), T = o.W[j], pole = m.sub(o.E[j], m.mul(m.add(o.S[j], o.W[j]), 0.5)), [E, W, n] = ik(S, T, UP, FORE, m.len(pole) > 0.012 ? pole : m.cross(o.An[j], m.sub(o.W[j], o.S[j]))), h = o.hand[j];
    // 4人目だけ、足を食卓に載せている
    const foot = i === 3 ? m.euler(j ? -6 : 6, -80, 0) : m.euler(o.yaw + (j ? -14 : 14), 0, 0);
    list.push([S, along(S, E, n)], [E, along(E, W, n)], [W, quat(m.mul(h.N, -g), m.mul(h.F, -1), h.T)], [o.J[j], along(o.J[j], o.Kj[j], side)], [o.Kj[j], along(o.Kj[j], o.Aj[j], side)], [o.Aj[j], foot]); grip.push(h.curl, h.thumb, h.spread);
  });
  return { list, grip };
}
const src = readFileSync(APP + "hall.js", "utf8"), keysOf = (name) => { const a = src.indexOf(`${name} = path([`) + name.length + 8, b = src.indexOf("])", a) + 1; return vm.runInContext(src.slice(a, b), box); };
const path = (keys) => { const f = HALL.curve(keys.map(([n, u, v, z, ...up]) => ({ b: n, v: [...HALL.px(n, u, v, z), ...up] }))); return (n) => { const v = f(n), up = m.unit(v.slice(3)), z = m.unit(m.cross([1, 0, 0], up)); return [v.slice(0, 3), quat(m.cross(up, z), up, z)]; }; };
const cupAt = path(keysOf("cupAt")), discAt = path(keysOf("discAt")), last = {}, rows = [];
const TOP = 0.755, near = (id, q) => { const l = last[id]; if (l && l[0] * q[0] + l[1] * q[1] + l[2] * q[2] + l[3] * q[3] < 0) q = q.map((v) => -v); return (last[id] = q); }, seven = (id, [p, q]) => [...p.map((v) => v * 4000), ...near(id, q).map((v) => v * 32000)];
for (let f = 0; f < F; f++) {
  let n = FIRST + f; if (n > LAST) n = 2 * LAST - n;   // 元の動画が終わったあとは、笑っている所を逆にたどって、曲の頭へ戻るまで続ける
  const row = [];
  folk.forEach(({ L, play }, i) => { const { list, grip } = hallBones(play(n), L, i); list.forEach((e, k) => row.push(...seven(i * 100 + k, e))); row.push(...grip.map((v) => v * 1000)); });
  const [p, q] = discAt(Math.min(n, 1012)); row.push(...seven("disc", [[p[0], Math.max(p[1], TOP + 0.012), p[2]], q]), ...seven("cup", cupAt(Math.min(n, 966))), HALL.dolly(n)[0] * 4000, HALL.tilt(n)[0] * 100, ...folk.map(({ play }) => play(n).f[0] * 10));
  rows.push(row);
}
const p = pack(rows), values = { hallmeta: JSON.stringify({ C: p.C, N: F, first: FIRST, from: HALL.FROM, zero: HALL.frameOf(0), parts: head, size }) }, text = zstdCompressSync(Buffer.concat(pieces), { params: { [constants.ZSTD_c_compressionLevel]: 19 } }).toString("base64");
for (const [k, t] of [["hall", p.text], ["shape", text]]) for (let i = 0; i * 150000 < t.length; i++) values[k + i] = t.slice(i * 150000, (i + 1) * 150000);
export const luau = `local F = game:GetService("ReplicatedStorage"):WaitForChild("Inmu")
for _, c in F:GetChildren() do if c.Name:match("^hall") or c.Name:match("^shape") then c:Destroy() end end
local function put(k, v) local s = Instance.new("StringValue") s.Name = k s.Value = v s.Parent = F end
${Object.entries(values).map(([k, v]) => `put(${JSON.stringify(k)}, [==[\n${v}]==])`).join("\n")}
return "食堂 " .. #F:GetChildren()`;

// 確かめ: コマの間で骨が跳んでいない。腕が伸びきって、手が元の場所から離れていない
let jump = 0, where = ""; for (let f = 1; f < F; f++) for (let i = 0; i < 9; i++) for (let k = 0; k < 15; k++) { const o = i * 111 + k * 7, d = Math.hypot(...[0, 1, 2].map((a) => rows[f][o + a] - rows[f - 1][o + a])) / 4000; if (d > jump) (jump = d), (where = `${f}コマ目 人${i + 1} 骨${k}`); }
const miss = folk.map(({ L, play }, i) => Math.max(...Array.from({ length: 95 }, (_, k) => { const s = play(FIRST + k), o = HALL.figure(s, L), b = hallBones(s, L, i).list; return Math.max(m.len(m.sub(b[5][0], o.W[0])), m.len(m.sub(b[11][0], o.W[1]))); })));
assert(jump < 0.4, `骨が跳んでいる ${jump.toFixed(3)}m ${where}`); assert(Math.max(...miss) < 0.03, `手が元の場所から離れている ${miss}`);
