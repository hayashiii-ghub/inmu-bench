// 両目の中点が動画と重なるように、最初のカットのカメラの横・縦の位置を小刻みに決める
const fs=require('fs'),D=require(process.argv[2]||'/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/dance.js'),M=D.math; const rad=Math.PI/180, avg=a=>[a.reduce((s,p)=>s+p[0],0)/a.length,a.reduce((s,p)=>s+p[1],0)/a.length];
const LM=Object.fromEntries(fs.readFileSync('lm.jsonl','utf8').trim().split('\n').map(JSON.parse).map(j=>[j.n,j.f]));
const T=[0,.65,.98,1.28,1.58,1.9,4.1],C=[[1.86,-7.6,28.4],[1.85,-7.2,24.5],[1.8,-6.4,19.7],[1.74,-5.8,15.7],[1.7,-5.4,13.2],[1.69,-5.35,12.7],[1.69,-5.35,12.7]];
const at=b=>{let i=0;while(i<5&&T[i+1]<=b)i++;const k=Math.min(1,(b-T[i])/(T[i+1]-T[i]));return C[i].map((v,j)=>v*(1-k)+C[i+1][j]*k);};
const S=1.03,pts=[];for(let n=125;n<=179;n++){const b=((n-1)/30-4.189)*133/60;if(b<0)continue;const f=(LM[n]||[]).filter(f=>f.le.length).sort((a,b)=>b.box[2]-a.box[2])[0];if(!f)continue;const a=avg(f.le),e=avg(f.re),m=[(a[0]+e[0])/2*1280/1914,(a[1]+e[1])/2*1280/1914],d=Math.hypot(e[0]-a[0],e[1]-a[1])*1280/1914;
 const p=D.pose(b,2),q=M.add(p.HC,M.qrot(p.qH,[0,-.006,.079*S])),dist0=at(b)[0]-q[2]; let [z,pit]=at(b); const foc=d/(.064*S)*dist0, fov=2*Math.atan(360/foc)/rad;
 // カメラ座標での目の位置 → カメラの x, y
 const X=(m[0]-640)/foc*dist0, ang=pit*rad+Math.atan((360-m[1])/foc), y=q[1]-Math.tan(ang)*dist0, x=q[0]-X; pts.push([b,x,y,z,0,pit,fov]);}
const keys=[0,.35,.65,.82,.98,1.13,1.28,1.45,1.6,1.9,2.2,2.5,2.8,3.1,3.4,3.7,4],out=keys.map(k=>{const w=pts.map(p=>Math.exp(-(((p[0]-k)/.07)**2))),s=w.reduce((a,b)=>a+b,0);return[k,...[1,2,3,4,5,6].map(j=>+(pts.reduce((a,p,i)=>a+p[j]*w[i],0)/s).toFixed(j===5||j===6?2:3))];});
console.log(out.map(k=>'['+k.join(', ')+']').join(', '));
