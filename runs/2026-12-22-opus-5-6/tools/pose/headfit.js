// 目・鼻・口の点から、頭の大きさ・目の位置・表情を割り出す
const fs=require('fs'), D=require('/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/dance.js'), M=D.math;
const L=fs.readFileSync('lm.jsonl','utf8').trim().split('\n').map(JSON.parse);
const avg=a=>a.reduce((s,p)=>[s[0]+p[0]/a.length,s[1]+p[1]/a.length],[0,0]);
const W=1914,H=1076, rad=Math.PI/180;
const proj=(c,p)=>{ // カメラ座標へ（YXZ 回転の逆）
  let d=M.sub(p,[c[0],c[1],c[2]]); const y=-c[3]*rad,x=-c[4]*rad;
  let X=d[0]*Math.cos(y)+d[2]*Math.sin(y), Z=-d[0]*Math.sin(y)+d[2]*Math.cos(y), Y=d[1];
  const Y2=Y*Math.cos(x)-Z*Math.sin(x), Z2=Y*Math.sin(x)+Z*Math.cos(x); const f=H/2/Math.tan(c[5]*rad/2); return [W/2+f*X/-Z2,H/2-f*Y2/-Z2,-Z2,f]; };
const out={};
for(const {n,f} of L){ const b=((n-1)/30-4.189)*133/60; if(b<0||b>51.9)continue; const c=D.camera(b);
  for(const F of f){ if(!F.le.length||!F.re.length)continue; let a=avg(F.le),e=avg(F.re); if(a[0]>e[0])[a,e]=[e,a]; const m=[(a[0]+e[0])/2,(a[1]+e[1])/2], d=Math.hypot(e[0]-a[0],e[1]-a[1]);
    let best=null; for(let i=0;i<5;i++){ if(b<4.05&&i!==2)continue; const p=D.pose(b,i), q=proj(c,p.HC), k=q[3]/q[2]*.064; const er=Math.hypot(q[0]-m[0],q[1]-m[1])/k; if(er<2&&(!best||er<best.er)) best={er,i,p,q,k}; }
    if(!best)continue; const {i,p,q}=best, up=proj(c,M.add(p.HC,M.qrot(p.qH,[0,.05,0]))), rt=proj(c,M.add(p.HC,M.qrot(p.qH,[-.032,0,.085]))), lt=proj(c,M.add(p.HC,M.qrot(p.qH,[.032,0,.085]))), pd=Math.hypot(rt[0]-lt[0],rt[1]-lt[1]);
    // 頭の中心から見た両目の中点のずれ（m、頭の上向き・右向きの成分）
    const eye=proj(c,M.add(p.HC,M.qrot(p.qH,[0,0,.085]))), mm=eye[2]/eye[3], ux=[up[0]-q[0],up[1]-q[1]], ul=Math.hypot(...ux), v=((m[0]-eye[0])*ux[0]+(m[1]-eye[1])*ux[1])/ul*mm, h=((m[0]-eye[0])*-ux[1]+(m[1]-eye[1])*ux[0])/ul*mm;
    (out[i]??=[]).push({b,n,s:d/pd,v,h,d,pd}); } }
const med=a=>{a=[...a].sort((x,y)=>x-y);return a[a.length>>1]};
for(const i in out){ const g=out[i].filter(x=>x.pd>x.d*0&&x.d>12); const big=g.filter(x=>x.d>18);
  console.log('人'+(+i+1),'コマ',g.length,'大きさの倍率',med(big.map(x=>x.s)).toFixed(3),'上へのずれ',(med(big.map(x=>x.v))*1000).toFixed(1)+'mm','右へ',(med(big.map(x=>x.h))*1000).toFixed(1)+'mm');
  const cuts=[0,4.05,8.04,9.67,11.51,19.57,21.19,27.84,31.83,33.61,35.75,51.93]; for(let k=0;k<11;k++){ const z=g.filter(x=>x.b>=cuts[k]&&x.b<cuts[k+1]); if(z.length>3)console.log('   拍',cuts[k],'〜',cuts[k+1],'n',z.length,'倍率',med(z.map(x=>x.s)).toFixed(3),'上',(med(z.map(x=>x.v))*1000).toFixed(0),'右',(med(z.map(x=>x.h))*1000).toFixed(0),'目の間px',med(z.map(x=>x.d)).toFixed(0)); } }
console.log('--- センターの最初のカット'); for(const x of out[2].filter(x=>x.b<4.05&&x.n%4==0)) console.log(x.n,x.b.toFixed(2),'倍率',x.s.toFixed(3),'上',(x.v*1000).toFixed(0),'右',(x.h*1000).toFixed(0),'px',x.d.toFixed(0),'予測',x.pd.toFixed(0), D.camera(x.b).map(v=>v.toFixed(2)).join(' '), 'HC',D.pose(x.b,2).HC.map(v=>v.toFixed(2)).join(' '));
