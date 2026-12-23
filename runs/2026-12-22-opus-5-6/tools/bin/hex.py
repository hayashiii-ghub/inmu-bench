"""16進の色に線形の倍率を掛ける: hex.py '#69765c' .52,.38,.45 ..."""
import sys
L=lambda v:((v/255+.055)/1.055)**2.4 if v/255>.04045 else v/255/12.92
G=lambda v:round(255*min(1,(1.055*v**(1/2.4)-.055 if v>.0031308 else v*12.92)))
def mul(h,r): return '#'+''.join('%02x'%G(L(int(h[1+2*i:3+2*i],16))*r[i]) for i in range(3))
if __name__=='__main__':
    a=sys.argv[1:]
    for h,r in zip(a[::2],a[1::2]): print(h,'→',mul(h,[float(x) for x in r.split(',')]))
