import { DANCE, beat } from './side.mjs'; console.log([506, 513, 520, 527, 534, 541, 548, 551].map(n => n + ' ' + DANCE.pose(beat(n), 2, false).HC.map(v => (v * 1000).toFixed(0)).join()).join('  '));
