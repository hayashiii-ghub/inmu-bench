# 髪の外がわの線を、空との明るさの差で読む: outl.py コマ[:描画jpg] … → JSON {コマ:[[x,y]…]}
import sys,json; from PIL import Image, ImageFilter
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; R={}
for s in sys.argv[1:]:
    n,*p=s.split(':'); im=Image.open(S+(p[0] if p else 'f30h/%04d.jpg'%int(n))).convert('L').resize((1914,1076)).filter(ImageFilter.GaussianBlur(3)); px=im.load(); T=95; o=[]
    # 顔の中心（髪のある範囲）は目印から
    cx={'506':1040,'513':760,'520':800,'527':640,'534':780,'541':640,'548':880}[n]; yb={'506':560,'513':150,'520':700,'527':240,'534':690,'541':260,'548':600}[n]
    for y in range(8,yb,14):   # 左の縁
        if px[cx,y]>T: continue
        x=cx
        while x>2 and px[x,y]<=T: x-=1
        if x>4: o.append([x,y,0])
    for x in range(200,1500,14):   # 上の縁
        y=2
        if px[x,y]<=T: continue
        while y<300 and px[x,y]>T: y+=1
        if y<300: o.append([x,y,1])
    R[n]=o
json.dump(R,sys.stdout)
