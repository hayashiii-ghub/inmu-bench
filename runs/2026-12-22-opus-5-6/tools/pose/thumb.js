// 親指を出す腕の形をいくつか試し、動画の関節との差を出す
const D=require('/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/dance.js'),fs=require('fs');const p=D.pose(18.6,2);
const loc=(v)=>{const q=p.qC,d=D.math.sub(v,p.S[0]);return D.math.qrot([-q[0],-q[1],-q[2],q[3]],d).map(x=>+x.toFixed(3))};console.log('ひじ',loc(p.E[0]),'手首',loc(p.W[0]),'右ひじ',D.math.sub(p.E[1],p.S[1]).map(x=>+x.toFixed(3)),'cam',D.camera(18.6).map(x=>+x.toFixed(2)),'頭',p.HC.map(x=>+x.toFixed(2)),'S',p.S[0].map(x=>+x.toFixed(2)));
