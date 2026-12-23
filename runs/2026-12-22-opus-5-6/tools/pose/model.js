// コマごとの、いまの骨格とカメラを書き出す
const zero=[0,1,2,3,4].map(()=>[[0,0,0,0,0,0,0,0,0],[60,0,0,0,0,0,0,0,0]]);globalThis.TAKE={head:zero,face:[null,null,null,null,null]};   // ずらす前の骨格を基準にする
const D=require('/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/dance.js'),fs=require('fs'),o=[];
for(let n=126;n<=932;n++){const b=((n-1)/30-4.189)*133/60;if(b<0||b>=60)continue;o.push({n,b,cam:D.camera(b),p:[0,1,2,3,4].map(i=>{const p=D.pose(b,i);return{HC:p.HC,qH:p.qH,qC:p.qC,C:p.C,N:p.N,S:p.S,J:p.J,P:p.P}})})}
fs.writeFileSync('model.json',JSON.stringify(o));
