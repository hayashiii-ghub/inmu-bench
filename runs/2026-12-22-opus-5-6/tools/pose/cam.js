// カメラの高さと地平線の行、手すり・壁の写る位置を動画と比べる
const D=require('/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/dance.js');const R=Math.PI/180;
for(const t of [8.5,10.2,11.5,12.6,14.5,15.5,20.4,21.5,22.3,24.0,25.5,28,30]){const b=(t-4.189)*133/60,c=D.camera(b),f=538/Math.tan(c[5]*R/2);
 const pr=(x,y,z)=>{const dx=x-c[0],dy=y-c[1],dz=z-c[2],Y=c[3]*R,p=c[4]*R;const x1=dx*Math.cos(Y)-dz*Math.sin(Y),z1=dx*Math.sin(Y)+dz*Math.cos(Y),y1=dy*Math.cos(p)+z1*Math.sin(p),d=dy*Math.sin(p)-z1*Math.cos(p);return[957+f*x1/d,538-f*y1/d].map(Math.round)};
 console.log(t,'cam',c.map(v=>v.toFixed(2)).join(' '),'地平線',Math.round(538+f*Math.tan(c[4]*R)),'手すり中央',pr(0,1.18,-4.23),'左',pr(-3.7,1.18,-2.1),'右',pr(3.7,1.18,-2.1),'笠木中央',pr(0,.46,-4.05),'左',pr(-3.7,.46,-1.9),'足3',pr(0,0,0),'足2',pr(-.87,0,-1.42),'足1',pr(-1.9,0,-2.36));}
