# 顔の水平断面: 高さごとに、横位置 x での前面の奥行き(mm)
exec(open('sil.py').read().split("\nif __name__")[0])
F=params(); z=np.linspace(.0,.13,1301)
def sect(f,y,xs):
    o=[]
    for x in xs:
        d=face(np.stack([np.full_like(z,x),np.full_like(z,y),z],-1),f); i=np.where(d<0)[0]; o.append(z[i.max()]*1000 if len(i) else 0)
    return o
if __name__=='__main__':
    xs=np.array([0,12,20,25,30,34,38,42,46,50,55,60,65])/1000
    print('x    ',' '.join('%5.0f'%(x*1000) for x in xs))
    for k in (int(a) for a in (sys.argv[1:] or ['2'])):
        for y in (-.02,-.03,-.04,-.05,-.06,-.067,-.075,-.085,-.095,-.105): print('人%d %4.0f'%(k+1,y*1000),' '.join('%5.1f'%v for v in sect(F[k],y,xs)))
