// 拾った関節の位置(px)に骨格を合わせる: node fitsolo.js fall|freeze out.json
const D=require('/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/dance.js'),{add,sub,qrot,dot}=D.math,fs=require('fs');
const which=process.argv[2],WHO=which==='fall'?3:2,ME=D.CREW[WHO],B=t=>(t-4.189)*133/60;
const camAt=t=>{const [x,y,z,yw,p,f]=D.camera(B(t));return{C:[x,y,z],y:yw*Math.PI/180,p:p*Math.PI/180,f:360/Math.tan(f*Math.PI/360)}};
function proj(P,c){const d=sub(P,c.C),x=d[0]*Math.cos(c.y)-d[2]*Math.sin(c.y),q=d[0]*Math.sin(c.y)+d[2]*Math.cos(c.y),h=d[1],Y=h*Math.cos(c.p)+q*Math.sin(c.p),Z=Math.max(.2,h*Math.sin(c.p)-q*Math.cos(c.p));return[640+c.f*x/Z,360-c.f*Y/Z,Z]}
/** 画面の点を高さ h の面、または奥行き z の面へ戻す */
function unproj(u,v,c,{h,z}){const a=(u-640)/c.f,b=(360-v)/c.f,Y=b*Math.cos(c.p)+Math.sin(c.p),q=b*Math.sin(c.p)-Math.cos(c.p),X=a*Math.cos(c.y)+q*Math.sin(c.y),Z=-a*Math.sin(c.y)+q*Math.cos(c.y),k=h!==undefined?(h-c.C[1])/Y:(z-c.C[2])/Z;return[c.C[0]+X*k,c.C[1]+Y*k,c.C[2]+Z*k]}
// キー: [秒, 見えた点{関節:[x,y,重み]}, 初めの見当{...}]。pl=左足 pr=右足 hl/hr=左右の手 が床にあるときの印
const K=require('./keys_'+which+'.js');
const N=K.length,HAND=.075;
const last={};
const st=K.map(([t,o,g])=>{
  const c=camAt(t),x=(g.x??0)-0,q={c,t,b:B(t),g,o};
  const hip=o.lh&&o.rh?[(o.lh[0]+o.rh[0])/2,(o.lh[1]+o.rh[1])/2]:g.hip,z=g.z;
  const P=unproj(hip[0],hip[1],c,{z}),rel=p=>[p[0]-ME.x,p[1]/ME.h,p[2]-ME.z];
  const ft=(k,pl,dz)=>pl?rel(unproj(o[k][0],o[k][1],c,{h:.09})):o[k]?rel(unproj(o[k][0],o[k][1],c,{z:z+(dz??0)})):rel([P[0]+(dz??0),.5,z]);
  const s={f:0,H:1,p:rel(P),r:g.r,c:g.c||[0,8,0],h:g.h||[0,0,0],L:ft('la',g.pl,g.zl),R:ft('ra',g.pr,g.zr),Lt:g.Lt||[g.r[0],0],Rt:g.Rt||[-g.r[0],0],k:g.k||[15,15],aL:[...(g.tl||[.1,-.35,.25]),...(g.el||[.6,-.5,-.6]),0,0,1,0,1,0,.3,.3,.1],aR:[...(g.tr||[.1,-.35,.25]),...(g.er||[.6,-.5,-.6]),0,0,1,0,1,0,.3,.3,.1],wL:[0,0,0,0],wR:[0,0,0,0]};
  for(const a of ['L','R'])if(!(a==='L'?g.pl:g.pr))s[a][1]-=.09;else s[a][1]=0;
  for(const [m,w,k] of [['hl','wL','lw'],['hr','wR','rw']])if(g[m])last[m+g[m]]=s[w]=last[m+g[m]]?last[m+g[m]].slice():[...rel(unproj(o[k][0],o[k][1],c,{h:HAND})),1];
  q.s=s;return q});
// 動かす値の一覧 [項目, 番号, 基準からの許す幅]
const V=[];const A=(n,ix,sg)=>ix.forEach((i,k)=>V.push([n,i,Array.isArray(sg)?sg[k]:sg]));
A('p',[0,1,2],[.3,.3,.18]);A('r',[0,1,2],[25,18,18]);A('c',[0,1,2],[8,7,7]);A('h',[0,1,2],[25,25,18]);A('L',[0,1,2],[.4,.4,.3]);A('R',[0,1,2],[.4,.4,.3]);A('k',[0,1],[25,25]);
A('aL',[0,1,2,3,4,5],[.2,.25,.2,.6,.6,.6]);A('aR',[0,1,2,3,4,5],[.2,.25,.2,.6,.6,.6]);A('wL',[0,2],.1);A('wR',[0,2],.1);
const STEP={p:.01,r:1,c:1,h:1,L:.01,R:.01,k:1.5,aL:.012,aR:.012,wL:.005,wR:.005};
st.forEach(q=>{q.x0=V.map(([n,i])=>q.s[n][i]);q.x=q.x0.slice()});
const SG=8;
function joints(s){const p=D.rig(s,ME,true),c=v=>add(p.C,qrot(p.qC,v)),h=v=>add(p.HC,qrot(p.qH,v)),q=v=>add(p.P,qrot(p.qP,v));
 return{ls:p.S[0],rs:p.S[1],lel:p.E[0],rel:p.E[1],lw:p.W[0],rw:p.W[1],lh:q([.135,0,0]),rh:q([-.135,0,0]),lk:p.K[0],rk:p.K[1],la:p.A[0],ra:p.A[1],nose:h([0,-.02,.13]),le:h([.034,.02,.1]),re:h([-.034,.02,.1]),lea:h([.085,-.005,-.005]),rea:h([-.085,-.005,-.005]),lt:add(p.A[0],qrot(p.qT[0],[0,-.06,.2])),rt:add(p.A[1],qrot(p.qT[1],[0,-.06,.2])),_p:p}}
function put(q){V.forEach(([n,i],k)=>q.s[n][i]=q.x[k])}
function self(q){ // 1つのキーだけで決まる誤差
  put(q);const J=joints(q.s);let e=0;
  for(const k in q.o){const [u,v]=proj(J[k],q.c),w=q.o[k][2]??1,r2=((u-q.o[k][0])**2+(v-q.o[k][1])**2)/SG**2;e+=w*25*Math.log(1+r2/25)}
  V.forEach(([n,i,sg],k)=>{if((n==='L'&&q.g.pl||n==='R'&&q.g.pr)&&i===1)return;if((n==='wL'&&!q.g.hl)||(n==='wR'&&!q.g.hr))return;e+=((q.x[k]-q.x0[k])/(n==='r'?sg*(q.g.rs??1):sg))**2*.6});
  const T=[q.s.L,q.s.R];[0,1].forEach(j=>{const t=[T[j][0]+ME.x,(T[j][1]+.09/ME.h)*ME.h,T[j][2]+ME.z],d=Math.hypot(...sub(J._p.A[j],t));e+=(d/.012)**2;if(t[1]<.085)e+=((.085-t[1])/.01)**2});
  if(q.g.hl)e+=(Math.hypot(...sub(J._p.W[0],[q.s.wL[0]+ME.x,q.s.wL[1]*ME.h,q.s.wL[2]+ME.z]))/.01)**2;
  if(q.g.hr)e+=(Math.hypot(...sub(J._p.W[1],[q.s.wR[0]+ME.x,q.s.wR[1]*ME.h,q.s.wR[2]+ME.z]))/.01)**2;
  for(const k of ['nose','lw','rw','lk','rk','lel','rel','ls','rs'])if(J[k][1]<.07)e+=((.07-J[k][1])/.012)**2;
  if(J._p.P[1]<.13)e+=((.13-J._p.P[1])/.01)**2;
  return e}
const AC={p:6,r:900,c:1100,h:1500,L:14,R:14,k:900,aL:22,aR:22,wL:1,wR:1};
function acc(a,k,i){ // 前後のキーとのなめらかさ
  if(i<1||i>N-2||V[k][0][0]==='w')return 0;const h0=st[i].b-st[i-1].b,h1=st[i+1].b-st[i].b,z=2*((st[i+1].x[k]-st[i].x[k])/h1-(st[i].x[k]-st[i-1].x[k])/h0)/(h0+h1);return (z/AC[V[k][0]])**2*.5}
function plant(i){let e=0;for(const [m,n] of [['pl','L'],['pr','R'],['hl','wL'],['hr','wR']])for(const j of [i,i+1])if(j>0&&j<N&&st[j].g[m]&&st[j].g[m]===st[j-1].g[m])for(const c of [0,2]){const k=V.findIndex(v=>v[0]===n&&v[1]===c);e+=((st[j].x[k]-st[j-1].x[k])/.012)**2}return e}
let m=st.map(()=>V.map(()=>0)),vv=st.map(()=>V.map(()=>0));const IT=+process.argv[4]||900;
for(let it=1;it<=IT;it++){const lr=(it<IT*.6?1:it<IT*.85?.35:.12)*Math.min(1,it/30);
  for(let i=0;i<N;i++){const q=st[i],e0=self(q),p0=plant(i);
    V.forEach(([n],k)=>{if((n==='wL'&&!q.g.hl)||(n==='wR'&&!q.g.hr))return;const h=STEP[n]*.05,a0=acc(0,k,i-1)+acc(0,k,i)+acc(0,k,i+1);q.x[k]+=h;const e1=self(q),a1=acc(0,k,i-1)+acc(0,k,i)+acc(0,k,i+1),p1=(n==='L'||n==='R'||n[0]==='w')?plant(i):p0;q.x[k]-=h;
      const G=(e1-e0+a1-a0+p1-p0)/h*STEP[n];m[i][k]=.9*m[i][k]+.1*G;vv[i][k]=.98*vv[i][k]+.02*G*G;q.d=q.d||[];q.d[k]=-lr*STEP[n]*(m[i][k]/(1-.9**it))/(Math.sqrt(vv[i][k]/(1-.98**it))+1e-9)});
    V.forEach(([n],k)=>{if(q.d[k]!==undefined&&!((n==='L'&&q.g.pl||n==='R'&&q.g.pr)&&V[k][1]===1))q.x[k]+=q.d[k]})}
}
const out=[];
for(const q of st){put(q);const J=joints(q.s),er={};for(const k in q.o){const [u,v]=proj(J[k],q.c);er[k]=Math.round(Math.hypot(u-q.o[k][0],v-q.o[k][1]))}
  const r=(a,n=2)=>a.map(v=>+v.toFixed(n));
  console.log(q.t.toFixed(2),'b'+q.b.toFixed(2),'p',r(q.s.p),'r',r(q.s.r,0),'c',r(q.s.c,0),'h',r(q.s.h,0),'L',r(q.s.L),'R',r(q.s.R),'誤差',Object.entries(er).map(([a,b])=>a+b).join(' '));
  out.push({t:q.t,b:q.b,s:q.s,g:q.g,J:Object.fromEntries(Object.entries(J).filter(([k])=>k[0]!=='_').map(([k,v])=>[k,proj(v,q.c)]))})}
fs.writeFileSync(process.argv[3],JSON.stringify(out));
