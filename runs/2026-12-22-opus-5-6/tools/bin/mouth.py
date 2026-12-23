# 最初のカットの口もとを、動画(上)と描画(下)で並べる: mouth.py 出力 コマ…
import sys; from PIL import Image, ImageDraw
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,*N=sys.argv[1:]; N=[int(n) for n in N]; C=6; R=(len(N)+C-1)//C
o=Image.new('RGB',(C*320,R*516))
for k,n in enumerate(N):
    f=(n-128)/54; cy=480+int(130*f); w=int(150+80*f); b=(957-w,cy-int(w*.8),957+w,cy+int(w*.8))
    for j,p in enumerate(('f30h/%04d.jpg'%n,'frames/full_a_%s.jpg'%f'{(n-1)/30:.3f}')):
        im=Image.open(S+p).convert('RGB').resize((1914,1076)).crop(b).resize((316,253),Image.LANCZOS); ImageDraw.Draw(im).text((4,4),f'{n} b{((n-1)/30-4.189)*133/60:.2f}',fill=(255,255,0)); o.paste(im,((k%C)*320,(k//C)*516+j*256))
o.save(S+out,quality=92); print(o.size)
