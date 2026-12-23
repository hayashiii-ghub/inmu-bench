// 振り付けの数字を動画の関節の位置に合わせる: node calib.js 区間名   → calib_区間名.json
const fs=require('fs'),D='/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/dance.js',src=fs.readFileSync(D,'utf8'),OBS=JSON.parse(fs.readFileSync('obs.json'));
const SEC={ // [合わせる拍の範囲, 動かす部品, 動かす腕, 譜面のキーの範囲]
 A:[[[0,4]],['sway'],[],null],
 B:[[[4.06,11.45]],['crossKick'],[],[11,11.3]],
 E:[[[11.55,19.4]],['kneePump'],['thumb','up'],[11.4,19.39]],
 G:[[[4.06,8],[19.6,27.8]],[],['head','pull'],[19.6,27.9]],
 I:[[[27.9,28.1],[31.85,35.7]],['hopKick'],['point'],[27.95,35.7]],
 M:[[[35.8,51.9]],['sideStep','squatLean'],['wide','half','fold','down','swing','raise','over','face','sweep'],[35.72,52.1]],
 P:[[[52,59.5]],['REACT','watch'],['reach','idle'],null]}[process.argv[2]];
const [RANGE,PARTS,ARMS,KEYS]=SEC,L=[];
const SIG={p:.05,L:.05,R:.05,foot:.05,r:7,c:7,h:7,f:12,k:22,knee:22,beat:.05,arm:.08,pole:.4,z:.2},STEP={p:.004,L:.004,R:.004,foot:.004,r:.5,c:.5,h:.5,f:.5,k:1,knee:1,beat:.01,arm:.005,pole:.03,z:.01};
const put=(i0,s,name)=>{ if(+s===0||!(name in SIG))return; L.push({i0,i1:i0+s.length,v0:+s,name}); };
const NUM=/(?<![\w.)\]])-?(?:\d+\.\d+|\d+|\.\d+)(?![\w.])/g;
function body(i,end){ // キー1つぶんの { ... } を読む
  const t=src.slice(i,end),re=/([A-Za-z_]\w*)\s*:|\b(foot|toe|knee)\(|([<>])\s*-?[\d.]+|(?<![\w.)\]])(-?(?:\d+\.\d+|\d+|\.\d+))(?![\w.])/g; let m,cur='';
  while(m=re.exec(t)){ if(m[1])cur=m[1]; else if(m[2])cur=m[2]; else if(m[4])put(i+m.index,m[4],cur); } }
function keys(i0,i1,range){ const re=/\[(b(?: [-+] ([\d.]+))?|[\d.]+), \{/g; re.lastIndex=i0; let m;
  while((m=re.exec(src))&&m.index<i1){ const plain=!m[1].startsWith('b'); if(range){ if(!plain||+m[1]<range[0]||+m[1]>range[1])continue; } else if(plain&&PARTS[0]!=='REACT')continue;
    const s=plain?m[1]:m[2]; if(s)put(m.index+m[0].indexOf(s,plain?1:3),s,'beat');
    let j=m.index+m[0].length,d=1; while(d){ if(src[j]==='{')d++; if(src[j]==='}')d--; j++; } body(m.index+m[0].length,j); } }
const lineOf=s=>{ const i=src.indexOf(s); if(i<0)throw s; return i; };
for(const p of PARTS){ const i=p==='watch'?lineOf("[52, '見守る'"):lineOf(`const ${p} = `),e=p==='watch'?src.indexOf('\n];',i):Math.min(...['\n/**','\n// ─────','\n// ソロ'].map(q=>src.indexOf(q,i)).filter(x=>x>0)); keys(i,e,null); }
if(KEYS){ const i=lineOf('const SCORE = ['); keys(i,src.indexOf('\n];',i),KEYS); }
for(const a of ARMS){ const i=lineOf(`\n  ${a}: `),t=src.slice(i,src.indexOf('\n',i+1)); let m,k=0; NUM.lastIndex=0; const re=new RegExp(NUM.source,'g'); while((m=re.exec(t))&&k<6){ put(i+m.index,m[0],k<3?'arm':'pole'); k++; } }
const extra=(s,num,name)=>{ const i=lineOf(s); put(i+s.indexOf(num),num,name); };
if(process.argv[2]==='M'){ extra('squatLean = (b, y = .78)','.78','p'); extra('squatLean(48, .75)','.75','p');  }
if(process.argv[2]==='B'){ const m=src.match(/me\.z \+ (\.\d+) \*/); extra(m[0],m[1],'z'); }
L.sort((a,b)=>a.i0-b.i0); let code='',q=0; L.forEach((l,k)=>{ code+=src.slice(q,l.i0)+`V[${k}]`; q=l.i1; }); code+=src.slice(q);
const make=new Function('module','V',code),build=V=>{ const m={exports:{}}; make(m,V); return m.exports; };
const base=require(D),{qrot,add}=base.math,FR=[];
for(let n=124;n<=934;n++){ const b=((n-1)/30-base.VIDEO_START)*base.BPM/60; if(RANGE.some(([a,c])=>b>=a&&b<=c))FR.push([n-124,b,base.camera(b)]); }
const WJ=[1,1,1,1,1,1,.6,.6,1,1,1,1,.5,.35,.35,.35,.35],SW=[1,0,3,2,5,4,7,6,9,8,11,10,12,14,13,16,15];
const items=[]; for(const [n,b,c] of FR) for(let i=0;i<5;i++){ const o=OBS[n][i]; if(o.filter(j=>j[2]>.3).length<4||(i===3&&b>33.4&&b<35.8)||(i===2&&b>51.8))continue; items.push({b,i,c,o,cy:Math.cos(c[3]*Math.PI/180),sy:Math.sin(c[3]*Math.PI/180),cp:Math.cos(c[4]*Math.PI/180),sp:Math.sin(c[4]*Math.PI/180),f:360/Math.tan(c[5]*Math.PI/360)}); }
const out=new Float64Array(34);
function proj(M,t){ const p=M.pose(t.b,t.i),h=v=>add(p.HC,qrot(p.qH,v)),q=v=>add(p.P,qrot(p.qP,v)); const J=[...p.S,...p.E,...p.W,q([.135,0,0]),q([-.135,0,0]),...p.K,...p.A,h([0,-.02,.13]),h([.034,.02,.1]),h([-.034,.02,.1]),h([.085,-.005,-.005]),h([-.085,-.005,-.005])];
  const r=new Float64Array(51); J.forEach((P,j)=>{ const x0=P[0]-t.c[0],y0=P[1]-t.c[1],z0=P[2]-t.c[2],x=x0*t.cy-z0*t.sy,z=x0*t.sy+z0*t.cy,Y=y0*t.cp+z*t.sp,d=Math.max(.1,y0*t.sp-z*t.cp); r[j]=640+t.f*x/d; r[17+j]=360-t.f*Y/d; r[34+j]=d; }); return r; }
const N=L.length; let V=L.map(l=>l.v0),lam=.01;
function setup(V){ const M=build(V); let cost=0,sum=0,cnt=0; for(const t of items){ t.r=proj(M,t); let best=null; for(const sw of [0,1]){ let c=0; const w=new Float64Array(17),e=new Float64Array(34); for(let j=0;j<17;j++){ const o=t.o[sw?SW[j]:j],k=t.r[34+j]/t.f; if(o[2]<=.3)continue; const ex=(o[0]-t.r[j])*k,ey=(o[1]-t.r[17+j])*k,r2=ex*ex+ey*ey; w[j]=WJ[j]*o[2]*(t.i===2?2:1)/(1+r2/.04)**2*40; e[j]=ex;e[17+j]=ey; c+=WJ[j]*o[2]*(t.i===2?2:1)*40*r2/(1+r2/.04); } if(!best||c<best.c*.7)best={c,w,e}; } t.w=best.w;t.e=best.e;cost+=best.c; for(let j=0;j<17;j++)if(best.w[j]){ sum+=Math.min(.16,best.e[j]**2+best.e[17+j]**2); cnt++; } } L.forEach((l,k)=>cost+=((V[k]-l.v0)/SIG[l.name])**2); return {cost,rms:Math.sqrt(sum/cnt)*100}; }
let S=setup(V); console.log(process.argv[2],'数字',N,'個 観測',items.length,'人コマ  はじめ',S.rms.toFixed(1)+'cm'); const T0=Date.now();
for(let it=0;it<20&&Date.now()-T0<75e3;it++){
  const H=Array.from({length:N},()=>new Float64Array(N)),g=new Float64Array(N),rows=items.map(()=>[]);
  for(let k=0;k<N;k++){ const h=STEP[L[k].name],V2=V.slice(); V2[k]+=h; const M=build(V2); items.forEach((t,a)=>{ const r=proj(M,t); let any=0; const d=new Float64Array(34); for(let j=0;j<17;j++){ const s=t.r[34+j]/t.f/h; d[j]=(r[j]-t.r[j])*s; d[17+j]=(r[17+j]-t.r[17+j])*s; any+=Math.abs(d[j])+Math.abs(d[17+j]); } if(any>1e-7)rows[a].push([k,d]); }); }
  items.forEach((t,a)=>{ for(const [k,d] of rows[a]){ for(let j=0;j<17;j++)g[k]+=t.w[j]*(d[j]*t.e[j]+d[17+j]*t.e[17+j]); for(const [m,e] of rows[a])if(m<=k){ let s=0; for(let j=0;j<17;j++)if(t.w[j])s+=t.w[j]*(d[j]*e[j]+d[17+j]*e[17+j]); H[k][m]+=s; } } });
  L.forEach((l,k)=>{ const p=1/SIG[l.name]**2; H[k][k]+=p; g[k]-=p*(V[k]-l.v0); }); for(let i=0;i<N;i++)for(let j=0;j<i;j++)H[j][i]=H[i][j];
  let ok=false; for(let tr=0;tr<5&&!ok;tr++){ const A=H.map((r,i)=>Float64Array.from([...r,g[i]])); for(let i=0;i<N;i++)A[i][i]+=lam*H[i][i];
    for(let c=0;c<N;c++){ let p=c; for(let r=c+1;r<N;r++)if(Math.abs(A[r][c])>Math.abs(A[p][c]))p=r; [A[c],A[p]]=[A[p],A[c]]; for(let r=c+1;r<N;r++){ const m=A[r][c]/A[c][c]; if(m)for(let k=c;k<=N;k++)A[r][k]-=m*A[c][k]; } } const x=new Float64Array(N); for(let i=N-1;i>=0;i--){ let s=A[i][N]; for(let k=i+1;k<N;k++)s-=A[i][k]*x[k]; x[i]=s/A[i][i]; }
    const V2=V.map((v,k)=>L[k].name==='beat'?Math.min(L[k].v0+.13,Math.max(L[k].v0-.13,v+x[k])):v+x[k]); const S2=setup(V2); if(S2.cost<S.cost){ ok=true; const gain=S.cost-S2.cost; V=V2;S=S2;lam=Math.max(1e-4,lam*.3); if(gain<S.cost*.0005)it=99; } else { lam*=6; setup(V); } }
  if(!ok)break; }
console.log(process.argv[2],'おわり',S.rms.toFixed(1)+'cm',((Date.now()-T0)/1000).toFixed(0)+'秒');
{ const JN=['肩L','肩R','ひじL','ひじR','手L','手R','腰L','腰R','ひざL','ひざR','足L','足R','鼻','目L','目R','耳L','耳R'],E=Array.from({length:6},()=>Array.from({length:17},()=>[[],[]])); for(const t of items)for(let j=0;j<17;j++)if(t.w[j])for(const k of [t.i,5]){E[k][j][0].push(t.e[j]);E[k][j][1].push(t.e[17+j]);}
  const med=a=>a.length?[...a].sort((x,y)=>x-y)[a.length>>1]*100:NaN,ab=a=>a.length?[...a].map(Math.abs).sort((x,y)=>x-y)[a.length>>1]*100:NaN;
  console.log('  ずれの中央値 cm（横,縦 |大きさ|）'); for(const k of [5,0,1,2,3,4]) console.log('  '+(k===5?'全員':'人'+(k+1)),JN.map((n,j)=>`${n} ${med(E[k][j][0]).toFixed(0)},${med(E[k][j][1]).toFixed(0)} |${Math.hypot(ab(E[k][j][0]),ab(E[k][j][1])).toFixed(0)}|`).join('  ')); }
fs.writeFileSync(`calib_${process.argv[2]}.json`,JSON.stringify(L.map((l,k)=>({...l,v:V[k]}))));
