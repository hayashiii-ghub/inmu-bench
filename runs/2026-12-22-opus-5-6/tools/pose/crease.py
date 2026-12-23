import numpy as np, importlib.util as I
s=I.spec_from_file_location('sil','/private/tmp/claude-501/s/787324840394/scratchpad/pose/sil.py'); S=I.module_from_spec(s); s.loader.exec_module(S)
P=S.params(); f=P[1]; ys=np.arange(-.030,-.080,-.002)
def surf(z,y,g):
    a,b=0.,.1
    for _ in range(40):
        m=(a+b)/2
        if g(np.array([[m,y,z]]))[0]<0: a=m
        else: b=m
    return a
for name,g in (('全体',lambda p:S.face(p,f)),('mask',lambda p:S.mask(p,f))):
    for z in (.02,.045):
        x=np.array([surf(z,y,g) for y in ys])*1000; d=np.diff(x)
        print(name,'z=%.3f'%z,' '.join('%.2f'%v for v in d))
print('y',' '.join('%.0f'%(y*1000) for y in ys))
