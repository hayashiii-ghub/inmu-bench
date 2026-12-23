const fs=require('fs'),D='/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/dance.js';let s=fs.readFileSync(D,'utf8');
const A={}; for(const k of process.argv.slice(2)) for(const l of JSON.parse(fs.readFileSync(`calib_${k}.json`))) (A[l.i0]??=[]).push(l);
const G={p:.005,L:.005,R:.005,foot:.005,r:1,c:1,h:1,f:1,k:1,knee:1,beat:.01,arm:.01,pole:.05,z:.01};
const fmt=(v,g)=>{ v=Math.round(v/g)*g; let t=v.toFixed(3).replace(/0+$/,'').replace(/\.$/,''); if(t==='-0'||t==='')t='0'; return t.replace(/^(-?)0\./,'$1.'); };
let n=0; for(const i of Object.keys(A).map(Number).sort((a,b)=>b-a)){ const l=A[i][0],v=A[i].reduce((q,x)=>q+x.v,0)/A[i].length,t=fmt(v,G[l.name]); if(s.slice(l.i0,l.i1)!==String(src(l)))throw [l,s.slice(l.i0,l.i1)]; if(t!==s.slice(l.i0,l.i1))n++; s=s.slice(0,l.i0)+t+s.slice(l.i1); }
function src(l){return s.slice(l.i0,l.i1);}
fs.writeFileSync(D,s); console.log('書き換え',n,'個 /',Object.keys(A).length);
