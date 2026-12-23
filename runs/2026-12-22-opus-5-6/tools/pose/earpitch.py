# 耳と目の高さの差から、頭の上下の向きを決め直す。体の目印の点(obs)の目・耳と、いまの頭の向きの表で投影したモデルの目・耳を比べる
import json,numpy as np,sys
sys.path.insert(0,'.'); sys.argv=['x']
O=np.array(json.load(open('obs.json'))); O[O[...,2]<=0]=np.nan
M={m['n']:m for m in json.load(open('model.json'))}; C=[json.loads(l) for l in []] or json.load(open('headcmp.json'))
r=np.radians
def ry(a): c,s=np.cos(a),np.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rx(a): c,s=np.cos(a),np.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def rz(a): c,s=np.cos(a),np.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
OFF=int(open('off.txt').read()) if __import__('os').path.exists('off.txt') else 126
for i in range(5):
    v=[]
    for h in C:
        if h['i']!=i or h['d']<28 or h['rms']>2.6: continue
        k=h['n']-OFF
        if k<0 or k>=len(O): continue
        o=O[k,i]; e=o[13:15]; a=o[15:17]
        if np.isnan(e[:,0]).any() or np.nanmax(np.where(np.isnan(a[:,2]),0,a[:,2]))<.4: continue
        y,x,z=r(h['meas']); R=ry(y)@rx(x)@rz(z)
        if abs(h['meas'][0])>25: continue
        ey=(e[0,:2]+e[1,:2])/2; d=np.hypot(*(e[0,:2]-e[1,:2]))
        for j in (0,1):
            if a[j,2]<.4 or np.isnan(a[j,0]): continue
            u=(e[0,:2]-e[1,:2])/d; w=np.array([-u[1],u[0]]); q=(a[j,:2]-ey)@w/d*64*np.cos(y)   # 目の線に直角な向きのずれ(mm, 下が正)
            s=1 if j==0 else -1; p=np.array([s*.0712,-.0165,-.0065])-np.array([0,0,.0872])
            v.append([h['n'],h['meas'][1],h['d'],abs(q) if 0 else (q if w[1]>0 else -q)])
    v=np.array(v); 
    if len(v)<5: print(i+1,'少ない',len(v)); continue
    # 頭の座標で耳は目より 16.5mm 下・93.7mm 奥。上下の向き x(+が下向き) のとき、耳の見かけの高さは -9.5cos + 93.7 sin
    pit=np.degrees(np.arcsin(np.clip((16.5-v[:,3])/93.7,-1,1))); 
    print(i+1,'点',len(v),'耳の下がりmm 中央値',np.median(v[:,3]).round(1),'耳からの向き',np.median(pit).round(1),'表の向き',np.median(v[:,1]).round(1),'差の中央値',np.median(pit-v[:,1]).round(1),'四分位',np.percentile(pit-v[:,1],[25,75]).round(1),' 近い顔だけ',np.median((pit-v[:,1])[v[:,2]>60]).round(1) if (v[:,2]>60).sum()>4 else '-')
