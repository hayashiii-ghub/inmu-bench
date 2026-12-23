// どの部品に描画の時間がかかるか: node cost.mjs 拍
import { execFileSync } from 'node:child_process';
const b = process.argv[2] || 21, code = `(async()=>{const S=stage,g=S.gl.getContext(),px=new Uint8Array(4),hall=${b}>59.57,sc=hall?S.hall.scene:S.scene,I=S.gl.info;I.autoReset=false;
const T=()=>{const t=[];for(let i=0;i<9;i++){const s=performance.now();show(${b}+i*.01);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,px);t.push(performance.now()-s)}return t.sort((x,y)=>x-y)[4]};
const out=[];T();I.reset();show(${b});out.push('三角形 '+(I.render.triangles/1e6).toFixed(2)+'M 呼び出し '+I.render.calls);const base=T();out.push('全部 '+base.toFixed(1));
const less=(n,f,u)=>{f();T();const t=T();u();out.push(n+' '+(base-t).toFixed(1))};
less('影',()=>{S.gl.shadowMap.autoUpdate=false},()=>{S.gl.shadowMap.autoUpdate=true});
const all=[];sc.traverse(o=>{if(o.isMesh)all.push(o)});const tri=o=>{const g=o.geometry,n=(g.index?g.index.count:g.attributes.position?.count||0)/3;return n*(o.isInstancedMesh?o.count:g.instanceCount&&isFinite(g.instanceCount)?g.instanceCount:1)};
const big=all.map(o=>[tri(o),o]).sort((a,b)=>b[0]-a[0]);out.push('大きい順 '+big.slice(0,14).map(([n,o])=>(n/1e3).toFixed(0)+'k'+(o.castShadow?'影':'')+(o.material.type||'').replace('Material','').slice(0,8)+(o.visible?'':'隠')).join(' '));
const hide=(n,f)=>{const l=all.filter(f);const was=l.map(o=>o.layers.mask);less(n+'('+l.length+'個 '+(l.reduce((s,o)=>s+tri(o),0)/1e6).toFixed(2)+'M)',()=>l.forEach(o=>o.layers.mask=0),()=>l.forEach((o,i)=>o.layers.mask=was[i]))};
const hair=new Set(S.crew.flatMap(d=>[d.hair,d.hair2]).filter(Boolean)),head=new Set();S.crew.forEach(d=>d.head.traverse(o=>{if(o.isMesh&&!hair.has(o))head.add(o)}));
hide('髪',o=>hair.has(o));hide('顔と耳',o=>head.has(o));const inC=new Set();S.crew.forEach(d=>d.group.traverse(o=>{if(o.isMesh&&!hair.has(o)&&!head.has(o))inC.add(o)}));hide('体と服',o=>inC.has(o));hide('そのほか',o=>!inC.has(o)&&!hair.has(o)&&!head.has(o));
return out.join('\\n')})()`;
console.log(execFileSync('node', ['ui.mjs', '../frames/sp', process.argv[3] || '1280x720@1', '!' + code], { maxBuffer: 1e8 }).toString().split('\n').filter(l => !/^準備/.test(l)).join('\n').replace(/^.*→/, ''));
