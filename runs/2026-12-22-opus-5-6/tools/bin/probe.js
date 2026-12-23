// 横顔のカットで、頭の座標の点が画面のどこに写るか（1914x1076）
require('/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/take.js');
const D=require('/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/dance.js');
const t=+process.argv[2], b=(t-4.189)*133/60, p=D.pose(b,2,false), c=D.camera(b), {qrot,add,sub}=D.math, r=Math.PI/180;
const f=538/Math.tan(c[5]*r/2), cy=Math.cos(c[3]*r), sy=Math.sin(c[3]*r), cx=Math.cos(c[4]*r), sx=Math.sin(c[4]*r);
const view=q=>{ let [x,y,z]=sub(q,c); const x1=cy*x-sy*z, z1=sy*x+cy*z; const y2=cx*y+sx*z1, z2=-sx*y+cx*z1; return [957+f*x1/-z2,538-f*y2/-z2].map(v=>Math.round(v)); };
console.log('cam',c,'HC',p.HC.map(v=>v.toFixed(3)));
for (const [n,q] of Object.entries({eR:[-.032,0,.0855],eL:[.032,0,.0855],tip:[0,-.0334,.113],mR70:[-.0341,-.0668,.070],mR75:[-.0341,-.0668,.075],mR80:[-.0341,-.0668,.080],mR85:[-.0341,-.0668,.085],mR90:[-.0341,-.0668,.090],mL80:[.0341,-.0668,.080],ear:[-.08,-.015,-.0135]})) console.log(n,view(add(p.HC,qrot(p.qH,q))));
