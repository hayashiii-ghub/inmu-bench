// 全コマの関節を書き出す: node dump.js dance.js out.json
const D=require(require('path').resolve(process.argv[2])),{qrot,add}=D.math,out=[];
for(let n=124;n<=934;n++){const t=(n-1)/30,b=(t-D.VIDEO_START)*D.BPM/60;out.push([0,1,2,3,4].map(i=>{const p=D.pose(Math.min(Math.max(b,0),59.99),i),c=v=>add(p.C,qrot(p.qC,v)),h=v=>add(p.HC,qrot(p.qH,v)),q=v=>add(p.P,qrot(p.qP,v));
return [...p.S,...p.E,...p.W,q([.135,0,0]),q([-.135,0,0]),...p.K,...p.A,h([0,-.02,.13]),h([.034,.02,.1]),h([-.034,.02,.1]),h([.085,-.005,-.005]),h([-.085,-.005,-.005])].map(v=>v.map(x=>+x.toFixed(4)))}));}
require('fs').writeFileSync(process.argv[3],JSON.stringify(out));
