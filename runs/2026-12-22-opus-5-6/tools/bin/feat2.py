# 広げて平均した顔(人2,3,4,6)から、陰の強さの増分を当てはめる。GLSL の式は frames/hall_shade.json に貯める
import json,sys,numpy as np
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; V=json.load(open(S+'frames/face5.json')); g=lambda x,w:np.exp(-(x/w)**2); ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); H=np.hypot
Q=[('目のくぼみ',lambda P,q,Y:g(H((q-.031)*.55,(Y-.0085)*1.3),.0085),"g(length((a - vec2(.031, .0085)) * vec2(.55, 1.3)), .0085)"),
('目の下',lambda P,q,Y:g(H((q-.031)*.6,Y+.0105),.0055),"g(length((a - vec2(.031, -.0105)) * vec2(.6, 1.)), .0055)"),
('目の下の縁',lambda P,q,Y:g(H((q-.032)*.36,Y+.0045),.0034),"g(length((a - vec2(.032, -.0045)) * vec2(.36, 1.)), .0034)"),
('目',lambda P,q,Y:g(H((q-.032)*.36,Y+.0008),.0038),"g(length((a - vec2(.032, -.0008)) * vec2(.36, 1.)), .0038)"),
('目頭',lambda P,q,Y:g(H((q-.0185)*.6,Y+.0002),.0036),"g(length((a - vec2(.0185, -.0002)) * vec2(.6, 1.)), .0036)"),
('目じり',lambda P,q,Y:g(H((q-.0470)*.55,Y+.0008),.0032),"g(length((a - vec2(.0470, -.0008)) * vec2(.55, 1.)), .0032)"),
('目頭の上',lambda P,q,Y:g((Y-.0222+26*(q-.036)**2)/np.sqrt(1+2704*(q-.036)**2),.0066)*g(q-.0165,.0095),"g((a.y - .0222 + 26. * (a.x - .036) * (a.x - .036)) / sqrt(1. + 2704. * (a.x - .036) * (a.x - .036)), .0066) * g(a.x - .0165, .0095)"),
('上まぶた',lambda P,q,Y:g(H((q-.0385)*.65,(Y-.0085)*1.2),.0058),"g(length((a - vec2(.0385, .0085)) * vec2(.65, 1.2)), .0058)"),
('眉間',lambda P,q,Y:g(H(q*.8,(Y-.0085)*.8),.0095),"g(length((a - vec2(0., .0085)) * .8), .0095)"),
('鼻筋',lambda P,q,Y:g(q,.0045)*ss(-.042,-.034,Y)*ss(.010,-.002,Y),"g(a.x, .0045) * smoothstep(-.042, -.034, a.y) * smoothstep(.010, -.002, a.y)"),
('鼻のわき',lambda P,q,Y:g(q-.0115,.0048)*ss(-.040,-.030,Y)*ss(.006,-.006,Y),"g(a.x - .0115, .0048) * smoothstep(-.040, -.030, a.y) * smoothstep(.006, -.006, a.y)"),
('鼻先',lambda P,q,Y:g(H(q*.75,Y-P['noseY']-.0035),.0055),"g(length((a - vec2(0., noseY + .0035)) * vec2(.75, 1.)), .0055)"),
('鼻の下の帯',lambda P,q,Y:g(Y-P['noseY']+.0050,.0036)*ss(.024,.014,q),"g(a.y - noseY + .0050, .0036) * smoothstep(.024, .014, a.x)"),
('人中',lambda P,q,Y:g(Y-(P['mouthY']+P['noseY'])/2,.0050)*ss(.026,.016,q),"g(a.y - (mouthY + noseY) * .5, .0050) * smoothstep(.026, .016, a.x)"),
('上くちびる',lambda P,q,Y:g(H(q*.28,Y-P['mouthY']-.0050),.0042),"g(length((a - vec2(0., mouthY + .0050)) * vec2(.28, 1.)), .0042)"),
('下くちびる',lambda P,q,Y:g(H(q*.55,Y-P['mouthY']+.0075),.0050),"g(length((a - vec2(0., mouthY - .0075)) * vec2(.55, 1.)), .0050)"),
('くちびるの下',lambda P,q,Y:g(H(q*.5,Y-P['mouthY']+.0170),.0050),"g(length((a - vec2(0., mouthY - .0170)) * vec2(.5, 1.)), .0050)"),
('口角',lambda P,q,Y:g(H(q-P['mouthW']-.002,Y-P['mouthY']+.002),.0055),"g(length(a - vec2(mouthW + .002, mouthY - .002)), .0055)"),
('ほお',lambda P,q,Y:g(H(q-.040,Y+.026),.0130),"g(length(a - vec2(.040, -.026)), .0130)"),
('あご',lambda P,q,Y:g(H(q*.8,Y-P['chinY']-.013),.0100),"g(length((a - vec2(0., chinY + .013)) * vec2(.8, 1.)), .0100)"),
('ひたい',lambda P,q,Y:g(H(q*.6,Y-.042),.0140),"g(length((a - vec2(0., .042)) * vec2(.6, 1.)), .0140)"),
('こめかみ',lambda P,q,Y:g(H(q-.060,(Y-.020)*.7),.0110),"g(length((a - vec2(.060, .020)) * vec2(1., .7)), .0110)")]
CHEF='--chef' in sys.argv; who=[5] if CHEF else [1,2,3]; R=[]
yy,xx=np.mgrid[0:190,0:150]; Y0=(60-yy)/1000; X0=(xx-75)/1000; q0=np.abs(X0)
for j,i in enumerate(who):
    P=V[i]; v,r=np.load(S+f'frames/unwrap_{i+1}.npy'); ok=(v.min(-1)>.004)&(r.min(-1)>.004)&(Y0<.050)&(q0<.064); 
    if i==5: ok&=(X0>-.005)
    b=(P['brow0']+P['brow1'])/2; ok&=~((q0>.010)&(q0<.056)&(np.abs(Y0-b)<.0055)); ok&=CHEF|~((q0>.016)&(q0<.048)&(np.abs(Y0-.0002)<.0030)); ok&=~((q0<P['mouthW'])&(np.abs(Y0-P['mouthY'])<.0018)); k=np.flatnonzero(ok); q,Y,X=q0.flat[k],Y0.flat[k],X0.flat[k]
    F=np.stack([f(P,q,Y) for _,f,_ in Q],1); d=np.log(v.reshape(-1,3)[k])-np.log(r.reshape(-1,3)[k]); R.append((j,Y*10,X*10,F,d))
n=len(who); K=len(Q); M=np.concatenate([np.c_[np.zeros((len(Y),6*j)),np.ones(len(Y)),Y,X,Y*Y,Y*X,X*X,np.zeros((len(Y),6*(n-1-j))),F] for j,Y,X,F,d in R]); E=np.concatenate([d for *_,d in R]); J=np.concatenate([np.full(len(Y),j) for j,Y,*_ in R]); W0=np.array([1/(J==j).sum() for j in range(n)])[J]*len(J)/n; W=W0
reg=np.diag(([.5]+[20]*2+[60]*3)*n+[8. if CHEF else 25.]*K)
for _ in range(12): C=np.linalg.solve((M*W[:,None]).T@M+reg,(M*W[:,None]).T@E); e=np.abs(E-M@C).mean(1); W=W0/(1+(e/.25)**2)
print('ずれ 前',np.abs(E).mean().round(3),'後',np.abs(E-M@C).mean().round(3)); 
for k in range(K): print('  ',Q[k][0],C[6*n+k].round(2).tolist(),'残り',[round(float(np.mean((E-M@C)[(J==j)&(M[:,6*n+k]>.5)])),2) if ((J==j)&(M[:,6*n+k]>.5)).any() else None for j in range(n)])
for j,i in enumerate(who): print('人',i+1,'面の増分 定数',C[6*j].round(2).tolist())
J2=json.load(open(S+'frames/hall_shade.json')); names=[q[0] for q in Q]; key='chef' if CHEF else 'shade'; prev={x[2]:x[0] for x in J2.get(key,J2['shade'])}; f0=np.array([prev.get(nm,[0,0,0]) for nm in names]); poly=np.array(J2['poly'])
for j,i in enumerate(who): poly[i]+=C[6*j:6*j+6]
f1=f0+C[6*n:]; J2['poly']=poly.round(3).tolist(); J2[key]=[[f1[k].round(3).tolist(),Q[k][2],Q[k][0]] for k in range(K)]
if '--dry' not in sys.argv: json.dump(J2,open(S+'frames/hall_shade.json','w'),ensure_ascii=False)
