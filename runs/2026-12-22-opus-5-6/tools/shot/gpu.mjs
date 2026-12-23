// 空のページで GLSL を動かすための、ヘッドレス Chrome への窓口
import { spawn } from 'node:child_process'; import fs from 'node:fs';
export async function page() {
  const port = 9300 + process.pid % 20000, dir = fs.mkdtempSync('/private/tmp/claude-501/s/787324840394/scratchpad/shot/prof-');
  const ch = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${dir}`, '--use-angle=metal', '--no-first-run', '--no-default-browser-check', 'about:blank'], { stdio: 'ignore' });
  const sleep = ms => new Promise(r => setTimeout(r, ms)); let pg; for (let i = 0; i < 60 && !pg; i++) { await sleep(150); try { pg = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(p => p.type === 'page'); } catch {} }
  const ws = new WebSocket(pg.webSocketDebuggerUrl), wait = new Map(); let id = 0; await new Promise(r => ws.onopen = r);
  ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id) { wait.get(m.id)(m); wait.delete(m.id); } };
  const send = (method, params = {}) => new Promise(r => { wait.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
  const js = async x => { const r = await send('Runtime.evaluate', { expression: x, returnByValue: true, awaitPromise: true }); if (r.result?.exceptionDetails) throw new Error(r.result.exceptionDetails.exception?.description || r.result.exceptionDetails.text); return r.result?.result?.value; };
  return { js, close: async () => { ws.close(); ch.kill(); await sleep(300); fs.rmSync(dir, { recursive: true, force: true }); } };
}
