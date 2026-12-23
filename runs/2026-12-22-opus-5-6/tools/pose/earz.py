import sys; sys.path.insert(0,'.')
exec(open('fitside.py').read().split("\nif __name__")[0])
# 耳の中心の位置を変えながら、5〜8点を目で読んだコマの頭の向きを合わせ直し、残差が最小になる所を探す
good=[520,529,533,538,543,547]
def total(ex,ey,ez,lz):
    global pts
    def pts(F):
        P=_p(F); P['earR']=[-ex,ey,ez]; P['lobeR']=[-ex+.003,ey-.0295,lz]; return P
    s=0; A=[]
    for n in good: a,p,e,rms=fit(n,F3,O[n],W); s+=rms**2; A.append(a[0])
    return (s/len(good))**.5,A
for ez in (-.0205,-.0135,-.0065,0,.006,.012):
    for ex in (.0735,.080): 
        r_,A=total(ex,-.0165,ez,ez+.0105); print('z=%.4f x=%.4f'%(ez,ex),'残差 %.2f'%r_,'左右の向き',[round(float(a)) for a in A])
