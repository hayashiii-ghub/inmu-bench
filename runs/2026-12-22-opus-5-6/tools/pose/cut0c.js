// 最初のカットのカメラを、関節と両目の位置の両方に合わせ直す（距離と画角を分ける）
const fs=require('fs'),FILE='/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/dance.js',D0=require(FILE),M=D0.math,SRC=fs.readFileSync(FILE,'utf8');
const HEADLINE=SRC.split('\n').find(l=>l.startsWith('  head:  [['));const cache=new Map();
const load=a=>{const k=a.map(v=>v.toFixed(5)).join();if(cache.has(k))return cache.get(k);const m={exports:{}};new Function('module','require',SRC.replace(HEADLINE,`  head:  [[${a.slice(0,3)}], [${a.slice(3,6)}], [-1, .12, -.3], [0, -1, .1], .2, 0, .1],`))(m,require);cache.set(k,m.exports);return m.exports;};
let D=D0; const O=JSON.parse(fs.readFileSync('obs.json'));
const LM=Object.fromEntries(fs.readFileSync('lm.jsonl','utf8').trim().split('\n').map(JSON.parse).map(j=>[j.n,j.f])); const rad=Math.PI/180, avg=a=>[a.reduce((s,p)=>s+p[0],0)/a.length,a.reduce((s,p)=>s+p[1],0)/a.length];
const proj=(c,p)=>{let d=M.sub(p,[c[0],c[1],c[2]]);const y=-c[3]*rad,x=-c[4]*rad;let X=d[0]*Math.cos(y)+d[2]*Math.sin(y),Z=-d[0]*Math.sin(y)+d[2]*Math.cos(y),Y=d[1];const Y2=Y*Math.cos(x)-Z*Math.sin(x),Z2=Y*Math.sin(x)+Z*Math.cos(x),f=360/Math.tan(c[5]*rad/2);return[640+f*X/-Z2,360-f*Y2/-Z2];};
const T=[0,.65,.98,1.28,1.58,1.9,4]; const CAM=[[0,1.655,1.86,-7.6,28.4],[0,1.655,1.85,-7.2,24.5],[0,1.652,1.8,-6.4,19.7],[0,1.648,1.74,-5.8,15.7],[0,1.645,1.7,-5.4,13.2],[0,1.645,1.69,-5.35,12.7],[0,1.645,1.69,-5.35,12.7]]; let P=[-.01,.21,-.03,.4,-.5,-.3];
const cam=(P,b)=>{let i=0;while(i<5&&T[i+1]<=b)i++;const k=Math.min(1,Math.max(0,(b-T[i])/(T[i+1]-T[i]))),q=j=>CAM[i][j]*(1-k)+CAM[i+1][j]*k;return[q(0),q(1),q(2),0,q(3),q(4)];};
const build=D=>{const FR=[];for(let n=124;n<179;n+=1){const b=((n-1)/30-4.189)*133/60;if(b<0)continue;const p=D.pose(b,2),o=O[n-124][2],t=[];
  [[0,p.S[0]],[1,p.S[1]],[2,p.E[0]],[3,p.E[1]],[4,p.W[0]],[5,p.W[1]]].forEach(([j,q])=>{if(o[j][2]>.3)t.push([q,o[j],j<4?1:.5,'j'+j]);});
  const f=(LM[n]||[]).filter(f=>f.le.length).sort((a,b)=>b.box[2]-a.box[2])[0]; if(f){let a=avg(f.le),e=avg(f.re);if(a[0]>e[0])[a,e]=[e,a];const S=1.03,at=x=>M.add(p.HC,M.qrot(p.qH,[x*S,-.006,.079*S]));t.push([at(-.032),a.map(v=>v*1280/1914),1,'e'],[at(.032),e.map(v=>v*1280/1914),1,'e']);
   const m=[(a[0]+e[0])/2,(a[1]+e[1])/2].map(v=>v*1280/1914),dd=Math.hypot(e[0]-a[0],e[1]-a[1])*1280/1914;t.push([at,[dd],3,'d']);}
  FR.push([b,t]);}return FR;};
const huber=(r,k)=>Math.abs(r)<k?r:Math.sign(r)*Math.sqrt(2*k*Math.abs(r)-k*k);
const res=P=>{const FR=build(load(P));const r=[];for(const[b,t]of FR){const c=cam(P,b);for(const[q,o,w,k]of t){if(k==='d'){const u=proj(c,q(-.032)),v=proj(c,q(.032));r.push(w*(Math.hypot(u[0]-v[0],u[1]-v[1])-o[0]));continue;}const u=proj(c,q);r.push(huber(w*(u[0]-o[0]),12),huber(w*(u[1]-o[1]),12));}}
  r.push((P[0]+.01)*20,(P[1]-.21)*20,(P[2]+.03)*60,(P[3]-.4)*4,(P[4]+.5)*4,(P[5]+.3)*4);return r;};
const solve=(A,b)=>{const n=b.length;for(let i=0;i<n;i++){let m=i;for(let j=i+1;j<n;j++)if(Math.abs(A[j][i])>Math.abs(A[m][i]))m=j;[A[i],A[m]]=[A[m],A[i]];[b[i],b[m]]=[b[m],b[i]];for(let j=i+1;j<n;j++){const f=A[j][i]/A[i][i];for(let k=i;k<n;k++)A[j][k]-=f*A[i][k];b[j]-=f*b[i];}}const x=Array(n);for(let i=n-1;i>=0;i--){x[i]=b[i];for(let k=i+1;k<n;k++)x[i]-=A[i][k]*x[k];x[i]/=A[i][i];}return x;};
let r=res(P),e=r.reduce((s,x)=>s+x*x,0),lam=.01;for(let it=0;it<60;it++){const J=P.map((_,k)=>{const h=1e-4,q=[...P];q[k]+=h;const s=res(q);return s.map((x,i)=>(x-r[i])/h);});const A=J.map((a,i)=>J.map((c,j)=>a.reduce((s,x,k)=>s+x*c[k],0)+(i===j?lam*(a.reduce((s,x)=>s+x*x,0)+1e-3):0))),g=J.map(a=>-a.reduce((s,x,k)=>s+x*r[k],0)),dx=solve(A,g),Q=P.map((x,i)=>x+dx[i]),r2=res(Q),e2=r2.reduce((s,x)=>s+x*x,0);if(e2<e){P=Q;r=r2;const st=e-e2;e=e2;lam*=.4;if(st<1e-3)break;}else lam*=4;}
console.log('誤差',e.toFixed(0)); 
console.log('腕',P.map(v=>v.toFixed(3)).join(', '));const FR=build(load(P));for(const n of [125,128,132,136,140,144,152,165,176]){const x=FR.find(f=>Math.abs(f[0]-((n-1)/30-4.189)*133/60)<.02);if(!x)continue;const c=cam(P,x[0]);console.log(n,x[1].map(([q,o,,k])=>k==='d'?'':k+':'+proj(c,q).map((v,i)=>(v-o[i]).toFixed(0)).join(',')).join(' '));}
