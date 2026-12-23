import { uv } from './uv.mjs'; for (const a of process.argv.slice(2)) console.log(a, a.split(';').map(p => uv(p.split(',').map(Number), false).map(v => +v.toFixed(2)).join(',')).join('  '));
