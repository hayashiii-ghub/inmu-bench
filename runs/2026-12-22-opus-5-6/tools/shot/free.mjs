// 自由なカメラの見え方を確かめる: node free.mjs out.jpg 拍 cx,cy,cz 距離 "yaw,pitch yaw,pitch …"
import { execFileSync } from 'node:child_process';
const [out, b, c, dist, list] = process.argv.slice(2), [cx, cy, cz] = c.split(',').map(Number), R = Math.PI / 180;
const keys = list.split(' ').map(s => { const [y, p] = s.split(',').map(Number), d = +dist, x = cx + Math.sin(y * R) * Math.cos(p * R) * d, h = cy + Math.sin(p * R) * d, z = cz + Math.cos(y * R) * Math.cos(p * R) * d; return `b${b}@${[x, h, z, y, -p, 32].map(v => v.toFixed(3)).join()}`; });
const dir = '../frames/free_' + out.replace(/\W/g, ''); console.log(execFileSync('node', ['shoot.mjs', dir, '960x540', ...keys], { env: { ...process.env, MS: '1' } }).toString());
execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', dir + '/%03d.jpg', '-vf', 'tile=2x' + Math.ceil(keys.length / 2), '-frames:v', '1', '-update', '1', out]);
