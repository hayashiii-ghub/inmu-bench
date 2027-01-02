// 開いている Roblox Studio の場面に、INMU KING を最初から組む。使い方は、リポジトリの README の「Roblox 版を自分で組む」
import { spawn } from "node:child_process";
import { readFileSync, readdirSync } from "node:fs";
import { createInterface } from "node:readline";
import { setTimeout as sleep } from "node:timers/promises";
import { inflateSync, zstdCompressSync } from "node:zlib";
import { luau as dance } from "./bake.mjs";
import { luau as dinner } from "./bake-hall.mjs";

process.chdir(import.meta.dirname);
const option = Object.fromEntries(process.argv.slice(2).map((a) => a.split("=")));   // song=<曲の番号> studio=<Studio の番号>
if (option.song && !/^\d+$/.test(option.song)) throw new Error("song には、素材の番号を数字だけで渡す");
const join = (...names) => names.map((n) => readFileSync(`${n}.luau`, "utf8")).join("\n");
const quote = (s) => { let e = "=="; while (s.includes("]" + e + "]")) e += "="; return `[${e}[\n${s}]${e}]`; };

// ───── 動くスクリプト ─────
const client = join("lib", "light", "motion", "spots", "avatar", "plan", "play"), server = join("spots", "server");
// 1つの関数の中の local は200個までなので、場面のファイルは do … end で囲む
const scenes = readdirSync("mv").filter((f) => /^t-.*\.luau$/.test(f)).sort().map((f) => `do\n${join("mv/" + f.slice(0, -5))}\nend`);
const film = [join("lib", "light", "motion", "spots", "mv/kit", "mv/act", "mv/time"), ...scenes, join("mv/end", "mv/walk"), "return MV"].join("\n");
const install = `local function put(class, name, parent, source) local o = parent:FindFirstChild(name) if o then o:Destroy() end o = Instance.new(class) o.Name = name if source then o.Source = source end o.Parent = parent return o end
put("RemoteEvent", "InmuNet", game:GetService("ReplicatedStorage"))
local s = put("LocalScript", "Dance", game:GetService("StarterPlayer").StarterPlayerScripts, ${quote(client)})
local v = put("Script", "InmuServer", game:GetService("ServerScriptService"), ${quote(server)})
workspace.StreamingEnabled = false
workspace.INMU:SetAttribute("Song", ${option.song ? `"rbxassetid://${option.song}"` : "nil"})
game:GetService("StarterPlayer").CameraMaxZoomDistance = 40
game:GetService("StarterPlayer").DevTouchCameraMovementMode = Enum.DevTouchCameraMovementMode.Classic   -- スマホの標準の設定は、歩いた向きへカメラを回し続け、こちらで向けた向きも打ち消す
game:GetService("StarterGui").ScreenOrientation = Enum.ScreenOrientation.LandscapeSensor   -- スマホを縦に持っても、横の画面で始まる
local g = put("Folder", "Spawn", workspace.INMU)   -- 1人に1つずつ割りあてる。1か所だと、同時に入った人の頭の上に乗ってしまう
for k = 0, 14 do
	local p = Instance.new("SpawnLocation") p.Name, p.Anchored, p.Duration, p.Size, p.Transparency, p.CanCollide, p.CanQuery = "P" .. k, true, 0, Vector3.new(2, 1, 2), 1, false, false
	p.CFrame = CFrame.new(({ 0, 1.3, -1.3, 2.6, -2.6 })[k % 5 + 1] * 3.5, .3, ({ 6.2, 4.8, 7.6 })[k // 5 + 1] * 3.5) p.Parent = g
end
local m = put("ModuleScript", "InmuFilm", game:GetService("ReplicatedStorage"), ${quote(film)})
local store = game:GetService("ReplicatedStorage"):FindFirstChild("InmuMv") or Instance.new("Folder") store.Name, store.Parent = "InmuMv", game:GetService("ReplicatedStorage")
for _, f in store:GetChildren() do f.Parent = workspace.INMU end
for _, f in workspace.INMU:GetChildren() do if f.Name:match("^Fm%u") or ({ MvCast = 1, MvStreet = 1, MvHouse = 1, MvSplat = 1 })[f.Name] then f.Parent = store end end   -- MV だけで使う物。ほかは、パイが壁や床に当たるように、サーバーにも出しておく
return "遊ぶ人 " .. #s.Source .. " 文字 / 共通 " .. #v.Source .. " 文字 / MV " .. #m.Source .. " 文字、セット " .. #store:GetChildren()`;

// ───── MV の最後の字の絵。title.png（RGBA・8ビット・インターレース無し）を、1点4バイトの並びにほどいて渡す ─────
const png = readFileSync("title.png"), W = png.readUInt32BE(16), H = png.readUInt32BE(20), packed = [], ROW = W * 4, dots = Buffer.alloc(ROW * H);
for (let p = 8, n; p < png.length; p += n + 12) { n = png.readUInt32BE(p); if (png.toString("latin1", p + 4, p + 8) === "IDAT") packed.push(png.subarray(p + 8, p + 8 + n)); }
const raw = inflateSync(Buffer.concat(packed));
for (let y = 0; y < H; y++) for (let x = 0; x < ROW; x++) {
  const o = y * ROW + x, a = x < 4 ? 0 : dots[o - 4], b = y ? dots[o - ROW] : 0, c = x < 4 || !y ? 0 : dots[o - ROW - 4], [da, db, dc] = [a, b, c].map((v) => Math.abs(a + b - c - v));
  dots[o] = raw[y * (ROW + 1) + 1 + x] + [0, a, b, (a + b) >> 1, da <= db && da <= dc ? a : db <= dc ? b : c][raw[y * (ROW + 1)]];
}
const title = `local pic = AS:CreateEditableImage({ Size = Vector2.new(${W}, ${H}) })
pic:WritePixelsBuffer(Vector2.zero, pic.Size, Enc:DecompressBuffer(Enc:Base64Decode(buffer.fromstring("${zstdCompressSync(dots).toString("base64")}")), Enum.CompressionAlgorithm.Zstd))
local o = Instance.new("ImageLabel") o.Name, o.ImageContent, o.Parent = "Title", fixed(pic), workspace.INMU.Hall
return "最後の字の絵"`;

// ───── 組む順 ─────
// tei（歩ける家）は、ほかのセットに戸口をあけるので、セットの後ろ。deco（歩くときの飾り）は、その上に足す
const SETS = "street house room chapel nave shibuya bank jeru toko cave throne cellar tunnel dark lane tei deco".split(" ");
const steps = [
  // 保存していない場面では、形と絵を上げられず、プレイを押すと床も服も白くなる
  ["場面の確かめ", `assert(game.GameId ~= 0, "先に、Studio の File の Publish で、場面を自分のアカウントに保存する。一般公開の設定をするまでは、自分しか入れない")
for _, o in workspace:GetChildren() do assert(({ Camera = 1, Terrain = 1, Baseplate = 1, SpawnLocation = 1, INMU = 1 })[o.Name], "新しい Baseplate で動かす。今の場面にある物: " .. o.Name) end
for _, o in { workspace:FindFirstChild("INMU") or false, game:GetService("ReplicatedStorage"):FindFirstChild("InmuMv") or false } do if o then o:Destroy() end end   -- 組み直すとき、前の家や街が残っていると二重になる
return "よし"`],
  ["踊りと街の数字", dance],
  ["食堂の数字", dinner],
  ["空", join("lib", "light", "sky")],
  ["踊る5人", join("lib", "skin", "soft", "motion", "crew")],
  ["食堂", join("lib", "hall")],
  ["食堂の9人", join("lib", "skin", "motion", "folk")],
  ["屋上と街", join("lib", "skin", "roof")],
  ["明かり", join("lib", "light") + '\nmood("roof") return "屋上"'],
  ["顔にかかるパイ", join("lib", "cream")],
  ["最後の字", join("lib") + "\n" + title],
  ["MV の人", join("lib", "skin", "spots", "mv/kit", "mv/cast")],
  ...SETS.map((n) => [`場所 ${n}`, join("lib", "spots", "mv/kit", `mv/${n}`)]),
  ["スクリプト", install],
];

// ───── Studio につないで、順に動かす。Studio は同時に1本しか受けない ─────
const [command, ...flags] = process.env.STUDIO_MCP ? [process.env.STUDIO_MCP] : process.platform === "win32" ? ["cmd.exe", "/c", `${process.env.LOCALAPPDATA}\\Roblox\\mcp.bat`] : ["/Applications/RobloxStudio.app/Contents/MacOS/StudioMCP"];
const mcp = spawn(command, flags, { stdio: ["pipe", "pipe", "ignore"] }), waiting = new Map();
const gone = (why) => { for (const reply of waiting.values()) reply({ error: { message: `Studio とつなぐ部品が動かない（${command}）: ${why}` } }); };
mcp.on("error", (e) => gone(e.message)).on("exit", (code) => gone(`番号 ${code} で終わった`)); mcp.stdin.on("error", () => {});
const send = (m) => mcp.stdin.write(JSON.stringify({ jsonrpc: "2.0", ...m }) + "\n");
createInterface({ input: mcp.stdout }).on("line", (line) => {
  if (!line.startsWith("{")) return;
  const m = JSON.parse(line);
  if (m.method && m.id != null) send({ id: m.id, ...(m.method === "roots/list" ? { result: { roots: [] } } : { error: { code: -32601, message: "no" } }) });
  else waiting.get(m.id)?.(m);
});
let last = 0;
const call = (method, params, minutes = 0.5) => new Promise((done, fail) => {
  const id = ++last, timer = setTimeout(() => fail(new Error(`Studio から返事が無い（${method}）`)), minutes * 60_000);
  waiting.set(id, (m) => { clearTimeout(timer); waiting.delete(id); if (m.error) fail(new Error(m.error.message)); else done(m.result); });
  send({ id, method, params });
});
const use = async (name, input, minutes) => {
  const r = await call("tools/call", { name, arguments: input }, minutes), text = r.content.map((c) => c.text ?? "").join("\n");
  if (r.isError) throw new Error(text.split("AssistantCommand:").at(-1)); return text;
};

try {
  await call("initialize", { protocolVersion: "2025-06-18", capabilities: {}, clientInfo: { name: "inmu-king-build", version: "1" } });
  send({ method: "notifications/initialized" });
  let studios = [];   // つないだ直後は、開いている Studio が一覧に出そろわない。続けて2回、同じ数になるまで待つ
  for (let i = 0; i < 20; i++) { const text = await use("list_roblox_studios", {}), now = text.startsWith("{") ? JSON.parse(text).studios ?? [] : []; if (now.length && now.length === studios.length) break; studios = now; await sleep(700); }
  const open = studios.filter((s) => !option.studio || s.id === option.studio);
  if (open.length !== 1) throw new Error(["組む Studio が1つに決まらない。Studio で場面を開いてから動かす。2つ以上開いているなら studio=<番号> を付ける", ...studios.map((s) => `${s.id}  ${s.name}`)].join("\n"));
  for (const [name, code] of steps) {
    const t = Date.now(); process.stdout.write(`${name} … `);
    const said = await use("execute_luau", { studio_id: open[0].id, datamodel_type: "Edit", timeout: 900, code }, 15);
    console.log(`${said.trim().slice(0, 300)}（${((Date.now() - t) / 1000).toFixed(1)}秒）`);
  }
  console.log("できた。Studio の「プレイ」で遊べる");
} catch (e) { console.error(`\n止まった: ${e.message}`); process.exitCode = 1; }
mcp.removeAllListeners("exit"); mcp.stdin.end(); mcp.kill();
