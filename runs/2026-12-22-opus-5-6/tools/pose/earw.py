import sys; sys.path.insert(0,'.')
exec(open('fitside.py').read().split("\nif __name__")[0])
def pts(F):
    P=_p(F); P['earR']=[-.078,-.0165,-.0135]; P['lobeR']=[-.0745,-.046,-.003]; return P
for n in (533,547):
    a,p,e,rms=fit(n,F3,O[n],W); c=M[n]['cam']; Rc=ry(r(c[3]))@rx(r(c[4])); f=538/np.tan(r(c[5])/2); R=ry(r(a[0]))@rx(r(a[1]))@rz(r(a[2]))
    uv=lambda q:(lambda t:(round(float(957+f*t[0]/-t[2])),round(float(538-f*t[1]/-t[2]))))(Rc.T@(p+R@np.array(q)-np.array(c[:3])))
    print(n,a.round(1),'前の縁の候補 x=.0725:',[(z,uv([-.0725,-.0165,z])[0]) for z in (0,.005,.01,.015,.02,.025)]); print('   うしろの縁の候補 x=.088:',[(z,uv([-.088,-.0165,z])[0]) for z in (-.045,-.04,-.035,-.03,-.025,-.02)],'上下',uv([-.08,.0165,-.012])[1],uv([-.08,-.0465,-.004])[1])
