# 大写しの顔の向きと位置を、動画から目で読んだ点に合わせる(最小二乗)。出力は take.js の頭の行 [効き, 左右, 上下, かしげ, ...] の 3 角と目の位置
import json,sys,numpy as np
r=np.radians
def ry(a): c,s=np.cos(a),np.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rx(a): c,s=np.cos(a),np.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def rz(a): c,s=np.cos(a),np.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
M={m['n']:m for m in json.load(open('model.json'))}
# 頭の座標(m)。+x は踊り手の左=画面の右
def pts(F): return dict(eL=[.032,0,.0855],eR=[-.032,0,.0855],tip=[0,F['noseY']+.0084,F['noseZ']],sub=[0,F['noseY'],F['noseZ']-.017],mL=[F['mouthW'],F['mouthY'],.084],mR=[-F['mouthW'],F['mouthY'],.084],nL=[.0092,F['noseY']+.0012,F['noseZ']-.0125],nR=[-.0092,F['noseY']+.0012,F['noseZ']-.0125],aL=[F['noseW'],F['noseY']+.0076,F['noseZ']-.0228],aR=[-F['noseW'],F['noseY']+.0076,F['noseZ']-.0228],chin=[0,F['chinY']+.004,.079],earL=[.0745,-.0165,-.010],earR=[-.0745,-.0165,-.010])
def fit(n,F,obs,w={},scale=1):
    c=M[n]['cam']; Rc=ry(r(c[3]))@rx(r(c[4])); f=538/np.tan(r(c[5])/2); P=pts(F); K=list(obs)
    def res(v):
        R=ry(v[0])@rx(v[1])@rz(v[2]); o=[]
        for k in K:
            q=Rc.T@(np.array(v[3:])+R@(np.array(P[k])*scale)-np.array(c[:3])); o+=[(957+f*q[0]/-q[2]-obs[k][0])*w.get(k,1),(538-f*q[1]/-q[2]-obs[k][1])*w.get(k,1)]
        return np.array(o)
    v=np.array([r(c[3]),0,0,*(np.array(c[:3])+Rc@np.array([0,0,-.62]))]); lam=1e-3
    for _ in range(300):
        e=res(v); J=np.array([(res(v+np.eye(6)[j]*1e-5)-e)/1e-5 for j in range(6)]).T; H=J.T@J; d=np.linalg.solve(H+lam*np.diag(np.diag(H)),-J.T@e)
        if (res(v+d)**2).sum()<(e**2).sum(): v=v+d; lam=max(lam*.5,1e-9)
        else: lam*=4
    e=res(v).reshape(-1,2); return np.degrees(v[:3]).round(1),v[3:].round(4),{k:e[i].round(0).tolist() for i,k in enumerate(K)},np.sqrt((e**2).mean()).round(1)
if __name__=='__main__':
    F2=dict(noseW=.0195,noseY=-.043,noseZ=.1165,mouthW=.028,mouthY=-.0685,chinY=-.109); F4=dict(noseW=.0185,noseY=-.0407,noseZ=.1155,mouthW=.0237,mouthY=-.0664,chinY=-.115)
    for nz in (.106,.109,.112,.115,.118):
        a=fit(238,{**F2,'noseZ':nz},dict(eR=[841,474],eL=[1018,474],tip=[843,624],nL=[902,657],aL=[961,642],mL=[1000,768],chin=[930,942],earL=[1422,530]),dict(chin=.4,earL=.5),.976)
        b=fit(269,{**F4,'noseZ':nz},dict(eR=[953,420],eL=[1172,426],tip=[1158,592],nR=[1084,615],aR=[993,605],mR=[987,738],mL=[1144,711],chin=[1080,950],earR=[541,461]),dict(chin=.4,earR=.5),.961)
        print(nz,'人2',a[0],a[3],a[2]['tip'],a[2]['chin'],a[2]['earL'],'人4',b[0],b[3],b[2]['tip'],b[2]['chin'],b[2]['earR'])
    print(a,b)
