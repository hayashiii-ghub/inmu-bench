// 通しの動画を、コマを落とさずに書き出す（音なし）: node movie.mjs 出力.mp4 [コマ数]
import { spawn } from 'node:child_process'; import fs from 'node:fs';
const out = process.argv[2], N = +(process.argv[3] || 900), W = 1920, H = 1080, port = 9300 + process.pid % 20000, dir = fs.mkdtempSync('/private/tmp/claude-501/s/787324840394/scratchpad/shot/prof-');
const ch = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${dir}`, `--window-size=${W},${H}`, '--use-angle=metal', '--hide-scrollbars', '--no-first-run', '--no-default-browser-check', '--force-device-scale-factor=1', '--allow-file-access-from-files', 'file:///Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/index.html'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms)); let page;
for (let i = 0; i < 60 && !page; i++) { await sleep(150); try { page = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(p => p.type === 'page'); } catch {} }
const ws = new WebSocket(page.webSocketDebuggerUrl), wait = new Map(); let id = 0; await new Promise(r => ws.onopen = r);
ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id) { wait.get(m.id)(m); wait.delete(m.id); } else if (m.method === 'Runtime.exceptionThrown') console.log('ERR', m.params.exceptionDetails.exception?.description); };
const send = (method, params = {}) => new Promise(r => { wait.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
const js = async x => (await send('Runtime.evaluate', { expression: x, returnByValue: true, awaitPromise: true })).result.result?.value;
await send('Runtime.enable'); await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false });
for (let i = 0; i < 100 && !(await js('typeof window.show==="function"')); i++) await sleep(150);
for (let i = 0; i < 40 && !(await js(`innerWidth===${W}&&innerHeight===${H}`)); i++) await sleep(50);
console.log('画面', await js('(stage.fit(1),[innerWidth,innerHeight,stage.gl.domElement.width,stage.gl.domElement.height].join())'));
const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-vf', 'scale=in_color_matrix=bt601:in_range=full:out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] }), t0 = Date.now();
for (let n = 0; n < N; n++) {
  await js(`(show(${n / 30 * 133 / 60}),0)`);
  const r = await send('Page.captureScreenshot', { format: 'jpeg', quality: 97 });
  if (!ff.stdin.write(Buffer.from(r.result.data, 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
}
ff.stdin.end(); await new Promise(r => ff.on('close', r));
console.log(N + 'コマ', ((Date.now() - t0) / 1000).toFixed(0) + '秒'); ws.close(); ch.kill(); await sleep(300); fs.rmSync(dir, { recursive: true, force: true });
