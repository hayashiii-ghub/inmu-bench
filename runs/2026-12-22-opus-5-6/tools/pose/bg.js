const D=require('/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/dance.js');
const camAt=t=>{const [x,y,z,yw,p,f]=D.camera((t-4.189)*133/60);return{C:[x,y,z],y:yw*Math.PI/180,p:p*Math.PI/180,f:360/Math.tan(f*Math.PI/360)}};
function ray(u,v,c){const a=(u-640)/c.f,b=(360-v)/c.f,Y=b*Math.cos(c.p)+Math.sin(c.p),q=b*Math.sin(c.p)-Math.cos(c.p);return[a*Math.cos(c.y)+q*Math.sin(c.y),Y,-a*Math.sin(c.y)+q*Math.cos(c.y)]}
const floor=(u,v,c,h=0)=>{const r=ray(u,v,c),k=(h-c.C[1])/r[1];return[c.C[0]+r[0]*k,h,c.C[2]+r[2]*k].map(x=>+x.toFixed(2))};
const A=camAt(28.2),B=camAt(20.6),f=(n,c,l)=>console.log(n,l.map(([u,v])=>floor(u,v,c)).map(p=>`(${p[0]}, ${p[2]})`).join(' '));
f('28.2 左',A,[[107,458],[300,438],[533,413]]);f('28.2 右',A,[[787,421],[960,438],[1267,460]]);
f('20.6 左',B,[[0,506.7],[200,486.7],[553,453]]);f('20.6 右',B,[[720,453],[867,468.7],[1067,488],[1267,511]]);
module.exports={camAt,ray,floor};
