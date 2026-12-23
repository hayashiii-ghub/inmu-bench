import sys; from PIL import Image; import cmath
S='/private/tmp/claude-501/s/787324840394/scratchpad/'
for s in sys.argv[1:]:
    n,x,y=s.split(':')[:3]; p=(s.split(':')+[None])[3] or 'f30h/%04d.jpg'%int(n); x0,x1=map(int,x.split('-')); y0,y1=map(int,y.split('-'))
    im=Image.open(S+p).convert('L').resize((1914,1076)).crop((x0,y0,x1,y1)).resize((x1-x0,1),Image.BOX); v=[im.getpixel((i,0)) for i in range(x1-x0)]; N=len(v)
    k=45; m=[sum(v[max(0,i-k):i+k+1])/len(v[max(0,i-k):i+k+1]) for i in range(N)]; d=[a-b for a,b in zip(v,m)]
    best=sorted(((abs(sum(d[i]*cmath.exp(-2j*cmath.pi*i/P) for i in range(N)))/N*2,P) for P in range(18,150)),reverse=True)[:3]
    print(n,p[-12:],'周期px(振れ幅)',[(P,round(a,1)) for a,P in best],'平均',round(sum(v)/N))
