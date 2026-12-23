// ヘッドレスの Chrome で指定した時刻のコマを撮る: node shoot.mjs <outdir> <幅x高さ> <キー...>
//   キーは 秒 / b拍 / b拍@x,y,z,yaw,pitch,fov（自由なカメラ）
import { spawn } from 'node:child_process'; import fs from 'node:fs'; import path from 'node:path';
const [out, size, ...keys] = process.argv.slice(2), [W, H] = size.split('x').map(Number), port = 9300 + process.pid % 20000;
const url = process.env.URL_ || 'file:///Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/index.html';
const dir = fs.mkdtempSync('/private/tmp/claude-501/s/787324840394/scratchpad/shot/prof-');
const ch = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${dir}`, `--window-size=${W},${H}`, '--use-angle=metal', '--hide-scrollbars', '--no-first-run', '--no-default-browser-check', '--force-device-scale-factor=1', '--allow-file-access-from-files', url], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms)); let page;
for (let i = 0; i < 60 && !page; i++) { await sleep(150); try { page = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(p => p.type === 'page'); } catch {} }
const ws = new WebSocket(page.webSocketDebuggerUrl), wait = new Map(); let id = 0; await new Promise(r => ws.onopen = r);
const logs = []; ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id) { wait.get(m.id)(m); wait.delete(m.id); } else if (m.method === 'Runtime.exceptionThrown') logs.push('ERR ' + (m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text)); else if (m.method === 'Runtime.consoleAPICalled') logs.push(m.params.type + ' ' + m.params.args.map(a => a.value ?? a.description).join(' ')); };
const send = (method, params = {}) => new Promise(r => { wait.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
await send('Runtime.enable'); await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: +(process.env.DPR || 1), mobile: false });
const js = async x => { const r = await send('Runtime.evaluate', { expression: x, returnByValue: true, awaitPromise: true }); if (r.result.exceptionDetails) logs.push('EVAL ' + (r.result.exceptionDetails.exception?.description || r.result.exceptionDetails.text)); return r.result.result?.value; };
for (let i = 0; i < 80 && !(await js('typeof window.show==="function"')); i++) { if (logs.some(l => l.startsWith('ERR'))) { console.log(logs[0].slice(0, 900)); ws.close(); ch.kill(); await sleep(300); fs.rmSync(dir, { recursive: true, force: true }); process.exit(1); } await sleep(150); }
fs.mkdirSync(out, { recursive: true });
for (let i = 0; i < 40 && !(await js(`innerWidth===${W}&&innerHeight===${H}`)); i++) await sleep(50);
console.log('画面', await js('(stage.fit(devicePixelRatio),[innerWidth,innerHeight,stage.gl.domElement.width,stage.gl.domElement.height].join())'));   // 大きさが決まる前に描き始めると縦横比が崩れる
if (process.env.PRE) console.log('PRE', await js(process.env.PRE));
for (const [n, k] of keys.entries()) {
  const [a, v] = k.split('@'), b = a[0] === 'b' ? +a.slice(1) : (+a - 4.189) * 133 / 60;
  const ms = await js(`(()=>{const t=performance.now();show(${b}${v ? `,[${v}],true` : ''});return performance.now()-t})()`);
  const r = await send('Page.captureScreenshot', { format: 'jpeg', quality: 92 }); fs.writeFileSync(path.join(out, String(n).padStart(3, '0') + '.jpg'), Buffer.from(r.result.data, 'base64')); if (process.env.MS) console.log(k, ms?.toFixed(1) + 'ms');
}
console.log([...new Set(logs)].slice(0, 12).map(l => l.slice(0, 1800)).join('\n') || 'エラーなし'); ws.close(); ch.kill(); await sleep(300); fs.rmSync(dir, { recursive: true, force: true });
