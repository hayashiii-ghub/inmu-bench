# 横顔のカット(27.84〜31.83拍)。目で読んだ点から、頭の向きと、腰からの位置のずれを出す
import sys; sys.path.insert(0,'.')
import json,numpy as np
exec(open('fitpose.py').read().split("if __name__")[0])
from headcmp import q2m,SC,EY
from resid import m2q,half
F3=dict(noseW=.0195,noseY=-.043,noseZ=.1095,mouthW=.0255,mouthY=-.0685,chinY=-.1173)
_p=pts
def pts(F):
    P=_p(F); P['earR']=[-.0800,-.0150,-.0135]; P['lobeR']=[-.0745,-.0465,-.002]; P['mR']=[-.0350,-.0650,.0785]; P['mL']=[.0350,-.0650,.0785]; P['tip'][1]+=.0045; P['ck']=[.047,-.030,.0815]; return P
O={508:dict(tip=[1364,484],eR=[1232,379],earR=[846,432],lobeR=[874,537],mR=[1270,670],chin=[1200,832]),
511:dict(tip=[1421,137],aR=[1371,168],earR=[771,63],lobeR=[792,179],mR=[1291,347],chin=[1202,585]),
520:dict(tip=[1284,556],aR=[1180,609],eR=[1137,434],eL=[1280,432],earR=[663,493],lobeR=[716,634],mR=[1091,760],mL=[1274,714],chin=[1116,1030]),
529:dict(tip=[1240,240],aR=[1150,272],eR=[1097,107],eL=[1251,114],earR=[623,124],lobeR=[665,255],mR=[1051,392],mL=[1238,360],chin=[1139,640]),
533:dict(tip=[1183,623],aR=[1089,638],eR=[1042,484],eL=[1194,480],earR=[590,518],lobeR=[632,653],mR=[996,785],mL=[1169,754],chin=[1021,1027]),
538:dict(tip=[1223,280],aR=[1133,301],eR=[1076,133],eL=[1238,133],earR=[613,143],lobeR=[659,274],mR=[1034,421],mL=[1209,390],chin=[1108,644]),
543:dict(tip=[1259,341],aR=[1164,377],eR=[1105,208],eL=[1268,208],earR=[653,225],lobeR=[691,362],mR=[1074,482],mL=[1259,453],chin=[1148,726]),
547:dict(tip=[1244,615],aR=[1143,636],eR=[1093,482],eL=[1255,474],earR=[659,526],lobeR=[697,657],mR=[1076,756],mL=[1251,747],chin=[1150,958])}
for _n,_c in ((529,(1297,240)),(533,(1242,623)),(538,(1279,277)),(543,(1319,331))): O[_n]['ck']=list(_c)   # 向こうのほおの輪かく
O.update({505:dict(earR=[973,355],tip=[1306,412],chin=[1188,659]),506:dict(earR=[936,466],tip=[1326,523],chin=[1177,792]),510:dict(earR=[728,143],tip=[1403,238],chin=[1165,681]),
513:dict(earR=[729,46],tip=[1404,125],chin=[1204,537]),515:dict(earR=[723,84],tip=[1383,182],chin=[1177,594]),517:dict(earR=[712,188],tip=[1371,299],chin=[1134,797]),
523:dict(earR=[656,281],lobeR=[691,402]),527:dict(earR=[649,75],tip=[1282,192],eR=[1108,34],eL=[1267,34],chin=[1127,592]),531:dict(earR=[602,231],tip=[1242,358],eR=[1077,231],chin=[1093,748]),
535:dict(earR=[590,421],tip=[1186,539],eR=[1056,412],eL=[1215,412],chin=[1097,913]),540:dict(earR=[650,71],tip=[1261,182],eR=[1077,49],eL=[1245,61],chin=[1147,578]),
545:dict(earR=[633,499],tip=[1244,626],eR=[1086,458],eL=[1244,451],chin=[1143,958]),549:dict(earR=[643,313],tip=[1268,433],eR=[1093,291],chin=[1141,760]),
551:dict(earR=[632,196],lobeR=[660,316]),553:dict(earR=[563,100])})
W=dict(chin=.12,mR=.7,mL=.8,lobeR=.6,earR=.8,tip=1.2)
def place(n,F,obs,w,ang,size=1):   # 向きを決めたまま、位置だけを合わせる
    c=M[n]['cam']; Rc=ry(r(c[3]))@rx(r(c[4])); f=538/np.tan(r(c[5])/2); P=pts(F); R=ry(r(ang[0]))@rx(r(ang[1]))@rz(r(ang[2])); K=list(obs); fixed=len(K)<3
    def res(v):
        o=[]
        for k in K:
            q=Rc.T@(v+R@np.array(P[k])-np.array(c[:3])); o+=[(957+f*q[0]/-q[2]-obs[k][0])*w.get(k,1),(538-f*q[1]/-q[2]-obs[k][1])*w.get(k,1)]
        if fixed: o+=[(-(Rc.T@(v-np.array(c[:3])))[2]-.62)*3000]
        return np.array(o)
    v=np.array(c[:3])+Rc@np.array([0,0,-.62])
    for _ in range(30):
        e=res(v); J=np.array([(res(v+np.eye(3)[j]*1e-5)-e)/1e-5 for j in range(3)]).T; v=v-np.linalg.lstsq(J,e,rcond=None)[0]
    return v,np.sqrt((res(v)**2).mean())
if __name__=='__main__':
    ns=sorted(O); bb=lambda n:((n-1)/30-4.189)*133/60; good=[n for n in ns if len(O[n])>=5 and n not in (508,511)]; A=[]
    for n in good: a,p,e,rms=fit(n,F3,O[n],W); A.append(a); print(n,'向き',a.tolist(),'残差',rms,{k:[int(q) for q in v] for k,v in e.items()})
    A=np.array(A); g=np.array(good,float); B=np.array(ns,float); k=np.exp(-.5*((B[:,None]-g[None])/3.2)**2)+1e-9*np.exp(-np.abs(B[:,None]-g[None])*.2); k/=k.sum(1,keepdims=True); S=k@A
    lead=np.clip((520-B)/12,0,1)[:,None]; S=S+lead*np.array([[5,3,1.5]]); rows=[]   # 出だしは少し横向きが強い
    for n,a in zip(ns,S):
        p,rms=place(n,F3,O[n],W,a); q=M[n]['p'][2]; y,x,z=r(a); R=ry(y)@rx(x)@rz(z); hh=q2m(half(np.array(q['qC']),m2q(R)))
        eye=np.array(q['N'])+hh@np.array([0,.085,.012])+R@np.array([0,.115,.012])+R@np.array([0,EY[2],0]); d=(p-eye)*1000
        print(n,round(bb(n),2),a.round(1).tolist(),d.round().tolist(),'距離',round(float(np.linalg.norm(p-np.array(M[n]['cam'][:3]))),2),'残差',rms.round(1)); rows.append([bb(n),*a.tolist(),*d.tolist()])
    json.dump(rows,open('side.json','w'))
