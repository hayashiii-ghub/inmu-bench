// 当てはめ結果を dance.js に貼る短い表にする
const D=require('/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/dance.js');
const n2=v=>{let s=(+v.toFixed(2)).toString();return s.replace(/^(-?)0\./,'$1.').replace(/^-0$/,'0')},a2=a=>'['+a.map(n2).join(', ')+']',a0=a=>'['+a.map(v=>(Math.round(v)||0)).join(', ')+']';
const pol=a=>{const m=Math.max(...a.map(Math.abs));return a2(a.map(v=>v/m))};
for(const w of ['fall','freeze']){const F=require('./fit_'+w+'.json');
 // 床の手は全キーで1か所に固定する
 const av=(k,g)=>{const q=F.filter(q=>q.g[g]);return q.length?[0,1,2].map(i=>q.reduce((s,x)=>s+x.s[k][i],0)/q.length):null};
 console.log('//',w,'wL',(av('wL','hl')||[]).map(n2).join(),'wR',(av('wR','hr')||[]).map(n2).join());
 // 床の足も、同じ印が続く間は平均の1か所にそろえる
 for(const [m,s] of [['pl','L'],['pr','R']])for(const id of new Set(F.map(q=>q.g[m]).filter(Boolean))){const q=F.filter(q=>q.g[m]===id);for(const i of [0,2]){const v=q.reduce((a,x)=>a+x.s[s][i],0)/q.length;q.forEach(x=>x.s[s][i]=v)}q.forEach(x=>x.s[s][1]=0)}
 for(const q of F){const s=q.s;console.log(`  [${n2(q.b)}, ${a2(s.p)}, ${a0(s.r)}, ${a0(s.c)}, ${a0(s.h)}, ${a2(s.L)}, ${a2(s.R)}, ${a0(s.Lt)}, ${a0(s.Rt)}, ${a0(s.k)}, ${a2(s.aL.slice(0,3))}, ${pol(s.aL.slice(3,6))}, ${a2(s.aR.slice(0,3))}, ${pol(s.aR.slice(3,6))}],`)}
}
