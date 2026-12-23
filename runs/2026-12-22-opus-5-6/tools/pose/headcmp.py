import json,numpy as np,sys
M={m['n']:m for m in json.load(open('model.json'))}; H=json.load(open('heads.json'))
def rx(a): c,s=np.cos(a),np.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def ry(a): c,s=np.cos(a),np.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rz(a): c,s=np.cos(a),np.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def q2m(q): x,y,z,w=q; return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def eul(m): return np.degrees([np.arctan2(m[0,2],m[2,2]),np.arcsin(np.clip(-m[1,2],-1,1)),np.arctan2(m[1,0],m[1,1])])   # YXZ: 左右, 上下(+で下向き), かしげ
r=np.radians; import re; LK=re.findall(r'scale: ([\d.]+), eye: (-?[\d.]+)',open('/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/body.js').read()); SC=[float(v[0]) for v in LK]; EY=[float(v[1]) for v in LK]; KD=[.953,.976,.993,.961,.956]; out=[]
for h in H:
    m=M.get(h['n'])
    if not m: continue
    c=m['cam']; Rc=ry(r(c[3]))@rx(r(c[4])); t=np.tan(r(c[5])/2); dx,dy=(h['x']-957)/538*t,-(h['y']-538)/538*t; ray=ry(-np.arctan(dx))@rx(np.arctan2(dy,np.hypot(1,dx)))
    Rh=Rc@ray@rz(r(-h['roll']))@ry(r(h['yaw']))@rx(r(h['pitch'])); p=m['p'][h['i']]; Rm=q2m(p['qH']); s=SC[h['i']]
    eye=np.array(p['HC'])+Rm@np.array([0,EY[h['i']],.0872*s]); v=Rc.T@(eye-np.array(c[:3])); px=957+538*v[0]/-v[2]/t; py=538-538*v[1]/-v[2]/t
    dist=.064*s*KD[h['i']]*np.cos(r(h['yaw']))/(h['d']/538*t)   # 両目の間から出した距離
    out.append(dict(n=h['n'],b=h['b'],i=h['i'],rms=h['rms'],d=h['d'],exp=h['ex'],meas=eul(Rh).round(1).tolist(),model=eul(Rm).round(1).tolist(),ex=round(float((px-h['x'])/h['d']*64)),ey=round(float((h['y']-py)/h['d']*64)),z=round(float(dist),2),zm=round(float(-v[2]),2),Rc=Rc.tolist(),eye=(np.array(c[:3])+Rc@(np.array([dx,dy,-1])*(-v[2]))).round(3).tolist()))
json.dump(out,open('headcmp.json','w'))
if __name__=="__main__" and len(sys.argv)>2:
    who=int(sys.argv[1]); st=float(sys.argv[2]); last=-9
    for o in out:
        if o['i']==who and o['b']-last>=st: last=o['b']; print(f"{o['b']:6.2f} 測{o['meas']} 今{o['model']} 目のずれ 横{o['ex']} 縦{o['ey']} 距離 {o['z']}/{o['zm']} 残{o['rms']} {o['d']:.0f}px {o['exp'] if len(sys.argv)>3 else ''}")
